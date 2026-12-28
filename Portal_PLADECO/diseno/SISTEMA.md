# Sistema de diseño del Portal PLADECO

Versión 45.470, 27 de diciembre de 2026. Rige lo que se ve en pantalla. La impresión conserva su hoja propia.

## Cómo se edita

1. Cambia los archivos de `diseno/fuente/`. No edites `diseno/sistema.css`, porque se genera.
2. Ejecuta `python3 diseno/compilar.py` desde `Portal_PLADECO/`.
3. Sube la versión en `sw.js` y `CHANGELOG.md`.

El sistema usa capas de CSS: `ds-modos` (alto contraste, texto grande y elementos ocultos) le gana a `ds-tema` (oscuro) y esta a `ds` (el resto). Por eso ordena estilos antiguos sin borrarlos. Un estilo `!important` escrito dentro del HTML por un script sigue mandando.

| Archivo | Contenido |
|---|---|
| `fuente/0-tema.css` | Variables de color, sombra, radio y tiempo |
| `fuente/1-base.css` | Encabezados, textos, pestañas, tarjetas, indicadores, notas, botones, tablas, mapas |
| `fuente/2-portada.css` | Portada |
| `fuente/3-marco.css` | Barra, menú, pie, buscador, asistente, celular, movimiento reducido |
| `fuente/4-oscuro.css` | Ajustes del modo oscuro (sin uso) |
| `fuente/5-fuentes.css` | Diagrama de fuentes del PLADECO (`#fuentesPladeco`) |
| `graficos.js` | Paleta, letra, ejes y leyendas de los gráficos. No toca los datos |
| `interfaz.js` | Sugerencias de búsqueda y botones del pie |
| `relieve-rengo.svg` | Curvas de nivel de la comuna cada 150 m, sacadas del modelo de elevación de la maqueta 3D |

## Colores

| Uso | Variable | Valor |
|---|---|---|
| Barra y pie | `--az-900` | #0B1F35 |
| Franja de encabezado, bloques oscuros | `--az-800` | #102D4A |
| Enlaces, serie principal de gráficos | `--az-600` | #1E4976 |
| Acción principal | `--ve-700` | #147A45 |
| Acento sobre azul oscuro | `--lima` | #C5E86C |
| Fondo suave y tarjetas | `--fondo`, `--superficie` | #F7F9FC, #FFFFFF |
| Texto, secundario, apoyo | `--tx`, `--tx-2`, `--tx-3` | #14243A, #475569, #5B6B80 |
| Líneas | `--linea`, `--linea-2` | #E2E8F0, #CBD5E1 |
| Correcto, aviso, error, informativo | `--ok`, `--av`, `--er`, `--in` | #15803D, #92400E, #B91C1C, #1D4ED8 |
| Gráficos | `--g1` a `--g8` | #1E4976 #2E8B57 #5B8FC7 #C98A1B #B4492F #2F8C8C #7A5C8E #94A3B8 |

Los gráficos de los ODS conservan sus colores oficiales. Los colores de estado nunca van solos: llevan texto o ícono.

## Letra

Poppins seminegrita para títulos. Instrument Sans normal y negrita para todo lo demás. Ambas se sirven desde el portal. El cuerpo mide 16 px y el mínimo es 13 px.

## Medidas

Radios de 8, 12 y 16 px. Movimientos de 150, 200 y 250 ms, que se anulan si la persona pide menos movimiento. Controles táctiles de 44 px.

## Componentes

- **Encabezado interior:** ruta, título, bajada y acciones sobre la franja azul con el relieve de Rengo. Es igual en las 43 vistas.
- **Pestañas:** línea bajo la activa. En celular, las listas largas usan un selector.
- **Indicador:** número, nombre, unidad y fuente, sin adornos.
- **Nota:** borde lateral de 3 px y fondo suave.
- **Tabla:** encabezado fijo, filas alternadas. En celular, cada fila pasa a ficha.
- **Diagrama de fuentes:** pestañas alrededor del logo. Se maneja con clic, toque o flechas del teclado. Al imprimir salen los cuatro textos.
- **Íconos:** de línea, `.ico` con los símbolos `#ico-…` del portal.

## Qué dejó de mostrarse

Nada se borró del HTML. En pantalla se ocultan elementos repetidos:

- Logo del PLADECO dentro de la foto de portada. Sigue en la barra.
- Tarjeta de cierre que repetía el botón «Siguiente».
- Separadores de parte en las vistas de una sola sección. Siguen en el documento completo.
- Rótulos sobre los títulos de los bloques «Ejes», «Desafíos» y «Qué más puedes revisar», y las letras E a I de este último.
- Texto que cubría las fotos de la galería en celular.

## Error corregido

En la v45.469, el bloque «Qué más puedes revisar» de la portada aparecía arriba de las secciones interiores. Ahora solo sale en la portada.

## Pruebas del 27 de diciembre de 2026

Se hicieron en el computador del equipo, con Chrome.

| Prueba | Resultado |
|---|---|
| 43 vistas a 1366 y 390 px | Revisadas con capturas, sin desborde |
| Ocho vistas de 320 a 1920 px, diez anchos | Sin desborde |
| Enlaces y archivos | 380 enlaces, 115 archivos, 0 rotos |
| Rutas, incluidas las antiguas | 198 probadas, sin errores |
| Funciones: 225 acciones, filtros, historial, territorio, impresión | Correctas |
| Contraste en las 43 vistas | 4,5:1 o más en los textos medidos (3:1 en los grandes). No se midió el texto sobre fotos ni degradados |
| Alto contraste | 7:1 o más en las dos vistas medidas |
| Carga con red móvil lenta simulada | 4,9 s, igual que la v45.469 medida en las mismas condiciones |
| Movimiento de la página al cargar | 0 |

## Pendiente

- Probar en teléfonos físicos, Safari, Firefox y lectores de pantalla.
- El portal va siempre en modo claro (decisión del 9 de diciembre de 2026, confirmada el 27). La paleta oscura no se usa.
- Bajar la carga en celular a 2,5 s exige separar el código de `index.html`.

## Archivos intervenidos

`index.html`, `nucleo/menu.js`, `sw.js`, `CHANGELOG.md` y la carpeta `diseno/`. Las comparaciones están en `diseno/capturas/`.

La segunda y la tercera revisión (v45.473) están en `SEGUNDA_REVISION.md`.
