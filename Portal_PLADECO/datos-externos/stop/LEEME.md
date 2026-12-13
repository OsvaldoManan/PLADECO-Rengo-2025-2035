# Datos de la plataforma STOP de Carabineros

Alimenta el bloque «Actualización semanal · plataforma STOP de Carabineros» de la sección de seguridad
pública del portal (`stop-rengo.json`).

## Qué hay aquí

- `crudo-2026-12-12.json`: respuestas del sitio tal como llegaron (consulta del 12-12-2026, semana 48/2026).
- `construir.py`: arma `stop-rengo.json` desde el archivo crudo. No corrige cifras; valida contra la fuente.
- `capturar-en-consola.js`: consultas para repetir la captura desde el navegador.

## Cómo actualizar

1. Abrir <https://stop.carabineros.cl/> en el navegador y revisar cuál es la última semana publicada.
2. Ajustar `SEMANA_REF` en `capturar-en-consola.js`, pegar el código en la consola del navegador y esperar
   (unos 6 minutos; una consulta a la vez, con pausa). Descarga `crudo-AAAA-MM-DD.json`.
3. Opcional, para el contraste: abrir Estadística → Umbrales de la 4.ª Comisaría de Rengo y copiar el texto
   de la ficha en el campo `umbrales_texto_en_pantalla` del archivo crudo.
4. Ejecutar:

       python3 Portal_PLADECO/datos-externos/stop/construir.py \
           Portal_PLADECO/datos-externos/stop/crudo-AAAA-MM-DD.json \
           Portal_PLADECO/stop-rengo.json Portal_PLADECO/rengo-limite.geojson

El sitio tiene protección contra robots: no se debe consultar con scripts automáticos ni saltarse esa
protección. Por eso este dato no entra en la descarga nocturna (`descargar.py`).

## Lo que hay que saber de la fuente

- **Ámbito.** Las tablas son de la unidad policial «4TA. COM. RENGO», no de la comuna. La comisaría tiene
  destacamentos dependientes fuera de Rengo (en la plataforma figuran la Subcomisaría Requínoa y la Tenencia
  Quinta de Tilcoco) y sus cifras pueden incluirlos. La plataforma no ofrece consulta por comuna.
- **Nombres de campo cruzados.** En las respuestas, `…PastYear` trae el año de la semana consultada y
  `…ThisYear` el año anterior. Se comprobó contra la tabla que muestra el propio sitio (semana 48/2026:
  lesiones año a la fecha 2025 = 683, 2026 = 703) y contra las consultas de 2025 y 2024.
- **Variación.** El campo `…ChangeRate` del sitio viene con el signo invertido; la página lo recalcula y el
  portal hace lo mismo: (año consultado − año anterior) / año anterior.
- **Semanas y acumulado no cuadran.** La suma de los valores «última semana» de un año queda bajo su
  acumulado anual (2026: 2.386 frente a 2.630). Se publican ambos tal como vienen, con una nota.
- **Mapa.** Los hexágonos (1.200 m, últimos 90 días) no traen comuna: se dejan los que tienen el centro
  dentro del límite comunal. Los factores de riesgo sí traen comuna y se filtran por «RENGO».
