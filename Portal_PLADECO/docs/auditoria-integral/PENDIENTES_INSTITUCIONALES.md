# Pendientes institucionales

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463 (etiqueta `respaldo-v45.463`).

Aquí está lo que el equipo del portal no puede resolver sin la Municipalidad u otra institución. Mientras no lleguen los antecedentes, el portal mantiene el aviso correspondiente.

## Prioritarios

| Antecedente | Quién puede resolverlo | Por qué importa |
|---|---|---|
| Acuerdo del Concejo o decreto que apruebe el plan | Secretaría Municipal | El portal declara «Sin constancia de aprobación registrada» |
| Primer reporte de avance de las acciones | SECPLAC y direcciones | Las 225 acciones están sin reporte |
| Casilla que recibe los reportes ciudadanos | Administración Municipal, OIRS | Hoy se usa contacto@municipalidadrengo.cl, sin confirmar que sea la correcta |
| Acto administrativo de las 21 unidades vecinales | Secretaría Municipal, DIDECO | De él dependen los límites y la numeración |
| Porcentajes de agua y alcantarillado | SECPLAC | Las cifras del plan, citadas en 20 acciones, no coinciden con el Censo 2024 |
| Nombres oficiales de los seis ejes | SECPLAC | Cambian según la sección |
| Denominación SECPLAN o SECPLAC | Administración Municipal | Se usan ambas; no se unificó |
| Respaldo de los rankings regionales | SII, Consejo para la Transparencia | Se retiraron de los textos destacados. Queda una mención en el FODA, «Manufactura 1° regional» |
| Revisión de la política de privacidad | Asesoría Jurídica | Incluye el contador de visitas y los formularios |
| Validación de la lectura fácil | Vecinos y vecinas, DIDECO | Los textos figuran como versión preliminar |
| Campo de localización por acción | SECPLAC | Permitiría mostrar todas las acciones de un barrio |
| Licencia y periodicidad de cada conjunto de datos | Instituciones de origen | Varias fuentes no la declaran |

## Registro completo

De 144 temas registrados, 132 siguen abiertos. Esta lista se genera desde el registro público del portal.

### Instrumento y aprobación (10)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Denominación | Ambas denominaciones conviven en el portal para el mismo conjunto. Definir una sola denominación oficial. | `denominacion-acciones` |
| Fecha de actualización | Pendiente. Requiere que SECPLAC indique la fecha de publicación de la revisión y confirme si la fecha de .legal-meta corresponde solo a la política de privacidad. | `fecha-actualizacion` |
| Estado del PLADECO | Pendiente. Requiere que SECPLAC entregue el número y la fecha del acuerdo o decreto de aprobación, o confirme que el instrumento sigue en trámite; con ese dato se cambia versionInfo.estadoInstrumento. | `estado-instrumento` |
| Respaldo de las citas ciudadanas | Pendiente. Requiere que el equipo que levantó la encuesta archive el consentimiento y el verbatim, o que se retiren las citas textuales y se dejen solo los hallazgos agregados. | `consentimiento-citas` |
| Aprobación del PLADECO por el Concejo | Pendiente. La cronología lo muestra como «sin confirmación registrada» y no como cumplido. Requiere que el municipio indique la fecha y el número del acuerdo o decreto de aprobación, o confirme que sigue en tramitación. | `cronologia-aprobacion-concejo` |
| Período del plan e inicio de la implementación | Pendiente. Requiere que SECPLAC confirme cómo se cuenta el período 2025-2035 según el acuerdo o decreto del instrumento. | `horizonte-2025-2026` |
| Compromisos públicos | Pendiente. Requiere que SECPLAC declare el criterio con que se seleccionan los compromisos públicos, confirme o corrija su vínculo con las acciones de la Matriz (window.COMPROMISOS_PUBLICOS) y entregue el acto y la fecha que respaldan los $20.000 millones del hospital. | `compromisos-seleccion-y-cifras` |
| Calendario de la Carta Gantt frente al registro de hitos | Pendiente. Requiere que SECPLAC indique qué calendario rige y, por cada macroproceso cumplido, su constancia (acta, informe o presentación) en window.constanciasHitos con la clave gantt-P1 … gantt-P8. | `gantt-fechas-vs-hitos` |
| Fecha prevista de la aprobación del Concejo | Pendiente. Requiere que SECPLAC confirme la fecha de la sesión y, si hubo acuerdo, registre su número y fecha en window.constanciasHitos (clave aprobacion-concejo) y en versionInfo.estadoInstrumento. | `aprobacion-fecha-prevista` |
| Cortes de los horizontes corto, mediano y largo | Pendiente. Requiere los cortes oficiales de plazo. | `reorg-horizontes-cortes` |

