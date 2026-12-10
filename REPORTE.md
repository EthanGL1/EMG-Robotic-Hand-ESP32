# Mano robótica controlada por EMG con ESP32

## Resumen ejecutivo

Este informe describe el alcance que puede comprobarse en el repositorio: firmware ESP32 para adquisición y accionamiento, herramientas Python para adquisición/análisis offline, cinco archivos CSV sEMG publicados, una selección de 23 mallas STL, un esquemático KiCad del Modo 3, un candidato experimental de control adaptativo con pruebas sintéticas y documentación de uso, datos y límites.

El proyecto se presenta como prototipo universitario, no como dispositivo médico ni prótesis validada. El repositorio distingue tres flujos: captura EMG, análisis offline y control de servos. El modelo PyTorch no se ejecuta en el ESP32; el control multigesto usa umbrales y patrones calibrados. Las pruebas de software no sustituyen compilación/carga local, movimiento físico, mediciones biomecánicas ni revisión de seguridad.

## 1. Objetivo y alcance

Documentar de forma reproducible el sistema de adquisición, análisis y control EMG de una mano robótica, junto con su electrónica, CAD distribuido y límites de la evidencia disponible. La revisión se limita a archivos rastreados en el repositorio y a las pruebas automatizadas existentes. Los valores marcados como reportados proceden del equipo y no se presentan como mediciones independientes.

## 2. Arquitectura

| Modo | Entrada y procesamiento | Salida | Evidencia y límite |
|---|---|---|---|
| 1: captura | Dos canales sEMG y protocolo D3/V3 en el ESP32; OWO/Python recibe los datos por puerto serial. | Visualización y registros CSV/JSON. | El objetivo de muestreo configurado no es una medición de tasa efectiva. La captura no acciona la mano en tiempo real. |
| 2: análisis | CSV históricos compatibles; segmentación por repetición, filtrado y extracción de características; clasificador PyTorch lineal o MLP. | Métricas/gráficas y modelo local. | La validación cruzada divide repeticiones, no participantes ni sesiones independientes; no demuestra generalización externa. |
| 3: control | Firmware multigesto vigente y, por separado, un candidato adaptativo con umbrales/RMS/MAV; también existe un ciclo temporizado sin EMG. | El controlador vigente envía comandos a servos e indicadores LED; el candidato adaptativo solo controla servos. | Ninguno usa el modelo PyTorch. Pruebas sintéticas no prueban movimiento, seguridad ni desempeño físico. |

**Figura 1. Arquitectura del sistema.** Las rutas de captura, análisis y control son independientes.

```mermaid
flowchart LR
    accTitle: Arquitectura de la mano EMG
    accDescr: Dos canales sEMG se dirigen a captura o control. La captura produce CSV para análisis offline; el controlador multigesto gobierna servos y LED. El candidato adaptativo y el ciclo sin EMG son firmware alternativos.
    sensor_a[AD8232 canal A] -->|GPIO34| capture[ESP32 Modo 1]
    sensor_b[AD8232 canal B] -->|GPIO35| capture
    capture -->|UART D3/V3| python_capture[OWO y Python]
    python_capture --> csv[CSV local]
    csv --> offline[Análisis offline PyTorch]
    offline --> local_outputs[Resultados locales]
    sensor_a -->|GPIO34| controller[ESP32 Modo 3]
    sensor_b -->|GPIO35| controller
    controller -->|GPIO23, 22, 21, 19, 18| servos[Cinco servos]
    controller -->|GPIO32, 33, 26, 27, 14| leds[Cinco LED]
    timed_cycle[Sketch de ciclo temporizado] --> servos
    adaptive["Control adaptativo experimental (sin validación física)"] --> servos
```

**Figura 2. Flujo de análisis offline.** Los rasgos se calculan por repetición antes de una partición estratificada aleatoria; el diseño actual no agrupa sesiones.

