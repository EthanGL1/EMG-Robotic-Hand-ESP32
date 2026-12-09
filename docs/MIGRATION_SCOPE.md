# Alcance del paquete

El árbol activo contiene los desarrollos mantenidos del prototipo y documentación necesaria para instalarlos, ejecutarlos y evaluar sus límites.

- firmware/mode1/: firmware D3/V3 principal y sketches auxiliares de diagnóstico y protocolo.
- firmware/mode3/: exactamente dos controladores de mano, uno original colectivo y uno actualizado multigesto con LEDs.
- software/mode1/: OWO 3.2.0, grabador D3/V3, herramienta de diagnóstico y pruebas automatizadas.
- software/acquisition/: adquisición serial auxiliar.
- software/experimental_protocols/: protocolos de experimentación y visualización.
- software/signal_processing/: revisión de calidad de señal.
- software/machine_learning/: herramienta histórica de entrenamiento offline, sin modelo publicado ni enlace a firmware.
- software/requirements/: dependencias separadas por función.
- hardware/kicad/: fuentes editables disponibles; no hay esquemáticos completos de D3/V3 o de LEDs.
- hardware/bom/: BOM de electrónica y materiales con estados de verificación.
- cad/stl/: 23 mallas seleccionadas y documentación mecánica.
- data/raw_csv/: cinco archivos de origen intactos.
- data/processed_results/: destino documentado para salidas derivadas.
- docs/: instalación, arquitectura, seguridad, evidencia y checkpoints.
- tools/tests/: regresiones de rutas, manifiestos y firmware.

Las versiones de Modo 3 retiradas se recuperan del historial Git; no se duplican dentro del árbol activo. No se incluyen CAD paramétrico, STEP, G-code, perfiles de impresión específicos, modelo entrenado vigente ni validación física del conjunto. contexto/ permanece en su ubicación local y fuera de esta publicación.
