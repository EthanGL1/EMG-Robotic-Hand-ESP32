"""Source-level regression checks for the selected Modo 3 controller.

These checks protect key control-flow contracts. They do not simulate ESP32
timing, ADC behavior, PWM, wiring, or physical hand movement.
"""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
SKETCH = (
    ROOT
    / "firmware"
    / "mode3"
    / "multigesture_led_controller"
    / "multigesture_led_controller.ino"
)


def function_body(source: str, name: str) -> str:
    match = re.search(
        rf"\b(?:void|bool|int|float)\s+{re.escape(name)}\s*\([^)]*\)\s*\{{",
        source,
    )
    if not match:
        raise AssertionError(f"Function {name} was not found")
    opening = source.find("{", match.start())
    depth = 0
    for index in range(opening, len(source)):
        if source[index] == "{":
            depth += 1
        elif source[index] == "}":
            depth -= 1
            if depth == 0:
                return source[opening + 1 : index]
    raise AssertionError(f"Function {name} has unbalanced braces")


class Mode3ActiveContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = SKETCH.read_text(encoding="utf-8")

    def test_arm_interlock_precedes_all_servo_and_pose_updates(self) -> None:
        loop = function_body(self.source, "loop")
        enable = function_body(self.source, "habilitar")
        connect = function_body(self.source, "conectarServos")
        guard = loop.find("if(!armado) return;")
        arming = loop.find("if(reposoCuenta>=20 && !armado){armado=true; conectarServos();}")
        servo_dispatch = loop.find("mover();")
        pose_update = loop.find("pose!=pred")
        self.assertGreaterEqual(guard, 0, "unarmed classification must not actuate")
        self.assertGreaterEqual(arming, 0, "sustained rest must arm the controller")
        self.assertLess(arming, guard, "servo outputs become available only after arming")
        self.assertGreater(servo_dispatch, guard)
        self.assertGreater(pose_update, guard)
        self.assertNotIn("attach(", enable, "enabling must not start PWM before arming")
        self.assertIn("!armado", connect, "servo PWM connection must require the arm interlock")
        self.assertIn("conectado", connect, "servo outputs must attach only once per enable")
        self.assertEqual(connect.count("attach("), 1)

    def test_runtime_led_tracks_current_classification(self) -> None:
        loop = function_body(self.source, "loop")
        led_logic = function_body(self.source, "indicadoresLED")
        classification = loop.find("pred=clasificar();")
        indicator = loop.find("indicadoresLED(pred);")
        self.assertGreaterEqual(classification, 0)
        self.assertGreater(indicator, classification)
        self.assertRegex(led_logic, r"\?HIGH:LOW")
        self.assertIn("digitalWrite(PIN_LEDS[i],LOW)", self.source)
        self.assertIn("const int PIN_LEDS[5]={32,33,26,27,14};", self.source)
        self.assertRegex(self.source, r"const int RELAX=0, PUNO=1, ABRIR=2, MEDIO=3, DUDOSO=5;")
        self.assertIn("const int PULGAR=4;", self.source)

    def test_manual_calibration_preserves_selected_internal_mode(self) -> None:
        calibration = function_body(self.source, "calibrar")
        self.assertNotRegex(calibration, r"\bmodo\s*=\s*4\s*;")
        self.assertRegex(self.source, r"\bmodo\s*=\s*4\b")


if __name__ == "__main__":
    unittest.main()