### Ejes, objetivos y acciones (23)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Acciones del plan | La matriz operativa tiene 25 acciones más que la suma declarada por eje, y la diferencia no se concentra en un eje: cambia en cinco de los seis. Conviene confirmar cuál es la cifra oficial del instrumento. Mientras tanto (v45.356), el enlace «Matriz Estratégic | `acciones-200-225` |
| Títulos de objetivos | El mismo código OE aparece con varias redacciones de título, lo que rompe cualquier agrupación por nombre. Requiere normalizar la redacción en la fuente. | `oe-titulos` |
| Localización de las acciones | Pendiente. Requiere que el equipo municipal incorpore un campo de localización (unidad vecinal o localidad) a la matriz, o declare que las acciones son de alcance comunal. | `acciones-sin-territorio` |
| Etiquetas de eje en las citas ciudadanas | Pendiente. El bloque de participación muestra la numeración oficial y deja constancia; la asignación definitiva la debe validar el equipo municipal. | `voz-nna-ejes` |
| Nombres y colores de los ejes | Pendiente. Requiere que SECPLAC fije la taxonomía y la paleta de los ejes. Con eso: rotular el eje en la lista de políticas, unificar los colores y declarar en el Mapa de articulación la nomenclatura que use. | `taxonomia-ejes` |
| Áreas verdes por habitante | Fijar línea base, fuente, año y una meta única. | `areas-verdes-linea-base` |
| Línea base del acceso a apoyo psicológico | Confirmar el año de aplicación de la encuesta. | `meta-apoyo-psicologico-linea-base` |
| Envejecimiento 2024 | Pendiente. Requiere definir el nombre y la cifra de cada indicador. | `reorg-envejecimiento-19-7-17-9` |
| Número de ODS vinculados al plan | Pendiente. Requiere que SECPLAC confirme cuántos ODS cubre el plan y con qué tabla se dibujan los gráficos. | `reorg-ods-vinculados` |
| Significado del color en el semáforo de metas | Pendiente. El municipio debe decidir los rótulos y la regla del color. | `reorg-semaforo-color-rotulos` |
| Índice de envejecimiento 2035 | Pendiente. Requiere la proyección oficial. | `reorg-envejecimiento-2035` |
| Primer año de la serie del índice de envejecimiento | Pendiente. Confirmar el año censal. | `reorg-envejecimiento-anio-inicial` |
| Distritos rurales que pierden población | Pendiente. Confirmar el conteo y la clasificación rural o mixta. | `reorg-distritos-rurales-pierden` |
| DEPTOS: entrevistas o acciones | Pendiente. | `reorg-deptos-entrevistas-acciones` |
| Tasas de ejecución e inversión | Pendiente. Requiere definir cada tasa y su fuente. | `reorg-tasas-ejecucion-inversion` |
| Acciones por eje en la tabla de #erd | Pendiente. | `reorg-erd-acciones-por-eje` |
| Numeraciones de ejes no inventariadas | Pendiente. Se espera la lista oficial de ejes de SECPLAC. | `reorg-ejes-taxonomias-no-inventariadas` |
| Trazabilidad hereda el desfase del mapa de articulación | Pendiente. | `reorg-trazabilidad-ejes-desfase` |
| Meta del IIGAM | Pendiente. Requiere la formulación oficial de la meta. | `reorg-meta-iigam` |
| Nombre y período de la ERD | Pendiente. | `reorg-erd-nombre-periodo` |
| «78% de las acciones» en #coherencia | Pendiente. | `reorg-coherencia-78` |
| Distribución por eje dentro de #financiamiento | Pendiente. | `reorg-financiamiento-por-eje` |
| Nombres y colores de los 6 ejes | Pendiente. Requiere que SECPLAC entregue la lista oficial (número, nombre largo, nombre corto y color) para unificar los textos. | `ejes-nomenclatura` |

