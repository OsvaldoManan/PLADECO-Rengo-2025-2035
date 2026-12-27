# Manual de actualización

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463.

Está escrito para funcionarios municipales. Los tres primeros casos no requieren programar.

## 1. Informar el avance de una acción

1. Abra `seguimiento/acciones.csv` en Excel.
2. Busque la acción por su número. No cambie las cuatro primeras columnas.
3. Complete `estado`, `fecha_corte` y, si lo conoce, `avance`. **Si no conoce el avance, déjelo en blanco. No escriba 0.**
4. Ponga en `enlace_respaldo` la dirección del documento.
5. Guarde como CSV y reemplace el archivo en GitHub.
6. Abra la ficha de la acción en el portal, por ejemplo `#accion/91`, y confirme el dato.

La lista de estados y la opción con Google Sheets están en `seguimiento/LEEME.md`.

## 2. Informar metas e indicadores

Use `seguimiento/metas.csv` e `indicadores.csv`. Agregue una fila por año e indique siempre la fuente.

## 3. Cambiar la etapa del plan

1. Edite `nucleo/estado-pladeco.json`.
2. En la etapa, complete `estado`, `fecha` (DD-MM-AAAA), `documento`, `enlace` y `unidad`.
3. No marque una etapa sin documento.
4. La etapa Aprobación exige cambiar además `versionInfo.estadoInstrumento` y agregar la constancia. Pida apoyo técnico.

## 4. Cambios que requieren apoyo técnico

| Qué cambia | Dónde | Después |
|---|---|---|
| Unidad vecinal o localidad | `nucleo/territorios.py` | `python3 nucleo/territorios.py` y luego el generador de texto |
| Texto de una acción | `_POL` en `index.html` | `python3 herramientas/generar_texto.py` |
| Obras y proyectos | `vecinos/obras.json` | El generador de texto |
| Lectura fácil | `lectura-facil.json` | Mantener `borrador` hasta validarla con vecinos |
| Inconsistencia resuelta | `discrepanciasDatos` en `index.html` | Cambiar el estado a `resuelto` y escribir cómo se resolvió |

Los programas se ejecutan desde la carpeta `Portal_PLADECO`.

## 5. Publicar una versión

1. Suba el número en `sw.js` y agregue la entrada con fecha en `CHANGELOG.md`. Sin ese paso, quienes ya visitaron el portal pueden seguir viendo la versión anterior.
2. Revise el portal en el computador y en un teléfono.
3. Suba los cambios a la rama `main`, con autorización.
4. A los pocos minutos, confirme el número de versión en el pie del portal.

## 6. Si algo sale mal

- **El dato no aparece**: revise el aviso con el número de fila en el tablero.
- **Se ve la versión anterior**: recargue la página dos veces.
- **Hay que deshacer**: en GitHub, revierta el último cambio.
