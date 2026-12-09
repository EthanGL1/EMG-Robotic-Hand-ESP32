# Principios de ingeniería y validación

1. **Identidad por hash:** los sketches, CSV y mallas se registran mediante SHA-256; las fuentes del ZIP se identifican antes de reorganizar.
2. **Separación de modos:** D3/V3 registra señales; Modo 2 analiza datos offline; Modo 3 controla servos directamente desde el ESP32.
3. **Fuentes recuperables:** las versiones retiradas siguen en el historial Git. Las carpetas locales fuente y el ZIP original permanecen fuera del árbol público y sin modificación.
4. **Salidas en rutas conocidas:** datos de captura en `data/raw_csv/`; productos de análisis en `data/processed_results/`; el ignore no agrega automáticamente nuevos archivos CSV al repositorio.
5. **Evidencia delimitada:** compilación, tests y análisis estático no prueban cableado, muestreo físico, seguridad, movimiento, ajuste ni ensamble.
6. **Reproducibilidad de calibración:** documentar tiempos, modos, criterios internos, pines, baud y filtro por firmware; no equiparar una calibración temporizada a calidad de señal validada.
7. **Cambios mecánicos trazables:** conservar hashes, atribución y licencias del conjunto STL. No inferir perfiles ni G-code para impresoras desconocidas.
8. **Seguridad por diseño:** servos con alimentación independiente y revisión del rango; BOOT/`detach()` no es corte de potencia ni paro de emergencia.
9. **Datos humanos:** confirmar consentimiento y autorización de publicación antes de agregar nuevas grabaciones; los cinco CSV existentes se mantienen byte a byte y no se amplía su conjunto en esta actualización.
10. **Revisión colaborativa:** el PR se mantiene abierto para revisión. No se fuerza el push ni se fusiona automáticamente a `main`.
