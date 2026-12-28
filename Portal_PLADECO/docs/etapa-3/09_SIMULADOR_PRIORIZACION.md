# Simulador de priorización

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Dirección: `#simulador-prioridad/<uv o loc>/<pesos>`. Es un ejercicio experimental. No es un índice oficial, no asigna recursos y la municipalidad no ha aprobado sus pesos. La página lo advierte al inicio.

## Criterios

| Criterio | Peso inicial | Datos | Situación |
|---|---|---|---|
| Vulnerabilidad social | 25 % | Índice compuesto de vulnerabilidad | Con datos |
| Accesibilidad a servicios | 20 % | Distancia a la salud pública y personas cerca de un paradero | Con datos |
| Déficit de infraestructura | 15 % | Agua de red pública, hacinamiento e internet | Con datos |
| Riesgo socioambiental | 15 % | Personas en zonas de riesgo y temperatura del suelo | Con datos |
| Inversión histórica | 10 % | Proyectos por cada 1.000 habitantes | Solo por localidad |
| Demandas ciudadanas | 10 % |  | Sin datos por territorio |
| Crecimiento demográfico | 5 % |  | Sin datos comparables |

## Método

1. Cada dato se lleva a una escala de 0 a 100 entre los percentiles 5 y 95.
2. Cada criterio promedia sus datos y el puntaje promedia los criterios según su peso.
3. Los datos que faltan no se rellenan. Un territorio necesita datos en criterios que sumen al menos 70 % del peso y 100 habitantes o más.
4. Los puntajes se reparten en cinco grupos de igual tamaño, así que siempre habrá alguno en «muy alta». La prioridad es relativa.
5. La firmeza se prueba con 300 variaciones de los pesos, de hasta 25 % cada una. La semilla es fija, así que el resultado se repite.

Con los pesos iniciales, los criterios con datos por unidad vecinal suman 75 % del peso.
