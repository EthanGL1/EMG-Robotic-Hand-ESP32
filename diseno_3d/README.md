# Mallas de mano y muñeca derivadas de InMoov

## Contenido y alcance

La selección contiene 23 archivos STL binarios bajo `mano_derecha/`, con 48 cuerpos de malla organizados en seis grupos: palma, dedos, poleas, transmisión, antebrazo y muñeca. Un cuerpo de malla no equivale necesariamente a una pieza independiente.

Es una selección incompleta, no un kit validado. No incluye fuente CAD paramétrica, STEP, proyecto de laminado, 3MF, G-code, escala verificada ni evidencia de ajuste físico. Revisa diseno_3d/MANIFEST.csv e Inventario_STL.csv para nombres, tamaños, triángulos, SHA-256 y estimaciones de material. El formato STL no declara unidades.

## Atribución y cambios

Atribución: Gaël Langevin / InMoov, The new InMoov Hand (2020), https://inmoov.fr/inmoov-hand/; página Hand i2: https://inmoov.fr/hand-i2/; descargas: https://inmoov.fr/download/.

Referencias de montaje asociadas: https://inmoov.fr/rotational-wrist/ y https://inmoov.fr/hand-and-forarm/. Comprueba las instrucciones de la pieza y revisión concretas antes de ensamblar.

La atribución upstream identifica Creative Commons Attribution-NonCommercial 3.0 Unported (CC BY-NC 3.0): https://creativecommons.org/licenses/by-nc/3.0/. Se aplica a las mallas indicadas y no otorga licencia sobre el código, esquemáticos, datos ni documentación. No implica aprobación de InMoov.

Las notas locales describen una polea SG90 con cavidad circular nominal de 5,10 mm, una rueda principal de transmisión extraída del conjunto dividido i2_WristGearV1 y cuerpos individuales suministrados como archivos separados, además de una variante local reforzada RotaWrist3. No se comparó cada archivo byte a byte con un archivo upstream exacto; no se afirma que coincidan con una versión concreta ni que una pieza esté probada.

## Selección y organización recibidas

La selección documentada corresponde a una mano derecha i2Hand, cinco poleas para SG90, piezas de transmisión i2, antebrazo InMoov V4 y muñeca RotaWrist reforzada. La nota de preparación anterior informa que no se escaló la mano ni se añadieron piezas de la mano antigua S.A.R.R.A.; no sustituye una comparación con todos los archivos upstream. Las piezas están organizadas por grupo funcional:

- `mano_derecha/palma`: i2_WristLargeV2 e i2_Adapter1109MG.
- `mano_derecha/dedos`: dedos, puntas y cubiertas.
- `mano_derecha/poleas`: el STL que contiene las cinco poleas.
- `mano_derecha/transmision`: engranaje principal individual y otros seis cuerpos del juego dividido. Varios nombres describen dimensiones, no una función confirmada; consulta el manual i2 para identificarlos.
- `mano_derecha/antebrazo`: RobPart2, RobPart3, RobPart4, RobPart5 y RobCap3.
- `mano_derecha/muneca`: RotaWrist1V4, RotaWrist2V3 y RotaWrist3 reforzada local.

Son 23 archivos y 48 cuerpos geométricos, no 48 componentes funcionales. El STL con cinco poleas contiene las cinco unidades. La preparación previa informa que el conjunto original i2_WristGearV1, de siete cuerpos, se dividió en siete STL; ese original no debe contarse además de los archivos que enumera el manifiesto. Usa `diseno_3d/MANIFEST.csv` como lista de la selección efectivamente distribuida y no dupliques una pieza ya impresa.

## Notas geométricas históricas

Las cifras siguientes proceden de notas de preparación y análisis geométrico anteriores; no se midieron de nuevo en este cierre ni demuestran ajuste o resistencia física:

