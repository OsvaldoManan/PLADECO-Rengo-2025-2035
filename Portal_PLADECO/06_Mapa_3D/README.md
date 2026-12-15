# Mapa 3D solar-territorial de Rengo

Insumo para la Estrategia Energética Local (EEL) de Rengo, Región de O'Higgins. Elaborado el 15-12-2026 con datos públicos.

## Cómo abrirlo

Doble clic en `mapa_3d_rengo.html`. Funciona sin servidor y sin internet: lleva dentro three.js y todos los datos (1,5 MB).

Parámetros en la dirección, para repetir una misma vista:

`mapa_3d_rengo.html#vista=ciudad&fecha=2026-06-21&hora=12:00&exag=2&apt=1&ui=0`

| Parámetro | Valores |
|---|---|
| `vista` | `general`, `cenital`, `ciudad`, `cordillera` |
| `fecha`, `hora` | `AAAA-MM-DD`, `HH:MM` (hora oficial de Chile continental) |
| `exag` | 1 a 4 |
| `cam` | `x,y,z,tx,ty,tz` en km |
| `apt`, `buf`, `techos` | `1` activa aptitud solar, distancia a la red y techos |
| `modo` | `clase` u `horas` |
| `ui` | `0` oculta los paneles |

`window.__mapa.diag()` entrega en la consola la posición del sol, la grilla y los resultados.

## Capas

Cultivos, huertos, viñas, zona urbana, vegetación, áreas verdes, áreas protegidas, cuerpos de agua, ríos y canales, vías, ferrocarril, líneas eléctricas, edificación, árboles, límite comunal, subestaciones y plantas solares, nombres, sol y su trayectoria. Los conteos corresponden a todo el recuadro (-71,00 a -70,43; -34,64 a -34,25), no solo a la comuna.

## Fuentes

| Dato | Fuente | Licencia | Descarga |
|---|---|---|---|
| Límite, usos, aguas, vías, edificios, árboles, energía, lugares | © OpenStreetMap contributors, vía Overpass API | ODbL 1.0 | 15-12-2026 |
| Elevación | Terrain Tiles en AWS (Terrarium, zoom 12; SRTM y otras) | Datos abiertos con atribución | 15-12-2026 |
| Posición del sol | Algoritmo de NOAA, según Meeus | — | — |
| Software | three.js r147 y OrbitControls | MIT | 15-12-2026 |

## Método de la aptitud solar

1. Grilla de 380 × 260 nodos (unos 138 × 167 m). Pendiente y orientación se calculan con la elevación real, sin exagerar.
2. **Factor de orientación:** 1 entre 315° y 45° (norte). Baja de forma lineal hasta 0,4 al sur; el castigo se aplica en proporción a la pendiente y es completo desde 15°, porque en terreno plano la orientación no importa.
3. **Factor de pendiente:** 1 hasta 15°; baja a 0,7 a los 25° y a 0 a los 40°.
4. **Horas de sol directo:** cada 15 minutos se traza un rayo hacia el sol y se descuenta la sombra del relieve. Se usa la proporción de horas con sol sobre la duración del día, promediada entre ambos solsticios.
5. **Índice** = orientación × pendiente × horas. Muy alta desde 0,85; alta desde 0,70; media desde 0,50; baja desde 0,30; no apta bajo 0,30.
6. Se excluyen ríos y cuerpos de agua, áreas verdes y protegidas, bosque y zona urbana.
7. La distancia a líneas y subestaciones (1, 3 y 5 km) se informa aparte y no cambia la clase.

Los pesos y cortes son un criterio propio de este trabajo, no una norma. El mapa clasifica siempre con los solsticios, para que los km² no cambien al mover la fecha; las horas de sol del día elegido se ven en «Horas de sol del día».

### Resultado (dentro de la comuna, 583,8 km² en la grilla)

| Clase | km² |
|---|---|
| Muy alta | 189,6 |
| Alta | 62,7 |
| Media | 86,3 |
| Baja | 107,7 |
| No apta | 111,2 |
| Excluida | 26,3 |

## Limitaciones

- La aptitud es indicativa a escala comunal. **No reemplaza un estudio de sitio.**
- No considera la propiedad, la calidad agrícola del suelo, la norma urbanística, la nubosidad, la nieve, la capacidad de la red ni el acceso.
- OpenStreetMap es incompleto: dentro de la comuna registra 797 edificios (el Censo 2024 cuenta 25.124 viviendas) y casi nada de bosque nativo. Parte de lo apto puede tener vegetación protegida.
- La red incluye líneas de transmisión, donde una planta pequeña no siempre puede conectarse. La red de distribución casi no está en OpenStreetMap.
- Las sombras consideran solo el relieve, no edificios ni árboles. Se calculan con el terreno dentro del recuadro: cerros más al oriente pueden acortar el sol de la mañana en la alta cordillera.
- El modelo de elevación es de unos 30 m, promediado y remuestreado a unos 150 m. Suaviza cumbres y quebradas angostas.
- El límite es el de OpenStreetMap (584,1 km²) y no tiene valor oficial.

## Fuentes oficiales que mejorarían el resultado

Explorador Solar (Ministerio de Energía), catastro de vegetación de CONAF, capacidad de uso de suelos de CIREN, IDE Chile y coordenadas de PMGD de la CNE. Estas últimas se pueden cargar en el mapa como CSV con columnas de nombre, potencia, este, norte y huso (UTM, WGS84 o SIRGAS).

## Trazabilidad

`datos/trazabilidad.json` y `datos/trazabilidad_cifras.csv` registran, para cada cifra que publica la sección «Estrategia Energética Local» del portal, el archivo local del que sale, cómo se calculó, su fuente pública y si coincide con lo publicado. También guardan la huella SHA-256 de cada archivo de `datos/` y del mapa, y los cruces con otros datos del portal: la superficie de la comuna (584 km² en OpenStreetMap frente a 683,7 km² en la ficha del Censo 2024), la radiación solar del diagnóstico del clima y las viviendas del Censo.

`datos/resultado_aptitud.json` es la salida de `window.__mapa.diag()` con el mapa abierto en `#apt=1&techos=1`. Para regenerar la trazabilidad:

```
python3 -I scripts/05_trazabilidad.py datos/resultado_aptitud.json
```

Para comprobar un archivo: `shasum -a 256 datos/energia_osm.geojson` debe dar la huella registrada.

## Archivos

- `datos/`: un GeoJSON por capa, `elevacion_grilla.npy`, `.asc` y `_meta.json`, y `mascara_comuna.npy`.
- `datos/crudos/` (30 MB) y `scripts/`: descargas originales y programas que arman el mapa. Se guardan en el equipo de trabajo y no se publican.
- `vista_previa.png`, `aptitud_2026-06-21_1000.png`, `aptitud_2026-12-21_1800.png`.