```mermaid
flowchart LR
    accTitle: Flujo del modelo offline
    accDescr: Un archivo compatible se valida, divide por etiquetas y repeticiones, filtra segmentos aislados, calcula rasgos y entra a validación cruzada. El ajuste final queda como archivo local y no se despliega en el ESP32.
    csv_input[CSV histórico compatible] --> schema[Validación de esquema]
    schema --> segments[Segmentos por repetición]
    segments --> filter[Filtrado y ventana de 0.5 a 3.0 s]
    filter --> features[15 rasgos por canal]
    features --> cv[Validación cruzada estratificada]
    cv --> metrics[Métricas y figuras locales]
    features --> final_model[Modelo final local]
    final_model -. no desplegado .-> esp32[ESP32 Modo 3]
```

## 3. Registros EMG y análisis

El repositorio contiene cinco registros originales sEMG y 24 submuestras equilibradas derivadas. El propietario confirmó que cuenta con autorización para distribuir públicamente estos archivos; no se publica documentación personal ni se afirma aprobación de un comité de ética. El número de archivos no permite inferir participantes. La revisión de encabezados no prueba anonimización. Las 24 submuestras se agrupan por seis registros de origen y la identidad de participante no está confirmada; consulta [Privacidad y datos](documentacion/PRIVACIDAD_Y_DATOS.md). Actions no procesa el contenido de los CSV.

| Archivo | Filas | Canales | Repeticiones de gestos reportadas por etiquetas | Observación para el entrenador actual |
|---|---:|---|---:|---|
| `emg_20261124_095357.csv` | 9.740 | 1 | 1 de anular | Una clase/repetición; insuficiente para validación cruzada de cuatro pliegues. |
| `emg_20261124_095444.csv` | 296.860 | 1 | 8 por cada una de 6 clases | Esquema histórico de una señal; cumple el recuento mínimo, sin separar sesiones/personas. |
| `emg_20261124_134402.csv` | 72.083 | 1 | 2–4 por clase observada | No cumple el mínimo de cuatro repeticiones para todas las clases del entrenador actual. |
| `emg_20261124_163514.csv` | 296.875 | 1 | 8 por cada una de 6 clases | Esquema histórico de una señal; cumple el recuento mínimo, sin separar sesiones/personas. |
| `emg_dual_20261124_174114.csv` | 405.905 | 2 | 8 por cada una de 7 clases | Incluye extensión y campos de fase; el esquema histórico acepta los dos canales tras normalización explícita. |

Además, el repositorio incluye 24 submuestras equilibradas de seis registros de origen, con 98.000 filas por archivo y 14 ensayos por muestra. Su método, columnas y manifiestos se describen en [la guía del conjunto equilibrado](datos/muestras_equilibradas/README.md). La identidad de participantes no está confirmada en ese paquete; no se consideran 24 sujetos independientes.

El código de características usa reposo y gesto de una misma repetición, filtra ambos segmentos y extrae una ventana configurada entre 0,5 y 3,0 s desde el inicio del movimiento. La documentación de colocación de electrodos y preparación de piel aún no está registrada; la literatura metodológica describe esos factores como parte importante de la adquisición y la interpretación de sEMG (De Luca, 1997; Hermens et al., 2000). La configuración del entrenador se resume abajo; las cifras describen código, no rendimiento observado.

| Parámetro del modelo offline | Configuración en el código |
|---|---|
| Modelo por defecto | Clasificador lineal de PyTorch; MLP disponible como alternativa. |
| Características | 15 por canal; 15 para registros mono y 30 para dos canales. |
| Ventana de características | 0,5–3,0 s del segmento de movimiento; frecuencia de muestreo asumida: 1.000 Hz. |
| Validación | RepeatedStratifiedKFold, 4 pliegues × 10 repeticiones, semilla 0. |
| Ajuste | 300 épocas; Adam; tasa 0,01; weight decay 0,05. |
| Agrupación de prueba | Por repetición etiquetada; no por persona/sesión. |
| Despliegue | El modelo se guarda localmente; no se carga al firmware. |

La exactitud calculada por esa validación no debe describirse como desempeño clínico, entre personas, entre sesiones ni en tiempo real. Este informe no publica métricas de clasificación derivadas de los CSV.

## 4. Implementación de control

