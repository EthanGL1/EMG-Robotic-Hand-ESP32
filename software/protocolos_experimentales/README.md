# Protocolos experimentales anteriores

`grabar_abrir_cerrar.py` y `owo_multimovement_gui.py` implementan sesiones anteriores con protocolo de texto y serial a 921600 baud. Sus salidas raw se guardan bajo `datos/datos_originales/` y el puerto se detecta o se elige en ejecución. Estos scripts son herramientas de protocolo, no el grabador D3/V3 actual.

Cierra el Monitor Serie antes de iniciar. Los programas tienen efectos de adquisición/ventanas al ejecutarse y no son import-safe. Verifica cada formato serial frente al sketch compatible antes de capturar.
