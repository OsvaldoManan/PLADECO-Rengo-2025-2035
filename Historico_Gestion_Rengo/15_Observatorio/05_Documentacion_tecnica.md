# Documentación técnica

## Archivos

| Archivo en `Portal_PLADECO/` | Contenido |
|---|---|
| `inteligencia/historico.js` | Núcleo: datos, filtros, navegación, gráficos de línea, buscador, temas, descargas y método |
| `inteligencia/historico-consulta.js` | Portada, biblioteca, lector, buscador, tabla, informe y guardados |
| `inteligencia/historico-territorio.js` | Proyectos, mapa, localidades, direcciones, programas y ejes |
| `inteligencia/historico-analisis.js` | Máquina del tiempo, hitos, cobertura, comparador, finanzas, gráficos, relatos y calidad |
| `inteligencia/historico/` | Datos en JSON |
| `diseno/fuente/9-historico.css` | Estilos. Se compilan con `python3 diseno/compilar.py` |
| `07_Maqueta_3D/scripts/mapas_historico.py` | Mapa «Evolución histórica de Rengo» |

El núcleo se comparte con los otros tres archivos en `window.Intel.hg`. Cada uno se carga solo cuando se abre una de sus vistas.

## Direcciones web

`#historico-gestion/VISTA/ARGUMENTO/filtros`

Los filtros van al final, por ejemplo `#historico-gestion/proyectos/lugar=loc-rosario&estado=Terminado`. Los nombres son `q`, `desde`, `hasta`, `lugar`, `alc`, `dir`, `tema`, `eje`, `estado`, `tipo`, `fondo`, `doc`, `enlace`, `cal` y `pend`. Las direcciones de v45.480 siguen funcionando.

## Datos

`12_Scripts/clasificar.py` asigna lugar, recinto, tipo, fuente de recursos y posibles repetidos. `12_Scripts/exportar_portal.py` escribe los archivos del portal. Ninguno cambia la base.

Un vínculo territorial se guarda con su motivo: `C` lo indica el documento, `N` lo nombra el título, `E` nombra un recinto con ubicación oficial, `S` nombra un sector del catastro.

La relación con el plan usa cuatro niveles: `A` validada por la institución, `B` función documentada, `C` coincidencia temática y `D` pendiente. Ningún programa asigna `A`.

## Privacidad

Los guardados quedan en el navegador, en `pladeco.historico`. No se envían. El buscador no acepta apellidos. No se publican RUT, domicilios, teléfonos ni la ubicación de cámaras y alarmas.
