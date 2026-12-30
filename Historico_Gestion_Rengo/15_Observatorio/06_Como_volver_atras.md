# Cómo volver a la versión anterior

La versión publicada antes de este cambio es v45.480. Está guardada en la etiqueta local `respaldo-v45.480`.

## Si aún no se publica

No hay que hacer nada en el sitio. El trabajo está en la rama `feature/observatorio-rengo-en-el-tiempo`.

## Si ya se publicó

1. Abra una rama nueva desde la versión publicada.
2. Recupere los archivos del portal que cambió esta versión:

```bash
git checkout respaldo-v45.480 -- Portal_PLADECO/index.html Portal_PLADECO/diseno Portal_PLADECO/inteligencia Portal_PLADECO/07_Maqueta_3D Portal_PLADECO/novedades.json
```

3. En `sw.js` y `CHANGELOG.md` no recupere la versión anterior: suba el número y anote que se volvió atrás. Si el número baja, los navegadores pueden conservar la versión nueva.
4. Pruebe en un computador y en un teléfono.
5. Publique solo con autorización.

Si entre medio se publicaron otros cambios, revise antes los archivos uno por uno, porque el paso 2 también los quitaría.

Los datos guardados por cada persona en su navegador no se pierden.
