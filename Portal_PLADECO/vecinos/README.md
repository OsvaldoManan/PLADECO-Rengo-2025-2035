# Consulta tu dirección y Qué se está haciendo

Dos vistas del portal que usan los mismos datos. Versión v45.456, 26 de diciembre de 2026.

| Archivo | Qué es |
| --- | --- |
| `vecinos.js` | Código de ambas vistas |
| `direccion.json` | Calles, esquinas, zonas, áreas de riesgo y distancias a pie. Lo escribe `direccion.py` |
| `obras.json` | 120 obras, estudios y compras. Lo escribe `obras.py` |

## Consulta tu dirección

- **Privacidad.** La búsqueda ocurre en el equipo de la persona. No se envía la calle ni la ubicación, y el mapa se dibuja con datos del portal, sin servicios externos.
- **Sin número de casa.** OpenStreetMap tiene muy pocos números en Rengo y no hay un registro público. Se busca por calle y esquina, o tocando el mapa.
- **Zona.** Las zonas del plan regulador no cubren la calzada. En una esquina se muestran todas las que están a 25 m o menos. Fuera del límite urbano se muestra la zona del Plan Regulador Intercomunal Río Claro.
- **Riesgo.** Indica si el punto está dentro de un área de inundación (AR-2) o de remoción en masa (AR-1) del plan intercomunal, o a 50 m o menos. Son datos para planificar, no avisos de emergencia. El incendio forestal no se informa por dirección, porque su fuente es de zonas amplias.
- **A pie.** Distancia por calles y pasajes desde el punto, con muestras cada 60 m. Es aproximada.
- **Obras.** Las que nombran la calle o están a 400 m o menos en línea recta. La ubicación es aproximada y falta validarla con la Secretaría de Planificación.
- **Límite.** Es referencial. No reemplaza el certificado de informaciones previas de la Dirección de Obras Municipales.

Comprobación del 26 de diciembre de 2026: en 197 esquinas se comparó el resultado con los planos originales del MINVU. Coinciden 195. Las otras dos están a un metro del borde de los 25 m, por la simplificación de los polígonos.

## Qué se está haciendo

| Etapa | Regla |
| --- | --- |
| En marcha | La fuente registra gasto reciente o la declara en ejecución |
| Con recursos | Tiene dinero asignado, convenio decretado o está en licitación |
| En preparación | Está en diseño, en evaluación o postula a fondos |
| Por confirmar | Su plazo venció sin cierre informado, o las fuentes no coinciden |
| Terminadas | La Cuenta Pública 2025 la informa como ejecutada o realizada, o la SUBDERE la cerró en 2026 |

Los montos del Banco Integrado de Proyectos y de SUBDERE se leen de los datos del portal. Los de la Cuenta Pública 2025 se copiaron de las páginas citadas (207 a 223). `obras.py` falla si queda fuera un proyecto del BIP 2026 o uno abierto de SUBDERE. Las iniciativas que aparecen en más de una fuente se cuentan una vez.

## Cómo moverse en Rengo

- **Paraderos.** Los 103 que OpenStreetMap registra dentro de la comuna. Pueden faltar algunos.
- **Distancia al paradero.** En línea recta, desde el punto central de cada manzana o entidad del Censo 2024 hasta el paradero registrado más cercano, aunque esté fuera de la comuna. Por localidad es el promedio, según la población de cada unidad. En las entidades rurales grandes es menos precisa.
- **Tiempo en auto.** Desde la unidad habitada más cercana al centro de población de cada localidad hasta la Plaza de Armas. Se calculó con el servicio público de OSRM el 27 de diciembre de 2026, sin congestión. El Baluarte y Tipaume no tienen estimación, porque el camino registrado más cercano está a más de 1 km.
- **Recorridos rurales.** No se muestran. Las únicas listas públicas encontradas son de servicios especiales para las elecciones de 2017 y 2023.

## Fuentes

- Plan Regulador Comunal de Rengo y Plan Regulador Intercomunal Río Claro: MINVU.
- Calles y plazas: © OpenStreetMap contributors (ODbL). Plazas: también el catastro de espacios públicos de 2026.
- Colegios: Mineduc. Centros de salud: DEIS, Ministerio de Salud. Localidades: INE, Censo 2024.
- Obras: Banco Integrado de Proyectos (noviembre de 2026), SUBDERE (30 de diciembre de 2026) y Cuenta Pública 2025.

- Transporte: OpenStreetMap contributors (ODbL), Galbus (tarifario 2025), EFE Trenes de Chile y Ministerio de Transportes (junio de 2026).

Los programas `direccion.py`, `obras.py`, `transporte.py` y `07_Maqueta_3D/scripts/cercania.py` están en el equipo de trabajo y no se publican con el portal.
