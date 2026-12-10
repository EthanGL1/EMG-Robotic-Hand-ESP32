# Referencias y recursos

Las fuentes de esta lista brindan contexto científico, especificaciones declaradas por fabricantes o procedencia de activos. No validan el montaje, los datos ni el desempeño de esta mano. Las referencias científicas y técnicas siguen el estilo APA 7; se añadió una fuente de procedimiento en una sección separada.

## Referencias científicas, técnicas y de procedencia

Analog Devices. (n.d.). *AD8232: Single-lead, heart rate monitor front end* (Rev. D) [Data sheet]. https://www.analog.com/media/en/technical-documentation/data-sheets/ad8232.pdf

Creative Commons. (n.d.). *Attribution-NonCommercial 3.0 Unported (CC BY-NC 3.0).* https://creativecommons.org/licenses/by-nc/3.0/

De Luca, C. J. (1997). The use of surface electromyography in biomechanics. *Journal of Applied Biomechanics, 13*(2), 135–163. https://doi.org/10.1123/jab.13.2.135

De Luca, C. J., Gilmore, L. D., Kuznetsov, M., & Roy, S. H. (2010). Filtering the surface EMG signal: Movement artifact and baseline noise contamination. *Journal of Biomechanics, 43*(8), 1573–1579. https://doi.org/10.1016/j.jbiomech.2010.01.027

Espressif Systems. (n.d.). *ADC calibration driver—ESP32—ESP-IDF Programming Guide.* Retrieved December 9, 2026, from https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/adc/adc_calibration.html

Hermens, H. J., Freriks, B., Disselhorst-Klug, C., & Rau, G. (2000). Development of recommendations for SEMG sensors and sensor placement procedures. *Journal of Electromyography and Kinesiology, 10*(5), 361–374. https://doi.org/10.1016/S1050-6411(00)00027-4

InMoov. (n.d.). *Hand i2.* https://inmoov.fr/hand-i2/

Langevin, G. (n.d.). *The new InMoov hand.* InMoov. https://inmoov.fr/inmoov-hand/

Ngeo, J., Tamei, T., & Shibata, T. (2014). Continuous and simultaneous estimation of finger kinematics using inputs from an EMG-to-muscle activation model. *Journal of NeuroEngineering and Rehabilitation, 11*, Article 122. https://doi.org/10.1186/1743-0003-11-122

TowerPro. (n.d.). *SG90 analog.* https://towerpro.com.tw/product/sg90-analog/

## Recurso de procedimiento

Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents* (arXiv:2609.00065). arXiv. https://doi.org/10.48550/arXiv.2609.00065

La ficha de arXiv consultada el 9 de diciembre de 2026 presenta la versión vigente v2. Esta fuente se cita por el uso de procedimientos documentales; no es evidencia científica del desempeño EMG o mecánico del prototipo.

## Correspondencia y alcance

- Los trabajos de De Luca y Hermens aportan contexto para adquisición, procesamiento y colocación de sensores sEMG. No validan por sí solos las frecuencias ni los umbrales elegidos en este código.
- Ngeo et al. estudian estimación continua de cinemática de dedos con una metodología distinta; no es una validación del modelo PyTorch ni del controlador de este proyecto.
- La ficha TowerPro se refiere al producto SG90 del fabricante. No confirma que los servos físicos del proyecto sean originales, esa variante o tengan las mismas especificaciones.
- Las páginas de InMoov y la licencia Creative Commons se usan para atribuir las mallas identificadas en los manifiestos. No establecen la procedencia de cada modificación ni una licencia para el resto del repositorio.
- La guía de Espressif describe calibración ADC para ESP-IDF; no verifica la calibración del ADC ni el cableado de esta placa Arduino.
