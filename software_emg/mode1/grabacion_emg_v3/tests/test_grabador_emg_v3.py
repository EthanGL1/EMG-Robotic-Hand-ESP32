import csv
import contextlib
import io
import json
import math
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import warnings
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "grabador_emg_v3.py"
API = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
PROJECT = Path(__file__).resolve().parents[4]
DOCTOR = PROJECT / "software_emg" / "mode1" / "doctor.py"


def require(name):
    if name not in API:
        raise AssertionError(f"V3 contract missing: {name}")
    return API[name]


class SerialProtocolTests(unittest.TestCase):
    def test_v3_roundtrip_preserves_sequence_timestamps_adc_and_skew(self):
        build = require("build_v3_line")
        parse = require("parse_serial_line")
        line = build(12, 3456789, 2048, 1650.4, 1900, 1532.1, 37, 2)
        sample = parse(line)
        self.assertEqual(sample.sample_index, 12)
        self.assertEqual(sample.timestamp_us, 3456789)
        self.assertEqual(sample.emg1_raw, 2048)
        self.assertAlmostEqual(sample.emg1_mV, 1650.4, places=1)
        self.assertEqual(sample.emg2_raw, 1900)
        self.assertAlmostEqual(sample.emg2_mV, 1532.1, places=1)
        self.assertEqual(sample.channel_skew_us, 37)
        self.assertEqual(sample.deadline_misses, 2)

    def test_legacy_three_column_stream_remains_readable_and_marks_missing_raw(self):
        parse = require("parse_serial_line")
        sample = parse("123,1650,1710", fallback_sequence=9)
        self.assertEqual(sample.sample_index, 9)
        self.assertEqual(sample.timestamp_us, 123000)
        self.assertIsNone(sample.emg1_raw)
        self.assertEqual(sample.emg1_mV, 1650)
        self.assertEqual(sample.emg2_mV, 1710)
        self.assertEqual(sample.protocol_version, "legacy-v1")


class SignalProcessingTests(unittest.TestCase):
    def test_default_filter_contract_matches_archived_owo_settings(self):
        SignalProcessor = require("SignalProcessor")
        processor = SignalProcessor()
        config = processor.filter_config()
        self.assertEqual(config["bandpass_order"], 2)
        self.assertEqual(config["bandpass_hz"], [20.0, 450.0])
        self.assertEqual(config["notch_hz"], 60.0)
        self.assertEqual(config["notch_q"], 30.0)
        self.assertEqual(config["phase_mode"], "causal")
        self.assertEqual(config["rms_window_samples"], 150)
        signal = processor._signal
        numpy = processor._np
        bandpass = signal.butter(2, [20.0, 450.0], btype="bandpass", fs=1000, output="sos")
        notch_b, notch_a = signal.iirnotch(60.0, 30.0, fs=1000)
        notch = signal.tf2sos(notch_b, notch_a)
        numpy.testing.assert_allclose(
            processor.sos,
            numpy.vstack((notch, bandpass)),
            rtol=1e-12,
            atol=1e-12,
        )

    def test_rms_window_is_trailing_and_clears_without_padding(self):
        RmsWindow = require("RmsWindow")
        window = RmsWindow(2)
        self.assertIsNone(window.update(3.0))
        self.assertAlmostEqual(window.update(4.0), math.sqrt(12.5))
        self.assertAlmostEqual(window.update(0.0), math.sqrt(8.0))
        window.clear()
        self.assertIsNone(window.update(2.0))

    def test_threshold_calibration_uses_mean_sigma_and_hysteresis(self):
        HysteresisThreshold = require("HysteresisThreshold")
        detector = HysteresisThreshold(calibration_min_samples=3)
        detector.calibrate([1.0, 1.05, 0.95])
        self.assertAlmostEqual(detector.rest_mean, 1.0)
        self.assertAlmostEqual(detector.rest_std, math.sqrt(0.005 / 3))
        self.assertAlmostEqual(detector.activation_threshold, 1.0 + 3 * detector.rest_std)
        self.assertAlmostEqual(detector.release_threshold, 1.0 + 1.5 * detector.rest_std)
        self.assertEqual(detector.update(detector.activation_threshold + 0.1), "activo")
        self.assertEqual(detector.update((detector.activation_threshold + detector.release_threshold) / 2), "activo")
        self.assertEqual(detector.update(detector.release_threshold - 0.1), "reposo")

    def test_streaming_filter_uses_causal_bandpass_and_notch_independently_per_channel(self):
        SignalProcessor = require("SignalProcessor")
        Sample = require("Sample")
        Phase = require("Phase")
        processor = SignalProcessor(
            sample_rate_hz=1000,
            rms_window_samples=100,
            calibration_samples=100000,
            filter_warmup_samples=0,
        )
        phase = Phase("puno", "movement", 1, "T001", 3.0)
        outputs = []
        for index in range(3000):
            sample = Sample(
                index,
                index * 1000,
                2000,
                100.0 * math.sin(2 * math.pi * 60 * index / 1000),
                2000,
                100.0 * math.sin(2 * math.pi * 100 * index / 1000),
                0,
                0,
                "v3",
            )
            outputs.append(processor.process(sample, phase))
        tail = outputs[-500:]
        ch1_rms = math.sqrt(sum(item.emg1_filtered_mV**2 for item in tail) / len(tail))
        ch2_rms = math.sqrt(sum(item.emg2_filtered_mV**2 for item in tail) / len(tail))
        self.assertLess(ch1_rms, 1.0)
        self.assertGreater(ch2_rms, 30.0)
        config = processor.filter_config()
        self.assertEqual(config["bandpass_hz"], [20.0, 450.0])
        self.assertEqual(config["notch_hz"], 60.0)
        self.assertEqual(config["phase_mode"], "causal")
        self.assertEqual(config["rms_window_samples"], 100)

    def test_signal_processor_clears_filter_and_rms_state_on_discontinuity(self):
        SignalProcessor = require("SignalProcessor")
        Sample = require("Sample")
        Phase = require("Phase")
        processor = SignalProcessor(rms_window_samples=3, calibration_samples=100, filter_warmup_samples=0)
        phase = Phase("extension", "movement", 1, "T001", 3.0)
        first = Sample(10, 10000, 2000, 100.0, 2000, 110.0, 0, 0, "v3")
        after_gap = Sample(12, 12000, 2000, 120.0, 2000, 130.0, 0, 0, "v3")
        processor.process(first, phase)
        result = processor.process(after_gap, phase, quality_flags="sequence_gap;timestamp_gap")
        self.assertIn("filter_reset_discontinuity", result.processing_quality)
        self.assertIsNone(result.emg1_rms_mV)
        self.assertIsNone(result.emg2_rms_mV)

    def test_filter_warmup_restarts_only_for_the_channel_that_rails(self):
        SignalProcessor = require("SignalProcessor")
        Sample = require("Sample")
        Phase = require("Phase")
        processor = SignalProcessor(rms_window_samples=1, calibration_samples=100, filter_warmup_samples=2)
        phase = Phase("extension", "movement", 1, "T001", 3.0)
        processor.process(Sample(0, 0, 2000, 100.0, 2000, 110.0, 0, 0, "v3"), phase)
        processor.process(Sample(1, 1000, 4095, 100.0, 2000, 110.0, 0, 0, "v3"), phase)
        result = processor.process(Sample(2, 2000, 2000, 100.0, 2000, 110.0, 0, 0, "v3"), phase)
        self.assertIn("filter_warmup_emg1", result.processing_quality)
        self.assertNotIn("filter_warmup_emg2", result.processing_quality)

    def test_csv_keeps_raw_unfiltered_and_processed_channels_in_distinct_columns(self):
        SessionWriter = require("SessionWriter")
        Sample = require("Sample")
        Phase = require("Phase")
        ProcessedSample = require("ProcessedSample")
        with tempfile.TemporaryDirectory() as temp:
            writer = SessionWriter(Path(temp), "P004", "S004", {"filter": {"phase_mode": "causal"}})
            sample = Sample(0, 1000, 2048, 100.0, 2040, 110.0, 5, 0, "v3")
            processed = ProcessedSample(
                emg1_filtered_mV=12.5,
                emg2_filtered_mV=14.5,
                emg1_rms_mV=5.25,
                emg2_rms_mV=6.25,
                activation_flexors="activo",
                activation_extensors="reposo",
                activation_state="activo",
                processing_quality="ok",
                processing_time_ms=0.1,
            )
            writer.write(
                sample,
                Phase("pulgar", "movement", 2, "T003", 3.0),
                "ok",
                processed=processed,
                elapsed_s=4.5,
                phase_elapsed_s=0.5,
                timing={
                    "device_interval_us": 1000,
                    "device_jitter_us": 0,
                    "effective_sample_rate_hz": 1000.0,
                    "host_interarrival_ms": 1.0,
                },
            )
            result = writer.finish()
            with Path(result["csv_path"]).open("r", newline="", encoding="utf-8-sig") as stream:
                row = next(csv.DictReader(stream))
            self.assertEqual(row["emg1_raw"], "2048")
            self.assertEqual(row["emg1_mV"], "100.000")
            self.assertEqual(row["emg1_filtered_mV"], "12.500000")
            self.assertEqual(row["emg1_rms_mV"], "5.250000")
            self.assertEqual(row["emg2_filtered_mV"], "14.500000")
            self.assertEqual(row["activation_flexors"], "activo")
            self.assertEqual(row["activation_extensors"], "reposo")
            self.assertEqual(row["class_id"], "1")
            self.assertEqual(row["global_trial_index"], "3")
            self.assertEqual(row["movement_label_source"], "protocol")
            self.assertEqual(row["model_prediction"], "")
            self.assertEqual(row["time_from_start_s"], "4.500000")
            self.assertEqual(row["phase_elapsed_s"], "0.500000")
            self.assertEqual(row["data_integrity"], "valid")
            self.assertEqual(row["device_interval_us"], "1000")
            self.assertEqual(row["host_interarrival_ms"], "1.000000")

