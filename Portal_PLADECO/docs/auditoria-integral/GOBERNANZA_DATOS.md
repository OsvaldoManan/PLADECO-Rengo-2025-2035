# Gobernanza de datos

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463.

## Fuentes únicas

Cada dato se corrige en un solo archivo.

| Dato | Archivo | Lo usan | Responsable propuesto |
|---|---|---|---|
| Territorios | `nucleo/territorios.json`, generado por `nucleo/territorios.py` | Mapas, selectores, calculadora, buscador, versión en texto | SECPLAC con DIDECO |
| Límites de unidades vecinales | `nucleo/unidades-vecinales.geojson` | Mapas | SECPLAC |
| Acciones del plan | `_POL` en `index.html` | Matriz, tablero, fichas, buscador, versión en texto | SECPLAC |
| Avance de acciones, metas e indicadores | `seguimiento/acciones.csv`, `metas.csv`, `indicadores.csv` | Tablero, fichas, semáforo, compromisos | Unidad responsable; consolida SECPLAC |
| Estado del instrumento | `nucleo/estado-pladeco.json` | Vista «Estado del PLADECO» y portada | Secretaría Municipal y SECPLAC |
| Inconsistencias | `discrepanciasDatos` en `index.html` | Metodología | SECPLAC |
| Registros reemplazados | `nucleo/registros-previos.js` | Ninguno; es respaldo | SECPLAC |

La asignación de responsables es una propuesta que la Municipalidad debe confirmar.

## Reglas

1. **Sin reporte no es 0 %.** Un campo vacío se guarda vacío, se muestra «Sin reporte» y no entra en los promedios.
2. **Una posible fuente de financiamiento no es dinero asignado.** Solo `presupuesto_aprobado`, con respaldo, indica recursos comprometidos.
3. **Una acción se asocia a un territorio solo si su texto lo nombra.** Que no lo nombre no significa que no llegue ahí.
4. **Ninguna estimación se presenta como cifra oficial.** La población por unidad vecinal se rotula como cálculo del portal.
5. **Ningún dato se corrige en silencio.** El valor anterior y el motivo quedan registrados.
6. **El estado del plan cambia solo con un documento.**
7. **No se publican datos personales** ni respuestas que identifiquen a una persona.

## Grados de validación

- **Validada**: coinciden dos fuentes.
- **Pendiente**: hay una sola fuente o las fuentes difieren.
- **Por confirmar por la Municipalidad**: falta un acto administrativo.

## Validación automática

El lector de `seguimiento/` deja fuera una fila con estado desconocido, avance sin estado, avance mayor que 100 o año fuera de 2025-2035, y avisa el número de fila y el motivo.

## Hacia un observatorio territorial

El catálogo de territorios tiene identificadores estables (`uv-u09`, `loc-rosario`) y no depende del PLADECO. Otro instrumento municipal puede citarlos sin crear un registro nuevo. Para sumar uno se necesita su archivo de iniciativas con identificador, unidad responsable, territorio, estado, fecha de corte y documento de respaldo. No se creó ninguna sección para instrumentos que aún no tienen datos.
