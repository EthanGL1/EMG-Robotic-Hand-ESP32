# Guía para colaboradores

## Cambios de software y firmware

- Conserva los nombres de variables, funciones, clases, rutas, comandos seriales, etiquetas y encabezados de datos que forman parte de las interfaces existentes.
- Mantén separados los protocolos D3/V3, los protocolos auxiliares de texto, el análisis offline y los dos firmwares alternativos del Modo 3.
- Documenta en español técnico. No presentes una configuración, una compilación o una prueba sintética como validación del hardware.
- Mantén los archivos de dependencias separados por entorno y evita añadir dependencias que no use el cambio.

## Datos, hardware y licencias

- No publiques CSV humanos, metadatos reidentificables ni resultados a nivel de participante sin permiso verificable de redistribución. El paquete público actual se limita a las 24 submuestras enumeradas en `datos/muestras_equilibradas/`; las capturas originales en `datos/datos_originales/` se ignoran por Git.
- Conserva las atribuciones de terceros y declara el alcance de las licencias. No atribuyas una licencia a datos, código o esquemáticos si no está documentada.
- Antes de energizar, revisa la limitación de corriente de los LEDs, la alimentación de los servos y el paro físico. Una revisión de archivos no confirma seguridad eléctrica ni mecánica.

## Integración

Describe el propósito del cambio y las rutas afectadas. Actualiza la documentación y los manifiestos cuando cambie el contenido distribuible. Integra los cambios autorizados en `main`; no dejes el cierre del proyecto pendiente únicamente en una rama temporal. No reescribas el historial ni uses `force push`.

Los scripts de mantenimiento y pruebas funcionales se conservan para quienes desarrollen cambios posteriores. Cada colaborador debe informar qué verificó, con qué entorno y qué quedó pendiente; los resultados de software no sustituyen las comprobaciones físicas.