El Modo 3 multigesto lee entradas de GPIO34 y GPIO35, calibra reposo y patrones, compara la envolvente con umbrales y ordena poses para los cinco servos. El código espera una condición sostenida de reposo antes de conectar PWM. Hay dos alternativas independientes: un ciclo temporizado que no lee EMG y un candidato adaptativo que implementa modo proporcional y umbral adaptativo. El candidato se portó desde el proyecto de referencia del equipo y no reemplaza el control multigesto de Ethan; tiene pinout LO/LED incompatible y permanece como experimento de código. No se deben cargar varios sketches como si fueran una sola lógica. El AD8232 es un front-end de biopotenciales; el datasheet no caracteriza los breakouts utilizados ni valida la seguridad del montaje local (Analog Devices, n.d.).

| Elemento | Configuración del controlador multigesto | Verificación pendiente |
|---|---|---|
| Entradas sEMG | GPIO34 y GPIO35; dos canales. | Confirmar placa, señales, niveles y cableado del montaje real. |
| Servos | GPIO23, 22, 21, 19 y 18. | Confirmar modelo, alimentación, límites articulares y corriente de bloqueo. |
| LED de estado | GPIO32, 33, 26, 27 y 14. | Resolver limitación de corriente y verificar el montaje; el esquema no muestra resistencias. |
| Clasificación | Calibración de reposo y patrones/umbrales; sin inferencia PyTorch en el ESP32. | Validar con contracciones repetidas, desconexión de electrodo y condiciones de ruido. |
| Parada | Botón BOOT y abortos de calibración según código. | No equivalen a un corte físico de alimentación de servos; añadir/verificar desconexión física y topes. |

El candidato adaptativo se conserva en [su ficha de uso](firmware/modo_3/control_adaptativo_emg/README.md), con pinout, límites y procedencia. LO está desactivado por defecto: el código propone GPIO32/33/25/26, que comparte tres líneas con los LED vigentes de Ethan. La prueba de simulación activa LO solo para comprobar esa rama lógica; no acredita una conexión eléctrica compatible. Este sketch no tiene LED y no reproduce el arranque del Modo 3 vigente.

**Figura 3. Esquemático disponible.** El PDF/PNG KiCad corresponde al Modo 3 multigesto. El propio repositorio advierte que existen infracciones ERC, conexiones LO/SND no utilizadas y una alimentación de servos no especificada.

![Esquemático del controlador Modo 3 con dos canales EMG, cinco servos y cinco indicadores LED. El dibujo no valida corriente, cableado físico ni seguridad.](electronica/kicad/control_multigesto/esquematico_de_la_mano.png)

**Figura 4. Flujo de CI.** El workflow prueba código sintético, valida hashes e intenta compilar los sketches con plataformas/bibliotecas fijadas; no procesa registros humanos.

```mermaid
flowchart LR
    accTitle: Flujo de calidad continua
    accDescr: Cada push o pull request ejecuta pruebas Python y sintéticas C++, verifica manifiestos y hashes, y compila los seis sketches con dos combinaciones fijadas del núcleo ESP32 y la biblioteca de servos.
    change[Push o pull request] --> tests[Pruebas Python]
    change --> manifests[Manifiesto y SHA-256]
    change --> compile[Compilación ESP32]
    change --> cpp[Pruebas C++ sintéticas y ESP32 simulado]
    tests --> status[Estado de Actions]
    cpp --> status
    manifests --> status
    compile --> status
    raw_data[CSV sEMG] -. no leído en CI .-> status
```

## 5. Diseño mecánico y estimaciones

La descripción ampliada se conserva en [Análisis biomecánico](documentacion/ANALISIS_BIOMECANICO.md). El equipo reporta cinco dedos accionados por tendones internos y las longitudes de la Tabla 4. Los cortes de los STL muestran medidas proyectadas, no brazos de momento. Para un radio supuesto de 5 mm y un giro nominal de 180°, el recorrido lineal ideal calculado es 15,71 mm. La tensión diferencial de 35,30 N se deriva de un par supuesto de 0,1765 N·m; ni ese par, ni el recorrido, ni la fuerza se midieron en el prototipo. Estudios de cinemática EMG se citan como contexto metodológico, no como mediciones de esta mano (Ngeo et al., 2014). La guía de Espressif describe el ADC del ESP-IDF, pero no certifica la calibración de la API Arduino usada por el firmware (Espressif Systems, n.d.).

