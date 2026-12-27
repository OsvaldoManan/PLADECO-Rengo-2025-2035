# Sistema de diseño

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463.

Las variables están en `institucional.css`, que carga al final y prevalece, y en `index.html`.

## Color

| Uso | Variable | Valor |
|---|---|---|
| Titulares y superficies institucionales | `--c-azul-profundo` | #17324D |
| Azul del escudo | `--id-azul` | #17497C |
| Acción principal | `--c-verde` | #286449 |
| Acento patrimonial | `--id-terracota` | #AD2910 |
| Ocre, solo como relleno | `--id-ocre` | #D6940F |
| Ocre para texto | `--id-ocre-txt` | #7A5406 |
| Texto | `--c-texto` | #27343B |
| Fondo | `--c-fondo` | #F7F8F5 |
| Agrupaciones | `--c-gris-azulado` | #E8EDF1 |

El color nunca es la única señal: cada estado lleva su nombre escrito. El tema oscuro tiene sus propios valores.

## Tipografía

- Poppins para títulos e Instrument Sans para textos.
- Tamaño mínimo de 13 px y texto corrido desde 14 px. Campos de formulario a 16 px en el celular.
- Escala: 13, 14, 16, 20, 25, 31, 39 y 49 px (`--ts-*`).

## Espacio y forma

- Espaciado: 4, 8, 12, 16, 24, 32, 48 y 64 px (`--esp-1` a `--esp-8`).
- Radios: 3, 5, 7, 10 y 14 px, más la píldora.
- Sombras suaves y solo para elevar un elemento sobre otro.

## Componentes

| Componente | Regla |
|---|---|
| Encabezado de sección | Un título, una frase y las fuentes a la vista |
| Pestañas | En el celular se convierten en un selector con Anterior y Siguiente |
| Ficha de territorio o de acción | Enlace propio, estado de validación, fuente y descarga |
| Aviso | Dice qué falta y qué significa que falte |
| Barra de herramientas | Al final de cada sección: compartir, copiar, imprimir, informar un error y ver la metodología |
| Tabla | Desplazamiento dentro de su propio contenedor |

## Modos

- **Texto grande**: `--zt` de 1,15 o 1,3 sobre todo el contenido. El mapa no se agranda.
- **Alto contraste**: fondo negro, texto blanco, títulos amarillos y enlaces celestes subrayados.
- **Impresión**: tamaño carta, solo la sección abierta, con institución, enlace y fecha.

## Redacción

Español de Chile, mayúscula solo al inicio, frases breves y verbos en los botones. Miles con punto y decimales con coma.
