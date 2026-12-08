# Composición comercial de Rengo — Patentes municipales 2025/2

**Fuente:** Rol de patentes comerciales, I. Municipalidad de Rengo (DAF), 2.º semestre 2025 (`patentes_rengo_limpio.csv`, `patentes_geocoded.csv`, `nodes_comercial.csv`).
**Dataset del portal:** `comercio_rengo_2025s2.json` (anonimizado y agregado; sin nombres, rol ni numeración).
**Universo:** 1.764 patentes válidas (el CSV trae 1.774 filas, pero 10 son totales del reporte fuente). Recaudación del semestre: **$796.322.330**.

---

## 1. Hallazgos clave

1. **Una economía de comercio de proximidad.** El comercio minorista (CIIU 47) reúne **998 patentes (56,6 %)**. Le siguen restaurantes y comidas (134; 7,6 %) y manufactura (103; 5,8 %). Entre los tres suman el **70,0 %** de las patentes. Los giros más frecuentes son "frutas y verduras" (111), "almacén de comestibles" (47), "paquetería" (47) y "minimercado" (39).

2. **Muchas patentes, poca recaudación.** El minorista concentra más de la mitad de las patentes, pero solo el **15,3 %** de la recaudación ($121,8 M). El sector financiero es el caso opuesto: con **16 patentes (0,9 %) aporta el 24,1 %** ($192,2 M). Manufactura, financiero y minorista generan juntos el **67,6 %** de la recaudación.

3. **La recaudación depende de muy pocos contribuyentes.** La mitad de las patentes (**895; 50,7 %**) paga el valor mínimo modal de **$46.912**, que coincide con la mediana. El **1 % de patentes de mayor valor (18) aporta el 65,4 %** de la recaudación y el 10 % superior, el 87,8 %. En cambio, la mitad inferior aporta solo el 4,8 %. El promedio ($451.430) no representa a la patente típica.

4. **Concentración sectorial alta en número y moderada en monto.** El índice HHI por rubro es **3.374** si se mide por número de patentes (concentración alta, por el peso del minorista). Si se mide por recaudación baja a **1.788** (moderada), porque los montos se reparten entre manufactura, finanzas, minorista y mayorista.

5. **Un comercio monocéntrico.** El núcleo urbano ("Rengo Comuna") concentra **1.196 patentes (67,8 %)** y el **74,5 % de la recaudación** ($593,0 M). Ninguna villa o localidad supera las 24 patentes; la mayor es Villa Primavera. Hay 107 patentes (6,1 %) sin zona especificada.

6. **Ejes comerciales.** Si se descuenta el agrupador de direcciones no geocodificadas (522 patentes), los ejes principales son la **Feria Libre (272 patentes, 15,4 %)**, **Arturo Prat (216)**, **San Martín (91)** y **Carlos Condell (65)**. La Feria Libre es el mayor polo por número, pero recauda solo $19,3 M (2,4 %). Carlos Condell, con 65 patentes, recauda $76,6 M.

7. **La base turística es gastronómica.** Las actividades características del turismo (CIIU 55, 56, 79, 90, 91 y 93) suman **157 patentes (8,9 %)** y **$21,3 M (2,7 % de la recaudación)**. De ellas, 134 son restaurantes, 17 son actividades deportivas o recreativas, **3 son alojamientos** y **1 es una agencia de viajes**. El déficit de alojamiento es la brecha más clara. Revisando los giros se encuentran 5 registros de hotel, motel o pensión: dos hoteles están codificados como comercio minorista.

8. **Alcoholes.** **161 patentes (9,1 %)** tienen patente de alcoholes, que recaudan $15,2 M. Por clase de la Ley 19.925, predominan los restaurantes (C: 64), los minimercados (H: 40) y los depósitos de bebidas alcohólicas (A: 21). Les siguen el expendio de cerveza (F: 11) y los supermercados (P: 8). 55 de las 157 patentes turísticas tienen patente de alcoholes.

9. **Tipo de patente.** El tipo **P** agrupa **1.479 patentes (83,8 %)** y el **96,3 %** de la recaudación. El tipo **U** (254; 14,4 %) corresponde sobre todo a comercio menor; 89 de esas patentes están en Ferias Libres. El tipo **L** (31) agrupa a profesionales como arquitectos, ingenieros y médicos. *Los informes no documentan el significado de P/U/L; la interpretación se infirió de los giros.*

10. **Calidad de datos que conviene corregir en origen.**
    - 12 códigos de actividad perdieron su cero inicial (por ejemplo, "15000" o "16100", que corresponden a agricultura), así que se clasifican como manufactura.
    - 8 restaurantes están codificados en la división 11 (bebidas).
    - La fila de totales del reporte fuente dice "Total Registros: 1911", pero el archivo contiene 1.764 patentes. Hay que aclarar esa diferencia de 147 con la DAF.

## 2. Limitación: un solo semestre

El rol disponible corresponde **solo al 2.º semestre de 2025**. Con un solo corte no se puede medir el crecimiento o la contracción del comercio, la rotación (altas y bajas de patentes), la estacionalidad ni el efecto de políticas como la formalización en Apalta o los incentivos al alojamiento. Todas las cifras son una fotografía del semestre.

**Recomendación:** solicitar a la DAF los roles de patentes de **semestres anteriores** (idealmente desde 2015, en el mismo formato de exportación) y establecer una **extracción semestral estandarizada**. Esa extracción debería incluir:
- código CIIU completo con 6 dígitos;
- zona normalizada;
- fecha de otorgamiento y de caducidad;
- un identificador seudonimizado.

Con eso se podrían construir series de stock, altas, bajas y recaudación por rubro y zona, además de indicadores de seguimiento del PLADECO y del PLADETUR.

## 3. Propuesta de sección para el portal

