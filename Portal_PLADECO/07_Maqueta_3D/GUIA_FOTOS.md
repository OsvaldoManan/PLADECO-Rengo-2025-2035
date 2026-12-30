# Guía de fotografías y edificios de la maqueta 3D

## 1. Qué pedir a los equipos municipales

**Cada edificio, seis tomas:** frente completo; oblicua desde cada lado (dos); vista con su entorno; dos detalles (acceso, ventanas, techo o torre).
**Plaza de Armas:** las cuatro esquinas, los accesos, los ejes peatonales, la pileta, el mobiliario, los pavimentos y los árboles, más el plano vigente con su fecha.
**Para comparar años:** pararse en el mismo punto, con la misma altura y el mismo encuadre de la foto anterior.
**Cómo tomarlas:** día nublado o sol de costado, cámara nivelada, sin zoom digital, archivo original. Evitar personas reconocibles, patentes e interiores de viviendas.

| A quién | Qué pedir |
|---|---|
| Comunicaciones | Originales de los lugares piloto, con fecha y autoría |
| Secretaría Comunal de Planificación | Planos de plazas y obras, fotos de antes, durante y después |
| Dirección de Obras Municipales | Número de pisos, alturas y plantas de los edificios |
| Quien administre ortofotos o vuelos | Fecha, cobertura, sistema de coordenadas y permiso de uso |

### Ficha de recepción (una por imagen)

Lugar · Fecha de la toma · Autoría · Unidad que entrega · Usos autorizados (portal, maqueta, impresos) · Crédito que debe aparecer · Hacia dónde mira la cámara · Proyecto relacionado y documento que lo respalda.

## 2. Agregar una fotografía

1. Revisa la imagen: licencia o autorización, personas, patentes y viviendas.
2. Guarda dos copias WebP **sin metadatos** en `fotos/`: miniatura (hasta 40 KB, unos 480 px de ancho) y ampliada (hasta 220 KB, unos 1.280 px).
3. Suma una entrada en `datos/archivo_visual.json`. Copia una existente y completa todos los campos.
   - `fecha` y `precision_fecha`: `2016-09-17` y `día`; `2005-01` y `mes`; `2019` y `año`. No completes una fecha que no consta.
   - `camara` es el punto desde donde se tomó, no el objeto.
   - `proyecto` lleva el identificador del archivo histórico **solo** si un documento lo respalda. La cercanía no basta.
   - `encuadre`: el mismo texto en dos fotos con encuadre idéntico activa el deslizador. Sin él, se muestran lado a lado.
   - `revision` debe empezar con `Aprobada` para incluir la imagen. Si solo se puede enlazar, deja `miniatura` y `ampliada` en `null` y llena `pagina`.
4. `python3 scripts/archivo_visual.py` revisa el catálogo; `python3 scripts/armar.py` rehace la maqueta (cerca de un minuto).

El conjunto de imágenes no puede pasar de 2,5 MB. Las imágenes generadas o las reconstrucciones no son evidencia y no van en este catálogo.

## 3. Agregar un edificio

1. Suma su contorno de OpenStreetMap a `datos/hitos_osm.json`, con `clase` propia y `alto` de referencia.
2. Escribe su función en `scripts/modelos_foto.js`. `fachada(P, Q, planta, y)` entrega un marco en metros sobre un lado del contorno: `m.cubo(grupo, x, y, z, ancho, alto, fondo, color)`.
   - `B`: volumen, siempre visible. `F`: detalle, solo de cerca. `V`: vidrio.
3. Llámala donde `plantilla.html` recorre `D.HI`, según la `clase`.
4. Modela solo los lados que muestran las fotos; los demás quedan simples. Anótalo en `modelo` y `pendiente` del lugar.

## 4. Pendientes por lugar

| Lugar | Fotos enlazadas | Falta |
|---|---|---|
| Basílica Santa Ana | 5 | Seis tomas del exterior (las dos laterales y la posterior no existen en fuentes abiertas) y alto real. |
| Municipalidad de Rengo | 4 | Costados sur y oriente, patio interior, planos y número de pisos (DOM). |
| Plaza de Armas de Rengo | 12 | Plano vigente con senderos y pavimentos; tomas de las cuatro esquinas, accesos y ejes peatonales. |
| Teatro Municipal de Rengo | 1 | Fotografía actual del frente y de los costados. |
| Estación Rengo | 4 | Costados norte y sur, y lado de la vía. |
| Gimnasio Municipal de Rengo | 2 | Seis tomas con el lado identificado. |
| Avenida Bisquertt | 2 | Tomas por cuadra, con fecha. |
| Estación Rosario | 2 | Edificio de la estación: seis tomas. |
| Parroquia de Rosario | 0 | No se encontró ninguna fotografía con licencia abierta: seis tomas. |
| Mercado Municipal | 0 | No se encontró ninguna fotografía con licencia abierta: seis tomas. |
| Camino principal de Esmeralda | 1 | Un hito de la localidad (plaza, escuela o sede) con seis tomas. |
| Plaza Lo de Lobo | 1 | Tomas de esquinas, juegos y accesos. |
| Puente Popeta | 1 | Ubicación confirmada y tomas desde ambas riberas. |

Ortofoto: no hay una con fecha y permiso conocidos; se mantiene la imagen Sentinel-2 del 16-02-2026.
