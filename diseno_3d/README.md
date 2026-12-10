# Mallas STL para mano y muñeca

## Inventario

La carpeta `mano_derecha/` contiene 23 archivos STL binarios, con 48 cuerpos de malla organizados en palma, dedos, poleas, transmisión, antebrazo y muñeca. Un cuerpo de malla no equivale necesariamente a una pieza funcional independiente.

Consulta [MANIFEST.csv](MANIFEST.csv) e [Inventario_STL.csv](mano_derecha/documentacion/Inventario_STL.csv) para nombres, triángulos, dimensiones registradas, SHA-256 y estimaciones de material. STL no declara unidades.

## Atribución y licencia

Atribución: Gaël Langevin / InMoov, *The new InMoov Hand* (2020), [inmoov.fr/inmoov-hand](https://inmoov.fr/inmoov-hand/); página relacionada: [Hand i2](https://inmoov.fr/hand-i2/). Referencias de montaje: [muñeca rotacional](https://inmoov.fr/rotational-wrist/) y [mano y antebrazo](https://inmoov.fr/hand-and-forarm/).

Licencia indicada para las mallas atribuidas: [Creative Commons Attribution-NonCommercial 3.0 Unported (CC BY-NC 3.0)](https://creativecommons.org/licenses/by-nc/3.0/). Esta licencia no cubre automáticamente el firmware, software, datos, esquemáticos ni documentación. La atribución no implica respaldo de InMoov.

No se realizó una comparación byte a byte de cada malla con un archivo upstream concreto ni se verificó físicamente el ajuste o ensamblaje. Conserva los nombres de archivo tal como se distribuyen.

## Alcance de fabricación

El inventario es una selección parcial, no un kit completo ni una mano validada. No se incluye CAD paramétrico, STEP, proyecto de laminado, G-code, escala verificada ni perfil probado para una impresora específica. Revisa la [guía de impresión FDM](GUIA_DE_IMPRESION.md) y los manuales aplicables antes de fabricar.

Confirma dimensiones, adaptadores, recorrido de tendones, holguras, retención de poleas y ensamblaje en un montaje de banco sin alimentación. Las mallas por sí solas no demuestran compatibilidad de servos, transmisión de par, resistencia ni seguridad mecánica. El costo proporcional del PLA se documenta en la [lista de materiales y costos](../electronica/materiales_y_costos/LISTA_DE_MATERIALES_Y_COSTOS.md).
