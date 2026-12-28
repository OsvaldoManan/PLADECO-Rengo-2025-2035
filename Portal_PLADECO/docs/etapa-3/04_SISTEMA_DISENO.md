# Sistema de diseño

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

El sistema está descrito en [diseno/SISTEMA.md](../../diseno/SISTEMA.md). Esta etapa agrega un archivo y no cambia los colores, la letra ni los logotipos.

- `diseno/fuente/8-inteligencia.css`: fichas, atlas, comparadores, simulador, informes, presentaciones y Mi Rengo.
- `diseno/impresion-inteligencia.css`: hoja de los informes en PDF. Está aislada, así que el estilo del portal no la altera.

Para cambiar algo, edite `diseno/fuente/` y ejecute `python3 diseno/compilar.py`.

## Decisiones

| Tema | Decisión |
|---|---|
| Ancho | Contenedor de 1440 px en pantallas de 1600 px o más. Los mapas tienen pantalla completa |
| Modo oscuro | No se activa. El equipo pidió el 27 de diciembre de 2026 dejar el portal siempre claro |
| Numeración del menú | Se conserva. El equipo la pidió expresamente |
| Orden de la portada | Franja de la SUBDERE, novedades y visitas quedan al inicio, como pidió el equipo. «Rengo en una mirada» viene después |
| Colores de los territorios comparados | Azul, naranjo, verde y violeta, siempre con nombre escrito |
| Sin dato | Se escribe «No disponible» o «Sin dato». Nunca se dibuja como cero |

Esta etapa se diseñó directamente en el código. No se usaron tableros de Claude Design.
