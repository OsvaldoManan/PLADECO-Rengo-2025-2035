# La historia de cada proyecto (v45.494)

- `fichas.py` reúne las fuentes y escribe `fichas.json`. Se corre de nuevo cuando cambia alguna: `python3 fichas.py`.
- `uniones.txt` guarda las decisiones revisadas a mano: `=` misma obra, `?` posible (se muestra y no se une), `x` descartada.
- `ficha.js` muestra la sección `#historia-proyecto`. Cada proyecto se abre con `#historia-proyecto/CÓDIGO`, sea del Banco o de SUBDERE.

Cómo se une un registro a un proyecto, en este orden: mismo código; decisión de `uniones.txt`; mismo nombre (parecido de 0,95 o más) con años compatibles y una sola opción posible.

Reglas: los montos de cada fuente se muestran por separado y nunca se suman; el Banco informa miles de pesos; un dato ausente no es un cero; estar en el Banco o transferir fondos no prueba que la obra se hizo. Los códigos de resultado que la fuente no describe se muestran tal cual.

Pendiente: que la SECPLAC valide las uniones y las coincidencias posibles.
