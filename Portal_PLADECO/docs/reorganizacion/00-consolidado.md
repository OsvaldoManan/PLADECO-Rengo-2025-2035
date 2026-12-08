# Reorganización del portal · propuesta consolidada

Une las seis propuestas de grupo (`grupo-A` a `grupo-F`). Es una propuesta: nada está implementado. Las cifras de palabras son estimaciones de cada agente, a medir de nuevo después de construir.

## 1. Resultado en una línea

**De 75 vistas a 33, y de unas 106.000 palabras visibles a unas 25.700 al abrir cada vista (−76 %), sin borrar ningún dato.** Lo que sale de la vista inicial pasa a pestañas, a «Ver detalle» o a un anexo de consulta. Todos los enlaces antiguos (`#id`) siguen funcionando.

| Grupo | Vistas hoy | Vistas propuestas | Palabras hoy | Palabras al abrir | Esfuerzo |
|---|---:|---:|---:|---:|---|
| A · Indicadores | 7 | 3 | 5.588 | ~1.500 | medio-alto |
| B · Población | 9 | 4 | 13.193 | ~3.750 | alto |
| C · Territorio | 10 | 4 | 13.157 | ~4.500 | bajo → alto |
| D · Voces | 11 | 5 | 11.575 | ~5.000 | bajo → alto |
| E · El plan | 14 | 8 | 19.283 | ~5.450 | medio |
| F · Gestión y consulta | 24 | 9 | 43.210 | ~5.540 | medio |
| **Total** | **75** | **33** | **106.006** | **~25.740** | |

## 2. Mapa nuevo (9 secciones)

1. **El PLADECO** — `#contexto` (absorbe mvv) · `#cronograma-gantt` «Cómo se hizo el plan» (absorbe comisiones, equipo) · `#historia`
2. **Rengo en datos** — `#dashboard` «Indicadores de Rengo» (datos-vivo, graficos) · `#censo` «Población» (antes-despues, proyeccion-poblacion) · `#ficha-comunal` «Economía y posición regional» (comparador) · `#analisis-estrategico-censo` «Brechas entre localidades» (desigualdad, territorial-adv) · `mbht-bienestar`
3. **Tu territorio** — `#mapa` «Tu barrio o localidad» (territorio, comparador-uv, territorios-prioritarios, calculadora-uv, cuadernillo) · `#ict-espacios-publicos` · `#seguridad-publica` · `#seguridad-vial` «Tránsito y movilidad» (movilidad-vial)
4. **Lo que dijo la comunidad** — `#participacion` «Quiénes participaron» (nueva: procedencia, actas, galeria) · `#voz` (suenos, sociedad-civil, etnografía social) · `#nna` · `#diagnostico-institucional` (voz-institucional, etnografía institucional)
5. **El plan** — `#resumen` «El plan en una mirada» (mitad de viz) · `#argumentario` (comparador-instrumentos) · `#foda` (prospectiva) · `#decisiones` · `#matriz` · `#trazabilidad` (coherencia) · `#erd` (ods-sec)
6. **Cómo se cumple** — `#semaforo` «Metas y seguimiento» (metas-trayectoria, resto de viz) · `#gestion` (visualizaciones-avanzadas) · `#recursos` (situacion-financiera, cuenta-publica, financiamiento, inversion-subdere, inversion-bip-sni) · `#red-actores` (sna, sna-gobernanza)
7. **Concejo Municipal** — `#concejo` (validacion-concejo, faq-concejo, compromisos, hoja de ruta, protocolo de actualización)
8. **Participa** — `#participa` (encuesta, presupuesto-participativo)
9. **Consulta y descargas** — `#preguntas` (faq, glosario) · `#descargas` (documentos, datos-abiertos) · `#anexos` (metodologia, poa) · `#acerca` (institucional, educacion, visitas, portal-cta)

## 3. Pieza técnica común (se construye una vez, antes de cualquier grupo)

Todos los grupos llegaron a lo mismo:

- **Pestañas con dirección propia.** Cada vista absorbida queda como panel con su `id` antiguo. Un ayudante en `PV.go()` abre el panel que contiene el destino (`window.__pvSub`, que ya usa `matriz`). No hace falta mapa de alias salvo casos puntuales.
- **Redibujar al mostrar.** Chart.js, Leaflet (`invalidateSize`), D3 y la nube de palabras quedan en 0×0 si se crean ocultos. Al abrir una pestaña hay que disparar el dibujo y el arranque perezoso.
- **Mover claves de registro.** `POR_VISTA`, `MIDEN_CONTENEDOR`, `MOLDE_SECCIONES`, `lazyInitOnView`, `initXTabs` (`closest('section')`) y los selectores CSS por id de sección dependen del id de la vista. Si no se mueven, los gráficos desaparecen sin error.
- **Pestañas aisladas.** Manejadores como `.anest-tab-btn` o `showAna` actúan sobre todo el documento; hay que acotarlos a su vista.