### Territorio y población (27)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Unidades vecinales | Resuelto en parte en v45.464. Todos los módulos leen un solo catálogo (nucleo/territorios.json). Falta el acto administrativo que confirme los límites y la numeración de las unidades vecinales. | `uv-tres-registros` |
| Campos sin información en la ficha territorial | Pendiente. Requiere fotografías con lugar y fecha por territorio, un campo de localización en la matriz y la definición del registro oficial de unidades vecinales. | `ficha-territorial-ausencias` |
| Población por territorio de la ficha básica | Resuelto en v45.464. La población de cada unidad vecinal se calcula con el Censo 2024 y los límites del Ministerio de Desarrollo Social; ya no se usa el 25,5 % fijo. | `poblacion-uv-data-no-censal` |
| Índice de vulnerabilidad de Rosario y Rengo | Corregir CENSO_LOCALIDADES_GEO y CENSO_VULNERABILIDAD con la hoja validada. | `icp-localidades-fuente` |
| Superficie de la comuna | Fijar la superficie oficial y su fuente. | `superficie-comunal` |
| Cartografía vectorial oficial | Pedir a SECPLAC las capas de las láminas PLAD-UV-2026 y PLAD-DC-CR y el límite comunal oficial. | `geometria-oficial-pendiente` |
| Proyección de población a 2035 | Unificar la serie con el libro de la proyección. | `poblacion-proyeccion-2035` |
| Población de las pirámides de edad | Pendiente. Requiere definir la pirámide oficial (Censo 2024). | `reorg-piramide-totales` |
| Valores de 2017 en «Rengo: antes y después» | Desde v45.460 no se muestran: la vista indica «sin dato comparable». Pendiente obtener los valores oficiales de 2017. | `antes-despues-2017-sin-respaldo` |
| Agua y alcantarillado en los fundamentos del plan | Pendiente. No se cambia el texto del plan: requiere que el equipo confirme la fuente y la forma de cálculo. | `servicios-plan-frente-a-censo` |
| Número de localidades de la comuna | Pendiente. Requiere la unidad territorial oficial para «localidades» y su correspondencia con los distritos. | `reorg-numero-localidades` |
| IVFT urbano y rural | Pendiente. Requiere definir cuál estructura de índices es la validada. | `reorg-ivft-urbano-rural` |
| Subtítulo del gráfico de población por localidad | Resuelto en v45.464. El gráfico muestra las 21 unidades vecinales y su subtítulo lo dice. | `reorg-chartpoblocal-subtitulo` |
| Población de los distritos de la proyección | Pendiente. Requiere la correspondencia entre distritos y total comunal. | `reorg-proy-distritos-suma` |
| Registros territoriales: cuatro, no tres | Resuelto en parte en v45.464. Todos los módulos leen un solo catálogo (nucleo/territorios.json) con los nombres del diagnóstico municipal de 2026. Los registros anteriores se conservan en el catálogo. Falta el acto administrativo que confirme los límites y la numeración. | `reorg-uv-cuatro-registros` |
| NNA como 25,5% fijo en #territorio y #comparador-uv | Resuelto en v45.464. El porcentaje fijo se retiró. La tabla y el comparador usan la población de 0 a 13 años que el Censo 2024 registra en cada unidad vecinal. | `reorg-nna-25-5-territorio-comparador` |
| Cuadernillo: lo que promete frente a lo que genera | Pendiente. | `reorg-cuadernillo-paginas-ranking` |
| Identidad local débil (encuesta n=119) | Pendiente. | `reorg-identidad-local-56-66` |
| Gráfico «Ciudadanos vs NNA» | Pendiente. | `reorg-grafico-ciudadanos-nna` |
| Año de la Encuesta Ciudadana (n=119) | Unificar el rótulo de la encuesta. | `encuesta-ciudadana-anio` |
| Población urbana y rural en «¿Viven igual en la ciudad y en el campo?» (#territorial-adv) | Revisar la asignación de localidades a urbano y rural y la fuente de los proyectos. | `ciudad-campo-poblacion` |
| Población migrante internacional 2024 | Indicar en cada cita qué fuente y qué definición de migrante se usa. | `migrantes-2024` |
| Población de los distritos del MBHT | Pendiente. Requiere que SECPLAC confirme el universo de población del MBHT (manzanas con índice o comuna completa) y el criterio con que se excluyeron manzanas. | `mbht-poblacion-distritos` |
| Niveles de vulnerabilidad del ICP en #censo | Pendiente. Requiere que SECPLAC fije una sola clasificación del ICP (cortes y nombres) o declare por qué la tabla usa otra. | `censo-niveles-icp` |
| Coordenadas de las localidades en los mapas del censo, territorios prioritarios y Explora tu territorio | Pendiente. Requiere que SECPLAC entregue los centroides o límites oficiales de las localidades censales (INE, Censo 2024) o valide punto a punto los diez casos. | `localidades-coordenadas-osm` |
| Siniestro de tránsito georreferenciado fuera del límite comunal | Pendiente. Requiere revisar el registro de origen (CONASET · Carabineros). | `siniestro-fuera-de-comuna` |
| Puntos de localidad frente a los polígonos oficiales de localidad censal | Pendiente. Requiere que SECPLAC valide o reemplace los puntos con los centroides oficiales de las localidades censales del Censo 2024. | `localidades-ine-2017` |

### Finanzas e inversión (13)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Reconocimiento SUBDERE en la portada | Pendiente. Requiere que SECPLAC entregue el documento o el enlace oficial de la SUBDERE, para confirmar las cifras y citarlo como fuente junto al banner. | `reconocimiento-subdere` |
| Patrimonio municipal (saneamiento financiero) | Pendiente. Requiere los balances (SINIM o Contraloría) para fijar la serie y el período, o declarar que se trata de mediciones distintas. | `patrimonio-municipal` |
| Peso del FNDR y mezcla de financiamiento | Pendiente. Requiere que SECPLAC defina qué mide cada porcentaje. | `reorg-fndr-mix-financiamiento` |
| Proyectos BIP: 195 frente a 1.182 | Resuelto en v45.464. La tabla de proyectos por localidad indica que son 195 proyectos asignados a 25 localidades. | `reorg-bip-195-1182` |
| Meta de captación de fondos externos | Pendiente. | `reorg-captacion-10-9` |
| Patrimonio: estados financieros frente a cuenta pública | Pendiente. | `reorg-patrimonio-eeff` |
| Resultado del ejercicio / superávit | Pendiente. | `reorg-superavit` |
| Años de los puntos-ancla de la cuenta pública | Pendiente. | `reorg-cuenta-publica-anclas-anio` |
| Dependencia del FCM | Pendiente. Requiere definir el denominador de cada porcentaje. | `reorg-dependencia-fcm` |
| Gasto en personal | Pendiente. | `reorg-gasto-personal` |
| Inversión municipal por año | Pendiente. | `reorg-inversion-anual-universos` |
| Treemap de presupuesto por eje | Pendiente. Requiere fuente o retiro. | `reorg-treemap-sin-fuente` |
| Período de la cartera SUBDERE | Pendiente. | `reorg-subdere-periodo` |

### Participación y encuestas (22)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Colores institucionales | Pendiente. Requiere que el municipio indique cuál es la identidad cromática vigente o entregue el manual de marca. | `identidad-logotipo-escudo` |
| Tamaño de la encuesta a niños, niñas y adolescentes | Pendiente. Mientras tanto, el bloque de participación cita la encuesta SIN afirmar un tamaño de muestra, y el recuento agregado usa la cifra que viene acompañada de su metodología (4.036 en 27 establecimientos), declarando la contradicción. | `muestra-nna-21-4036` |
| Testimonios del carrusel de #suenos | Pendiente. Requiere acreditar la procedencia y el consentimiento de cada testimonio: los acreditados pasan a cita editorial y el resto se retira. | `testimonios-procedencia` |
| Ubicación de las organizaciones en el mapa de sociedad civil | Pendiente. Requiere la dirección de la sede de cada organización, o la confirmación de que no tiene sede propia, y la explicación de la diferencia entre 89 y 95. | `sociedad-civil-ubicacion` |
| Totales de participación del proceso | Pendiente. Requiere que SECPLAC concilie los totales por instrumento (universo, fecha y posible duplicación) y retire las cifras sin respaldo. | `participacion-totales` |
| Citas de niñas, niños y adolescentes y de nudos críticos | Publicar solo citas con instrumento, fecha, pregunta y constancia de consentimiento. | `voz-citas-construidas` |
| Porcentajes NNA posiblemente calculados sobre 21 | Pendiente. Requiere que SECPLAC confirme con qué base se calcularon los porcentajes. | `reorg-nna-porcentajes-base-21` |
| «100% de NNA evalúa negativamente» | Pendiente. | `reorg-nna-100-evalua-negativo` |
| Composición de la encuesta NNA | Pendiente. | `reorg-nna-composicion-49-6` |
| Personas que quieren participar | Pendiente. | `reorg-quiere-participar-92-49` |
| Encuesta ciudadana «de adultos» | Pendiente. | `reorg-encuesta-adultos-menores` |
| Menciones en 8 dominios | Pendiente. | `reorg-menciones-285-794` |
| Procedencia del análisis de frecuencia de #sociedad-civil | Pendiente. Decidir si se rotula como encuesta ciudadana o se retira de esa vista. | `reorg-frecuencia-procedencia` |
| Número de organizaciones | Pendiente. Requiere distinguir organizaciones vigentes, convocadas y georreferenciadas. | `reorg-organizaciones-89-95-330` |
| 140 personas encuestadas en #suenos | Pendiente. | `reorg-suenos-140` |
| Conceptos de la nube de sueños | Pendiente. | `reorg-nube-conceptos` |
| Empleo como consenso | Pendiente. Requiere que la lectura cite su fuente. | `reorg-consensos-empleo` |
| Inseguridad NNA 54,4% | Pendiente. | `reorg-inseguridad-nna-54-4` |
| Validación de citas NNA | Pendiente. | `reorg-validacion-citas-nna-programa` |
| Funciones de #participa sin canal real | Corregido en v45.467: el reporte prepara un correo que envía cada persona, el boletín declara que la suscripción no está habilitada y el calendario ya no muestra eventos sin respaldo (copia en nucleo/registros-previos.js). Falta que el municipio confirme el correo de recepción y, si quiere, habilite la suscripción. | `reorg-participa-funciones-demostrativas` |
| Respuestas de la encuesta ciudadana | Pendiente. | `reorg-encuesta-2096` |
| Composición de las 115 entrevistas institucionales | Confirmar el número de entrevistas y su composición. | `entrevistas-institucionales-115` |

### Otros temas (37)

| Tema | Qué se requiere | Registro |
|---|---|---|
| Nombre del IIGAM | Pendiente. Requiere que SECPLAC confirme el nombre oficial del índice, la institución que lo publica y el año de la medición que cita el portal. | `iigam-nombre` |
| Nombre del programa PADIS | Pendiente. Requiere que SECPLAC confirme el nombre oficial del programa de INDAP que cita el portal. | `padis-nombre` |
| Institución del CEAD (estadísticas delictuales) | Pendiente. Requiere que SECPLAC confirme qué institución publica las series delictuales 2005-2024 que usa el portal y corrija la nota de fuente que no corresponda. | `cead-institucion` |
| Cumplimiento del PLADECO anterior | Pendiente. Requiere la evaluación de cumplimiento del plan anterior, con su método y fuente, para fijar una cifra o declarar que son mediciones distintas, y confirmar el período del instrumento anterior. | `cumplimiento-plan-anterior` |
| Fecha y estado de los documentos descargables | Pendiente. Requiere el inventario del archivo municipal, con fecha y estado de cada documento. Para los 5 archivos del MBHT puede usarse la fecha del conjunto si SECPLAC confirma que les corresponde. | `documentos-fecha-estado` |
| Autoría y jornada de las fotografías institucionales | Pendiente. Requiere que el municipio confirme una autoría única y la jornada de cada fotografía, o declare formalmente que no consta. | `autoria-fotos-institucionales` |
| Extractos legibles de las actas | Pendiente. Requiere transcribir o recortar a mano la cabecera de cada acta (instancia, fecha y lugar), sin la hoja de firmas, con enlace al PDF completo. | `actas-extractos` |
| Número de direcciones municipales | Pendiente. Requiere el organigrama vigente para fijar el número de direcciones y distinguirlo del universo de la etnografía. | `direcciones-municipales` |
| Pies de fotografías del informe de espacios públicos | Confirmar fecha y lugar con el levantamiento original. | `fotos-informe-dia-semana` |
| Cobertura preescolar: línea base | Pendiente. Requiere que SECPLAC indique la línea base oficial de cobertura preescolar. | `reorg-preescolar-linea-base` |
| Número de empresas de la comuna | Pendiente. Requiere confirmar la cifra y el año del padrón SII. | `reorg-empresas-4439-4829` |
| Transparencia: diferencia con la media nacional | Pendiente. Requiere la media nacional y el año de la medición del CPLT. | `reorg-transparencia-media-nacional` |
| Posición de Rengo en el ranking de transparencia | Pendiente. Requiere la fuente del ranking nacional o retirar la afirmación. | `reorg-ranking-cplt` |
| Avance hacia la meta en las barras de brecha | Pendiente. Requiere el cálculo de avance validado. | `reorg-barras-avance-meta` |
| Casos de drogas 2024 | Pendiente. Requiere la fuente y la serie de cada cifra. | `reorg-drogas-2024` |
| Violencia intrafamiliar: cifras por fuente | Pendiente. Requiere rotular cada cifra con su serie, fuente y año. | `reorg-vif-cifras-por-fuente` |
| Tablero de seguimiento de #graficos | Pendiente. Requiere que el municipio defina el tablero oficial de seguimiento. | `reorg-tablero-seguimiento-16-8` |
| Benchmarking de #graficos: escalas mezcladas | Pendiente. Requiere la fuente y la unidad de cada serie. | `reorg-chartbench-escalas` |
| Lugar regional de Rengo por número de empresas | Pendiente. Requiere el ranking regional del SII. | `reorg-empresas-lugar-regional` |
| Escolaridad promedio | Pendiente. Rotular cada cifra con su fuente y año. | `reorg-escolaridad-10-4-11-8` |
| Bibliografía del análisis estratégico | Pendiente. | `reorg-anest-biblio-22-21` |
| Punto decimal en lugar de coma | Pendiente. Aplicar coma decimal. | `reorg-punto-decimal` |
| ICT: promedio comunal y tabla por zona | Pendiente. El municipio debe decidir qué tabla por zona es válida (escrita o calculada) y qué zonificación se usa. | `reorg-ict-promedio-y-zonas` |
| Espacios ICT en los registros de unidades vecinales | Pendiente. Confirmar de dónde salen los valores por UV. | `reorg-ict-espacios-75` |
| Cifras internas de #movilidad-vial | Pendiente. | `reorg-movilidad-vial-cifras-internas` |
| Base del Sankey del diagnóstico institucional | Pendiente. | `reorg-sankey-1216-904` |
| Estado del COSOC | Pendiente. Requiere que SECPLAC indique si el COSOC sesionó y validó citas. | `reorg-cosoc-estado` |
| Prioridad seguridad en la encuesta ciudadana | Pendiente. | `reorg-prioridad-seguridad-70-63` |
| Redes de actores | Pendiente. | `reorg-redes-actores` |
| Riesgos del plan | Pendiente. | `reorg-riesgos-7-12` |
| Pasos del tour guiado | Pendiente. | `reorg-tour-pasos-8-7` |
| Conjuntos de datos abiertos | Pendiente. | `reorg-datos-abiertos-2-8` |
| Filtro de fecha en #comisiones | Pendiente. | `reorg-comisiones-filtro-mayo` |
| Empresas y trabajadores de Rengo según el SII | Pendiente. SECPLAC debe indicar qué año y qué fuente usar; la ficha no se cambia sola. | `eco-sii-empresas-cifra-vigente` |
| Año del registro de 4.439 empresas | Confirmar con el padrón del SII qué año corresponde a 4.439 empresas. | `empresas-4439-anio` |
| Año de la medición de transparencia activa (97,89%) | Indicar el año de la fiscalización del CPLT y el documento en que se informa. | `cplt-9789-anio` |
| Número de espacios públicos del catastro ICT | Confirmar cuántos espacios usa el cuadernillo y corregir el rótulo. | `ict-56-65` |
