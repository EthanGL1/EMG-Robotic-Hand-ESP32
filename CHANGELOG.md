# Historial de cambios

## 2026-12-09 — Reconciliación de KiCad y LED

- Se incorporó la hoja fuente más reciente del controlador Modo 3, con GPIO14 asignado al LED amarillo del pulgar y los cátodos LED conectados a GND común.
- Se mantuvieron las salidas LED activas en HIGH y el estado apagado en LOW para corresponder al cableado reportado: ánodos a GPIO y cátodos a GND.
- Se registraron los colores de LED indicados y se dejó pendiente verificar la limitación de corriente integrada; no se inventó un valor de resistencia.


## 2026-12-08 — Consolidación del repositorio

- Se redujo el Modo 3 a dos implementaciones: el controlador original colectivo y el controlador actualizado multigesto con LEDs.
- Se movieron herramientas Python por función y se centralizaron las rutas de CSV raw y resultados procesados.
- Se mantuvieron el grabador OWO 3.2.0 D3/V3 y sus pruebas; los CSV de origen siguen sin cambios.
- Se actualizaron la guía raíz, los pinouts, los procedimientos de reproducibilidad, la BOM, las atribuciones y los manifiestos.
- Se añadieron regresiones para los cambios de interlock, LEDs, selección de modo y rutas de datos.
- La compilación y las pruebas offline no validan puertos conectados, adquisición física, actuadores ni seguridad eléctrica.

## 2026-12-08 — Paquete mecánico

- Se organizaron 23 mallas STL seleccionadas con inventario, atribución y guía general de impresión FDM.
- Se documentaron materiales reportados, requisitos de banco y componentes aún no identificados.
- Se conservaron las fuentes KiCad editables disponibles y sus limitaciones.
