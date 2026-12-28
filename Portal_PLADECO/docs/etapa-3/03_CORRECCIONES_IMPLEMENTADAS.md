# Correcciones implementadas

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

## Prioritarias (bloque A)

| Corrección | Antes | Después |
|---|---|---|
| Distancia desde el inicio de la página hasta el mapa comunal, 1350 px | 921 px | 714 px |
| Hasta la maqueta 3D, 1350 px | 1.716 px | 1.617 px |
| Hasta la consulta por dirección, 1350 px | 456 px | 384 px |
| Hasta el comparador de territorios, 1350 px | 534 px | 354 px |
| Hasta la calculadora del territorio, 1350 px | 536 px | 333 px |
| Territorio elegido | Se perdía al cambiar de sección | Se conserva en la dirección, en la pestaña y, si la persona lo pide, en el equipo |
| Diferencias entre localidad y unidad vecinal | Sin explicación | Explicación en cada ficha, comparación y resultado de búsqueda |
| Simulador e informes en el celular | Se salían de la pantalla | Se ajustan desde 320 px |
| Menú del celular | Quedaba abierto al cambiar de vista | Se cierra |

En un teléfono de 390 px también bajó la distancia en ocho de las nueve vistas medidas. En la matriz del plan subió 23 px (de 1.449 a 1.472). El detalle está en [registros/mediciones.csv](registros/mediciones.csv).

## Segunda revisión independiente

La hizo una revisión separada, sin conocer las conclusiones del desarrollo. Encontró 16 problemas. Los 16 se corrigieron.

| N.º | Problema | Corrección |
|---|---|---|
| 1 | El porcentaje de personas nacidas en otro país salía inflado (6,0 %), porque el INE reserva los conteos bajos y esas manzanas se descontaban del total | Total oficial en la comuna (5,1 %), Rengo (6,1 %), Rosario (6,6 %) y Esmeralda (2,4 %). En el resto se muestra solo si el dato cubre al 90 % de la población |
| 2 | Las áreas verdes figuraban en 0 donde el catastro no llega | «Sin dato» en 10 unidades vecinales y en las localidades rurales. El cálculo considera solo población urbana |
| 3 | Un mapa oculto cambiaba la dirección de otra vista | Una vista oculta ya no modifica la dirección |
| 4 | Faltaba advertir cuando vive poca gente | Aviso bajo 200 habitantes en fichas, informes, láminas y comparaciones |
| 5 | «Por cada 1.000 habitantes» rotulaba mal la población y borraba «miles de pesos» | Se conserva la unidad de cada dato |
| 6 | El informe comparativo fallaba con «Toda la comuna» como segundo territorio | Se quitó esa opción; la comuna ya aparece como referencia |
| 7 | Tres cifras del resumen no citaban su fuente | Todas entran al listado de fuentes |
| 8 | Leyenda incorrecta cuando casi todos los territorios valen cero | Dos clases: cero y el resto |
| 9 | Cuatro enlaces a vistas inexistentes | Corregidos |
| 10 | La actualización sin conexión podía guardar archivos viejos y faltaban dos módulos | Descarga siempre la copia nueva e incluye ambos |
| 11 | Cargar un respaldo en Mi Rengo borraba lo guardado y aceptaba datos dañados | Suma a lo que había y descarta lo inválido |
| 12 | «Atrás» no quitaba el territorio | Vuelve también al estado sin territorio |
| 13 | Los recorridos dejaban mapas abiertos en memoria | Se cierran al salir |
| 14 | Una capa quedaba pegada al cambiar rápido de tema en el tiempo | Se descarta |
| 15 | El cierre de la impresión se ejecutaba dos veces | Se ejecuta una |
| 16 | Barrios del programa ordenados por 2026 con datos de 2006 a 2019 | Se ordena por 2019 |

Las correcciones 12, 14 y 15 se revisaron en el código. Las demás se comprobaron también en el navegador, salvo la 16, que se comprobó en el archivo de datos.
