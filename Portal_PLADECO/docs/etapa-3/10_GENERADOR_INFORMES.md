# Generador de informes

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Código: `inteligencia/informes.js`, `inteligencia/modos.js` e `inteligencia/archivos.js`. Todo se arma en el equipo de la persona. No se envía nada a un servidor.

## Qué se puede generar

| Herramienta | Formatos |
|---|---|
| Construye tu informe: diagnóstico, ficha, comparación, ejecutivo, inversión, participación, seguimiento y brechas | PDF, Excel y CSV |
| Rengo en una página, comunal o por territorio | PDF y PNG, con código QR |
| Infografías: diez plantillas | PNG de 1080 × 1080, 1080 × 1350, 1080 × 1920, 1920 × 1080 y 1200 × 630 |
| Presentaciones: vecinal, Concejo y Rengo en 60 segundos | En pantalla completa y PDF horizontal |

## Reglas

- Cada cifra sale de los archivos del portal y cada informe lista sus fuentes. El anexo explica cómo se calculó cada dato.
- Sin reporte de avance se escribe que falta información. No se escribe 0 %.
- El PDF se obtiene desde la ventana de impresión, eligiendo «Guardar como PDF».
- El enlace del informe guarda su configuración y se puede compartir.
- Las láminas sin datos del territorio se omiten y se informa cuáles fueron.

## Lo que no está

No se genera una presentación editable de PowerPoint. Requiere sumar una biblioteca externa. Se entrega PDF horizontal.
