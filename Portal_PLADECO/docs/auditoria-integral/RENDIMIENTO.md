# Rendimiento

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463.

Son **mediciones de laboratorio**: Chromium sin ventana, 390 px, red de 1,6 Mbps con 150 ms de demora y procesador cuatro veces más lento. No son datos de usuarios reales. Cada corrida varía un poco.

## Celular con red lenta

| Métrica | Antes | Después | Meta | ¿Se cumple? |
|---|---|---|---|---|
| Primer contenido (FCP) | 4,6 s | 4,3 s | | |
| Contenido principal (LCP) | 10,9 s | 4,4 s | 2,5 s | No |
| Movimiento de la página (CLS) | 1,807 | 0 | 0,1 | Sí |
| Bloqueo total (TBT) | 837 ms | 744 ms | | |
| Carga completa | 12,3 s | 10,4 s | | |
| Datos transferidos | 2.271 KB | 1.883 KB | | |
| Solicitudes | 37 | 45 | | |
| Elementos en la página | 40.203 | 35.757 | | |

En escritorio, sin límite de red, la carga completa toma 0,4 s y el bloqueo es de 87 ms.

## Qué cambió

- El estilo de la portada se lee primero y la foto se entrega en dos tamaños.
- Se quitaron precargas que competían con la portada y una imagen de fondo de 461 KB.
- El ahorro de datos evita los mapas de fondo y se activa solo si el teléfono lo pide.
- La versión en texto permite consultar las acciones sin cargar el portal.

## Lo que no se alcanzó

- **LCP de 2,5 s.** El portal es un solo archivo de 5 MB, con 1,3 MB de estilos. El paso siguiente es separar estilos y código por sección y quitar los comentarios al publicar. Es una obra mayor, con riesgo de romper vistas, por lo que conviene hacerla aparte.
- **INP.** Requiere datos de usuarios reales; no se midió.
- **Lighthouse.** No estaba disponible en el equipo. No se declara ningún puntaje.
