# Modelo EMG offline

`modelo_emg_torch.py` acepta un CSV como argumento o busca `emg_*.csv` en `data/raw_csv/`. Escribe el gráfico y el archivo `.pt` en `data/processed_results/` sin modificar el CSV de entrada.

El análisis produce un vector de rasgos por repetición y aplica validación estratificada aleatoria a esa matriz. El filtro de fase cero se ejecuta dentro de los segmentos aislados de cada repetición, por lo que una repetición vecina no aporta contexto al filtro. No se separan grupos de participante o sesión y los ensayos de un mismo registro pueden aparecer en varios pliegues. La prueba sintética se ejecuta con `python -B -m unittest discover -s software/machine_learning/tests -p "test_*.py" -v`. No se publica inferencia online ni se consume un modelo desde el firmware.
