# Cruce territorial de las cuentas públicas y el PLADECO 2025-2035

Une los proyectos de las cuentas públicas de 2007 a 2025 con localidades, unidades vecinales, direcciones, ejes y documentos. La maqueta 3D, el mapa plano y las tablas usan los mismos códigos.

## Archivos

| Archivo | Contenido |
|---|---|
| `datos/*.csv` | Tablas relacionadas por código. Separador punto y coma, UTF-8 |
| `datos/proyectos_3d.geojson` | Un elemento por proyecto, WGS84, longitud y latitud |
| `datos/diccionario.csv` | Significado de cada columna |
| `datos/cola_revision.csv` | Registro de excepciones: lo que debe resolver cada dirección |
| `datos/conciliacion.csv` | Comparación con el cruce entregado el 30-12-2026 |
| `datos/paginas_citadas.csv` | Comprobación de cada mención contra su página |
| `COBERTURA.md` | Qué se ubicó, con qué precisión y qué falta |
| `pruebas_datos.json` | Resultado de las pruebas |
| `pruebas/` | Pruebas de la maqueta y del portal en el navegador |

## Reglas

1. Un proyecto tiene un solo código. Si nombra dos localidades, aparece en ambas y se cuenta una vez.
2. El estado de un corte es el del último año informado hasta ese corte. Si ese año trae estados de distinta clase, queda «Estado por verificar».
3. Un año sin cuenta se muestra como «Sin cuenta disponible», no como cero.
4. Un proyecto se asigna a una unidad vecinal solo si el registro la escribe o si su localidad pertenece a una sola.
5. Si nombra varias localidades, cada punto es el centro de la localidad. Si nombra una, el punto es la referencia más precisa que se conoce.
6. La confianza dice si el proyecto corresponde al lugar. La precisión dice qué representa el punto.
7. Los montos no se suman entre años, etapas ni unidades.
8. Con la cartera vigente solo se une por código BIP. Un nombre parecido queda como tentativa.
9. Los proyectos de cámaras y alarmas no se ubican.
10. Los proyectos sin mención en 2025 son antecedentes. Ninguno mide el cumplimiento del plan.

## Consultas listas

| Pregunta | Tabla |
|---|---|
| Localidad, año y estado | `localidad_anio_estado` |
| Dirección, eje y localidad | `direccion_eje_localidad`, `direccion_eje` |
| Unidad vecinal, equipamiento y proyecto | `uv_equipamiento` |
| Recursos, etapa y período | `recursos_etapa_periodo` |
| Localidad, programas, hitos y datos | `localidades`, `programas`, `hitos`, `observaciones` |
| Histórico y cartera vigente | `continuidad_cartera` |
| Población y proyectos por 1.000 habitantes | `localidades` |

## Cómo rehacerlo

```bash
cd Historico_Gestion_Rengo/12_Scripts
python3 cruce_territorial.py
python3 comprobar_paginas.py
cd ../../Portal_PLADECO/07_Maqueta_3D/scripts
python3 armar.py
```

Para comparar con un cruce anterior, agregue su carpeta: `python3 cruce_territorial.py CARPETA`. Ejecutarlo dos veces entrega los mismos archivos.

## Cuando llegue la próxima cuenta pública

1. Siga el manual de `09_Metodologia/Manual_Actualizacion_Anual.md` hasta exportar el portal.
2. Ejecute `cruce_territorial.py`. Las pruebas con números fijos van a fallar, porque habrá más proyectos. Revise cada diferencia y actualice el número esperado en `pruebas()` solo si se explica por la cuenta nueva.
3. En `mapas_historico.py` cambie el último año. En `cruce_territorial.py` cambie el año que separa antecedentes de proyectos nombrados en el plan solo si corresponde.
4. Ejecute `armar.py` y las pruebas de `pruebas/`.
5. Entregue `cola_revision.csv` a las direcciones. Sus respuestas entran por las planillas de `17_Validacion_PLADECO`.

No se cargan dos veces los mismos proyectos: el cruce lee la base del portal y no agrega filas propias.
