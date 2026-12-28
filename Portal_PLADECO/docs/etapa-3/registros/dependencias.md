# Registro de dependencias

Esta etapa no agrega bibliotecas externas ni servicios de pago.

| Dependencia | Uso | Dónde está |
|---|---|---|
| Leaflet | Mapas en 2D | En el portal, `vendor/leaflet` |
| Chart.js | Gráficos anteriores | En el portal, `vendor/chartjs` |
| D3 7.8.5 | Redes anteriores | cdnjs, con verificación de integridad |
| JSZip 3.10.1 | Una descarga anterior | jsDelivr, con verificación de integridad |
| Poppins e Instrument Sans | Letra | En el portal |
| OpenStreetMap | Fondo de calles | Servicio externo gratuito |
| Esri (imagen satelital, relieve y topografía) | Fondos de mapa | Servicio externo gratuito, con atribución |

El Excel, el código QR, las infografías y el mapa de la portada se generan con código propio (`inteligencia/archivos.js`, `inteligencia/informes.js` y `nucleo/portada.js`).

Para generar los datos se usa Python 3.9 con NumPy y Pillow. No se necesitan para ver el portal.
