# Lista de materiales y costos

Fecha de referencia de precios: **9 de diciembre de 2026**. Este documento separa los costos reportados para el proyecto de los precios de mercado comparables. Todas las referencias comerciales se consultaron en **Walmart.com, Estados Unidos**, en USD. Son referencias de un solo comercio; no acreditan una compra del proyecto, disponibilidad futura, compatibilidad exacta, envío a Ecuador, impuestos ni aranceles.

En las tablas, **No registrado** significa que no hay comprobante o precio de adquisición identificado para la pieza real del proyecto. Una cantidad descrita como reportada o configurada no confirma que el componente esté instalado. Los precios Walmart aparecen únicamente como comparadores y no se suman al subtotal del proyecto.

## 1. Componentes electrónicos

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Referencia Walmart EE. UU. | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---:|---|
| Electrónica | Placa de desarrollo ESP32 | La nota de Modo 1 menciona ESP32S Dev Module y ESP32-D0WD-V3; SKU y revisión de placa no identificados | 1 reportada | placa | No registrado | No calculable | USD 12.99 por placa ESP-WROOM-32/ESP-32S [Walmart](https://www.walmart.com/ip/20804518051?classType=VARIANT) | El anuncio es una placa comparable; no identifica la placa real del proyecto ni confirma su revisión. |
| Electrónica | Módulo sensor AD8232 | Breakout y topología desconocidos | 2 reportados | módulos | No registrado | No calculable | USD 10.40 por kit [Walmart](https://www.walmart.com/ip/907796958) | El anuncio consultado mostraba el kit agotado e incluía un módulo, un cable de electrodos y tres parches. La inclusión de esos accesorios en las unidades del proyecto no está verificada; no se cotizan de nuevo por separado. |

## 2. Sensores y electrodos

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Referencia Walmart EE. UU. | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---:|---|
| Sensores y electrodos | Electrodos superficiales | Seis posiciones reportadas para dos módulos de tres derivaciones; tipo, marca y conector desconocidos | 6 reportados | electrodos | No registrado | No calculable | Paquete de 100: USD 16.99; equivalencia USD 0.1699 por pad [Walmart](https://business.walmart.com/ip/ECG-Snap-Electrode-Monitoring-Non-Radiolucent-2-Packs-of-50-per-Pack-Bio-Protech/486455368) | El precio de seis unidades por prorrateo sería aproximadamente USD 1.02, pero el paquete citado se vende por 100 unidades. No se confirmó que el broche sea compatible con los cables reales. No sumar esta referencia a los parches que pueda incluir un kit AD8232. |

El registro local menciona dos juegos de derivaciones para AD8232 como requisito de configuración, pero no confirma que sean accesorios separados ni que estén instalados. El anuncio del kit AD8232 de referencia incluye un cable; no se asigna un precio separado a ese accesorio para evitar doble conteo.

## 3. Actuadores

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Referencia Walmart EE. UU. | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---:|---|
| Actuadores | Servomotores posicionales | SG90N en registros; fabricante, variante, torque y estado físico no identificados | 5 configurados/reportados | servos | No registrado | No calculable | Paquete genérico de 5 SG90: USD 10.99 por paquete, equivalente a USD 2.198 por servo [Walmart](https://www.walmart.com/ip/19992610867) | El comparador no confirma que sea la misma marca o variante SG90N. No se usa para afirmar compatibilidad o carga mecánica. |

## 4. Alimentación eléctrica

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Referencia Walmart EE. UU. | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---:|---|
| Alimentación | Batería de 5 V | Capacidad, química, protección y corriente de descarga de la unidad del proyecto desconocidas | 1 reportada | batería | No registrado | No calculable | Power bank de 5000 mAh: USD 7.88; 5 V/2.4 A [Walmart](https://www.walmart.com/ip/14749824645) | Es un comparador de mercado. No se ha demostrado que pueda alimentar cinco servos ni que corresponda a la batería reportada. |

## 5. Indicadores y controles

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Referencia Walmart EE. UU. | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---:|---|
| Indicadores | LED verde, azul, rojo, blanco y amarillo | Cinco estados definidos por firmware/esquemático; tipo, tensión directa y limitación de corriente desconocidos | 5 definidos en diseño | LED | No registrado | No calculable | Surtido de 100 LED de 5 mm, cinco colores: USD 8.59 por paquete; promedio aritmético USD 0.0859 por LED [Walmart](https://www.walmart.com/ip/21173911476?classType=REGULAR) | Montaje físico no confirmado. El promedio no representa una compra de cinco piezas sueltas ni un costo real. El diseño no permite inferir resistencia o driver integrado. |
| Controles | Pulsador momentáneo GPIO0 | El esquemático indica contacto normalmente abierto a GND; parte física y montaje no identificados | 1 en diseño | pulsador | No registrado | No calculable | Pulsador SPST normalmente abierto: USD 7.50 [Walmart](https://www.walmart.com/ip/671861706) | Comparador metálico anunciado a 10 A/125 VAC; no se confirmó la misma huella ni que sea la pieza instalada. No es un paro de emergencia. |

## 6. Materiales mecánicos

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---|
| Mecánica | Hilo de nylon para tendones | Diámetro, longitud consumida y carga nominal no registrados | 1 reportado | paquete | USD 2.00 reportado | USD 2.00 reportado | Precio informado por el propietario; no se encontró recibo ni consumo medido. |

## 7. Materiales de impresión 3D

El propietario reporta un carrete de PLA de 1 kg por **USD 22.00**, equivalente a **USD 0.022/g**. El inventario local estima **632.246 g** para los 23 STL seleccionados ([desglose de masa](../../cad/stl/STL_derecha/Documentacion/Consumo_PLA_por_grupo.csv)). El costo proporcional es **USD 13.909412**, que se presenta como **USD 13.91**. La masa proviene del inventario de mallas, no de un laminador, una impresión medida o un registro de fabricación.

| Grupo de impresión | Masa estimada | Tarifa reportada | Costo proporcional calculado |
|---|---:|---:|---:|
| Mano i2Hand | 241.702 g | USD 0.022/g | USD 5.317444 |
| Poleas SG90 | 9.175 g | USD 0.022/g | USD 0.201850 |
| Transmisión i2 | 40.217 g | USD 0.022/g | USD 0.884774 |
| Antebrazo V4 | 260.065 g | USD 0.022/g | USD 5.721430 |
| Muñeca RotaWrist | 81.087 g | USD 0.022/g | USD 1.783914 |
| **Total de uso estimado** | **632.246 g** |  | **USD 13.909412 ≈ USD 13.91** |

Las cifras de cada grupo conservan seis decimales para que el cálculo sea trazable; el total mostrado a centavos se redondea desde la masa y tarifa sin redondeos intermedios. El precio completo del carrete de USD 22.00 se registra como compra reportada, pero **no se suma** al costo proporcional del PLA consumido. No se encontró modelo de impresora, laminador, perfil, filamento específico ni registro de impresión para determinar consumo real.

## 8. Elementos de fijación

| Categoría | Componente | Modelo o referencia | Cantidad | Unidad | Precio unitario real | Subtotal real | Observaciones técnicas |
|---|---|---|---:|---|---:|---:|---|
| Fijación | Tornillos para fijar adaptadores a servos | Tipo, rosca, longitud y material no identificados | 5 reportados | tornillos | USD 0.05 reportado | USD 0.25 reportado | Cantidad y precio informados por el propietario; recibo no disponible. Los USD 0.25 corresponden a los cinco tornillos, no a los adaptadores. No se registró costo separado de adaptadores impresos. |

## 9. Equipos empleados

No se identificó un modelo de impresora 3D, computadora u otro equipo empleado, ni un precio de adquisición documentado. No se añade un costo de equipo al presupuesto de fabricación.

## 10. Presupuesto consolidado

| Concepto | Importe | Base |
|---|---:|---|
| PLA del conjunto STL seleccionado | USD 13.91 | Estimación proporcional de 632.246 g al precio reportado de USD 0.022/g. |
| Hilo de nylon | USD 2.00 | Precio reportado por el propietario, sin recibo. |
| Cinco tornillos | USD 0.25 | Precio reportado de USD 0.05 por unidad, sin recibo. |
| **Subtotal mecánico conocido** | **USD 16.16** | **Incluye PLA proporcional, nylon y tornillos. No incluye el carrete completo.** |
| Total de adquisición de todos los materiales utilizados | No calculable | No hay precios de adquisición confirmados para electrónica, electrodos, servos, batería, indicadores y pulsador; las referencias Walmart son comparadores. |

El documento y BOM.csv separan cantidades reportadas, elementos solo configurados o diseñados, costos informados por el propietario y referencias comerciales. No se incluyen cable USB, cableado eléctrico genérico, cableado genérico de señal o alimentación, ni conexiones genéricas como partidas presupuestarias. Las conexiones técnicas continúan descritas en los esquemáticos y documentos de conexiones. Los precios de Walmart pueden cambiar y no incluyen envío, importación ni impuestos a Ecuador.