## 4. Lo que bloquea (necesita al municipio o a SECPLAC)

**Antes de fusionar cifras que hoy se contradicen** (si se juntan sin decidir, quedan una al lado de la otra):

- Población 2017: 62.707 (`antes-despues`) frente a 58.825 (`proyeccion-poblacion`).
- Registro oficial de unidades vecinales: hay cuatro que suman 65.786, 34.927, 59.554 y 60.478 (Censo 63.620). Bloquea la ficha «Tu barrio».
- ODS articulados: 17, 16, 15 o 13 según la vista. Acciones: 200 o 225. Horizontes: tres cortes de años distintos.
- Montos: patrimonio 2023 31.406 MM$ frente a 9.400; dependencia del FCM 16 %, 55,8 % o 60,7 %; tres tasas de ejecución distintas.
- Regla del semáforo: el encabezado dice «verde = vamos bien» y el aviso dice que el color mide desafío, no avance.
- Lista oficial de ejes (ya pendiente) y número de localidades (20, 24, 25, 42 o 47).

**Decisiones editoriales y de privacidad (verificadas en el código):**

- El borrador de SECPLAC en `gestion` muestra un correo personal de Gmail de una autora (l. 16772).
- El «banco de objeciones» de `faq-concejo` dice estar escrito para «concejales aliados» (l. 19635).
- La cartera BIP son 10 proyectos de ejemplo (rotulados como tales) y se muestran como KPI junto a la cartera SUBDERE real.
- «Participa»: el reporte ciudadano y el boletín responden «te contactaremos» pero solo se guardan en el navegador; la encuesta figura activa aunque la analizada cerró el 10-12-2025; el calendario anuncia una votación de presupuesto participativo que está «en evaluación».
- Plazos 2026 de la ruta del Concejo escritos en futuro que ya pasaron; texto legal de 60 días y aprobación por silencio a confirmar por Secretaría Municipal.

**Discrepancias nuevas:** los seis grupos suman más de 80 casos, cerca de 60 sin registrar en `window.discrepanciasDatos`. Cada documento de grupo los lista con las dos vistas citadas. Registrarlos es el primer paso de implementación, sin cambiar ninguna cifra.

## 5. Orden de implementación sugerido

1. Registrar las discrepancias nuevas (sin tocar cifras).
2. Pieza técnica común (§3) y prueba con una fusión simple.
3. Fusiones de bajo riesgo, sin cifras en conflicto: Consulta y descargas (F), `#participa` y `#nna` (D), seguridad y espacios públicos (C), `#contexto`, `#foda`, `#argumentario` (E).
4. Fusiones medias: `#recursos`, `#concejo`, `#red-actores` (F), `#dashboard`, `#semaforo`, `#resumen` (A), resto de E.
5. Fusiones que esperan a SECPLAC: `#censo` y brechas (B), `#mapa` «Tu barrio» (C), `#voz` y diagnóstico (D).
6. Nuevo menú de 9 secciones al final, cuando las vistas ya existan.

Cada paso: commit propio en `mejora-visual`, revisión de sintaxis, `sw.js` y `CHANGELOG.md`. Publicar en `main` solo con aprobación.

## 6. Estado de implementación (v45.389–v45.392)

Hecho, sin cambiar contenido ni cifras:

- 79 discrepancias registradas en `window.discrepanciasDatos` (`reorg-*`), fuente `discrepancias-nuevas.js`.
- Mecanismo común `window.FUSIONES` (pestañas con dirección `#anfitriona/clave`, enlaces antiguos vigentes, redibujo al abrir).
- 75 → 34 vistas en 9 capítulos (`window.CAPITULOS_REORG`), con las 4 partes conservadas.
- «Después de aprobar» en Concejo: hoja de ruta (`#hoja-ruta`) y protocolo (`#protocolo-actualizacion`) trasladados.

Pendiente (necesita contenido nuevo o decisión de SECPLAC):

- Una sola copia de las cifras duplicadas (población 2017, índices territoriales, registros UV, ODS, montos).
- Selector único de la ficha «Tu barrio» (cuatro registros de UV).
- Vista nueva «Quiénes participaron» con la tabla de procedencia por instrumento (grupo D).
- Repartir `viz` entre Resumen y Metas; bloque «Cuatro formas de medir el dinero» en Recursos.
- Bloques «Esta sección en breve» para las vistas anfitrionas (molde).
- Decisiones editoriales: correo personal en el borrador SECPLAC, «concejales aliados», promesas de «Participa».
