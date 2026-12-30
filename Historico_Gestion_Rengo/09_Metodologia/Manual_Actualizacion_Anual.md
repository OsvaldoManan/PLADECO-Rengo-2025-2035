# Manual de actualización anual

Este manual explica cómo incorporar la cuenta pública de un año nuevo.

## Qué se necesita

- Un computador Mac con Python 3 y las bibliotecas `PyMuPDF`, `openpyxl`, `matplotlib` y `Pillow`.
- La carpeta `Historico_Gestion_Rengo` completa.
- El PDF de la cuenta pública o su dirección en el sitio municipal.

## Pasos

1. **Descargar.** Abra `12_Scripts/descargar_cuentas.py`, agregue el documento a la lista y ejecute `python3 descargar_cuentas.py`. El programa guarda el PDF, su fecha y su huella digital. No reemplaza originales.
2. **Comprobar los archivos.** Ejecute `python3 verificar_documentos.py`. Todos deben decir «correcto».
3. **Leer el texto.** Ejecute `procesar_ocr.py`, `extraer_tablas.py` y `preparar_lectura.py`, en ese orden.
4. **Anotar las cifras.** Es el único paso que hace una persona o un asistente. Siga `09_Metodologia/INSTRUCCIONES_EXTRACCION.md` y guarde los registros en `04_Tablas_Extraidas/registros/`. Cada cifra lleva página y texto de respaldo.
5. **Validar.** Ejecute `python3 validar_registros.py --todos`. Corrija lo que rechace.
6. **Revisar los balances a la vista.** Compare los totales con la imagen de la página. Anote las páginas revisadas en `paginas_verificadas.tsv`.
7. **Elegir el dato de cada serie.** Abra `12_Scripts/elegir_series.py` y agregue el valor del año nuevo. Si un documento posterior corrige un cierre, use el valor corregido y escriba una nota.
8. **Anotar contradicciones.** Agréguelas en `contradicciones_lectura.tsv`, con sus páginas.
9. **Actualizar el IPC.** Agregue el año en `07_Bases_de_Datos/ipc.json`. Si cambia el año base, cambie también los textos que dicen «pesos de 2025».
10. **Generar todo.** Ejecute `python3 actualizar.py --sin-descarga`. El programa se detiene si una prueba falla. También rehace el control de consistencia, las planillas de validación por dirección, el registro de búsqueda y las descargas. Se puede repetir sin duplicar datos. Si se buscaron documentos, anote antes el resultado en `busqueda_documentos.py`.
11. **Ampliar el rango de años.** En `Portal_PLADECO/inteligencia/historico.js`, cambie el último año (`A1`) y agregue el año a la lista `AF`. En `12_Scripts/clasificar.py`, agregue las localidades, escuelas o centros de salud nuevos.
12. **Actualizar el cruce territorial y la maqueta 3D.** Ejecute `python3 cruce_territorial.py`. Si una prueba no pasa, revise si cambió el dato o si hay un error antes de corregir el número esperado. En `Portal_PLADECO/07_Maqueta_3D/scripts/mapas_historico.py` cambie 2025 por el año nuevo y ejecute `python3 armar.py`. Tarda cerca de un minuto. El detalle está en `19_Cruce_Territorial/GUIA.md`.
13. **Actualizar las otras comunas.** Las cifras de `Portal_PLADECO/inteligencia/historico/comunas.json` vienen de los reportes comunales de la Biblioteca del Congreso Nacional. Revise si hay un año nuevo y anote la fecha de consulta.
14. **Escribir el informe de cambios.** Ejecute `python3 informe_cambios.py <marca de la versión anterior>`. Compara las dos versiones y cuenta todo de nuevo.
15. **Subir la versión** en `sw.js` y `CHANGELOG.md`, y agregar la novedad en `novedades.json`.
16. **Revisar el portal** en un computador y en un teléfono antes de pedir autorización para publicar.

## Si algo falla

El programa indica el paso en que se detuvo y la orden para continuar desde ahí. No borre los registros anteriores para resolver un error.

## Qué no se debe hacer

- Completar un dato faltante con una estimación.
- Escribir cero cuando no hay dato.
- Leer un valor por la altura de una barra. Solo sirve el número escrito.
- Sumar montos de un proyecto entre años.
- Registrar nombres, RUT, domicilios o datos de salud de personas.
- Subir los PDF originales al portal. Se enlaza la versión municipal.

## Cuenta pública de gestión 2026

La cuenta de la gestión 2026 debiera publicarse durante 2027. Al recibirla:

1. Guarde el PDF con el nombre `CP2026C` en la lista de `descargar_cuentas.py`. Si ya existe el mismo archivo, la huella digital lo detecta y no se agrega otra vez.
2. Agregue el IPC de 2026 y decida si el año base sigue siendo 2025. Si cambia, cambian todos los montos sin inflación.
3. En `12_Scripts/panel.py` cambie el rango `AN` y el nombre del archivo, y revise los ejemplos.
4. En `historico.js` cambie `A1` y agregue 2026 a `AF`.
5. Compare con la cuenta 2025 los valores que la cuenta nueva repita. Las diferencias se registran, no se reemplazan.
6. Ejecute `actualizar.py`, las pruebas y `informe_cambios.py`.

Extraer y validar son pasos distintos. Lo que lee el programa queda como propuesta hasta que la dirección municipal devuelve su planilla.

## Revisión por las direcciones municipales

1. `python3 validacion.py exportar` crea una planilla por dirección en `17_Validacion_PLADECO/para_revisar`.
2. Cada dirección completa las columnas de revisión y devuelve el archivo.
3. `python3 validacion.py revisar <archivo>` muestra qué se aceptará y qué no, sin cambiar nada.
4. `python3 validacion.py importar <archivo>` incorpora lo aceptado y guarda quién revisó, por unidad, y cuándo. Repetirlo no duplica.
5. `python3 actualizar.py --desde consistencia.py` lleva el resultado al portal.
