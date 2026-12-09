# Software del proyecto

| Carpeta | Función | Entrada |
|---|---|---|
| `modo_1/` | Aplicación OWO 3.2.0 y grabador D3/V3 | `OWO.py` |
| `adquisicion/` | Grabador por protocolo numérico anterior | `grabar_emg_v2.py` |
| `protocolos_experimentales/` | Sesión abrir/cerrar y GUI de clases anteriores | `grabar_abrir_cerrar.py`, `owo_multimovement_gui.py` |
| `procesamiento_senales/` | Herramienta de evaluación de señal anterior | `revisar_calidad.py` |
| `aprendizaje_automatico/` | Entrenamiento y evaluación offline exploratoria | `modelo_emg_torch.py` |
| `dependencias/` | Versiones fijadas por entorno | `modo_1.txt`, `analisis_investigacion.txt` |
| `project_paths.py` | Rutas compartidas para datos originales y resultados | módulo de soporte |

Las utilidades anteriores usan protocolos de texto serial y pueden abrir puertos al ejecutarse. No son equivalentes a la aplicación actual ni se deben importar como librerías. Para datos nuevos, cierra Serial Monitor, confirma el adaptador serial y verifica los permisos de captura antes de iniciar.
