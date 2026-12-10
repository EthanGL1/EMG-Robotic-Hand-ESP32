# Registro de asistencia de IA

Este registro identifica asistencia automatizada empleada para preparar esta rama. La responsabilidad académica y la revisión final corresponden a las personas autoras del proyecto.

| Fecha | Herramienta | Asistencia | Archivos afectados | Revisión pendiente |
|---|---|---|---|---|
| 2026-12-09 | OpenAI Codex | Auditoría del repositorio; propuesta de organización y README; pruebas de software; verificación de manifiestos; workflow de CI y compilación; integración de análisis geométrico reportado por el equipo con ecuaciones y limitaciones. | `README.md`, `REPORTE.md`, `documentacion/`, `firmware/compile_all.sh`, `herramientas/build_release_manifests.py`, `herramientas/pruebas/`, `.github/workflows/quality.yml`. | El equipo debe revisar y entender cada cambio, confirmar los datos geométricos y la procedencia de la figura, ejecutar/inspeccionar el CI y completar las mediciones físicas pendientes. |
| 2026-12-09 | OpenAI Codex | Traslado y adaptación del controlador EMG experimental del repositorio local de referencia proporcionado por el usuario; ajuste del sentido del pulgar, parada por serie, LO desactivado por defecto; incorporación de pruebas C++ sintéticas y un simulador ESP32. | `firmware/modo_3/control_adaptativo_emg/`, `firmware/pruebas/control_adaptativo/`, `firmware/compile_all.ps1`, `.github/workflows/quality.yml`, documentación asociada. | El equipo debe confirmar autoría/licencia del código previo (registrado como asistido por Claude en la referencia), revisar el algoritmo y pinout, resolver GPIO compartidos y validar en placa/mano antes de usarlo. |

No se añadieron grabaciones, pesos de modelos, métricas derivadas de participantes, credenciales ni datos nuevos. Las pruebas C++ del controlador nuevo usan señales sintéticas; GitHub Actions prueba código sintético, comprueba hashes y compila sketches. No lee los CSV sEMG publicados ni carga resultados de personas.

## Recurso de procedimiento

Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*. arXiv:2609.00065. https://doi.org/10.48550/arXiv.2609.00065

Esta referencia describe un recurso de procedimientos para agentes; no es evidencia científica de desempeño del prototipo. La ficha de arXiv consultada identifica la versión vigente como v2 y los cinco autores.
