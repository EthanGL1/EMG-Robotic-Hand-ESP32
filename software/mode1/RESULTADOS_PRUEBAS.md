# Resultados de verificación del Modo 1

**Fecha:** 8 de diciembre de 2026 · **Plataforma:** Windows x64 · **Python principal:** 3.15.2

| Verificación | Resultado | Alcance |
|---|---|---|
| Suite automatizada del grabador D3/V3 | PASS — 61/61 | Marcos seriales sintéticos, parsers, exportación y manejo de errores; sin señal ni participantes |
| Pruebas de herramientas del repositorio | PASS — 9/9 | Manifiestos, contrato estático de Modo 3 y rutas de datos |
| Sintaxis Python | PASS — 15/15 archivos | Análisis AST de los archivos del proyecto; se excluyeron entornos virtuales y cachés |
| Compilación de firmware mantenido | PASS — 5/5 | ESP32 core y ESP32Servo disponibles; ninguno fue cargado a una placa |
| OWO 3.2.0 `--version`, `--help`, `--list-ports` | PASS | Enumeración sin dispositivo; ningún puerto fue abierto |
| `doctor.py` | PASS | Dependencias directas detectadas: NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2 y pyserial 3.5 |
| `pip check` del Python base y `.venv-mode1` | PASS | No se detectaron dependencias rotas |
| `pip check` del entorno de análisis | PASS | CPython 3.12.16, 29 dependencias fijadas; NumPy 2.2.6, pandas 2.2.3, SciPy 1.15.3, scikit-learn 1.7.2, Matplotlib 3.10.3 y PyTorch 2.7.1 |
| Verificación de las 23 mallas STL | PASS | 48 cuerpos geométricos, 449 048 triángulos binarios y 22 454 332 bytes |
| Ancho de columnas de BOM | PASS | 18 filas de componentes, 10 columnas consistentes |
| ERC KiCad — esquemático base | FAIL | 38 violaciones registradas; requiere resolución eléctrica y de símbolos |
| ERC KiCad — variante sin LO | FAIL | 48 violaciones registradas; requiere resolución eléctrica y de símbolos |
| Adquisición con AD8232 / electrodos | NOT RUN | No se conectó hardware durante este cierre |
| Movimiento de servos, impresión y validación mecánica | NOT RUN | No se accionaron actuadores ni se imprimieron piezas |

Las pruebas automatizadas verifican lógica de software bajo fixtures sintéticos. No validan la señal analógica, tasa de muestreo física, calidad de contacto, seguridad eléctrica, fuerza, precisión angular, latencia extremo a extremo ni uso humano. Consulta [reproducibilidad](../../docs/REPRODUCIBILITY.md), [estado científico](../../docs/SCIENTIFIC_STATUS.md) y [problemas conocidos](../../docs/KNOWN_ISSUES.md).

El repositorio mantiene cinco sketches: tres utilidades/adquisición del Modo 1 y dos controladores independientes del Modo 3. Las versiones retiradas se recuperan desde el historial Git; no se compilaron como parte de este conjunto activo.
