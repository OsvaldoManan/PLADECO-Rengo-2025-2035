# Procedimiento de reversión

La etiqueta `v45.474-base-etapa3` marca la versión previa a esta etapa (`4f1b7ad`).

## Si esta versión todavía no se publica

No hay que hacer nada. `main` sigue en la versión 45.474.

## Si ya se publicó

Deshaga los cambios con un cambio nuevo, sin borrar la historia.

1. Cree una rama desde `main`.
2. Recupere la carpeta del portal desde la etiqueta:

```bash
git restore --source=v45.474-base-etapa3 --staged --worktree -- Portal_PLADECO
```

3. **Antes de guardar, revise qué se deshace.** Este paso también revierte cualquier dato que se haya actualizado después, como `seguimiento/acciones.csv`. Si hubo avances informados, recupere esos archivos desde `main`.
4. Suba el número de versión en `sw.js`. Tiene que ser mayor que el publicado; si no, quienes ya visitaron el portal seguirán viendo la versión nueva.
5. Escriba la entrada en `CHANGELOG.md`, guarde y publique con autorización.

Este procedimiento no se ha ejecutado. Se comprobó que la etiqueta existe y corresponde a la versión publicada.
