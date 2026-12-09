# Firmware de adquisición Modo 1 D3/V3

- Función: adquirir dos canales de salida AD8232 y transmitir tramas D3 con secuencia, marca temporal del dispositivo, ADC bruto, milivoltios, diferencia temporal entre canales, contador de incumplimientos de plazo y CRC-16.
- Entradas configuradas: GPIO34 y GPIO35.
- Parámetros de código: ADC de 12 bits, objetivo de tramas pareadas de 1 kHz y 921600 baudios. La tasa requiere medición en una placa conectada.
- No controla servos ni lee pines LO.
- SHA-256: `36A4D3E2FDB2641807E8A18AC8CF8E91E3C6237D14D9F149614E033738DB641E`.
