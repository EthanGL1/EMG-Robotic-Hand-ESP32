# Mode 1 D3/V3 acquisition firmware

- Purpose: acquire two AD8232 output channels and stream D3 frames with sequence, device timestamp, raw ADC, mV, channel skew, deadline-miss count, and CRC-16.
- Configured inputs: GPIO34 and GPIO35.
- Target settings: 12-bit ADC, paired 1 kHz frames, 921600 baud. These targets have not been measured on a connected board in this snapshot.
- Does not control servos or read LO pins.
- SHA-256: 36A4D3E2FDB2641807E8A18AC8CF8E91E3C6237D14D9F149614E033738DB641E.

