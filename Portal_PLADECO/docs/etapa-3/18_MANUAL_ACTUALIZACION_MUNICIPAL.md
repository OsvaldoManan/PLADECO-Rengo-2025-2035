# Manual de actualización municipal

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Para informar avances, metas y etapas del plan sirve el [manual anterior](../auditoria-integral/MANUAL_ACTUALIZACION.md), que no cambia. No requiere programar. Aquí está lo nuevo.

## Informar un avance

1. Abra `seguimiento/acciones.csv` en Excel.
2. Complete la fila de la acción. **Si no conoce el avance, déjelo en blanco. No escriba 0.**
3. Guarde como CSV y reemplace el archivo en GitHub.

El tablero, la ficha de la acción, el informe de seguimiento y la presentación al Concejo se actualizan solos.

## Actualizar datos por territorio (con apoyo técnico)

| Qué cambia | Archivo que se reemplaza | Qué ejecutar |
|---|---|---|
| Obras y proyectos | `vecinos/obras.json` | `python3 herramientas/generar_texto.py` |
| Indicadores | Los archivos de origen que lee `inteligencia/datos.py` | `python3 inteligencia/datos.py` y `python3 inteligencia/atlas.py` |
| Un mapa | La capa en `07_Maqueta_3D/datos/` | `python3 inteligencia/capas.py`, `datos.py` y `atlas.py` |
| Un recorrido | `inteligencia/recorridos.json` | Nada |
| Estado de un plan | La lista `INS` en `inteligencia/gobernanza.js` | Nada |
| Límites o nombres de territorios | `nucleo/territorios.py` | `python3 nucleo/territorios.py` y los dos programas de indicadores |

Los programas se ejecutan desde `Portal_PLADECO`. Al terminar, cambie la fecha `HOY` en `inteligencia/datos.py`.

## Publicar

1. Suba el número de versión en `sw.js` y escriba la entrada con fecha en `CHANGELOG.md`.
2. Revise el portal en un computador y en un teléfono.
3. Suba los cambios a `main`, con autorización.
4. Confirme el número de versión en el pie del portal.

## Mantención

- **Cada mes:** avances y obras.
- **Cada año:** matrícula, accidentes de tránsito y proyectos de inversión.
- **Cuando cambie:** estado de los planes, límites de las unidades vecinales y catastro de espacios públicos.
- **Dos veces al año:** revisar los enlaces externos.

## Volver a la versión anterior

La versión anterior está en la etiqueta `v45.474-base-etapa3`. Siga [registros/reversion.md](registros/reversion.md).
