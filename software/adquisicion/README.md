# Software de adquisición

`grabar_emg_v2.py` conserva un protocolo de captura de texto anterior a D3/V3. Detecta adaptadores USB serie conocidos o permite pasar el puerto por argumento. Genera archivos con marca temporal en `datos/datos_originales/` y puede importar `software/procesamiento_senales/revisar_calidad.py`.

La secuencia experimental, baudios y formato de columnas pertenecen a esa combinación de firmware/software. No uses el grabador con D3/V3 ni con el controlador Modo 3.
