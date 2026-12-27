# Resumen ejecutivo

Para Alcaldía, Administración Municipal, SECPLAN, DIDECO y Concejo Municipal. 27 de diciembre de 2026.

## En breve

Se revisó el Portal PLADECO completo y se corrigieron los problemas que podían llevar a una conclusión equivocada. También se rehicieron el menú y el buscador. **Las versiones v45.463 a v45.468 se publicaron el 27-12-2026.** La v45.469 repone la portada anterior por decisión del equipo. La tabla completa está al final.

## Lo más importante

1. **Un solo registro de barrios y localidades.** Antes había cuatro, y un mismo código nombraba lugares distintos.
2. **Sin reporte ya no aparece como 0 %.** Ninguna de las 225 acciones tiene un avance informado, y el portal ahora lo dice así.
3. **Los formularios ya no simulan envíos.** El reporte vecinal decía «registrado» sin enviar nada. Ahora prepara un correo.
4. **Cada acción y cada territorio tienen su ficha**, con enlace para compartir, fuente y descarga.
5. **Funciona mejor en el celular.** En pruebas con red lenta, la foto de la portada aparece en 5,5 segundos en vez de 10,9 (4,4 con la portada de la v45.465, que se retiró).
6. **Las ayudas de accesibilidad cambian la página de verdad**: texto grande, alto contraste y lectura fácil.

## Preguntas que ya se pueden responder

| Pregunta | Dónde |
|---|---|
| ¿Qué pasa en mi sector? | Mi territorio |
| ¿Qué proyectos hay, quién responde y en qué plazo? | Avances, ficha de acción |
| ¿Cómo se financiarían? | Ficha de acción; son fuentes posibles, no recursos asignados |
| ¿Cuál es el avance? | Avances; hoy, sin reporte |
| ¿Qué pasó con las propuestas ciudadanas? | Participación |
| ¿De dónde salen los datos y cómo los descargo? | Datos abiertos |

## Decisiones que necesita la Municipalidad

1. **Reportar el avance** de las acciones, con una unidad responsable y una frecuencia.
2. **Entregar el acuerdo o decreto de aprobación** del plan, o confirmar que sigue en trámite.
3. **Confirmar el correo** que recibirá los reportes vecinales.
4. **Oficializar las 21 unidades vecinales** y su numeración.
5. **Revisar los porcentajes de agua y alcantarillado** citados en 20 acciones, que no coinciden con el Censo 2024.

## Lo que falta

La portada aún no llega a la meta de 2,5 segundos en el celular: requiere dividir el portal en archivos más pequeños. También faltan pruebas en teléfonos físicos, en Safari y Firefox, y con personas usuarias. Siguen abiertos 132 temas de datos, en su mayoría a la espera de una definición municipal.

## Tabla consolidada

«Implementado» significa hecho y comprobado en laboratorio. «Parcial» indica que queda una parte pendiente.

| Dimensión | Problema detectado | Solución implementada | Archivo modificado | Prueba realizada | Resultado | Estado | Pendientes |
|---|---|---|---|---|---|---|---|
| Territorio | Cuatro registros contradictorios | Catálogo único de 61 territorios | `nucleo/territorios.*`, `nucleo/territorio.js`, `index.html` | Comparación de selectores | Coinciden | Implementado | Acto administrativo de las unidades vecinales |
| Seguimiento | Sin reporte figuraba como 0 % | Estado «Sin reporte», tablero y fichas | `nucleo/avances.js`, `seguimiento/` | 225 acciones y valores nulos | Correcto | Implementado | Primer reporte municipal |
| Estado del plan | Aprobación sin constancia | Vista de etapas con respaldo | `nucleo/estado-pladeco.json` | Revisión de la vista | Correcto | Implementado | Acuerdo o decreto |
| Portada y menú | Entrada confusa | Menú de siete entradas, seis de ellas numeradas; portada anterior repuesta en la v45.469 | `nucleo/menu.js`, `index.html` | 204 rutas | Ninguna perdida | Implementado | Ninguno |
| Buscador | No cruzaba tema y lugar | Índice estructurado | `nucleo/buscador.js` | 13 búsquedas | Pertinentes | Implementado | Ninguno |
| Asistente | Deducía avances | Respuestas con fuente | `nucleo/respuestas.js` | Consultas y teclado | Correcto | Implementado | Ninguno |
| Participación | Envíos simulados | Correo real y aviso | `index.html` | Formulario en 390 y 1366 px | No guarda ni simula | Implementado | Confirmar la casilla |
| Identidad visual | Letra pequeña y estilos dispares | Mínimo de 13 px y componentes comunes | `index.html`, `institucional.css` | 78 vistas comparadas | Sin desborde | Implementado | Nombres oficiales de los ejes |
| Accesibilidad | Ayudas sin efecto | Texto grande, contraste y lectura fácil | `index.html`, `lf-mode.js`, `lectura-facil.json` | Contraste, teclado y reflujo | 7:1 o más en las dos vistas medidas | Parcial | Lector de pantalla y validación vecinal |
| Celular | Mapa tapado y desbordes | Orden nuevo y barra inferior | `index.html` | 12 anchos y horizontal | Sin desborde | Parcial | Teléfonos físicos |
| Rendimiento | LCP de 10,9 s | Carga reordenada y ahorro de datos | `index.html`, `sw.js` | Medición de laboratorio | 4,4 s; CLS 0 | Parcial | Dividir el archivo para llegar a 2,5 s |
| Impresión | 33 páginas por ficha | Solo la sección abierta | `index.html`, `nucleo/extras.js` | PDF de cinco vistas | 3 páginas por ficha | Implementado | Ninguno |
| Indexación | Rutas con `#` | Versión en texto y sitemap | `texto/`, `sitemap.xml` | Lectura sin conexión y enlaces | Correcto | Implementado | Dominio municipal |
| Datos abiertos | Licencias y periodicidad ausentes | Se conserva el catálogo y se identifica la falta | `docs/auditoria-integral/` | Descarga y cita | Correcto | Parcial | Confirmar con cada fuente |
| Gráficos | Revisión desigual | Letra legible y dibujo comprobado | `index.html` | Ocho secciones | Sin lienzos vacíos | Parcial | Revisión uno por uno |
| Textos | Liderazgos sin respaldo | Retirados de los textos destacados | `index.html` | Búsqueda en el código | Queda una mención en el FODA | Parcial | Respaldo y revisión ortográfica completa |
| Cifras del plan | No coinciden con el Censo 2024 | Diferencia declarada, texto intacto | `index.html` | Contraste con el INE | Registrado | Pendiente | Definición de SECPLAC |
