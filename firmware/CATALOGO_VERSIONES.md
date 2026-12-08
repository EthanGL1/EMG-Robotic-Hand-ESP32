# Firmware version catalogue

All paths below contain the exact versioned source copied from the private workspace and identified by SHA-256. Buildability does not imply upload or physical validation.

| Mode | Version | Repository path | SHA-256 | Status |
|---|---|---|---|---|
| Mode 1 acquisition | D3/V3 | mode1/emg_grabar_v3/emg_grabar_v3.ino | 36A4D3E2FDB2641807E8A18AC8CF8E91E3C6237D14D9F149614E033738DB641E | Two-channel D3 acquisition; target 1 kHz, 921600 baud; no servos; live rate not measured |
| Mode 3 hand control | V1 originalisimo | mode3/v1_originalisimo/mano_abrir_cerrar/mano_abrir_cerrar.ino | 086AAC1725D0B798AF07A6D24E1892393DE1949D6BFCF5EA687FC471480E5E05 | Distinct historical copy |
| Mode 3 hand control | V1 historical | mode3/v1_historico/mano_abrir_cerrar/mano_abrir_cerrar.ino | B7EE737D7B31A9CA10C444B510FB795B53D8F9F796B0F5551543D3A70CE6C871 | Different source hash from originalisimo |
| Mode 3 hand control | V2 | mode3/v2/mano_abrir_cerrar_v2/mano_abrir_cerrar_v2.ino | EF988508244B2370323F549DFF2EBAAF879B0B75FD1EF499BC8A6D37ED800F01 | Historical collective control |
| Mode 3 hand control | V3 latency | mode3/v3_latency/mano_abrir_cerrar_v3_latency/mano_abrir_cerrar_v3_latency.ino | 61F7733AE8380FA5FA6E885BDC3232CB38C0889941D968EC01490A25CA9B3DE6 | Historical collective control |
| Mode 3 hand control | V4 baseline | mode3/v4_baseline/mano_abrir_cerrar_v4_latency/mano_abrir_cerrar_v4_latency.ino | A9246D798DBC0802FDB38AC0E4E1BCC9AED943D5510453E47852D8E55979B240 | Manuscript baseline; not physically tested |
| Mode 3 hand control | V5 candidate | mode3/v5_candidate/mano_abrir_cerrar_v5_sensibilidad_candidato/mano_abrir_cerrar_v5_sensibilidad_candidato.ino | E1F294840BA087D7661712BBB5C4F75A629AE7B5910AA22994B2B543C7093DC7 | Compile-only candidate; not physical baseline |

For Mode 3 V4 results and timing limits, see ../docs/ENGINEERING_PILLARS.md. Do not treat the Mode 1 D3/V3 acquisition sketch as a hand-control firmware.

