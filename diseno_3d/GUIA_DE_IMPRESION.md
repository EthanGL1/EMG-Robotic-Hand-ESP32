# Preparación general para impresión FDM

Esta guía documenta una secuencia adaptable a impresoras FDM. No proporciona un perfil universal ni un G-code. No se especificaron el modelo de impresora, laminador, boquilla instalada, marca/lote de filamento, diámetro medido ni volumen útil del equipo.

El conjunto seleccionado incluye 23 archivos STL binarios, 48 cuerpos geométricos y cinco categorías de inventario. Es incompleto y no constituye una mano validada. Consulta diseno_3d/MANIFEST.csv y los inventarios de diseno_3d/mano_derecha/documentacion/. STL no declara unidades: confirma dimensiones en el laminador respecto de una referencia conocida antes de imprimir.

Las estimaciones de material se basan en supuestos y no son consumo medido ni salida del laminador. `diseno_3d/README.md` conserva como referencia histórica una propuesta numérica anterior; no es configuración activa ni se ha validado con una impresora, laminador o bobina identificados. No uses esos valores como perfil por defecto.

## Configura la máquina real

Empieza por el perfil del fabricante para el modelo exacto y por la ficha del filamento. Registra:

- Impresora, firmware, volumen útil, superficie y boquilla instalada.
- Laminador y versión; perfiles de máquina y material seleccionados.
- Material, marca, lote y diámetro medido del filamento.
- Temperaturas, velocidad, ventilación, flujo y retracción indicados para la máquina y el filamento.
- Altura de capa, ancho de línea, perímetros, relleno, orientación, soportes y adhesión por pieza.

No existe un juego numérico que sirva para todas las impresoras. Calibra según el fabricante y registra los valores reales. No exportes G-code antes de seleccionar los perfiles correctos.

## Flujo de preparación

1. Empareja cada STL con el inventario y confirma que sea la pieza requerida. Un cuerpo de malla no necesariamente representa una pieza funcional distinta.
2. Abre la malla en el laminador y verifica sus dimensiones contra una referencia física conocida. No cambies la escala automáticamente por una suposición de unidades.
3. Revisa orientación, vista por capas, agujeros, guías de tendón, articulaciones, poleas y acceso para retirar soportes.
4. Calibra la impresora según el fabricante. Imprime una pieza pequeña representativa y mide ajuste antes de preparar el resto.
5. Revisa capas, paredes delgadas, soportes, retención y límites del volumen de construcción. Usa el consumo estimado por el laminador para las placas y parámetros seleccionados.
6. Guarda el proyecto de laminado y los perfiles de máquina/material. Para reproducibilidad, registra el SHA-256 del G-code.
7. Verifica guiado de tendones, retención de poleas y holguras en un banco sin alimentación. Los STL no prueban compatibilidad de servo, transmisión de par, resistencia ni seguridad mecánica.

## Registro para repetir una impresión

Guarda impresora y firmware, laminador y versión, perfiles de máquina/material, boquilla y superficie, material/marca/lote y diámetro medido del filamento, escala, orientación y cada parámetro de impresión utilizado (temperaturas, velocidad, altura de capa, ancho, perímetros, relleno, soportes y adhesión). Conserva el proyecto del laminador, la masa calculada por ese laminador, el SHA-256 del G-code y el resultado de impresión. Distingue esos valores medidos/configurados de las estimaciones del inventario.

## Ensamblaje y límites

El conjunto de 23 archivos está incompleto. Comprueba que estén todas las piezas estructurales, articulaciones, tendones, muñeca y elementos de retención antes de imprimir el conjunto. No realices pruebas con la mano puesta ni con una persona.

No se documenta un ensamblaje terminado, prueba de ajuste, resistencia ni resultado de impresión. Consulta diseno_3d/README.md y documentacion/LICENCIAS_Y_ATRIBUCIONES.md para procedencia y licencia.