| Variable biomecánica | Valor/intervalo reportado | Tipo de evidencia |
|---|---:|---|
| Longitudes físicas de los dedos | Pulgar 65; índice 80; medio 78; anular 75; meñique 70 mm | Reportadas por el equipo; falta medición independiente. |
| Ancho aproximado del canal | 2,1 mm | Lectura de cortes STL aportados; no es tolerancia validada en una impresión. |
| Separación proyectada eje–canal | 3,46–5,45 mm | Geometría 2D en cortes seleccionados; no es brazo de momento. |
| Longitud de tendón | 100 mm | Reportada por el equipo; ruta y longitud efectiva no medidas. |
| Desplazamiento ideal | 15,71 mm | Cálculo condicional: radio 5 mm × π rad. |
| Tensión diferencial de bloqueo | 35,30 N | Estimación condicional a par 0,1765 N·m y radio 5 mm; no es fuerza de prensión medida. |

![Cortes de los STL con canal estrecho en verde y alturas proyectadas de ejes en naranja; las distancias no representan brazos de momento reales.](documentacion/figuras/cortes_transversales_stl.png)

**Figura 5. Cortes transversales del STL.** Insumo visual proporcionado por el equipo. La atribución de esta figura no cambia la autoría de las mallas originales ni convierte las estimaciones en datos medidos.

## 6. Archivos CAD y fabricación

El repositorio distribuye 23 mallas STL seleccionadas y el PNG de inventario. Los activos se atribuyen a InMoov en la documentación de licencias; la licencia reportada para esas mallas se limita a los activos identificados y no otorga permiso automático sobre software, datos, textos o esquemas (Creative Commons, n.d.; InMoov, n.d.; Langevin, n.d.). El inventario visual es una representación de los STL, no una fotografía del prototipo ensamblado.

![Inventario visual de las 23 mallas STL y estimación geométrica de PLA; no es evidencia fotográfica de una impresión o ensamblaje.](diseno_3d/mano_derecha/documentacion/Inventario_visual_STL.png)

**Figura 6. Inventario geométrico de STL.** Los pesos y cuerpos indicados por la figura son estimaciones geométricas; no predicen G-code, consumo real, soportes, tolerancias ni resultado de impresión.

## 7. Verificaciones del repositorio

La revisión ejecuta tres suites Python, pruebas C++ sintéticas del candidato y compilación sintáctica Python. Pasan **115/115 comprobaciones locales**: 87 de las suites Python preexistentes más 21 pruebas unitarias y 7 verificaciones del sketch con un ESP32 simulado. El entorno Python fue CPython 3.11.9, con NumPy 2.4.6, pandas 3.0.3, SciPy 1.17.1, scikit-learn 1.9.0, PyTorch 2.12.0, Matplotlib 3.10.9 y pyserial 3.5; difiere de los entornos fijados en los archivos de dependencias. El workflow añade estas pruebas y la verificación de manifiestos en GitHub Actions, y compila los seis sketches con versiones fijadas. La compilación CI verifica buildabilidad bajo esas combinaciones, no el Arduino IDE local, la carga, la placa específica, el cableado ni el movimiento real.

| Verificación | Resultado de esta revisión | Qué demuestra / qué no demuestra |
|---|---|---|
| Pruebas de mantenimiento, rutas y contrato del Modo 3 | 10/10 aprobadas tras los cambios. | Contratos de archivos/código, no hardware. |
| Pruebas del análisis offline | 16/16 aprobadas tras los cambios. | Esquemas, rasgos sintéticos y validaciones de entrada, no validez clínica ni generalización. |
| Pruebas del grabador Modo 1 V3 | 61/61 aprobadas tras los cambios. | Protocolo, procesamiento y exportación con fixtures/pruebas, no calidad fisiológica real. |
| Pruebas unitarias del control adaptativo | 21/21 aprobadas con señales EMG sintéticas. | Filtrado, envolventes, calibración, modos, timeout y protecciones según sus aserciones; no datos fisiológicos ni desempeño de usuario. |
| Sketch adaptativo con ESP32 simulado | 7/7 aprobadas. | Secuencia serial, salida a servos simulados y una desconexión LO simulada; no temporización eléctrica, pines físicos ni movimiento real. |
| Sintaxis Python | `compileall` terminó sin errores tras los cambios. | Sintaxis, no ejecución integral de cada aplicación. |
| Repetición del entrenador offline | Dos ejecuciones locales sobre `emg_20261124_095444.csv` produjeron las mismas líneas resumidas de métricas; no se copiaron valores ni modelos al repositorio. | Comprueba repetibilidad en un CSV y este entorno, no generalización, rendimiento físico ni equivalencia entre entornos. |
| Manifiesto y SHA-256 | Generados al cerrar esta rama; el workflow incluye `--check` y verificación de hashes. | Integridad de archivo, no autoría ni licencia. |
| Compilación local ESP32/KiCad ERC | No ejecutable en el equipo de revisión: no hay `arduino-cli` ni `kicad-cli`. | El resultado del workflow queda pendiente; no se afirma validación física. |

