# Pruebas visuales

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Se revisaron las trece resoluciones del encargo, de 320 × 568 a 2560 × 1440, más el celular en horizontal (844 × 390).

- [capturas/iniciales](capturas/iniciales): versión 45.474, nueve vistas por resolución.
- [capturas/finales](capturas/finales): versión 45.475, veintiuna vistas por resolución.
- [capturas/comparaciones](capturas/comparaciones): antes y después, lado a lado.

Cada archivo de iniciales y finales reúne las vistas de una resolución.

## Errores vistos y corregidos

| Error | Dónde | Corrección |
|---|---|---|
| Formulario del simulador más ancho que la pantalla | 390 y 768 px | Se ajusta al ancho |
| Informes y Mi Rengo se salían | 320 px | Se ajustan |
| Barra del territorio en blanco con alto contraste | Todas | Toma los colores del modo |
| Etiqueta del menú inferior en dos líneas | 320 px | Letra ajustada |
| Franja de la SUBDERE cortada | 1600 px o más | Ancho corregido |
| Menú abierto al cambiar de vista | Celular | Se cierra |

Después de corregir no quedó desplazamiento horizontal ni errores en la consola en las vistas revisadas.

## Modo oscuro

No se capturó. El portal es siempre claro, por decisión del equipo del 27 de diciembre de 2026.

## Pendiente

En el celular, las categorías del buscador se recorren hacia el lado. En 1350 px, la barra del visor de mapas ocupa dos líneas.
