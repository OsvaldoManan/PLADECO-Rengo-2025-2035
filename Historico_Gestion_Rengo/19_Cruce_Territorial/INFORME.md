# Cruce territorial de las cuentas públicas y la maqueta 3D, v45.484

Informe del 30 de diciembre de 2026. El trabajo está en la rama local `feature/cruce-territorial-3d`. No se ha publicado: la versión en línea es la v45.483.

## Resumen

Se cruzaron 33 documentos, 1.732 proyectos, 40 localidades, 21 unidades vecinales, 6 ejes y las direcciones municipales. En la maqueta aparecen 952 proyectos de 24 localidades. Los otros 780 no tienen un punto: 101 son comunales, 2 son regionales y 677 no indican una localidad publicable.

De los 952, 929 nombran una localidad y 23 nombran varias. Son 981 relaciones, no 981 obras. Ningún valor original cambió.

## Qué permite hacer

1. Explorar una localidad o unidad vecinal, con sus habitantes, programas, hitos y datos.
2. Comparar dos años, dos períodos o dos localidades. Separa los proyectos en común de los que están en un solo lado.
3. Revisar proyectos por dirección, eje, estado, tipo, recursos, alcance, precisión y relación con el plan.
4. Consultar los documentos y abrir la página de cada mención, si tiene enlace público.
5. Pasar del mapa plano a la maqueta y volver con la misma selección, también en otra pestaña o con un enlace.
6. Ver una lista si el equipo no muestra gráficos 3D.

## Auditoría inicial

| Hallazgo | Qué se hizo |
|---|---|
| La capa partía en 2010 y omitía la cuenta de 2007 | Parte en 2007. Aparecen 952 proyectos, antes 855 |
| Si una cuenta traía dos estados, se mostraba el último que se leía | Quedan por verificar, con ambos respaldos. Son 28 proyectos, 17 de ellos en el mapa |
| El mapa plano solo le pasaba el año a la maqueta | Le pasa los códigos exactos de los proyectos |
| Un año sin cuenta podía leerse como cero | Dice «Sin cuenta disponible» |
| Sin gráficos 3D aparecía solo un aviso | Aparece la lista de proyectos |
| Cinco nombres de eje no eran los del portal | Usan los del portal |

El archivo ZIP recibido es una derivación de la v45.483. Se usó como referencia y para comparar. No se cargó como otra fuente.

## Pruebas

| Prueba | Resultado |
|---|---|
| Datos: claves, duplicados, referencias, páginas, coordenadas y cifras de control | 82 de 82 |
| Comparación con el ZIP, fila por fila | 10 de 10 archivos iguales |
| Maqueta contra las tablas, comparando códigos | 212 de 212 consultas |
| Recorridos de la maqueta, en 1440 y 390 píxeles | 28 de 28 en cada tamaño |
| Mapa plano y maqueta: filtros, vacío, retorno y otra pestaña, en 1440 y 390 | 11 de 11 en cada tamaño |
| Casos de aceptación anteriores del portal | 56 de 56 |
| Ancho de 30 vistas del portal en 320 y 768 píxeles | Sin desbordes |
| Accesibilidad automática del panel y la ficha | Sin reparos |
| Teclado, movimiento reducido y equipo sin WebGL | Comprobado |
| Otras capas de la maqueta | 58 de 58 iguales a las publicadas |

Cambiar un filtro toma entre 1 y 2 milisegundos, sin contar el dibujo.

**Páginas citadas.** Se buscó el nombre de cada proyecto en la página que cita: 1.329 de 1.412 menciones se confirmaron. En 69 la página usa otro nombre o solo una parte, y en 14 no hay texto suficiente. Esas 83 requieren que una persona mire la página.

**Cuatro casos revisados aparte.** Una obra de una localidad (`0781ea62`), una compartida (`5ee3d10a`), una con estados distintos (`27e3fed2`) y un convenio candidato (`0dec1759`). Los cuatro están en las páginas citadas. No se probó que el convenio financie la obra.

## Límites

- No hay coordenadas de obras. De las 981 relaciones, 493 usan un recinto identificado y 281 el centro de la localidad.
- Faltan las cuentas de 2008, 2009 y 2012.
- 1.435 menciones traen un monto y solo 40 dicen con claridad su etapa y su unidad. Por eso no hay modo financiero ni sumas.
- La dirección que ejecuta y la iniciativa oficial del plan quedan vacías: las cuentas no las dicen.
- Con la cartera vigente hay 37 coincidencias por código BIP y 71 por nombre, estas últimas sin confirmar.
- El mapa plano no usa los filtros de estado, tipo ni precisión. La maqueta lo avisa.
- No se agregaron capas de servicios dentro de este mapa. La maqueta ya las tiene como mapas separados.
- El celular se probó simulado, no en un teléfono.
- Una regla antigua de `.gitignore` deja fuera del repositorio varios programas de la maqueta, como `mapas.py`. En este equipo se puede rehacer todo; desde una copia del repositorio, todavía no. `armar.py` ya quedó guardado.
- No se usaron láminas de Claude Design. Se siguió el diseño que ya tiene la maqueta.

## Lo que necesita validación municipal

| Asunto | Casos |
|---|---:|
| Localidad de proyectos que no la indican | 677 |
| Relación con el plan pendiente | 632 |
| Lugar por confirmar | 394 |
| Respaldo sin enlace público | 218 |
| Posibles duplicados | 42 |
| Estados distintos en el último año | 28 |
| Convenios candidatos | 25 |

El detalle está en `datos/cola_revision.csv`.

## Archivos que cambiaron

- `12_Scripts/cruce_territorial.py` y `comprobar_paginas.py`: nuevos.
- `Portal_PLADECO/07_Maqueta_3D/scripts/historico3d.js`: nuevo, con la interfaz de la capa.
- `mapas_historico.py`, `plantilla.html`, `armar.py` y `maqueta_3d_rengo.html`.
- `inteligencia/historico-territorio.js`, `historico.js` e `historico-descargas.js`.
- `datos-abiertos/historico/cruce_territorial.zip`: nuevo.

La forma de rehacer todo está en `GUIA.md`.
