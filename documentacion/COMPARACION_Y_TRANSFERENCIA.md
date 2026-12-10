# Comparación y transferencia entre repositorios

## Alcance de la auditoría

Se comparó el repositorio de Ethan `EthanGL1/EMG-Robotic-Hand-ESP32` con el repositorio de referencia local que proporcionó el usuario. La rama actual parte de `origin/main` de Ethan y mantiene el firmware y los activos preexistentes. El repositorio de referencia no se modificó.

La copia se limitó a código genérico y pruebas sintéticas. No se copiaron las 24 muestras sEMG, los 18 bloques, las seis grabaciones fuente, modelos JSON por participante, resultados de personas, gráficas de desempeño humano, identificadores ni salidas producidas por los scripts de evaluación de la referencia. La fuente condiciona la divulgación de los datos humanos a verificar permisos documentados e institucionales; consulta [Privacidad y datos](PRIVACIDAD_Y_DATOS.md).

## Comparación funcional

| Área | Repositorio de Ethan antes de esta rama | Repositorio de referencia | Decisión en esta rama |
|---|---|---|---|
| Modo 3 | Control multigesto con indicadores LED, patrones para puño, apertura, medio y pulgar; y un sketch temporizado sin EMG. | Control de dos canales con apertura/cierre, modo proporcional, adaptación de umbral, vigilancia y parada por software. | Se conserva `control_multigesto` sin reemplazarlo. Se agrega un candidato experimental independiente con código y pruebas sintéticas transferidos. |
| Calibración y decisión | Calibración por fases del multigesto, con su interfaz serial/LED propia. | Línea base/MVC, RMS o MAV, umbral adaptativo, anti-cocontracción, un modo de dos canales y otro proporcional. | La calibración automática del candidato se documenta por separado; no se mezcla con el protocolo LED de Ethan. |
| Seguridad de señal | El controlador vigente no lee LO y no detecta pérdida de electrodos. | La cadena de referencia tiene detección LO configurable, saturación, señal plana, watchdog y timeout. | Se preserva parte de la lógica en el candidato. LO queda desactivado por defecto porque sus GPIO propuestos chocan con LED de Ethan. Estas protecciones solo tienen pruebas sintéticas. |
| Pinout | EMG 34/35; servos 23/22/21/19/18; LED 32/33/26/27/14. | EMG 34/35; servos 23/22/21/19/18; propuesta LO 32/33/25/26. | Se adaptó el sentido angular invertido del pulgar. El candidato no conserva LED y no es plug-and-play; hay que resolver LO/LED y revisar alimentación antes de usarlo. |
| Evidencia | Cinco registros sEMG publicados, 23 STL, proyecto KiCad, software de adquisición/análisis y documentación existente. | Incluye más material experimental y modelos locales del equipo de referencia. | Se mantienen los archivos rastreados de Ethan; no se incorporan resultados ni modelos de la referencia. El análisis biomecánico reportado y la figura geométrica aportados por el equipo se documentan con límites explícitos. |

## Archivos de control transferidos

- `firmware/modo_3/control_adaptativo_emg/control_adaptativo_emg.ino`
- `firmware/modo_3/control_adaptativo_emg/control_emg.h`
- `firmware/modo_3/control_adaptativo_emg/README.md`
- `firmware/pruebas/control_adaptativo/pruebas_unitarias.cpp`
- `firmware/pruebas/control_adaptativo/prueba_sketch.cpp`
- `firmware/pruebas/control_adaptativo/simulador_esp32/`
- `firmware/pruebas/control_adaptativo/run_tests.sh`

El puerto retiró el botón físico como requisito, conservó el pulgar con ángulo invertido, desactivó LO por defecto y cambió rutas y referencias del simulador. El algoritmo mantiene origen en el código del proyecto local de referencia; la tabla de asistencia de IA registra su procedencia y esta adaptación.

## Elementos organizativos añadidos

Se incorporaron un workflow de Actions de lectura, suites C++ reproducibles, compilación de todos los sketches, informe técnico, trazabilidad académica, evaluación provisional, análisis biomecánico, mapa de pines actualizado y manifiestos de publicación. El workflow prueba código sintético, verifica hashes y compila fuentes; no entrena modelos ni lee CSV humanos.

## Conflictos y condiciones para integrar físicamente

El Modo 3 vigente conecta LED a GPIO32, GPIO33 y GPIO26, mientras que la propuesta LO del candidato usa GPIO32/33/25/26. La prueba simulada habilita LO para ejercitar el caso de electrodo suelto, pero no representa esos conflictos eléctricos. Antes de activar LO se debe cambiar el pinout, actualizar KiCad, comprobar niveles y volver a compilar. También se requieren revisión de fuente/retorno común, corriente y topes mecánicos. No se cambió el firmware original de Ethan a causa de estas incompatibilidades.

El candidato es una alternativa académica que necesita revisión del equipo. No sustituye medición en placa, verificación de seguridad ni autorización de autores/licencia antes de integrar a la rama principal.