class SerialIntegrityTests(unittest.TestCase):
    def test_corrupted_crc_is_rejected(self):
        parse = require("parse_serial_line")
        build = require("build_v3_line")
        line = build(1, 1000, 100, 90.0, 110, 100.0, 8, 0)
        corrupted = line[:-1] + ("0" if line[-1] != "0" else "1")
        with self.assertRaises(require("ProtocolError")):
            parse(corrupted)

    def test_unrecognized_or_truncated_frame_is_rejected(self):
        parse = require("parse_serial_line")
        with self.assertRaises(require("ProtocolError")):
            parse("D3,1,1000,not-a-number")

    def test_legacy_stream_is_explicitly_marked_as_missing_raw_adc(self):
        parse = require("parse_serial_line")
        tracker = require("QualityTracker")()
        flags = tracker.update(parse("123,1650,1710", fallback_sequence=0))
        self.assertIn("legacy_raw_unavailable", flags)
        self.assertEqual(tracker.summary()["legacy_samples"], 1)

    def test_quality_tracker_marks_sequence_gap_adc_rail_and_firmware_overrun(self):
        parse = require("parse_serial_line")
        build = require("build_v3_line")
        tracker = require("QualityTracker")()
        tracker.update(parse(build(10, 1000, 100, 90.0, 150, 100.0, 9, 0)))
        flags = tracker.update(parse(build(12, 3000, 4095, 3300.0, 150, 100.0, 11, 1)))
        self.assertIn("sequence_gap", flags)
        self.assertIn("adc_near_rail_emg1", flags)
        self.assertIn("firmware_deadline_miss", flags)
        self.assertEqual(tracker.summary()["sequence_gaps"], 1)

    def test_quality_tracker_marks_timestamp_gap(self):
        parse = require("parse_serial_line")
        build = require("build_v3_line")
        tracker = require("QualityTracker")()
        tracker.update(parse(build(0, 1000, 100, 90.0, 150, 100.0, 9, 0)))
        flags = tracker.update(parse(build(1, 5000, 101, 91.0, 151, 101.0, 9, 0)))
        self.assertIn("timestamp_gap", flags)
        self.assertEqual(tracker.summary()["timestamp_gaps"], 1)

    def test_device_rate_remains_measurable_across_low_rate_and_missing_sequence_intervals(self):
        QualityTracker = require("QualityTracker")
        Sample = require("Sample")
        tracker = QualityTracker()
        tracker.update(Sample(0, 1000, 100, 90.0, 150, 100.0, 0, 0, "v3"))
        low_rate_flags = tracker.update(Sample(1, 5000, 101, 91.0, 151, 101.0, 0, 0, "v3"))
        self.assertIn("timestamp_gap", low_rate_flags)
        self.assertAlmostEqual(tracker.metrics()["effective_sample_rate_hz"], 250.0)

        tracker = QualityTracker()
        tracker.update(Sample(0, 1000, 100, 90.0, 150, 100.0, 0, 0, "v3"))
        missing_flags = tracker.update(Sample(3, 4000, 103, 93.0, 153, 103.0, 0, 0, "v3"))
        self.assertIn("sequence_gap", missing_flags)
        self.assertAlmostEqual(tracker.metrics()["effective_sample_rate_hz"], 1000.0)

    def test_sequence_wrap_duplicate_and_device_restart_are_counted_separately(self):
        QualityTracker = require("QualityTracker")
        Sample = require("Sample")
        tracker = QualityTracker()
        tracker.update(Sample(0xFFFFFFFF, 1000, 100, 90.0, 150, 100.0, 0, 0, "v3"))
        wrap_flags = tracker.update(Sample(0, 2000, 101, 91.0, 151, 101.0, 0, 0, "v3"))
        self.assertIn("sequence_wrap", wrap_flags)
        self.assertNotIn("sequence_gap", wrap_flags)
        duplicate_flags = tracker.update(Sample(0, 2000, 101, 91.0, 151, 101.0, 0, 0, "v3"))
        self.assertIn("duplicate_frame", duplicate_flags)
        restart_flags = tracker.update(Sample(0, 100, 102, 92.0, 152, 102.0, 0, 0, "v3"))
        self.assertIn("esp32_restart", restart_flags)
        self.assertEqual(tracker.summary()["sequence_wraps"], 1)
        self.assertEqual(tracker.summary()["duplicate_frames"], 1)
        self.assertEqual(tracker.summary()["esp32_restarts"], 1)

    def test_device_rate_and_jitter_are_measured_from_device_timestamps(self):
        QualityTracker = require("QualityTracker")
        Sample = require("Sample")
        tracker = QualityTracker()
        tracker.update(Sample(0, 1000, 100, 90.0, 150, 100.0, 0, 0, "v3"))
        tracker.update(Sample(1, 2000, 101, 91.0, 151, 101.0, 0, 0, "v3"))
        tracker.update(Sample(2, 3100, 102, 92.0, 152, 102.0, 0, 0, "v3"))
        metrics = tracker.metrics()
        self.assertEqual(metrics["device_interval_us"], 1100)
        self.assertAlmostEqual(metrics["effective_sample_rate_hz"], 2_000_000 / 2100)
        self.assertAlmostEqual(metrics["device_jitter_rms_us"], math.sqrt(5000))

    def test_d3_rejects_values_that_exceed_firmware_integer_width(self):
        parse = require("parse_serial_line")
        build = require("build_v3_line")
        with self.assertRaises(require("ProtocolError")):
            parse(build(0x100000000, 1000, 100, 90.0, 150, 100.0, 0, 0))
        with self.assertRaises(require("ProtocolError")):
            parse(build(1, 0x10000000000000000, 100, 90.0, 150, 100.0, 0, 0))


