# Planilla de seguimiento del PLADECO

Esta carpeta guarda el avance del plan. El portal la lee cada vez que alguien lo abre.
Muestra lo que diga la planilla en **Avances del plan** (tablero, ficha de cada acción, semáforo y metas año a año), en el **Tablero de gestión institucional** del Semáforo, y también en los compromisos del Concejo.
No hace falta tocar el código del portal.

## Las tres planillas

**`acciones.csv`:** una fila por cada una de las 225 acciones del plan.
Las columnas `id_accion`, `eje`, `accion` y `responsable_plan` ya vienen llenas. Son solo de referencia; no las cambie.
Complete estas columnas:

| Columna | Qué poner | Ejemplo |
|---|---|---|
| `estado` | uno de los estados de la lista de abajo. Es obligatorio para que la fila se lea | en ejecución |
| `avance` | avance físico, porcentaje de 0 a 100. Si no se conoce, déjelo en blanco | 25 |
| `anio` | año en que se ejecuta (2025 a 2035), opcional | 2026 |
| `fecha_corte` | fecha del dato, en formato día-mes-año | 30-11-2026 |
| `nota` | comentario breve, opcional. Es obligatoria si la acción está atrasada: explique el motivo | Licitación adjudicada |
| `avance_financiero` | porcentaje del presupuesto ejecutado, de 0 a 100, opcional | 10 |
| `fecha_inicio`, `fecha_termino` | fechas reales o comprometidas, opcionales | 01-03-2027 |
| `proximo_hito` | qué viene después, opcional | Apertura de ofertas |
| `etapa_financiera` | `idea`, `formulación`, `postulación`, `financiamiento aprobado`, `licitación`, `ejecución`, `recepción` o `cierre`, opcional | postulación |
| `presupuesto_aprobado`, `presupuesto_ejecutado` | montos con respaldo, opcionales | $ 45.000.000 |
| `codigo_bip`, `id_mercado_publico` | identificadores, opcionales | |
| `enlace_respaldo` | dirección https del documento que respalda el dato, opcional | |

Estados que se pueden usar:

- `programada`: tiene fecha o presupuesto comprometido, pero no ha comenzado.
- `no iniciada`: la unidad confirma que no ha comenzado.
- `en formulación`: se está preparando el proyecto.
- `en ejecución`: está en marcha.
- `suspendida`, `atrasada` (con el motivo en la nota), `finalizada`, `cancelada`.
- `no aplica`: la acción ya no corresponde.

Los estados antiguos `en curso` y `cerrada` se siguen leyendo como «en ejecución» y «finalizada».

Una fila con `estado` y `avance` en blanco significa «sin reporte». El portal la muestra así y no la cuenta como 0 %.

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

**`indicadores.csv`:** el valor medido de los 10 indicadores de gestión institucional (I-1 a I-10), los del tablero que se reporta al Concejo.
Funciona igual que `metas.csv`: **una fila por cada indicador y año**. Para informar otro año o un nuevo corte del mismo indicador, copie la fila y cambie `anio`, `valor` y `fecha_corte`.

| Columna | Qué poner | Ejemplo |
|---|---|---|
| `id_indicador`, `nombre` | ya vienen llenas; no las cambie | I-4 · Sesiones del COSOC por año |
| `unidad` | en qué se mide el valor, opcional | sesiones |
| `anio` | año medido (2025 a 2035) | 2026 |
| `valor` | número medido, con coma o punto decimal | 3 |
| `fecha_corte` | fecha del dato, en formato día-mes-año | 31-12-2026 |
| `responsable` | unidad que mide | SECPLAC |
| `fuente` | de dónde sale el dato | Actas del COSOC 2026 |

El portal muestra, bajo el nombre de cada indicador, el valor del año más reciente y su fecha de corte. Si un indicador no tiene dato, la tabla sigue igual que hoy.
La línea base 2026 y las metas 2027 y 2029 ya están en el portal; no se repiten aquí.

## Cómo actualizar

**Opción A, archivos en GitHub (la más simple):**

1. Abra el archivo en Excel. Viene separado por punto y coma, como lo usa Excel en Chile.
2. Complete las filas y guarde en formato CSV.
3. En GitHub, entre a `Portal_PLADECO/seguimiento/` y use *Add file › Upload files* para reemplazar el archivo.
4. Pasados unos minutos, el portal muestra el cambio.

**Opción B, Google Sheets (sin entrar a GitHub):**

1. Importe los tres CSV en una planilla de Google, una hoja para cada uno.
2. Vaya a *Archivo › Compartir › Publicar en la web*, elija cada hoja y el formato **Valores separados por comas (.csv)**, y copie los enlaces.
3. Pegue esos enlaces en `config.json`, en `acciones_url`, `metas_url` e `indicadores_url`. Esto se hace una sola vez.
4. Desde ese momento, todo lo que se cambie en la planilla de Google aparece en el portal. Si Google no responde, el portal usa los archivos de esta carpeta.

## Qué pasa con los errores

El portal **nunca inventa ni corrige un dato**. Si una fila trae algo que no entiende, la deja fuera. Por ejemplo: un estado que no está en la lista, un avance sin estado, un avance mayor que 100, un año fuera de 2025–2035, una meta o un indicador que no existe, o un valor que no es un número.
En la vista aparece un aviso con el número de fila y el motivo, para corregirla en la planilla.

Cada vista muestra también la fecha del último reporte (la `fecha_corte` más reciente) y de dónde se leyó.
