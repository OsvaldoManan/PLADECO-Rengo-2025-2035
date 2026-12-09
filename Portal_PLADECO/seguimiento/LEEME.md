# Planilla de seguimiento del PLADECO

Esta carpeta guarda el avance del plan. El portal la lee cada vez que alguien lo abre.
Muestra lo que diga la planilla en **Anexos técnicos › Plan Operativo Anual** y en **Metas y seguimiento**, y también en los compromisos del Concejo.
No hace falta tocar el código del portal.

## Las dos planillas

**`acciones.csv`:** una fila por cada una de las 225 acciones del plan.
Las columnas `id_accion`, `eje`, `accion` y `responsable_plan` ya vienen llenas. Son solo de referencia; no las cambie.
Complete estas columnas:

| Columna | Qué poner | Ejemplo |
|---|---|---|
| `estado` | `no iniciada`, `en curso` o `cerrada` | en curso |
| `avance` | porcentaje de 0 a 100 | 25 |
| `anio` | año en que se ejecuta (2025 a 2035), opcional | 2026 |
| `fecha_corte` | fecha del dato, en formato día-mes-año | 30-11-2026 |
| `nota` | comentario breve, opcional | Licitación adjudicada |

Una fila con `estado` y `avance` en blanco significa «sin reporte». El portal muestra esa acción como «no iniciada / 0 %».

**`metas.csv`:** el valor medido de cada una de las 16 metas del Semáforo.
Hay **una fila por cada meta y año**. Para informar otro año de la misma meta, copie la fila y cambie `anio` y `valor`.

| Columna | Qué poner | Ejemplo |
|---|---|---|
| `id_meta`, `eje`, `indicador`, `unidad` | ya vienen llenas; no las cambie | 13 · 6 · Acciones PLADECO ejecutadas · % |
| `anio` | año medido (2025 a 2035) | 2026 |
| `valor` | número medido, con coma o punto decimal | 18,5 |
| `fecha_corte` | fecha del dato, en formato día-mes-año | 31-12-2026 |
| `responsable` | unidad que mide | SECPLAC |
| `periodicidad` | cada cuánto se mide | anual |
| `fuente` | de dónde sale el dato | Informe de gestión 2026 |

La línea base 2024 y las metas 2028 y 2035 ya están en el portal; no se repiten aquí.

## Cómo actualizar

**Opción A, archivos en GitHub (la más simple):**

1. Abra el archivo en Excel. Viene separado por punto y coma, como lo usa Excel en Chile.
2. Complete las filas y guarde en formato CSV.
3. En GitHub, entre a `Portal_PLADECO/seguimiento/` y use *Add file › Upload files* para reemplazar el archivo.
4. Pasados unos minutos, el portal muestra el cambio.

**Opción B, Google Sheets (sin entrar a GitHub):**

1. Importe los dos CSV en una planilla de Google, una hoja para cada uno.
2. Vaya a *Archivo › Compartir › Publicar en la web*, elija cada hoja y el formato **Valores separados por comas (.csv)**, y copie los enlaces.
3. Pegue esos enlaces en `config.json`, en `acciones_url` y `metas_url`. Esto se hace una sola vez.
4. Desde ese momento, todo lo que se cambie en la planilla de Google aparece en el portal. Si Google no responde, el portal usa los archivos de esta carpeta.

## Qué pasa con los errores

El portal **nunca inventa ni corrige un dato**. Si una fila trae algo que no entiende, la deja fuera. Por ejemplo: un estado distinto de los tres permitidos, un avance mayor que 100, un año fuera de 2025–2035 o una meta que no existe.
En la vista aparece un aviso con el número de fila y el motivo, para corregirla en la planilla.

Cada vista muestra también la fecha del último reporte (la `fecha_corte` más reciente) y de dónde se leyó.