class HostTimingTests(unittest.TestCase):
    def test_host_interarrival_interval_and_jitter_are_not_device_latency(self):
        HostTimingTracker = require("HostTimingTracker")
        monitor = HostTimingTracker()
        self.assertIsNone(monitor.update(10.0)["host_interarrival_ms"])
        second = monitor.update(10.0011)
        third = monitor.update(10.0020)
        self.assertAlmostEqual(second["host_interarrival_ms"], 1.1)
        self.assertAlmostEqual(third["host_interarrival_ms"], 0.9)
        self.assertAlmostEqual(third["host_jitter_rms_ms"], 0.1)


class ProtocolAndExportTests(unittest.TestCase):
    def test_cli_rejects_personal_name_before_opening_serial_port(self):
        main = require("main")
        errors = io.StringIO()
        with mock.patch("serial.Serial") as open_serial:
            with contextlib.redirect_stderr(errors):
                result = main(["--port", "PORT_TEST", "--participant-id", "Personal Name"])
        self.assertEqual(result, 2)
        self.assertIn("ID seudónimo", errors.getvalue())
        open_serial.assert_not_called()

    def test_phase_lookup_respects_boundaries_and_end_of_protocol(self):
        phase_at_elapsed = require("phase_at_elapsed")
        phases = [
            require("Phase")("reposo", "calibration_rest", 0, "CAL", 10.0),
            require("Phase")("pulgar", "movement", 1, "T001", 3.0),
        ]
        self.assertEqual(phase_at_elapsed(phases, 0).trial_id, "CAL")
        self.assertEqual(phase_at_elapsed(phases, 10).trial_id, "T001")
        self.assertIsNone(phase_at_elapsed(phases, 13))

    def test_protocol_contains_eight_trials_per_active_class_and_404_seconds(self):
        make_protocol = require("make_protocol")
        phases = make_protocol(repetitions=8, seed=23)
        movements = {name: 0 for name in ("pulgar", "indice", "medio", "anular", "menique", "puno", "extension")}
        for phase in phases:
            if phase.phase == "movement":
                movements[phase.movement] += 1
        self.assertEqual(set(movements.values()), {8})
        self.assertEqual(sum(phase.duration_s for phase in phases), 404)
        self.assertEqual(phases[0].phase, "calibration_rest")
        self.assertEqual(phases[-1].phase, "final_rest")
        trial_ids = [phase.trial_id for phase in phases if phase.phase == "movement"]
        self.assertEqual(len(trial_ids), len(set(trial_ids)))

    def test_protocol_timings_and_repetitions_are_configurable_and_seeded(self):
        make_protocol = require("make_protocol")
        kwargs = {
            "repetitions": 2,
            "seed": 23,
            "calibration_rest_s": 2.0,
            "trial_rest_s": 1.0,
            "movement_s": 0.5,
            "final_rest_s": 1.0,
        }
        first = make_protocol(**kwargs)
        again = make_protocol(**kwargs)
        self.assertEqual(first, again)
        self.assertEqual(sum(phase.duration_s for phase in first), 24.0)
        self.assertEqual(first[0].duration_s, 2.0)
        self.assertEqual(first[-1].duration_s, 1.0)

    def test_protocol_position_reports_countdown_progress_and_global_trial(self):
        protocol_position = require("protocol_position")
        phases = require("make_protocol")(
            repetitions=1,
            seed=5,
            calibration_rest_s=1.0,
            trial_rest_s=0.5,
            movement_s=0.25,
            final_rest_s=0.5,
        )
        position = protocol_position(phases, 1.25)
        self.assertEqual(position.phase.phase, "trial_rest")
        self.assertAlmostEqual(position.phase_elapsed_s, 0.25)
        self.assertEqual(position.global_trial_index, 1)
        self.assertEqual(position.movements_completed, 0)
        self.assertAlmostEqual(position.progress, 1.25 / 6.75)
        self.assertAlmostEqual(position.remaining_s, 5.5)

    def test_csv_is_exported_with_required_fields_and_no_overwrite(self):
        SessionWriter = require("SessionWriter")
        Sample = require("Sample")
        Phase = require("Phase")
        required = {
            "participant_id", "session_id", "trial_id", "sample_index", "timestamp_us",
            "emg1_raw", "emg2_raw", "emg1_mV", "emg2_mV", "movement", "phase",
            "repetition", "signal_quality"
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            phase = Phase("reposo", "calibration_rest", 0, 0, 1)
            sample = Sample(0, 1000, 100, 80.5, 120, 95.2, 12, 0, "v3")
            first = SessionWriter(root, "P001", "SAME", {"protocol": "test"})
            first.write(sample, phase, "ok")
            out1 = first.finish(completed=True, summary={})
            csv1 = Path(out1["csv_path"])
            self.assertTrue(csv1.is_file())
            with csv1.open("r", newline="", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                self.assertTrue(required.issubset(set(reader.fieldnames)))
                rows = list(reader)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["movement"], "reposo")
            self.assertEqual(rows[0]["signal_quality"], "ok")
            first_bytes = csv1.read_bytes()
            second = SessionWriter(root, "P001", "SAME", {"protocol": "test"})
            second.write(sample, phase, "ok")
            out2 = second.finish(completed=True, summary={})
            self.assertNotEqual(Path(out1["csv_path"]).parent, Path(out2["csv_path"]).parent)
            self.assertEqual(csv1.read_bytes(), first_bytes)
            self.assertTrue(Path(out1["metadata_path"]).is_file())
            json.loads(Path(out2["metadata_path"]).read_text(encoding="utf-8"))

    def test_interrupted_recording_is_kept_as_partial_and_marked_incomplete(self):
        SessionWriter = require("SessionWriter")
        Sample = require("Sample")
        Phase = require("Phase")
        with tempfile.TemporaryDirectory() as temp:
            writer = SessionWriter(Path(temp), "P002", "S001", {"protocol": "test"})
            writer.write(
                Sample(0, 2000, 100, 80.5, 120, 95.2, 12, 0, "v3"),
                Phase("reposo", "calibration_rest", 0, 0, 1),
                "ok",
            )
            output = writer.finish(completed=False, summary={"reason": "user_stop"})
            csv_path = Path(output["csv_path"])
            self.assertTrue(csv_path.name.endswith(".partial.csv"))
            self.assertTrue(csv_path.is_file())
            metadata = json.loads(Path(output["metadata_path"]).read_text(encoding="utf-8"))
            self.assertFalse(metadata["completed"])
            self.assertEqual(metadata["summary"]["reason"], "user_stop")

    def test_synthetic_serial_frames_flow_through_quality_label_and_csv_export(self):
        record_frame = require("record_serial_frame")
        build = require("build_v3_line")
        tracker = require("QualityTracker")()
        Sample = require("Sample")
        Phase = require("Phase")
        with tempfile.TemporaryDirectory() as temp:
            writer = require("SessionWriter")(Path(temp), "P003", "S003", {"protocol": "integration"})
            phase = Phase("puno", "movement", 1, "T001", 3.0)
            first, first_flags = record_frame(
                writer, tracker, build(0, 1000, 100, 80.0, 120, 95.0, 10, 0), phase
            )
            second, second_flags = record_frame(
                writer, tracker, build(2, 3000, 4095, 3300.0, 121, 96.0, 10, 1), phase
            )
            self.assertIsInstance(first, Sample)
            self.assertIn("sequence_gap", second_flags)
            self.assertIn("adc_near_rail_emg1", second_flags)
            result = writer.finish(completed=True, summary=tracker.summary())
            with Path(result["csv_path"]).open("r", newline="", encoding="utf-8-sig") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[1]["movement"], "puno")
            self.assertEqual(rows[1]["signal_quality"], second_flags)
            self.assertIn("sample_rate_unvalidated", first_flags)
            self.assertNotIn("ok", first_flags)


