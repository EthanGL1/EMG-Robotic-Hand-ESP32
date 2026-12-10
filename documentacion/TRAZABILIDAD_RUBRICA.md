# Trazabilidad académica provisional

## Fuente y límite de esta evaluación

El PDF oficial de la rúbrica no estaba disponible en el espacio de trabajo durante esta revisión. La distribución de puntos de abajo procede de un resumen de seis criterios compartido para el proyecto y **debe confirmarse contra la versión oficial de la asignatura antes de entregar**. La matriz relaciona evidencia del repositorio; no sustituye la calificación del docente ni las pruebas físicas.

| Criterio provisional | Puntos | Evidencia actual del repositorio | Falta para cerrar el criterio |
|---|---:|---|---|
| Diseño y fabricación 3D | 20 | Inventario de 23 STL, manifiestos, guía general FDM y atribución de piezas InMoov. | Confirmar variante ensamblada; fotografías propias del prototipo y piezas; material, impresora, laminado, orientación, tolerancias y ajuste medidos. El inventario no demuestra por sí solo una impresión funcional. |
| Análisis biomecánico | 15 | Longitudes reportadas por el equipo, cortes geométricos aportados y estimaciones con supuestos explícitos en [Análisis biomecánico](ANALISIS_BIOMECANICO.md). | Medir grados de libertad, rango articular, trayectoria y brazo de momento del tendón, radio efectivo, tensión y fuerza de prensión. |
| Control por EMG | 25 | Firmware multigesto vigente de Ethan y candidato adaptativo separado. El candidato añade RMS/MAV, normalización, umbral adaptativo, modo proporcional, cocontracción y parada por software; 21 pruebas unitarias y 7 verificaciones en un simulador ESP32 pasan localmente con señales sintéticas. | El candidato no está validado en placa ni con la mano; no conserva LED y tiene conflicto de pines LO/LED, por lo que LO queda desactivado por defecto. Compilar con versiones reales, revisar pinout/fuente/topes, cargar en banco y comprobar gestos. La compilación y simulación no prueban desempeño ni seguridad física. |
| Evaluación del desempeño | 20 | El análisis offline implementa características por repetición y validación cruzada estratificada. Los registros tienen distintos esquemas y cantidades por clase, descritos en [Datos y modelos](DATOS_Y_MODELOS.md). | El resumen de rúbrica disponible indica evaluación cuantitativa con al menos dos sujetos, cinco minutos de reposo para activaciones falsas, 20 intentos de actuación y gráficas de señal cruda, envolvente y umbral; confirmar los detalles en el PDF oficial. Separar sujetos/sesiones cuando corresponda y reportar denominadores, aciertos, falsos disparos y latencia. La validación aleatoria por repetición no prueba generalización entre sesiones/personas. |
| Documentación y reproducibilidad | 10 | Guías de uso, arquitectura, pines, datos, limitaciones, referencias, dependencias fijadas, manifiesto SHA-256 y workflow de pruebas/compilación. | Confirmar el PDF de rúbrica, versiones reales de hardware/software, revisión del equipo y decisiones de licencia/autores. El CI no procesa CSV humanos ni publica métricas. |
| Demostración y trabajo en equipo | 10 | El repositorio incluye firmware, esquema, CAD y documentación técnica. | Incorporar evidencia de demostración propia y registro de roles/aportes confirmado por el equipo; no inventar nombres, tareas ni resultados. |

## Condición de seguridad

El software y una compilación no acreditan aislamiento eléctrico, seguridad en contacto humano ni parada de emergencia. Revisar la alimentación real de los servos, la limitación de corriente de cada LED, el cableado, las señales de desconexión y un interruptor físico antes de conectar electrodos o hacer pruebas con la mano energizada.

## Lectura de estados

- **Documentado:** existe un archivo rastreable en este repositorio.
- **Implementado:** el código contiene la lógica; no implica que el equipo la haya compilado o usado.
- **Verificado por prueba de software:** pasó una prueba automatizada con su alcance descrito.
- **Validado físicamente:** requiere evidencia del prototipo real; no se asigna esta etiqueta por tener STL, esquemas o código.

Los puntos provisionales y la estimación antes/después se presentan en el informe de auditoría entregado junto con el pull request. Las mejoras de documentación y CI no reemplazan experimentos ni evidencia del equipo.
