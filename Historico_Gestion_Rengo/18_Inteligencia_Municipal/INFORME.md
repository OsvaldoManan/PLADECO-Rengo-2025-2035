# Sistema de inteligencia municipal y territorial, v45.483

Informe del 30 de diciembre de 2026. El trabajo está en la rama `feature/inteligencia-municipal` y no se ha publicado. La versión en línea es la v45.482.

## Resumen

La base documental es la misma: 33 documentos, 11.377 datos, 1.732 proyectos y 623 programas. Ningún valor original cambió. Lo que cambia es cómo se consulta, se compara, se revisa y se descarga. La comparación completa entre las dos versiones está en [Cambios_entre_versiones.md](Cambios_entre_versiones.md).

## Auditoría inicial (v45.482)

| Hallazgo | Qué se hizo |
|---|---|
| La barra de filtros no decía qué partes de una vista respondían a cada filtro | Cada filtro indica qué cambia y qué no |
| Al elegir una localidad, la vista de programas mostraba programas sin relación con ella | Se separan los que nombran el lugar de los que no indican alcance |
| Un año sin cuenta podía leerse como cero | Queda vacío o con trama, con su código de ausencia |
| Había porcentajes calculados sobre una base negativa | No se calculan cuando la cifra cambia de signo |
| El informe partía en 2010 y Rosario mostraba 105 proyectos, no 118 | Parte en 2007 y coincide con la lista, el mapa y la ficha |
| Las 28 herramientas estaban en menús desplegables | Menú lateral por temas, con buscador |
| La tecla Escape no cerraba los filtros | Corregido, y el foco vuelve al botón |
| A 320 píxeles se cortaba la cabecera | Corregido |

## Clasificación de los requerimientos

| Sección | Requerimiento | Estado |
|---:|---|---|
| 4, 5 | Auditoría, línea base e informe automático de diferencias | Implementado y comprobado |
| 6 a 8 | Diseño, sistema visual y ejes | Implementado parcialmente: se usó el sistema de diseño del portal, sin láminas de Claude Design |
| 9 a 11 | Navegación, barra lateral y cabecera | Implementado y comprobado |
| 12 | Buscador universal | Implementado y comprobado |
| 13 | Portada | Implementado parcialmente: faltan fotografías históricas comparables |
| 14 | Tarjetas ciudadanas | Implementado y comprobado |
| 15, 16 | Rengo en cifras y presentación | Implementado y comprobado |
| 17 | Pantalla dividida | Implementado y comprobado |
| 18 a 21 | Filtros, programas, ausencias y finanzas | Implementado y comprobado |
| 22, 23 | Fechas, versiones y control de calidad | Implementado y comprobado |
| 24 | 270 diferencias | Implementado parcialmente: 207 tienen una causa propuesta y 63 siguen sin causa conocida |
| 25 | Duplicados | Pendiente de validación institucional: 42 pares propuestos, ninguno fusionado |
| 26 | Planillas por dirección | Implementado y comprobado: 19 planillas, con importación de prueba |
| 27 | Validación estratégica | Pendiente de validación institucional: ningún registro validado |
| 28 | Proyectos sin ubicación | Pendiente de información: 780 no nombran un lugar que se pueda ubicar |
| 29, 30 | Atlas y ficha territorial | Implementado y comprobado |
| 31 | Comparador en mapa y 3D | Implementado parcialmente: la demanda ciudadana no se publica por localidad |
| 32, 38, 39 | Laboratorio, gráficos y evidencia | Implementado y comprobado. Los PDF municipales se abren en su sitio, no dentro del portal (limitación técnica) |
| 33, 34 | Redes y convenios | Implementado y comprobado |
| 35 | Otras comunas | Implementado y comprobado: 31 indicadores de 37 comunas |
| 36 | Planifica Rengo | Implementado y comprobado. Es un ejercicio con supuestos de quien lo usa, no una proyección oficial |
| 37 | Continuidad | Implementado parcialmente: las cuentas no informan cambios de unidad ni de población objetivo |
| 40 | Documentos ausentes | Pendiente de información: faltan 2008, 2009 y 2012. En esta etapa no se hizo una búsqueda nueva |
| 41 | Investigación | Implementado parcialmente: los ejemplos de R y Python se ejecutaron; los de Stata, SPSS y Power BI no. Sin Parquet |
| 42 | Informes | Implementado y comprobado: 15 plantillas |
| 43 | Celulares | Implementado parcialmente: comprobado en pantallas simuladas, no en Safari de iPhone |
| 44 | Accesibilidad | Implementado parcialmente: revisión automática; falta una con personas y lectores de pantalla |
| 45 | Microinteracciones | Implementado y comprobado |
| 46 | Rendimiento | Implementado parcialmente: ver mediciones |
| 47 | Código | Implementado parcialmente: el observatorio está en módulos; el resto del portal sigue en `index.html` |
| 48 | Actualización anual | Implementado parcialmente: el procedimiento está escrito; no se ha probado con la cuenta 2026 |
| 49 | Quince casos | Implementado y comprobado, con los límites de los casos 13 y 14 |

## Pruebas

Los programas están en `pruebas/`. Usan un navegador real contra una copia local del portal.