class ArduinoSketchContractTests(unittest.TestCase):
    def test_acquisition_firmware_uses_nonconflicting_pins_and_v3_frame(self):
        sketch = PROJECT / "firmware" / "mode1" / "emg_grabar_v3" / "emg_grabar_v3.ino"
        self.assertTrue(sketch.is_file(), "Debe existir el firmware de grabación V3")
        source = sketch.read_text(encoding="utf-8")
        for required in (
            "PIN_EMG_FLEXOR = 34",
            "PIN_EMG_EXTENSOR = 35",
            "SAMPLE_RATE_HZ = 1000",
            "SERIAL_BAUD = 921600",
            '"D3,%"',
            "crc16",
        ):
            self.assertIn(required, source)
        self.assertNotIn("ESP32Servo", source)

    def test_acquisition_uses_one_calibrated_adc1_conversion_for_each_fixed_input(self):
        sketch = PROJECT / "firmware" / "mode1" / "emg_grabar_v3" / "emg_grabar_v3.ino"
        source = sketch.read_text(encoding="utf-8")
        for required in (
            "ADC_CHANNEL_6",
            "ADC_CHANNEL_7",
            "adc_oneshot_config_channel",
            "adc_oneshot_read",
            "adc_cali_raw_to_voltage",
            "ADC_ATTEN_DB_12",
            "ADC_BITWIDTH_12",
        ):
            self.assertIn(required, source)
        self.assertNotIn("analogReadMilliVolts", source)
        self.assertNotIn("analogRead(", source)

    def test_acquisition_uart_writes_complete_bounded_d3_frames_without_blocking(self):
        sketch = PROJECT / "firmware" / "mode1" / "emg_grabar_v3" / "emg_grabar_v3.ino"
        source = sketch.read_text(encoding="utf-8")
        for required in (
            "MAX_D3_FRAME_BYTES = 84",
            "SERIAL_BITS_PER_BYTE = 10",
            "static_assert",
            "Serial.availableForWrite()",
            "Serial.write(",
            "pending_deadline_misses",
        ):
            self.assertIn(required, source)
        maximum_line = "D3,4294967295,18446744073709551615,4095,3300,4095,3300,4294967295,4294967295,FFFF\n"
        frame_bytes = len(maximum_line.encode("ascii"))
        self.assertEqual(frame_bytes, 82)
        self.assertLessEqual(frame_bytes, 84)
        self.assertLess(frame_bytes * 10 * 1_000_000 / 921_600, 1_000)

    def test_five_servo_v2_keeps_the_approved_signal_pin_map(self):
        sketch = PROJECT / "firmware" / "mode3" / "v2" / "mano_abrir_cerrar_v2" / "mano_abrir_cerrar_v2.ino"
        self.assertTrue(sketch.is_file(), "Debe existir una copia versionada del sketch actualizado")
        source = sketch.read_text(encoding="utf-8")
        self.assertIn("{23, 22, 21, 19, 18}", source)
        self.assertIn("{34, 35}", source)
        self.assertIn("{32, 25}", source)
        self.assertIn("{33, 27}", source)
        servo_pins = {23, 22, 21, 19, 18}
        emg_pins = {34, 35}
        lead_off_pins = {32, 33, 25, 27}
        standalone_middle_servo_pin = 26
        self.assertTrue(servo_pins.isdisjoint(emg_pins | lead_off_pins))
        self.assertNotIn(standalone_middle_servo_pin, servo_pins | emg_pins | lead_off_pins)