Se propone una sección `#comercio` con el mismo patrón visual de `#seguridad-vial`: `sec-header` con badge, KPIs, tarjetas Chart.js en grilla 2×2, mapa Leaflet con barra de herramientas y leyenda, y tarjetas de análisis. Todos los datos se leerían de `comercio_rengo_2025s2.json`.

**1 · Encabezado.** Badge "Diagnóstico Económico · Comercio". Título: "Composición comercial de Rengo (patentes 2025/2)". Un párrafo `bloque-lectura` con el hallazgo 1 y el hallazgo 3, más un aviso de que se trata de un corte único.

**2 · KPIs** (`kpi-grid`, 6 tarjetas):

| KPI | Valor | Campo JSON |
|---|---|---|
| Patentes vigentes | 1.764 | `meta.n_validos` |
| Recaudación semestral | $796,3 M | `meta.recaudacion_total` |
| Comercio minorista | 56,6 % | `por_rubro[cod=47].pct` |
| Patentes en centro urbano | 67,8 % | `por_zona.centro_urbano.pct` |
| Patentes turísticas (ACT) | 157 (8,9 %) | `turismo.n` / `turismo.pct` |
| Recaudación del 1 % superior | 65,4 % (`kpi-alert amber`) | `concentracion.distribucion_pagos` |

**3 · Gráficos Chart.js** (grilla 2×2 + 1 ancho):
- **Patentes por rubro:** barras horizontales del top 12 más "Otros", desde `por_rubro`.
- **Recaudación por rubro:** barras horizontales desde `por_rubro.recaudacion`. Se puede alternar entre número y monto, o mostrar ambos lado a lado para evidenciar el contraste.
- **Turismo (ACT):** dona o barras desde `turismo.por_division`, destacando "Alojamiento: 3".
- **Alcoholes por clase:** barras desde `por_clase.por_letra_ley`.
- **Ancho completo:** curva de concentración (Lorenz simplificada con los puntos 1 %, 5 %, 10 % y 50 % de `distribucion_pagos`) o, como alternativa, barras por tipo P/U/L.

**4 · Mapa Leaflet** (`#comMap`):
- **Capa 1 (por defecto):** `puntos_agregados`, círculos proporcionales a `n` (grilla de ~150 m) coloreados por `rubro_principal`.
- **Capa 2 (toggle):** "Ejes comerciales" desde `por_eje_comercial.ejes`, con popup que muestra eje, n, recaudación y % turismo.
- **Capa 3 (toggle):** polígonos ZOIT propuestos (`zoit.csv`) y el límite comunal (`boundary.csv`).
- **Toolbar:** filtro "solo turismo", que usa `n_turismo` por celda, y un contador.
- **Nota al pie:** "522 patentes sin ubicación precisa (núcleo urbano) y 183 en celdas con menos de 3 patentes no se muestran por privacidad."

**5 · Tablas y listas.** Top 15 zonas más "otras" (`por_zona`). Top 20 giros (`top_giros`).

**6 · Tarjetas de análisis.** Seis lecturas basadas en los hallazgos 2, 3, 5, 6, 7 y 10.

**7 · Recuadro metodológico.** Fuente, semestre único, criterios de anonimización y discrepancias con los informes, tomados de `validacion`.

## 4. Nota de validación

El script `build_comercio.py` ejecuta 16 chequeos y **todos resultan OK** (detalle en `validacion.json` y en el bloque `validacion` del JSON):

- **Cuadre de totales:**
  - La suma de `por_rubro.n` es 1.764, igual a `n_validos`.
  - También dan 1.764 las sumas por división, por tipo, por clase y por zona (centro + no especificado + top 15 + otras), así como ejes + suprimidos y puntos + celdas suprimidas + sin ubicación.
  - La suma de `por_rubro.recaudacion` es $796.322.330, igual a `recaudacion_total`.
  - Las sumas por tipo y por ejes + suprimidos cuadran salvo diferencias de redondeo.
- **Coincidencias con los informes:**
  - Total $796,3 M; patente $736,7 M; alcoholes $15,2 M en 161 establecimientos.
  - Centro urbano: 1.196 patentes.
  - Turismo: 157 patentes y $21,3 M.
  - Minorista 998/$122 M, restaurantes 134/$20 M, serv. profesionales 86/$6 M, serv. personales 78, salud 65/$6 M, mayorista 51/$82 M, vehículos 33/$17 M, reparaciones 20, almacenamiento 19, educación 18/$11 M, financiero $192 M, inmobiliario $44 M y transporte $38 M.

**Discrepancias registradas (no resueltas):**
- **Manufactura:** el informe indica 89 patentes y $163 M. El dataset, con las divisiones CIIU 10–33, da 103 patentes y $224,5 M. No fue posible reproducir la regla del informe.
- **"Otros":** el informe indica 61 patentes y $71 M; en el dataset es un residuo de 22 patentes y $7,9 M, así que no son comparables.
- **Número de patentes:** los informes citan 1.774, cifra que incluye las 10 filas de totales.
- **Patentes geocodificadas en su calle:** el informe v2 dice 851, el informe de contexto dice ~1.240 y el archivo da 910 en calle, más 272 en la feria y 60 por zona.
- **Desglose turístico:** el informe detalla 155 de las 157 patentes; las 2 restantes son de las divisiones 90 y 91.

**Privacidad:**
- El JSON no contiene nombres, rol ni numeración. Se verificó automáticamente que ningún nombre ni rol del CSV aparece en el archivo.
- Los puntos del mapa son centroides de celdas de ~150 m: se publican 72 celdas y se suprimen las que tienen menos de 3 patentes.
- Se suprimen los nodos de calle con menos de 3 patentes.
- Todo monto de una categoría con menos de 3 patentes se publica como `null`.
