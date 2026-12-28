# Metodología de brechas

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Dirección: `#brechas-oportunidades/<id>`. Código: `inteligencia/analisis.js`.

## Cómo se calcula cada cruce

1. Se toman dos datos por territorio.
2. Cada territorio se compara con la mediana de su grupo: sobre ella es «alto» y bajo ella es «bajo». No se compara con una meta.
3. El resultado es uno de cuatro: las dos condiciones a la vez, solo la primera, solo la segunda o ninguna.
4. Las localidades con menos de 100 habitantes y los territorios sin dato quedan como «Información insuficiente».
5. Se muestra la correlación por orden (Spearman) con la cantidad de territorios. Con tan pocos casos solo describe.

Que dos condiciones coincidan no demuestra que una cause la otra. La página lo dice en cada cruce.

## Cruces

| Cruce | Tipo de lectura | Situación |
|---|---|---|
| Personas mayores y distancia a la salud | Proximidad | Disponible |
| Vulnerabilidad e inversión histórica | Asociación territorial | Disponible, por localidad |
| Niñez y áreas verdes | Cobertura | Disponible en las 11 unidades vecinales que cubre el catastro |
| Accidentes de tránsito y colegios | Asociación territorial | Disponible |
| Calor del suelo y vegetación | Exposición | Disponible |
| Zonas de riesgo y población | Exposición | Disponible |
| Paraderos y población rural | Cobertura | Disponible |
| Crecimiento y distancia a servicios | Proximidad | Disponible |
| Hacinamiento y acceso al transporte | Cobertura | Disponible |
| Servicios esenciales y puntos críticos de invierno | Proximidad | Disponible, por recinto |
| Servicios públicos y población | Cobertura | Disponible |
| Inversión y demandas ciudadanas |  | No se puede responder: las demandas no se publican por territorio |
| Campo y conexión a internet | Accesibilidad | Disponible |
| Alumbrado público y lugares de interés |  | No se puede responder: no hay catastro de luminarias |
| Áreas verdes y vulnerabilidad | Asociación territorial | Disponible en las unidades vecinales que cubre el catastro |

## Brechas de un territorio

En fichas e informes, un indicador se marca como brecha cuando el territorio está en el quinto más desfavorable de su grupo. Se requieren al menos ocho territorios con dato y no se marca si hay demasiados empates.