if __name__ == "__main__":
    unittest.main(verbosity=2)

class DashboardAndLaunchTests(unittest.TestCase):
    def test_busy_serial_port_error_tells_user_to_close_serial_monitor(self):
        explain = require("friendly_serial_open_error")
        message = explain("PORT_TEST", PermissionError("Access is denied"))
        self.assertIn("PORT_TEST", message)
        self.assertIn("monitor serie", message.casefold())

    def test_version_flag_reports_python_application_version_without_opening_port(self):
        main = require("main")
        output = io.StringIO()
        with mock.patch("serial.Serial") as open_serial, contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as result:
                main(["--version"])
        self.assertEqual(result.exception.code, 0)
        self.assertIn("3.2.0", output.getvalue())
        open_serial.assert_not_called()

    def test_dashboard_has_four_panels_raw_filtered_rms_and_five_second_window(self):
        self.assertEqual(require("PLOT_WINDOW_SECONDS"), 5.0)
        create_dashboard_figure = require("create_dashboard_figure")
        import matplotlib
        matplotlib.use("Agg", force=True)
        import matplotlib.pyplot as plt

        figure, axes, lines = create_dashboard_figure(plt)
        try:
            self.assertEqual(len(axes), 4)
            self.assertEqual(
                [axis.get_title() for axis in axes],
                ["Flexores: cruda y filtrada", "Flexores: RMS", "Extensores: cruda y filtrada", "Extensores: RMS"],
            )
            self.assertEqual(
                set(lines),
                {"emg1_raw", "emg1_filtered", "emg1_rms", "emg2_raw", "emg2_filtered", "emg2_rms"},
            )
            self.assertIn("GPIO34", axes[0].get_ylabel())
            self.assertIn("GPIO35", axes[2].get_ylabel())
            self.assertEqual(len(lines["emg1_raw"].get_xdata()), 0)
        finally:
            plt.close(figure)

    def test_port_selection_is_generic_and_prompts_when_multiple_adapters_exist(self):
        select_serial_port = require("select_serial_port")
        SimpleNamespace = __import__("types").SimpleNamespace
        ports = [
            SimpleNamespace(device="COM4", description="CP210x USB to UART Bridge", hwid="USB VID:10C4"),
            SimpleNamespace(device="COM8", description="CH340 USB Serial", hwid="USB VID:1A86"),
        ]
        prompts = []
        selected = select_serial_port(
            ports,
            input_fn=lambda prompt: (prompts.append(prompt) or "2"),
            output_fn=lambda _text: None,
        )
        self.assertEqual(selected, "COM8")
        self.assertTrue(prompts)
        only_device = [SimpleNamespace(device="/dev/ttyUSB0", description="CP210x USB UART", hwid="USB")]
        self.assertEqual(select_serial_port(only_device), "/dev/ttyUSB0")
        with self.assertRaises(require("PortSelectionError")):
            select_serial_port([])

    def test_launch_without_available_serial_port_returns_friendly_status(self):
        main = require("main")
        errors, output = io.StringIO(), io.StringIO()
        with mock.patch("serial.tools.list_ports.comports", return_value=[]), mock.patch("serial.Serial") as open_serial:
            with contextlib.redirect_stderr(errors), contextlib.redirect_stdout(output):
                result = main([])
        self.assertEqual(result, 2)
        self.assertIn("puertos seriales", (errors.getvalue() + output.getvalue()).lower())
        open_serial.assert_not_called()

    def test_gui_startup_exception_closes_serial_and_reports_traceback(self):
        main = require("main")

        class FakeSerial:
            closed = False

            def close(self):
                self.closed = True

        port = FakeSerial()

        def fail_gui(*_args, **_kwargs):
            raise ImportError("Tk backend unavailable")

        errors = io.StringIO()
        with mock.patch("serial.Serial", return_value=port), mock.patch.dict(main.__globals__, {"RecorderGUI": fail_gui}):
            with contextlib.redirect_stderr(errors):
                result = main(["--port", "PORT_TEST", "--participant-id", "SUBJECT_01"])
        self.assertEqual(result, 1)
        self.assertTrue(port.closed)
        self.assertIn("Tk backend unavailable", errors.getvalue())

    def test_gui_run_exception_closes_serial_port(self):
        RecorderGUI = require("RecorderGUI")

        class TrackingSerial:
            closed = False

            def close(self):
                self.closed = True

        port = TrackingSerial()
        with tempfile.TemporaryDirectory() as temp:
            app = RecorderGUI(port, "PORT_TEST", "SUBJECT_002", temp, repetitions=1)
            with mock.patch.object(app, "_run_window", side_effect=RuntimeError("backend failure")):
                with self.assertRaisesRegex(RuntimeError, "backend failure"):
                    app.run()
        self.assertTrue(port.closed)

    def test_interactive_launch_collects_port_and_pseudonymous_participant(self):
        resolve_launch_details = require("resolve_launch_details")
        SimpleNamespace = __import__("types").SimpleNamespace
        args = require("build_argument_parser")().parse_args([])
        questions = []
        resolved = resolve_launch_details(
            args,
            ports=[SimpleNamespace(device="COM4", description="CP210x USB to UART Bridge", hwid="USB")],
            input_fn=lambda prompt: (questions.append(prompt) or "P012"),
            output_fn=lambda _text: None,
        )
        self.assertEqual(resolved.port, "COM4")
        self.assertEqual(resolved.participant_id, "P012")
        self.assertEqual(len(questions), 1)

    def test_direct_run_parser_keeps_defaults_and_exposes_protocol_configuration(self):
        parser = require("build_argument_parser")()
        defaults = parser.parse_args([])
        self.assertIsNone(defaults.port)
        self.assertEqual(defaults.repetitions, 8)
        self.assertEqual(defaults.calibration_rest_s, 10.0)
        self.assertEqual(defaults.trial_rest_s, 4.0)
        self.assertEqual(defaults.movement_s, 3.0)
        self.assertEqual(defaults.final_rest_s, 2.0)
        selected = parser.parse_args([
            "--port", "COM4", "--participant-id", "P021", "--repetitions", "2",
            "--calibration-rest", "5", "--trial-rest", "1", "--movement-duration", "2",
            "--final-rest", "1", "--seed", "17",
        ])
        self.assertEqual(selected.repetitions, 2)
        self.assertEqual(selected.seed, 17)
        self.assertEqual(selected.port, "COM4")

    def test_mode1_readme_documents_launch_csv_signal_and_latency_limits(self):
        readme = PROJECT / "software_emg" / "mode1" / "README_MODO1.md"
        self.assertTrue(readme.is_file())
        text = readme.read_text(encoding="utf-8").lower()
        for required in (
            "python 3.15.2",
            "serial port is not fixed",
            "emg1_raw",
            "emg1_filtered_mv",
            "portable",
            "requirements-mode1",
            "causal",
            "latency",
            "not verified",
            "mode 1",
            "filtfilt",
            "pinout.md",
            "electrical isolation",
        ):
            self.assertIn(required, text)


