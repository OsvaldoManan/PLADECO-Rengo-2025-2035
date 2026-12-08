# Emojis que funcionan como íconos · pendientes para la etapa visual

Origen: corrección de contenido C5 (v45.375, 08-12-2026), rama `mejora-visual`.

En C5 se quitaron los emojis de **títulos, párrafos, listas, enlaces y mensajes del asistente**:
101 bloques de texto HTML y 117 cadenas del asistente. Los que siguen **no se tocaron** porque
cumplen función de ícono de interfaz o vienen de campos de datos `icon`/`emoji`. La etapa visual
(Claude Design) debe reemplazarlos por íconos de línea del sistema de diseño (sprite `#ico-…`,
trazo 1,7 px, `currentColor`), sin cambiar textos ni datos.

Inventario tomado en el navegador abriendo las 75 vistas.

## 1. Controles repetidos en todas las secciones · HECHO en v45.381

Reemplazados por íconos de línea del sprite (`ico-link`, `ico-check`, `ico-star`, `ico-star-fill`, `ico-printer`,
`ico-book`, `ico-target`, `ico-sun`, `ico-moon`, `ico-menu`, `ico-chev-l`, `ico-chev-r`, `ico-map`). Pendiente:
el botón de alto contraste del panel de accesibilidad (🌙) y el saludo del asistente (☀️ 👋 🌙).

| Ícono | Dónde | Función |
|---|---|---|
| 🔗 | junto al título de cada sección (lo agrega un script) | enlace permanente a la sección |
| ☆ / ★ | junto al título | Agregar a Mi PLADECO (favorito) |
| 🖨 | barra de la sección | imprimir |
| 📖 · 🎯 | notas «Lectura» e «Implicancia PLADECO» | rótulo de cada nota |
| ☀️ / 🌙 | barra superior | cambiar tema |
| ☰ | barra inferior móvil | Secciones |
| ❮ ❯ | minimapa y carruseles | anterior / siguiente |
| 🔬 | minimapa plegado | abrir minimapa |

## 2. Íconos propios de componentes · HECHO en v45.383

Las secciones 2 y 3 se resolvieron con una capa que cambia el emoji por el ícono de línea del sprite al
mostrarse (script «EMOJIS DE COMPONENTES A ÍCONOS DE LÍNEA», objeto `window.iconosEmoji`). No se
reescribieron los datos: los campos `icon`/`emoji`, los atributos (`title`, `aria-label`), las listas
desplegables, los campos de texto y los gráficos de canvas conservan el emoji. La tabla de equivalencias
está en `window.iconosEmoji.mapa` (≈90 emojis, 31 íconos nuevos en el sprite).

Quedan como están, a propósito:
- `★☆` de `.rc-stars` (valoración); «★» solo se cambia en `.sc-icon` y `.ds-icon`.
- Signos de interfaz: ✕ ✓ ✗ ↵ ⇅ ⇵ ↔ ⇄ ↗ ➤ ➔ ↻, el ▶ de acordeones (`.sv-acc-chevron`, `.gr-instr-arrow`)
  y del botón de video (`.yt-play`), y ©.
- ♙ y ☰ (no son emojis de color; se ven como texto).
- Emojis dentro de gráficos de canvas (Chart.js): un SVG no se puede dibujar ahí.

Verificación: recorrido de las 75 vistas; quedan visibles solo ©, ▶ de interfaz y los signos de arriba.

| Sección | Componente (clase) | Íconos |
|---|---|---|
| historia | `.hist-marker-icon` | 🚆 🍇 |
| educacion | tarjetas | 🧭 🏫 🔬 🎧 |
| censo | indicadores | 👪 ♿ 🏥 💡 |
| diagnostico-institucional | tarjetas | 🎬 ⚗️ 🚀 |
| etnografia, voz, argumentario | `.ds-icon`, `.sc-icon` | ★ ✎ |
| voz | `.rc-stars` (valoración) | ★★★☆☆ |
| voz | `.fq-icon` | 🚀 🚨 |
| ict-espacios-publicos | `.ict-zona-icon`, `.ict-ins-icon`, filtros | 🏛 🏘 🌆 🌿 📊 ☰ ♻ ⭐ |
| seguridad-vial | `.sv-acard-ico`, `.sv-acc-ico` | 🏙️ 📍 🚗 📉 💥 ⚠️ 🛣️ 🚦 🚸 💡 🌾 🚲 📊 |
| mbht-bienestar | dimensión | 🛣️ |
| analisis-estrategico-censo | índices | 🏋 🚰 📱 👪 |
| proyeccion-poblacion, antes-despues | tarjetas | 🔮 |
| sociedad-civil | tarjetas | 🌿 💧 🚌 |
| suenos | tarjetas | 🌟 |
| voz-institucional | `.voz-nna-emoji` | 👧 👦 |
| coherencia | `.coh-tipo-icon` | ⚓ ⛓ 🌱 |
| erd | tarjetas | 🗨️ 💧 🍇 |
| resumen | grupos prioritarios | 👶 ♀ ♿ 🚀 |
| sna, sna-gobernanza | leyenda y tarjetas | ★ 🔭 🌎 |
| financiamiento | `.fc-icon` | 🌃 🌁 |
| faq-concejo | tarjetas | 🔥 🗳 |
| institucional | tarjetas | ✏️ ♙ ⚡ 📱 🌏 |
| galeria | categorías | 📷 🏪 🌾 ⚽ |
| encuesta | botón | 🗳️ |
| participa | canales | 📧 📺 📍 📮 |
| presupuesto-participativo | tarjetas | 📰 🎥 |
| datos-abiertos | tarjetas | 📋 |
| documentos | tarjetas | 🏥 |
| pie de página | `.footer-about-ico` | 🌱 🧒 |