- **Poleas SG90:** la modificación local reportada sustituye por un círculo el perfil interior inferior de las cinco cavidades, entre z=0 y aproximadamente z=4,254 mm. La envolvente reportada es aproximadamente 16,994 × 17,000 × 10,004 mm; se informó un diámetro libre de unos 5,099 mm y un máximo cercano a 5,106 mm a z=1 mm. Mide el eje, horn, tornillo, profundidad y juego axial del servo real. Una cavidad circular de 5,10 mm no transmite par por sí sola; verifica fijación mecánica y deslizamiento en una sola polea sin carga antes de imprimir o montar el resto. El adaptador i2_Adapter1109MG no está certificado para SG90.
- **Engranaje i2:** la nota anterior informa que `i2_Engranaje_Principal_29mm.stl` se extrajo del conjunto de siete cuerpos y solo se trasladó al origen de impresión. Sus dimensiones informadas son 29,040 × 29,040 × 21,000 mm; el cuello, 20,999 mm; el alojamiento de RotaWrist2, 21,605 mm; y el de RotaWrist3, 21,628 mm. Las holguras diametrales nominales calculadas entonces fueron 0,606 y 0,629 mm. La operación de extracción/traslación y esas holguras no se revalidaron aquí; confirma dentado, fijación y ajuste axial en banco sin alimentación. No sustituyas engranajes por una variante no incluida en `MANIFEST.csv`.
- **RotaWrist3 y acople:** las notas previas consignan una envolvente de 47,200 × 44,331 × 43,606 mm, ligamento local mínimo de 3,143 mm en 26 cortes, abertura nominal para perno de 8,039 mm frente a aproximadamente 8,000 mm en la palma, y 91 posiciones estáticas entre −45° y +45° en incrementos de 1° sin colisión superficial detectada entre palma y muñeca. La revisión no se repitió. No demuestra movimiento continuo, tolerancia de impresión, resistencia, seguridad del perno M8 ni una transmisión montada; verifica la fijación y holgura real antes de cualquier carga.
- **Ensamblaje sugerido en notas previas:** mano derecha i2Hand con SG90 en la palma y sin motor adicional de giro longitudinal; RobPart2 con RobPart5 y RobPart3 con RobPart4; presentar RobCap3 y RotaWrist1/2 antes de fijar; comprobar si el M3 × 12 mm de referencia sirve para el conjunto real. Retira pre-soportes solo conforme al manual aplicable y mantén adhesivo fuera de engranajes y tapas de mantenimiento. Son indicaciones para inspección, no una receta de montaje validada; el paquete sigue incompleto y no incluye tornillería ni mecanismo de retención certificado.

## Estimaciones y parámetros de impresión no verificados

`mano_derecha/documentacion/Consumo_PLA_por_grupo.csv` registra 632,246 g estimados al asumir un 20 % de relleno y 823,380 g para el volumen sólido de las 23 mallas (664,02 cm³ a la densidad supuesta de PLA de 1,24 g/cm³). El cálculo histórico estimó la fracción del núcleo interior con cortes de sección de hasta unos 2 mm, descontó paredes equivalentes a 4–5 perímetros de 0,42 mm y dejó sólidas las tapas de 0,8 mm; contó pre-soportes integrados, pero no soportes añadidos, brim, purga o fallos. No proviene de un laminador, G-code ni masa impresa. La nota previa también compara 580 g aportados por el usuario (380 + 170 + 30 g sin asignación a grupos) con la estimación; esa comparación no confirma cuánto filamento se necesita para una impresora concreta.

Una nota anterior propuso PLA, 20 % giroide, escala 100 %, boquilla 0,4 mm, línea 0,42 mm, filamento 1,75 mm, boquilla 200–215 °C, cama 50–60 °C, capas de 0,20 mm para mano/cubiertas y 0,16 mm para transmisión/poleas/muñeca, cuatro o cinco perímetros y tapas de al menos 0,8 mm. **Estos valores son una propuesta histórica sin impresora, laminador, boquilla instalada ni bobina identificados; no son un perfil validado ni los valores por defecto del proyecto.** Sigue `GUIA_DE_IMPRESION.md` y la ficha del fabricante para la máquina y el material reales. No exportes G-code desde estos valores sin calibración propia.

### Coincidencia con S.A.R.R.A.

En el commit público e7af02821fb1813cdce1e0e7c977571ef15ef1dc del repositorio fiifidawson/S.A.R.R.A, los hashes Git blob de seis archivos coinciden con copias locales: robpart2V4.stl, robpart3V4.stl, robpart4V4.stl, robpart5V4.stl, RotaWrist1V4.stl y RotaWrist2V3.stl. La coincidencia confirma la presencia de bytes idénticos en ese repositorio, no la ruta de origen ni la autoría original. Su licencia MIT raíz no sustituye las condiciones CC BY-NC 3.0 identificadas para los diseños InMoov. No se implica aprobación de ninguno de los proyectos.

## Preparación y límites

Lee diseno_3d/GUIA_DE_IMPRESION.md antes de laminar. El equipo, laminador, boquilla, filamento y escala no se especificaron; selecciona ajustes para la impresora y el filamento reales. Confirma ajuste, poleas, recorrido de tendones y holguras en un banco sin energía.