class Mode1DoctorTests(unittest.TestCase):
    def test_missing_packages_receive_install_guidance_without_opening_serial(self):
        result = subprocess.run(
            [sys.executable, "-S", str(DOCTOR)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("required Python packages are missing", result.stderr)
        self.assertIn("python -m pip install -r", result.stderr)
        self.assertNotIn("COM4", result.stderr)


class RecorderSafetyTests(unittest.TestCase):
    class FakeSerial:
        def reset_input_buffer(self):
            return None

        def close(self):
            return None

    def test_recording_requires_recent_d3_so_adc_columns_are_present(self):
        import time
        RecorderGUI = require("RecorderGUI")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P099", temp, repetitions=1, seed=1)
            gui.last_valid_at = time.monotonic()
            gui.start_recording()
            self.assertIsNone(gui.active_writer)
            gui.last_v3_at = time.monotonic()
            gui.start_recording()
            self.assertIsNotNone(gui.active_writer)
            self.addCleanup(gui.stop_recording, False, "test_cleanup")
            output = gui.active_writer.directory
            gui.stop_recording(completed=False, reason="test_stop")
            self.assertTrue((output / "recording.partial.csv").is_file())

    def test_preview_plot_prunes_all_series_to_a_synchronized_five_second_window(self):
        RecorderGUI = require("RecorderGUI")
        Sample = require("Sample")
        ProcessedSample = require("ProcessedSample")
        gui = RecorderGUI(self.FakeSerial(), "COM4", "P100", tempfile.gettempdir(), repetitions=1, seed=1)
        processed = ProcessedSample(1.0, 2.0, 3.0, 4.0, "sin_calibrar", "sin_calibrar", "sin_calibrar", "ok", 0.1)
        for second in range(10):
            sample = Sample(second, second * 1_000_000, 1000, float(second), 1100, float(second + 1), 0, 0, "v3")
            gui._append_plot_sample(float(second), sample, processed)
        self.assertLessEqual(gui.times[-1] - gui.times[0], require("PLOT_WINDOW_SECONDS"))
        self.assertEqual(len(gui.times), 6)
        self.assertTrue(all(len(series) == len(gui.times) for series in gui.curves.values()))


    def test_gui_record_path_accepts_synthetic_d3_and_writes_separate_raw_fields(self):
        import time
        RecorderGUI = require("RecorderGUI")
        build = require("build_v3_line")
        ReaderPacket = require("ReaderPacket")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P101", temp, repetitions=1, seed=1)
            now = time.monotonic()
            gui.last_valid_at = now
            gui.last_v3_at = now
            gui.start_recording()
            self.addCleanup(gui.stop_recording, False, "test_cleanup")
            frame = build(0, 1000, 2048, 1650.0, 2040, 1643.5, 12, 0)
            gui.incoming.put(ReaderPacket(time.monotonic(), frame))
            gui._refresh(None)
            self.assertEqual(gui.active_writer._rows, 1)
            output = gui.active_writer.directory
            gui.stop_recording(completed=False, reason="test_stop")
            with (output / "recording.partial.csv").open("r", newline="", encoding="utf-8-sig") as stream:
                row = next(csv.DictReader(stream))
            self.assertEqual(row["emg1_raw"], "2048")
            self.assertEqual(row["emg1_mV"], "1650.000")
            self.assertEqual(row["emg2_raw"], "2040")
            self.assertEqual(row["emg2_mV"], "1643.500")
            self.assertEqual(row["movement_label_source"], "protocol")
            self.assertEqual(row["model_prediction"], "")

    def test_prestart_d3_packet_is_not_written_as_calibration_sample(self):
        import time
        RecorderGUI = require("RecorderGUI")
        ReaderPacket = require("ReaderPacket")
        build = require("build_v3_line")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P102", temp, repetitions=1, seed=2)
            now = time.monotonic()
            gui.last_v3_at = now
            gui.start_recording()
            self.addCleanup(gui.stop_recording, False, "test_cleanup")
            gui.incoming.put(ReaderPacket(gui.record_started - 0.001, build(0, 1000, 2000, 1650, 2001, 1651, 0, 0)))
            gui._refresh(None)
            self.assertEqual(gui.active_writer._rows, 0)
            gui.stop_recording(False, "test_stop")

    def test_stop_saves_already_received_in_window_packets_before_closing_partial(self):
        import time
        RecorderGUI = require("RecorderGUI")
        ReaderPacket = require("ReaderPacket")
        build = require("build_v3_line")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P103", temp, repetitions=1, seed=3)
            now = time.monotonic()
            gui.last_v3_at = now
            gui.start_recording()
            self.addCleanup(gui.stop_recording, False, "test_cleanup")
            output = gui.active_writer.directory
            gui.incoming.put(ReaderPacket(time.monotonic(), build(0, 1000, 2000, 1650, 2001, 1651, 0, 0)))
            gui.stop_recording(False, "user_stop")
            with (output / "recording.partial.csv").open("r", newline="", encoding="utf-8-sig") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 1)

    def test_active_recording_rejects_duplicate_and_legacy_rows_before_dsp(self):
        import time
        RecorderGUI = require("RecorderGUI")
        ReaderPacket = require("ReaderPacket")
        build = require("build_v3_line")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P104", temp, repetitions=1, seed=4)
            now = time.monotonic()
            gui.last_v3_at = now
            gui.start_recording()
            self.addCleanup(gui.stop_recording, False, "test_cleanup")
            writer = gui.active_writer
            processor = gui.signal_processor
            timestamp = time.monotonic()
            frame = build(10, 10000, 2048, 1650.0, 2040, 1643.5, 12, 0)
            gui.incoming.put(ReaderPacket(timestamp, frame))
            gui.incoming.put(ReaderPacket(timestamp + 0.001, frame))
            gui.incoming.put(ReaderPacket(timestamp + 0.002, "11,1650,1643"))
            gui._refresh(None)
            self.assertEqual(writer._rows, 1)
            self.assertEqual(processor.samples_after_reset, [0, 0])
            self.assertEqual(gui.invalid_frame_counts["duplicate_frame"], 1)
            self.assertEqual(gui.invalid_frame_counts["legacy_not_recordable"], 1)
            gui.stop_recording(False, "test_stop")

    def test_known_queue_loss_and_missing_end_coverage_cannot_be_marked_complete(self):
        import time
        RecorderGUI = require("RecorderGUI")
        SessionWriter = require("SessionWriter")
        ReaderPacket = require("ReaderPacket")
        Phase = require("Phase")
        build = require("build_v3_line")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P105", temp, repetitions=1, seed=5)
            gui.tracker = require("QualityTracker")()
            gui.active_phases = [Phase("reposo", "calibration_rest", 0, "CAL", 0.1), Phase("medio", "movement", 1, "T001", 0.2)]
            gui.record_started = time.monotonic() - 0.4
            gui._session_queue_drops_at_start = 0
            gui.reader.dropped_lines = 20
            gui._reported_queue_drops = 0
            gui.last_valid_at = gui.record_started + 0.05
            gui.active_writer = SessionWriter(Path(temp), "P105", "S001", {"protocol_version": "v3"})
            gui.incoming.put(ReaderPacket(gui.record_started + 0.05, build(0, 1000, 2000, 1650, 2001, 1651, 0, 0)))
            gui._refresh(None)
            self.assertIsNone(gui.active_writer)
            directory = Path(temp) / "P105" / "S001"
            self.assertTrue((directory / "recording.partial.csv").is_file())
            metadata = json.loads((directory / "metadata.json").read_text(encoding="utf-8"))
            self.assertFalse(metadata["completed"])
            self.assertGreater(metadata["summary"]["host_queue_dropped_lines"], 0)
            self.assertEqual(metadata["summary"]["stop_reason"], "data_integrity_failure")

    def test_zero_variance_and_zero_baselines_are_rejected(self):
        Detector = require("HysteresisThreshold")
        detector = Detector(calibration_min_samples=3)
        for values in ([0.0, 0.0, 0.0], [1.0, 1.0, 1.0]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                detector.calibrate(values)
        self.assertFalse(detector.calibrated)

    def test_unavailable_channel_after_filter_reset_is_not_reported_as_rest(self):
        Processor = require("SignalProcessor")
        Sample = require("Sample")
        processor = Processor(rms_window_samples=1, calibration_samples=100, calibration_min_samples=1, filter_warmup_samples=3)
        for detector in processor.detectors:
            detector.calibrate([1.0, 1.1, 0.9])
        sample = Sample(1, 1000, 2000, 100.0, 2000, 100.0, 0, 0, "v3")
        result = processor.process(sample, quality_flags="sequence_gap")
        self.assertEqual(result.activation_state, "senal_no_disponible")
        self.assertEqual(result.activation_flexors, "calentamiento")

    def test_sustained_800_hz_device_stream_is_flagged_outside_filter_design_rate(self):
        Tracker = require("QualityTracker")
        Sample = require("Sample")
        tracker = Tracker()
        flags = ""
        for index in range(350):
            flags = tracker.update(Sample(index, index * 1250, 2000, 100.0, 2000, 100.0, 0, 0, "v3"))
        self.assertIn("sample_rate_out_of_range", flags)
        self.assertAlmostEqual(tracker.metrics()["effective_sample_rate_hz"], 800.0, delta=0.1)
        self.assertEqual(tracker.metrics()["device_rate_scope"], "rolling_last_1000_intervals")

    def test_sequence_wrap_with_missing_frames_counts_gap_not_restart(self):
        Tracker = require("QualityTracker")
        Sample = require("Sample")
        tracker = Tracker()
        tracker.update(Sample(0xFFFFFFFE, 1000, 100, 90.0, 150, 100.0, 0, 0, "v3"))
        flags = tracker.update(Sample(1, 4000, 103, 93.0, 153, 103.0, 0, 0, "v3"))
        self.assertIn("sequence_wrap", flags)
        self.assertIn("sequence_gap", flags)
        self.assertEqual(tracker.summary()["missing_samples"], 2)
        self.assertNotIn("esp32_restarts", tracker.summary())

    def test_protocol_repetitions_follow_performance_order_and_rest_cues_next_gesture(self):
        make_protocol = require("make_protocol")
        cue = require("phase_instruction")
        phases = make_protocol(repetitions=3, seed=42)
        movements = [phase for phase in phases if phase.phase == "movement"]
        seen = {}
        for phase in movements:
            seen[phase.movement] = seen.get(phase.movement, 0) + 1
            self.assertEqual(phase.repetition, seen[phase.movement])
        rest = next(phase for phase in phases if phase.phase == "trial_rest")
        following = next(phase for phase in phases if phase.phase == "movement" and phase.trial_id == rest.trial_id)
        self.assertIn(following.movement, cue(rest, phases))
        self.assertIn("reposo", rest.movement)

    def test_record_serial_frame_rejects_legacy_and_duplicate_before_write_or_dsp(self):
        with tempfile.TemporaryDirectory() as temp:
            writer = require("SessionWriter")(Path(temp), "P106", "S001", {})
            tracker = require("QualityTracker")()
            processor = require("SignalProcessor")()
            phase = require("Phase")("reposo", "calibration_rest", 0, "CAL", 1.0)
            record = require("record_serial_frame")
            try:
                with self.assertRaises(require("ProtocolError")) as legacy:
                    record(writer, tracker, "1,1.0,1.0", phase, signal_processor=processor)
                self.assertEqual(legacy.exception.code, "legacy_not_recordable")
                frame = require("build_v3_line")(5, 5000, 2000, 100.0, 2000, 100.0, 0, 0)
                record(writer, tracker, frame, phase, signal_processor=processor)
                before = processor.samples_after_reset[:]
                with self.assertRaises(require("ProtocolError")) as duplicate:
                    record(writer, tracker, frame, phase, signal_processor=processor)
                self.assertEqual(duplicate.exception.code, "duplicate_frame")
                self.assertEqual(writer._rows, 1)
                self.assertEqual(processor.samples_after_reset, before)
            finally:
                writer.finish(False, {})

    def test_reader_failure_is_persistent_even_when_notification_queue_is_full(self):
        import queue
        class BrokenSerial:
            def readline(self):
                raise OSError("device disconnected")
        output = queue.Queue(maxsize=1)
        output.put("full")
        reader = require("SerialReader")(BrokenSerial(), output)
        reader.run()
        self.assertEqual(reader.failure_message, "device disconnected")
        self.assertEqual(output.get_nowait(), "full")

    def test_manual_completion_with_insufficient_samples_is_downgraded_to_partial(self):
        import time
        RecorderGUI = require("RecorderGUI")
        Phase = require("Phase")
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(self.FakeSerial(), "COM4", "P107", temp, repetitions=1, seed=7)
            gui.tracker = require("QualityTracker")()
            gui.active_phases = [Phase("reposo", "calibration_rest", 0, "CAL", 0.1), Phase("medio", "movement", 1, "T001", 0.2)]
            gui.record_started = time.monotonic() - 0.5
            gui.active_writer = require("SessionWriter")(Path(temp), "P107", "S001", {"protocol_version": "v3"})
            output_dir = gui.active_writer.directory
            gui.stop_recording(True, "protocol_complete")
            self.assertTrue((output_dir / "recording.partial.csv").is_file())
            metadata = json.loads((output_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertFalse(metadata["completed"])
            self.assertEqual(metadata["summary"]["stop_reason"], "data_integrity_failure")
            self.assertEqual(metadata["summary"]["planned_movement_count"], 1)
            self.assertEqual(metadata["summary"]["completed_movement_count"], 0)

    def test_contiguous_synthetic_d3_protocol_can_finish_as_a_complete_session(self):
        import random
        import time
        from unittest.mock import patch
        RecorderGUI = require("RecorderGUI")
        ReaderPacket = require("ReaderPacket")
        build = require("build_v3_line")
        rng = random.Random(1902)
        with tempfile.TemporaryDirectory() as temp:
            gui = RecorderGUI(
                self.FakeSerial(), "COM4", "P109", temp, repetitions=1, seed=9,
                calibration_rest_s=2.5, trial_rest_s=0.02, movement_s=0.1, final_rest_s=0.05,
            )
            gui.last_v3_at = time.monotonic()
            gui.start_recording()
            output_dir = gui.active_writer.directory
            started = gui.record_started
            duration = sum(phase.duration_s for phase in gui.active_phases)
            count = round(duration * 1000)
            for index in range(count):
                noise1 = rng.gauss(0, 7.0)
                noise2 = rng.gauss(0, 8.0)
                frame = build(
                    index, index * 1000,
                    max(100, min(4000, int(2048 + noise1 * 3))), 1650.0 + noise1,
                    max(100, min(4000, int(2050 + noise2 * 3))), 1600.0 + noise2,
                    0, 0,
                )
                gui.incoming.put(ReaderPacket(started + index / 1000.0, frame))
            with patch.object(require("time"), "monotonic", return_value=started + duration + 0.01):
                gui._refresh(None)
            self.assertIsNone(gui.active_writer)
            self.assertTrue((output_dir / "recording.csv").is_file())
            metadata = json.loads((output_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertTrue(metadata["completed"])
            self.assertEqual(metadata["application_version"], require("MODE1_APP_VERSION"))
            self.assertEqual(set(metadata["dependency_versions"]), set(require("MODE1_DEPENDENCIES")))
            self.assertTrue(all(isinstance(version, str) and version for version in metadata["dependency_versions"].values()))
            self.assertEqual(metadata["summary"]["stop_reason"], "protocol_complete")
            self.assertTrue(metadata["summary"]["calibration"]["complete"])
            self.assertEqual(metadata["summary"]["samples_recorded"], count)
            self.assertEqual(metadata["summary"]["completed_movement_count"], 7)

    def test_status_exposes_participant_release_threshold_quality_and_connection(self):
        import time
        RecorderGUI = require("RecorderGUI")
        gui = RecorderGUI(self.FakeSerial(), "COM4", "P108", tempfile.gettempdir(), repetitions=1)
        gui.last_v3_at = time.monotonic()
        status = gui._status_text()
        for required in ("P108", "liberación", "conectado", "progreso"):
            self.assertIn(required.lower(), status.lower())


    def test_mode1_default_output_uses_existing_shared_recordings_folder(self):
        expected = PROJECT / "software_emg" / "mode1" / "grabaciones" / "raw"
        self.assertEqual(Path(require("DEFAULT_OUTPUT")).resolve(), expected.resolve())

    def test_owo_entrypoint_uses_v3_recorder_help_without_opening_com(self):
        import subprocess
        import sys
        owo = PROJECT / "software_emg" / "mode1" / "OWO.py"
        completed = subprocess.run(
            [sys.executable, str(owo), "--help"],
            capture_output=True, text=True, timeout=20, check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("--repetitions", completed.stdout)
        self.assertIn("--participant-id", completed.stdout)
        self.assertNotIn("No se pudo abrir", completed.stderr)
