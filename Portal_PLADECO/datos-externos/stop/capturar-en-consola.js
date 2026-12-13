/* Captura de la plataforma STOP de Carabineros para el portal PLADECO Rengo (v45.431 · [stop]).

   El sitio tiene protección contra robots, así que no se consulta con un script: se abre
   https://stop.carabineros.cl/ en el navegador, como cualquier visitante, se pega este código en la
   consola (F12 → Consola) y se espera unos 6 minutos. Al terminar descarga «crudo-AAAA-MM-DD.json».
   Hace las mismas consultas que la página (menú Estadística y menú de capas), una por vez y con pausa.

   Antes de correrlo, revise SEMANA_REF: debe ser la última semana publicada (primer valor del
   selector «Semana»). Después: python3 construir.py crudo-AAAA-MM-DD.json ../../stop-rengo.json ../../rengo-limite.geojson
   La semana de referencia y la fecha de consulta viajan dentro del archivo. */
(async function () {
  const UNIDAD = '4TA. COM. RENGO', PREF = 'PREF. CACHAPOAL', ZONA = 'VI ZONA CARABS. LIB. B. OHIGGINS';
  const SEMANA_REF = ['SEMANA 48', '2026'];
  const ANOS = ['2023', '2024', '2025', '2026'];
  const BBOX = '-71.00,-34.63,-70.44,-34.26', ZOOM = 12; // cubre toda la comuna de Rengo
  const pausa = ms => new Promise(r => setTimeout(r, ms));
  const pedir = async ruta => { const r = await axios.post(ruta); await pausa(1300); return r.data; };
  const sinSvg = o => JSON.parse(JSON.stringify(o, (k, v) => (k === 'legend_svg' ? undefined : v)));
  const [S, A] = SEMANA_REF;

  const semanas = await pedir('cargasemana');
  const C = {
    nota: 'Respuestas de stop.carabineros.cl tal como las entrega el sitio (sin modificar).',
    capturas: { tablas: new Date().toISOString() },
    extraccion: new Date().toLocaleDateString('sv'), semana_ref_id: SEMANA_REF,
    unidad: UNIDAD, prefectura: PREF, zona: ZONA,
    semanas_disponibles: ['Seleccione'].concat(semanas.map(x => x.cadena)),
    semana_ref: {}, casos_por_semana: {}, cierre_anual: {}, mapa: {},
  };
  // tablas de la semana de referencia: 5x = unidad, 4x = prefectura, 3x = zona, 1x = país; x1 casos, x2 detenidos, x3 detenciones, x4 umbrales
  C.semana_ref.unidad_casos = await pedir(`tablaeventos/51/${S}/${A}/${UNIDAD}`);
  C.semana_ref.unidad_detenidos = await pedir(`tablaeventos/52/${S}/${A}/${UNIDAD}`);
  C.semana_ref.unidad_detenciones = await pedir(`tablaeventos/53/${S}/${A}/${UNIDAD}`);
  C.semana_ref.unidad_umbrales = await pedir(`tablaeventos/54/${S}/${A}/${UNIDAD}`);
  C.semana_ref.prefectura_casos = await pedir(`tablaeventos/41/${S}/${A}/${PREF}`);
  C.semana_ref.zona_casos = await pedir(`tablaeventos/31/${S}/${A}/${ZONA}`);
  C.semana_ref.nacional_casos = await pedir(`tablaeventos/11/${S}/${A}/NACIONAL`);
  // casos de cada semana de los cuatro años
  for (const s of semanas.map(x => x.VALUE1).filter(v => ANOS.includes(v.split('@')[1]))) {
    const [sem, ano] = s.split('@');
    C.casos_por_semana[s] = await pedir(`tablaeventos/51/${sem}/${ano}/${UNIDAD}`);
  }
  // detenidos y detenciones al cierre de cada año completo
  for (const ano of ANOS.slice(0, -1)) for (const d of ['2', '3'])
    C.cierre_anual[ano + '_' + d] = await pedir(`tablaeventos/5${d}/SEMANA 53/${ano}/${UNIDAD}`);
  // mapa: delitos de los últimos 90 días (hexágonos) y factores de riesgo
  const f = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const hoy = new Date(), desde = new Date(); desde.setDate(desde.getDate() - 91);
  C.mapa = { bbox: BBOX, zoom: ZOOM, rango: [f(desde), f(hoy)], delitos_hexagonos: {}, factores_riesgo: {} };
  for (const capa of ['EVE_LESIONES', 'EVE_ROB_FUVI', 'EVE_ROB_VI', 'EVE_ROB_FU', 'EVE_HURTO'])
    C.mapa.delitos_hexagonos[capa] = sinSvg(await pedir(`serviceCall4/${BBOX}/${capa}/${ZOOM}/${f(desde)} 23:59/${f(hoy)} 00:00`));
  for (const tipo of ['SITUACIONAL', 'SOCIAL', 'VIAL', 'INCENDIO FORESTAL'])
    C.mapa.factores_riesgo[tipo] = sinSvg(await pedir(`serviceCall3/${BBOX}/ctpi_tipo?valorCampo=${encodeURIComponent(tipo)}`));
  // para el contraste de construir.py: abra Estadística → Umbrales de la unidad y copie el texto de la ficha en este campo
  C.umbrales_texto_en_pantalla = '';
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(C)], { type: 'application/json' }));
  a.download = 'crudo-' + f(hoy) + '.json'; a.click();
  console.log('Captura lista:', Object.keys(C.casos_por_semana).length, 'semanas');
})();
