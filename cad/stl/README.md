# Mallas de mano y muñeca derivadas de InMoov

## Contenido y alcance

La selección contiene 23 archivos STL binarios bajo cad/stl/STL_derecha/, 48 cuerpos de malla y cinco categorías: mano i2Hand derecha, poleas SG90, transmisión i2, antebrazo InMoov V4 y piezas reforzadas RotaWrist. Un cuerpo de malla no equivale necesariamente a una pieza independiente.

Es una selección incompleta, no un kit validado. No incluye fuente CAD paramétrica, STEP, proyecto de laminado, 3MF, G-code, escala verificada ni evidencia de ajuste físico. Revisa cad/stl/MANIFEST.csv e Inventario_STL.csv para nombres, tamaños, triángulos, SHA-256 y estimaciones de material. El formato STL no declara unidades.

## Atribución y cambios

Atribución: Gaël Langevin / InMoov, The new InMoov Hand (2020), https://inmoov.fr/inmoov-hand/; página Hand i2: https://inmoov.fr/hand-i2/; descargas: https://inmoov.fr/download/.

La atribución upstream identifica Creative Commons Attribution-NonCommercial 3.0 Unported (CC BY-NC 3.0): https://creativecommons.org/licenses/by-nc/3.0/. Se aplica a las mallas indicadas y no otorga licencia sobre el código, esquemáticos, datos ni documentación. No implica aprobación de InMoov.

Las notas locales describen una polea SG90 con cavidad circular nominal de 5,10 mm, una rueda principal de transmisión extraída del conjunto dividido i2_WristGearV1 y cuerpos individuales suministrados como archivos separados, además de una variante local reforzada RotaWrist3. No se comparó cada archivo byte a byte con un archivo upstream exacto; no se afirma que coincidan con una versión concreta ni que una pieza esté probada.

### Coincidencia con S.A.R.R.A.

En el commit público e7af02821fb1813cdce1e0e7c977571ef15ef1dc del repositorio fiifidawson/S.A.R.R.A, los hashes Git blob de seis archivos coinciden con copias locales: robpart2V4.stl, robpart3V4.stl, robpart4V4.stl, robpart5V4.stl, RotaWrist1V4.stl y RotaWrist2V3.stl. La coincidencia confirma la presencia de bytes idénticos en ese repositorio, no la ruta de origen ni la autoría original. Su licencia MIT raíz no sustituye las condiciones CC BY-NC 3.0 identificadas para los diseños InMoov. No se implica aprobación de ninguno de los proyectos.

## Preparación y límites

Lee cad/stl/PRINTING_GUIDE.md antes de laminar. El equipo, laminador, boquilla, filamento y escala no se especificaron; selecciona ajustes para la impresora y el filamento reales. Confirma ajuste, poleas, recorrido de tendones y holguras en un banco sin energía.
