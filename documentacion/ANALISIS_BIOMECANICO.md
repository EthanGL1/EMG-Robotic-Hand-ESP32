# Análisis biomecánico y geométrico

## Alcance y procedencia

Esta nota reúne parámetros reportados por el equipo y una lectura geométrica de cortes transversales de los STL. No es una medición independiente del prototipo ni una validación mecánica. Las longitudes deben confirmarse contra la mano ensamblada; la imagen de cortes fue proporcionada por el equipo y sus cotas no se recalcularon aquí.

El repositorio contiene una selección de 23 mallas. La atribución y el alcance de la licencia de las mallas se describen en [diseño 3D](../diseno_3d/README.md) y [licencias](LICENCIAS_Y_ATRIBUCIONES.md).

## Geometría reportada

| Dedo | Longitud física reportada (mm) |
|---|---:|
| Pulgar | 65 |
| Índice | 80 |
| Medio | 78 |
| Anular | 75 |
| Meñique | 70 |

El equipo también reportó un tendón de nylon de 100 mm y un recorrido nominal de 180° para el actuador. Son especificaciones reportadas, no recorridos medidos bajo carga. Los cinco servos independientes en el código tampoco demuestran cinco grados de libertad mecánicos independientes.

## Cortes de los STL

![Cortes transversales de las familias larga y corta; el canal está marcado en verde y las alturas proyectadas de los ejes, en naranja. Las flechas representan una separación geométrica en el corte, no un brazo de momento medido.](figuras/cortes_transversales_stl.png)

**Figura 1.** Cortes transversales suministrados por el equipo. Se reporta un canal estrecho de aproximadamente 2,1 mm. Las separaciones verticales dibujadas entre la altura de un eje proyectado y la del conducto se encuentran entre 3,46 y 5,45 mm en los cortes analizados. Son distancias 2D; no equivalen a brazos de momento perpendiculares a la línea real de tracción durante el movimiento.

La figura identifica dos familias de corte de 50,14 mm y 39,10 mm. Esas longitudes describen las secciones mostradas y no deben confundirse con las longitudes físicas reportadas para los dedos.

## Estimaciones cinemáticas y de tensión

Para un radio de enrollamiento **supuesto** de 5 mm y una rotación nominal de 180° (π rad), el desplazamiento lineal ideal es:

\[
\Delta x = r\,\theta = 5\ \mathrm{mm}\times\pi = 15{,}71\ \mathrm{mm}.
\]

El valor reportado de 35,30 N corresponde a una tensión diferencial ideal de bloqueo si se supone un par de eje de 0,1765 N·m y un radio de 5 mm:

\[
F = \tau/r = 0{,}1765\ \mathrm{N\,m}/0{,}005\ \mathrm{m} = 35{,}30\ \mathrm{N}.
\]

No se midieron el radio efectivo, el par del servo instalado, la tensión del tendón ni la fuerza de prensión. Por tanto, 15,71 mm y 35,30 N son estimaciones ideales condicionadas a los supuestos indicados; 35,30 N no es una fuerza medida ni una fuerza de agarre. La ficha del SG90 de TowerPro sirve como referencia de un producto, pero no confirma la marca, variante, tensión de operación ni par real de los servos de este prototipo ([referencias](REFERENCIAS.md)).

## Mediciones pendientes

| Magnitud | Estado | Método que falta |
|---|---|---|
| Grados de libertad mecánicos | No medidos | Identificar articulaciones y acoplamientos con el conjunto ensamblado, dedo por dedo. |
| Recorrido angular articular | No medido | Registrar el ángulo inicial/final de cada articulación con un método y resolución declarados. Los grados enviados al servo no sustituyen esta medición. |
| Brazo de momento efectivo | No medido | Medir la trayectoria del tendón y su distancia perpendicular al eje a lo largo del movimiento. |
| Radio efectivo de enrollamiento | Supuesto: 5 mm | Medir geometría de la polea y el radio bajo las capas de tendón y carga. |
| Tensión y fuerza de prensión | No medidas | Medir con dinamómetro/celda de carga calibrada, identificando la configuración y el punto de aplicación. |
| Ajuste y holgura | No medidos | Inspeccionar piezas impresas, articulaciones, tendones y topes en la mano ensamblada y sin energía. |

No se debe conectar el prototipo a una persona ni energizar servos durante una prueba mecánica hasta revisar la alimentación, el movimiento libre, los topes y un medio físico para retirar la alimentación de los actuadores.
