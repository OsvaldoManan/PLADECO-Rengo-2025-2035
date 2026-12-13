# Diagnóstico del clima de Rengo (v45.432)

Datos que alimentan el módulo «Diagnóstico del clima de Rengo» (`#territorial-adv`, bloque `dcd-diag`).

| Archivo | Qué es |
|---|---|
| `era5-crudo-2026-12-13.json` | Serie diaria 1981-01-01 a 2026-11-30 del reanálisis ERA5 (Copernicus/ECMWF), servida por Open-Meteo (CC BY 4.0), tal como llegó. Celda −34,5 / −71,0, 321 m. |
| `conaf-ficha-06115-2026-12-13.json` | Ficha de Rengo del Visor Comunal de CONAF (`evaluacion-prioritaria.conaf.cl/capas/fichas/06115.json`), tal como llegó. |
| `construir.py` | Arma `Portal_PLADECO/clima-diagnostico.json`. La cabecera trae la consulta para repetir la descarga. |

## Datos abiertos (v45.433)

`construir.py` también escribe en `Portal_PLADECO/datos-abiertos/clima/` un CSV por tipo de diagnóstico: temperatura, lluvia, sol, clima mensual, días extremos e incendios. `emergencias-climaticas.csv` se mantiene a mano (una fila por norma leída). `datasets.json` los ofrece como cinco conjuntos en la categoría «Clima y ambiente». Si cambian los archivos, hay que actualizar ahí el tamaño de cada uno.

## Cuidados

- **Pedir siempre `models=era5`.** Sin ese parámetro Open-Meteo mezcla ERA5 con otro modelo desde 2017 y la serie salta (las heladas caen de unas 25 a 1 por año).
- **ERA5 no es una estación.** Es una celda de unos 25 km. Frente a la estación DGA Rengo (36 años en común) la correlación de la lluvia anual es 0,93, pero ERA5 marca 53 % más lluvia. Por eso el módulo muestra la lluvia como porcentaje del promedio 1991-2020.
- **No se publican las horas de sol** de esa fuente (unas 3.800 al año, valor poco creíble); se publica la radiación solar.
- **El último año puede venir incompleto**: `construir.py` lo deja aparte en `parcial` y no entra en promedios ni tendencias.
- Emergencias, marco legal y referencias APA 7 están escritos en `index.html`; cada decreto enlaza a su texto en el Diario Oficial o en la Biblioteca del Congreso. Solo se listan normas cuyo texto se pudo leer.

## Pendiente de confirmar

- Si Rengo tiene aprobado su plan de acción comunal de cambio climático (Ley 21.455, art. 12).
- Cifras oficiales de daños en Rengo por las lluvias de junio de 2023 y junio de 2024 (pedir a SENAPRED O'Higgins).
