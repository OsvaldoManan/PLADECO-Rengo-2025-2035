# Pruebas funcionales

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Son comprobaciones automáticas en Chrome que siguen los diez casos del encargo. **No son una investigación con personas usuarias.** Se repitieron después de la segunda revisión.

| Caso | Qué se recorrió | Resultado |
|---|---|---|
| 1. Vecino de Rosario | Buscar Rosario, abrir su ficha, ver población, unidad vecinal, obras y acciones, pasar a movilidad y descargar | Funciona. El territorio se conserva |
| 2. Dirigente de Apalta | Ficha, espacios públicos, comparación con Rosario, láminas y enlace | Funciona. Avisa que viven 24 personas |
| 3. Profesional de SECPLAC | Cruce de vulnerabilidad e inversión, informe y exportación | Funciona: PDF, Excel y CSV |
| 4. Profesional de DIDECO | Unidades vecinales, población, equipamiento y presentación | Funciona. Las demandas no están por territorio |
| 5. Concejal | Tablero, filtro por eje, responsables, acción 91 y presentación al Concejo | Funciona. La acción 91 dice «Sin reporte» |
| 6. Investigador | Fuentes, métodos, bases, red institucional y citas | Funciona |
| 7. Persona mayor | Texto más grande, alto contraste, lectura fácil y ficha | Funciona |
| 8. Usuario móvil | «Ciclovías en Rosario», resultado, ficha, mapa y enlace | Funciona. Muestra primero las 3 acciones que calzan |
| 9. Presentación | Territorio, teclado, pantalla completa y salida | Funciona |
| 10. Comparación de mapas | Dos capas, transparencia, fuentes, enlace e imagen | Funciona |

## Rutas

Se probaron 167 direcciones. Todas las de la v45.474 siguen funcionando. Cinco direcciones antiguas (`#macro-introduccion`, `#macro-diagnostico`, `#macro-planificacion`, `#macro-cierre` y `#capitulo-1`) llevan a otra sección. Se compararon con la v45.474 y se comportan igual.

## Enlaces

- 223 enlaces internos: todos llevan a una sección existente.
- 115 archivos enlazados: no falta ninguno.
- 63 enlaces externos: 58 responden. Cuatro rechazan las consultas automáticas y hay que abrirlos a mano. Uno no existe: `https://doi.org/10.22320/rte.vi25.1773`. No se reemplazó, porque nadie ha confirmado la referencia correcta.

El detalle está en [registros/enlaces-externos.csv](registros/enlaces-externos.csv).

## Comprobaciones adicionales

- El Excel del diagnóstico comunal se abre con sus siete hojas.
- En la red institucional se puede arrastrar un nodo.
- El avance automático de «Rengo en 60 segundos» cambia de lámina cada 6,5 segundos, y la pausa lo detiene.

## Sin conexión

Con el portal visitado una vez, se abren sin conexión las fichas, el comparador, las presentaciones, las acciones, los informes y Mi Rengo. El atlas muestra la galería, pero los fondos necesitan conexión.

## No se probó

Teléfonos reales, Safari, Firefox y lectores de pantalla. Tampoco el acercamiento con la rueda del mouse en la red institucional ni la opción de ocultar fuentes en el PDF.
