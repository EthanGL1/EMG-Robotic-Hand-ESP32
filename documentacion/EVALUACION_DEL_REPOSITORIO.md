# Evaluación provisional del repositorio

## Límite de la calificación

El PDF oficial `Projects_Biomechanics_IIS2026_v2.pdf` no estaba accesible en los archivos locales revisados. Por ello, la calificación siguiente es una **estimación de auditoría**, no una interpretación oficial de la asignatura. Usa como provisional la distribución de seis criterios compartida previamente: 20 + 15 + 25 + 20 + 10 + 10 puntos. Confirma pesos y descriptores contra la rúbrica oficial antes de entregar.

La puntuación inicial se refiere al `origin/main` inspeccionado antes de esta rama (commit `0cf5464`); la posterior se refiere a las mejoras y pruebas registradas en esta rama. GitHub Actions compiló los seis sketches con ESP32 core 3.3.12 y 4.0.0 y ejecutó las suites Python, manifiestos y simulación sintética con éxito en el último run de `push` ([run 48481012360](https://github.com/EthanGL1/EMG-Robotic-Hand-ESP32/actions/runs/48481012360)). Esto verifica compilación de software; no sustituye la carga ni la validación física.

| Criterio | Calificación inicial | Calificación posterior | Evidencia | Aspectos pendientes | Prioridad |
|---|---:|---:|---|---|---|
| Diseño y fabricación 3D (20) | 13/20 | 15/20 | 23 STL, inventario geométrico, guía FDM y análisis de conductos/cortes en [Análisis biomecánico](ANALISIS_BIOMECANICO.md). | Fotos del prototipo propio, variante y ensamble exactos, material/perfil y tolerancias; prueba de ajuste físico. | Alta |
| Análisis biomecánico (15) | 3/15 | 8/15 | Longitudes reportadas, dimensiones proyectadas de STL y ecuaciones con supuestos explícitos; no se presentan estimaciones como medidas. | Medir DoF, rangos, recorrido, brazo efectivo, tensión, fuerza de prensión y error entre modelo y mano. | Muy alta |
| Control por EMG (25) | 14/25 | 18/25 | Firmware multigesto original conservado; candidato experimental con modo proporcional, umbral adaptativo y parada por software; 21 pruebas unitarias + 7 simuladas locales y compilación CI de los seis sketches en dos versiones del core. | Cargar en placa real, confirmar pinout, resolver conflicto LO/LED, probar mano/gestos y documentar fallos y seguridad. | Muy alta |
| Evaluación del desempeño (20) | 6/20 | 7/20 | Cinco registros, documentación de los esquemas y pruebas de análisis offline; la validación actual agrupa repeticiones de forma aleatoria. | Protocolo de la rúbrica con personas/sesiones, reposo e intentos; aciertos, falsas activaciones, latencia y gráficas de señal durante actuación. No afirmar generalización por la CV actual. | Muy alta |
| Documentación y reproducibilidad (10) | 5/10 | 8/10 | README, informe, comparación de repos, protocolo, referencias, trazabilidad, manifiestos SHA-256 y CI verde en el run de `push`. | Revisar PDF oficial, autoría/licencias y resolver permisos de los cinco CSV humanos ya presentes en la rama base antes de publicar. | Alta |
| Demostración y trabajo en equipo (10) | 2/10 | 3/10 | Repositorio organizado y trazabilidad de cambios preparada para revisión. | Fotos/video propios de la mano, demostración en vivo, roles y contribuciones confirmados por el equipo. | Alta |
| **Total estimado** | **43/100** | **59/100** | La mejora de 16 puntos refleja documentación, trazabilidad, código y pruebas automatizadas; se descuenta por permisos de datos no verificados. | La evidencia experimental y demostrativa sigue pendiente; no se estima una nota máxima por calidad visual o cantidad de archivos. | — |

## Acciones prioritarias antes de la entrega

1. **P0 — Rúbrica:** localizar y confirmar el PDF oficial; ajustar nombres, pesos, número de personas, intentos y entregables a su texto exacto.
2. **P0 — Privacidad:** verificar permisos escritos e institucionales para los cinco CSV humanos ya presentes en la rama base. Si no se acreditan, restringir el repo y evaluar retirar los datos y su historial público. No transferir muestras, bloques ni modelos de referencia hasta cerrar este punto.
3. **P0 — Seguridad y control:** revisar el esquema contra el prototipo; verificar fuente de servos, limitación de corriente de LED, tierras, topes y desconexión física; cargar un solo firmware elegido en una prueba de banco.
4. **P0 — Desempeño:** ejecutar el protocolo académico confirmado en el hardware real y registrar denominadores, falsas activaciones y latencias; no reutilizar pruebas sintéticas como evidencia de personas.
5. **P1 — Biomecánica:** medir rangos articulares, transmisión/tendón, fuerzas y corriente; anotar instrumentos, incertidumbre y condiciones.
6. **P1 — Fabricación/demostración:** agregar fotografías propias del prototipo y registrar material, impresión, ensamblaje, ajustes y fallos.
7. **P1 — Equipo y derechos:** confirmar autores y roles, atribución del código portado y licencia de materiales propios antes de fusionar/publicar.

## Mejoras de mayor valor con menor esfuerzo

- Adjuntar la rúbrica oficial y actualizar esta matriz: requiere poco trabajo y evita orientar el informe a requisitos equivocados.
- Añadir 4–6 fotografías auténticas del prototipo y una tabla corta de materiales/proceso: refuerza evidencia de fabricación y demostración rápidamente.
- Registrar la carga en placa y el pinout realmente usado: cierra una brecha clara del control sin producir una afirmación de desempeño.
- Medir repetidamente recorrido y fuerza con un protocolo sencillo e instrumento documentado: aporta valor biomecánico; requiere tiempo de laboratorio.
- Resolver LO/LED antes de elegir el controlador adaptativo: evita una incompatibilidad evidente y define cuál firmware se demuestra.