| Prueba | Resultado |
|---|---|
| Quince casos (1 a 12 y 14) | 56 de 56 comprobaciones |
| Rosario: lista, mapa, ficha, informe y Excel | 118 en los cinco; 110 exclusivos y 8 compartidos |
| Rosario sin relaciones pendientes | 73 proyectos. Al quitar el filtro vuelve a 118 |
| Rosario y Eje 1 | 16 programas |
| Efecto de 17 filtros | Cada filtro declarado cambia su vista en las vistas revisadas, salvo las diferencias que se explican abajo |
| Pantallas de 320, 360, 375, 414, 430, 768, 1024, 1366 y 1920 px (caso 13) | 30 vistas por ancho, sin desborde. A 390 y 1440 px se revisaron 48 vistas |
| Regresión (caso 15) | 57 secciones del portal, sin errores |
| Informes en PDF | 14 plantillas generadas, sin páginas vacías |
| Planillas de validación | Importar dos veces no duplica |

**Filtros.** La primera pasada marcó tres vistas. En el informe era una falla real de la barra y se corrigió. En continuidad era ruido: el conteo sí cambia, de 137 a 121 programas. En el mapa se repitió un filtro con espera más larga y no hubo efecto, como declara la barra.

### Accesibilidad

Se revisaron 48 vistas en computador y 48 en teléfono: nombres de controles, contraste, orden de títulos, tablas, descripciones de gráficos y tamaño de botones. Se corrigieron un color del mapa de calor (de 3,6 a 5,0 de contraste) y botones de 23 píxeles. **No se declara cumplimiento de WCAG 2.2 AA.**

### Rendimiento

Mediciones de laboratorio, en este computador. No son de usuarios reales.

| Medida | Computador | Teléfono simulado | Objetivo |
|---|---:|---:|---:|
| Contenido principal visible (LCP) | 2,5 s | 2,4 s | 2,5 s |
| Movimiento de la página (CLS) | 0,001 | 0,051 | 0,1 |
| Respuesta al toque, la más lenta de las medidas | Sin medir | 248 ms | 200 ms |

La respuesta más lenta es saltar a una sección en la ficha de localidad. Las demás tardan 72 ms o menos. No se ejecutó Lighthouse.

## Limitaciones y hallazgos por resolver

1. **Superávit de 2014.** La serie usa −164 millones, según un documento. Al menos cuatro documentos dicen +85 millones. No se cambió: debe resolverlo Finanzas.
2. **Gastos de 2025.** La cuenta pública dice $21.814 millones y SINIM $21.085 millones.
3. **Matrícula de 2025.** La cuenta dice 9.766 estudiantes y el Ministerio de Educación 9.552.
4. **Inscritos en salud, 2025.** La cuenta dice 63.840 y FONASA 66.068.
5. **Comparador antiguo.** La sección «Comparador con comunas vecinas» tiene cifras que no coinciden con el Censo 2024. No se alteraron: se agregó un aviso que lleva al comparador nuevo.
6. **Pobreza.** El comparador antiguo muestra 7,8 %. La CASEN 2024 estima 19,7 % por ingresos y 17,0 % multidimensional.
7. **Acciones del plan.** Las 225 acciones siguen sin reporte de avance.
8. **Indicadores del plan.** Ninguno de los 16 con línea base usa la misma definición que una serie histórica.
9. **Lugares por ubicar.** Hay nombres como Naranjal Nuevo o Quintalba que no están en el diccionario territorial. Figuran en las planillas para que cada dirección los confirme.
10. **Ubicación.** No hay coordenadas exactas de ninguna obra.

## Dónde está cada entregable

| N.º | Entregable | Ubicación |
|---:|---|---|
| 1, 2 | Código y rama | `feature/inteligencia-municipal` |
| 3 | Archivos modificados | `Cambios_entre_versiones.md` |
| 4 a 7 | Auditoría, mejoras, correcciones y filtros | Este informe |
| 8 | Calidad de datos | Portal, «Calidad de la información» |
| 9, 10 | Diferencias y duplicados | `datos-abiertos/historico/Control_Consistencia.xlsx` |
| 11 | Validación por dirección | `17_Validacion_PLADECO/para_revisar` |
| 12 | Base territorial | `Ubicacion_Proyectos.geojson` |
| 13 | Diccionario | `Diccionario_Variables.xlsx` |
| 14 | Fuentes | `Inventario_Cuentas_Publicas_Rengo.xlsx` |
| 15 | Método | `09_Metodologia` |
| 16 | Programas de actualización | `12_Scripts/actualizar.py` |
| 17 a 20 | Pruebas, rendimiento y accesibilidad | Este informe y `pruebas/` |
| 21, 22 | Capturas | Antes: `16_Transformacion/capturas`. Después: `capturas/` |
| 23 | Manual anual | `09_Metodologia/Manual_Actualizacion_Anual.md` |
| 24 | Versiones | `Portal_PLADECO/CHANGELOG.md` y vista «Fechas e historial» |
| 25, 27 | Volver atrás y publicar | Sección siguiente |
| 26 | Limitaciones | Este informe |

## Publicar y volver atrás

**Publicar.** Solo con autorización expresa. Se comprueba que `main` no haya cambiado, se sube la rama a `main` y se revisa el sitio en línea.

**Volver atrás.** La versión publicada quedó en la etiqueta local `respaldo-v45.482`. Desde una rama nueva:

```bash
git checkout respaldo-v45.482 -- Portal_PLADECO/index.html Portal_PLADECO/diseno Portal_PLADECO/inteligencia Portal_PLADECO/datos-abiertos/historico Portal_PLADECO/novedades.json
```

En `sw.js` se sube el número de versión, nunca se baja. También hay que quitar de su lista de precarga los siete módulos nuevos: cifras, comunas, convenios, paleta, pares, planifica y presenta.
