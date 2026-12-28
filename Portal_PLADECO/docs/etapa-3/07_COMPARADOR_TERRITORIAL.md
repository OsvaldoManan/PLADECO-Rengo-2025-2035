# Comparador territorial

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Dirección: `#comparador-uv/<id>+<id>`. Código: `inteligencia/comparar.js`.

Compara de dos a cuatro territorios con 43 indicadores, en cinco formas: tabla, barras, puntos, gráficos pequeños por tema y mapas. Descarga en Excel, CSV y PDF.

## Reglas

- Las cantidades se pueden ver en valor absoluto, por cada 1.000 habitantes o por km². La opción por km² aparece solo entre unidades vecinales, porque una localidad no tiene un límite publicado.
- Los porcentajes no cambian con esa opción.
- Si se mezclan localidades y unidades vecinales, se advierte que pueden contar a las mismas personas.
- Si un territorio tiene menos de 200 habitantes, se advierte que un porcentaje cambia mucho con pocas personas.
- Un dato ausente se escribe «Sin dato» y no entra a la comparación.
