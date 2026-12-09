# Software del proyecto

| Carpeta | Función | Entrada |
|---|---|---|
| `mode1/` | Aplicación OWO 3.2.0 y grabador D3/V3 | `OWO.py` |
| `acquisition/` | Grabador por protocolo numérico anterior | `grabar_emg_v2.py` |
| `experimental_protocols/` | Sesión abrir/cerrar y GUI de clases anteriores | `grabar_abrir_cerrar.py`, `owo_multimovement_gui.py` |
| `signal_processing/` | Herramienta de evaluación de señal anterior | `revisar_calidad.py` |
| `machine_learning/` | Entrenamiento/evaluación exploratoria offline | `modelo_emg_torch.py` |
| `requirements/` | Pinning separado para Modo 1 y análisis/entorno previo | `mode1.txt`, `research-analysis.txt` |
| `project_paths.py` | Rutas compartidas para datos raw y procesados | módulo de soporte |

Las utilidades anteriores usan protocolos de texto serial y pueden abrir puertos al ejecutarse. No son equivalentes a la aplicación actual ni se deben importar como librerías. Para datos nuevos, cierra Serial Monitor, confirma el adaptador serial y verifica los permisos de captura antes de iniciar.