## 8. Limitaciones y tareas antes de la entrega académica

1. Confirmar autores, contribuciones, origen de firmware/modelos/CAD y licencia apropiada para el software propio. No existe una licencia general del repositorio.
2. Confirmar el PDF de la rúbrica y los requisitos exactos de participantes, repeticiones, informe y demostración.
3. Mantener documentados los permisos confirmados por el propietario y la procedencia de los datos; obtener un mapeo verificable de participantes si se pretende evaluar generalización interparticipante. No inferir participantes a partir de la cantidad de archivos.
4. Completar fotografías propias de piezas impresas y conjunto montado, con material, perfil de laminado, orientación, tolerancias y ajustes observados.
5. Revisar el esquemático ERC y compararlo con el cableado real. Confirmar modelo/capacidad de la fuente de servos, tierra común cuando corresponda y protección de LED/actuadores.
6. Compilar y cargar el firmware con la placa, core, bibliotecas y pines realmente usados; conservar versiones y salida de compilación.
7. Validar topes, desconexión física de servos, pérdida de electrodo, saturación, ruido y posición segura antes de movimiento con contacto humano.
8. Diseñar una prueba de desempeño con criterios previos y datos sincronizados; reportar número de ensayos, sujetos/sesiones, aciertos, falsos activados, latencia y fallos con sus denominadores.
9. Medir DoF, recorrido angular, tendón, brazo de momento efectivo, fuerza y consumo/corriente en condiciones declaradas.
10. Mantener cualquier despliegue de Actions que procese registros humanos desactivado hasta confirmar que permisos y condiciones de tratamiento cubren ese procesamiento.

## 9. Evaluación estimada

La rúbrica oficial no estuvo accesible localmente; por tanto, la puntuación es provisional y utiliza seis pesos resumidos por el equipo. La estimación del repositorio inicial es **43/100** y la de esta rama después de las mejoras es **60/100**. La tabla criterio por criterio, la justificación, las prioridades y las acciones de mayor valor están en [Evaluación provisional del repositorio](documentacion/EVALUACION_DEL_REPOSITORIO.md). La comparación de activos, decisiones de transferencia y el conflicto de pines se documenta en [Comparación y transferencia](documentacion/COMPARACION_Y_TRANSFERENCIA.md).

La mejora estimada reconoce documentación reproducible y pruebas de software, no validación física. El CI remoto todavía debe pasar, y el candidato de control no debe cargarse hasta revisar su compatibilidad eléctrica.

## 10. Conclusión

El repositorio contiene una base técnica documentada con código, datos, CAD, electrónica, pruebas automatizadas y un proceso de CI verificable. Sus limitaciones principales para una calificación máxima son la falta de validación cuantitativa en el prototipo, la falta de mediciones biomecánicas y de seguridad, y la evidencia incompleta de fabricación, demostración y contribuciones. La puntuación no debe elevarse por el aspecto visual o por la cantidad de archivos.

Las referencias bibliográficas y de procedencia se presentan en [formato APA 7](documentacion/REFERENCIAS.md). La trazabilidad técnica por criterio está en [la matriz provisional](documentacion/TRAZABILIDAD_RUBRICA.md), con la puntuación estimada antes/después en el [informe de evaluación](documentacion/EVALUACION_DEL_REPOSITORIO.md).
