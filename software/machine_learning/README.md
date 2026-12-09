# Modelo EMG offline

`modelo_emg_torch.py` acepta un CSV como argumento o busca `emg_*.csv` en `data/raw_csv/`. Escribe el gráfico y el archivo `.pt` en `data/processed_results/` sin modificar el CSV de entrada.

El modelo lineal/MLP y la validación se diseñaron para exploración. La validación cruzada estratificada divide filas/ensayos del mismo registro, de modo que sus métricas no prueban generalización entre persona o sesión. No se publica inferencia online ni se consume el archivo `.pt` desde el firmware.
