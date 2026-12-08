# Contraste y distribución de espacios (v45.379)

Rama `mejora-visual`, 08-12-2026. Propuesta C del lienzo de Claude Design «Auditoría visual · Portal PLADECO
Rengo». Bloque `visual-contraste-espacios` en `index.html`. No cambia ningún texto ni dato.

## Medición en las 75 vistas (textos bajo WCAG AA)

| Tema | Antes | Después |
|---|---|---|
| Claro | 498 (156 combinaciones) | 3 |
| Oscuro | 377 (114 combinaciones) | 4 |

Quedan: pestañas «Quiz interactivo» (4,39:1), botón «Reiniciar» (4,24:1), chip «Todos» de la red de gobernanza
y dos botones de la encuesta en tema oscuro, por transiciones de color al pasar el cursor.

## Qué hace

1. **Ajuste automático** (`window.contrasteAuto`). Revisa el texto visible; si no alcanza 4,5:1 (3:1 en
   texto grande) oscurece o aclara su mismo tono hasta pasar. Si el texto es blanco sobre un botón de color,
   oscurece el fondo del botón y el texto queda blanco. Se recalcula al cambiar de vista, de tema o de
   tamaño. No toca barras, rellenos ni gráficos. Quedan fuera: elementos desactivados, `aria-hidden`, signos
   sin letras, texto sobre fotos o degradados, y lo marcado con `.no-contraste`.
2. **Botón «Saltar al contenido»**: fondo #15803d en ambos temas (5,0:1).
3. **Escala de espacios** `--esp-1…8` (4, 8, 12, 16, 24, 32, 48, 64 px). Subtítulos h3 sueltos: 32 px arriba y
   12 px abajo. Párrafos consecutivos de encabezados y glosario: 12 px.
4. **Largo de línea**: pie de página y tarjetas de historia, máximo 70 caracteres (antes, hasta 204).
5. **Celular (≤600 px)**: la sección ya no suma 12 px de sangría y las tarjetas usan 16 px. La mediana del
   borde izquierdo del texto bajó de unos 45–62 px a 20 px. El contenido termina con un margen inferior que
   deja libre el botón del asistente y la barra inferior.

## Pendiente para la siguiente etapa visual

- Unificar en la escala las 74 separaciones y los 27 rellenos distintos que siguen en las reglas propias de
  cada sección.
- Historia en celular: la línea de tiempo deja el texto a ~118 px del borde.
- Definir una paleta oficial de ejes con contraste propio (ver `inventario-nombres-ejes.md`). Así el ajuste
  automático deja de ser necesario.