## 3. Emojis que un script antepone a un texto · HECHO en v45.383 (misma capa)

Vienen de campos `icon` o de plantillas. Al cambiarlos por íconos de línea, quitar también el emoji
de la plantilla.

| Sección | Componente | Ejemplo |
|---|---|---|
| cronograma-gantt | `.cg-list-card-title`, `.cg-ptitle` (campo `icon` de cada fase, ~línea 28007) | 📋 Recopilación de Información… |
| cronograma-gantt | `.cg-list-card-period` y fechas | 📅 / 🕑 Ago S3 2025 → … |
| cronograma-gantt | hitos | 🏆 Hito · Documento de Actualización… |
| ict-espacios-publicos | `.ict-zpill`, `.ict-mtog-name`, botón «Perfil Zonal» | 🏛 Centro Urbano · 📍 Perfil Zonal |
| seguridad-vial | `.sv-tag` (fuente de financiamiento y plazo) | 💰 FNDR… · 🕒 Corto (2026) |
| analisis-estrategico-censo | `.anest-recom-loc` | 📍 El Baluarte (0,644)… |
| voz-institucional | `.voz-cita` | 🗣 «Acá cada unidad funciona…» |
| coherencia | `.coh-seq-tens` | ⚠ Si A sin B… |
| participa | antigüedad de los reportes | ⏱ 191d atrás |

## 4. Fuera de alcance de C5

- Campos `emoji:` de `V40_CAPITULOS` (~línea 33310): íconos de capítulo para la navegación.
- Textos en atributos (`aria-label`, `title`): no se modificaron.

## 5. Ícono del eje en chips, etiquetas y filtros · HECHO en v45.384

Script «ÍCONO DEL EJE EN CHIPS, ETIQUETAS Y FILTROS» (`window.iconosEje`). Pone `ico-eje-N` delante de
«Eje N» en: `.tz-chip`, `.mtr-chip`, `.arg-tag`, `.mc-eje`, `.od-eje`, `.nota-eje`, `.ficha-puente-card-eje`,
`.is-linea-eje`, `.mbht-rec-eje`, `.mtr-eje`, `.com-title`, `.tz-eje-n`. No cambia textos ni datos.

- Solo ejes 1, 2, 4 y 6, cuyos nombres coinciden en estas etiquetas (social/comunidad, económico,
  urbano/infraestructura, gestión municipal).
- Ejes 3 y 5 quedan sin ícono hasta que SECPLAC fije sus nombres (discrepancia `ejes-nomenclatura`):
  el ícono del Eje 5 (sirena, seguridad) no calza con «Cultura, Deporte e Identidad», que el portal también
  usa para el Eje 5; el Eje 3 aparece como «Educación», «Cuidados y Bienestar» y «Ordenamiento Territorial y
  Medio Ambiente». Para activarlos: agregar 3 y 5 a `CON_ICONO` y, si hace falta, cambiar `ico-eje-3`/`ico-eje-5`.
- No se aplica a tablas ni texto corrido. La tabla de la ERD numera ejes de la estrategia regional
  («Eje 1 Desarrollo Económico…»), que no son los del PLADECO.
- Verificación: 75 vistas, sin íconos duplicados; selector de trazabilidad y filtros de metas siguen con
  ícono tras redibujarse.

Nota de revisión: la verificación de la etapa 4 se repitió recorriendo las 75 vistas por su id
(`PV.units.map(u=>u.id)`); solo quedan visibles ↔ y ↗ (signos de interfaz), además de © y ▶.
