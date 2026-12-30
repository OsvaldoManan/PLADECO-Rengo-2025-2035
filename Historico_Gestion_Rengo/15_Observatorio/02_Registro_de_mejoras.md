# Registro de mejoras y problemas corregidos

## Problemas corregidos

| Problema | Causa | Evidencia | Corrección |
|---|---|---|---|
| Rosario daba 1.732, 90 o 73 proyectos según la vista | El territorio elegido no llegaba a los filtros, y el mapa solo contaba el lugar escrito | Revisión de las tres vistas | Una sola clasificación para lista, mapa e informe. Son 115: 90 nombran el lugar, 23 un recinto con ubicación oficial y 2 un sector |
| No se sabía por qué un proyecto estaba en una localidad | No se guardaba el motivo | Datos exportados | Cada proyecto indica cómo se ubicó |
| «1 programas» y otros plurales | Texto fijo | Fichas de dirección | Singular y plural según la cantidad |
| La página saltaba al cargar en el teléfono | No se reservaba espacio | Desplazamiento acumulado de 0,58 | Baja a 0,02 |

No se cambió ningún dato histórico. La comparación con v45.480 está en `04_Pruebas.md`.

## Errores propios, corregidos antes de entregar

- 80 datos de 2003 a 2006, 2008, 2009 y 2026 no salían en la tabla nueva. Ahora están los 11.377.
- La máquina del tiempo decía «0 proyectos» en 2012. Ahora dice «Sin documento».
- La descarga como imagen y SVG de los gráficos nuevos fallaba. Se probaron los siete y uno de línea.
- La portada nueva bajaba la lista completa de proyectos. Ahora usa totales ya calculados.

## Mejoras

- Portada con preguntas, buscador, evolución de la comuna y cuentas por año.
- Filtros que siguen en todas las vistas y viajan en el enlace.
- Máquina del tiempo, ficha de proyecto, relatos, panel de calidad y guardados.
- Comparador de años, períodos, indicadores, direcciones, localidades y documentos.
- Mapa con avance por año y paso a la maqueta 3D.
- Modo técnico con códigos, confianza y método.
