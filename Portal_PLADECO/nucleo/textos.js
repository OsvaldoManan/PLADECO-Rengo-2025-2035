/* nucleo/textos.js · el asistente responde con párrafos del propio portal. Sin inteligencia artificial, sin costo y sin enviar
   la pregunta a ninguna parte: busca en asistente/base.json dentro del navegador. Muestra el texto tal como está publicado,
   con su página y su fuente; no redacta ni calcula. */
(function(){
  'use strict';
  var VACIAS = {};
  ('a al algo ante aqui asi como con cual cuales cuando cuanto cuanta cuantos cuantas de del desde donde el ella en entre era es esa ese eso esta estan estas este esto estos existe favor fue gracias ha han hay hacer hola la las le les lo los mas me mi mis muy necesito no nos o para pero por porque puede puedo que quien quienes quiero rengo saber se segun ser si sin sobre son su sus tal tambien te tiene tienen todo tu un una unas uno unos va van y ya yo comuna decir dime hacen queda pasa pasar hizo haciendo van vamos cerca arreglar poner cambiar llegar construir mejorar faltar falta algo nueva nuevas nuevos anda andan')
    .split(' ').forEach(function (w) { VACIAS[w] = 1; });
  var IGUALES = [['basura', 'residuo', 'reciclaje', 'aseo'], ['plata', 'presupuesto', 'ingreso', 'gasto', 'financiamiento'], ['consultorio', 'cesfam', 'salud', 'hospital', 'posta'],
    ['colegio', 'escuela', 'liceo', 'educacion', 'educacional'], ['plaza', 'parque', 'verde', 'arbol'], ['delincuencia', 'delito', 'robo', 'seguridad', 'patrullaje'], ['micro', 'bus', 'locomocion', 'transporte', 'colectivo'],
    ['viejo', 'mayor', 'anciano', 'abuelo'], ['nino', 'infancia', 'adolescente', 'menor'], ['trabajo', 'empleo', 'desempleo', 'pega'], ['casa', 'vivienda', 'habitacional'], ['calle', 'vereda', 'pavimento', 'vial'],
    ['inmigrante', 'migrante', 'extranjero'], ['cesante', 'desocupado', 'desempleo', 'desocupacion'], ['luces', 'luz', 'luminaria', 'alumbrado'], ['alumno', 'estudiante', 'matricula'], ['muni', 'municipalidad', 'municipal'], ['perro', 'mascota', 'animal', 'canino'], ['luz', 'alumbrado', 'luminaria'], ['alcalde', 'alcaldia'], ['votar', 'electoral', 'eleccion'], ['discapacidad', 'inclusion'], ['pobre', 'pobreza'],
    ['calor', 'temperatura', 'clima', 'climatico'], ['sequia', 'hidrica', 'agua'], ['habitante', 'poblacion', 'persona'], ['gente', 'vive', 'viven', 'persona', 'poblacion'], ['ciudad', 'urbano'], ['fundo', 'fundacion', 'origen'], ['inundar', 'inunda', 'inundacion', 'desborde', 'temporal'], ['riesgo', 'incendio', 'emergencia'], ['campo', 'rural', 'agricola', 'agricultura'], ['opinar', 'participar', 'participacion'], ['ciclovia', 'bicicleta'], ['teatro', 'cultura', 'cultural'], ['cancha', 'deporte', 'deportivo']];
  function normal(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function raiz(w) { if (w.length < 4 || /\d/.test(w)) return w; w = w.replace(/(ces)$/, 'z').replace(/(es|s)$/, ''); if (w.length > 6) w = w.replace(/(c?it[oa])$/, ''); return w.length > 4 ? w.replace(/[aeo]$/, '') : w; }
  function palabras(s) { return normal(s).split(/[^a-z0-9]+/).filter(function (w) { return w.length > 1 && !VACIAS[w]; }).map(raiz); }
  /* palabras de cada texto, calculadas una sola vez */
  var FICHAS = new WeakMap();
  function ficha(b) { var f = FICHAS.get(b); if (!f) { f = { t: palabras(b[0]), x: palabras(b[3]) }; FICHAS.set(b, f); } return f; }
  var PARES = null;
  function pares() { if (!PARES) { PARES = {}; IGUALES.forEach(function (g) { g = g.map(raiz); g.forEach(function (w) { PARES[w] = (PARES[w] || []).concat(g.filter(function (x) { return x !== w; })); }); }); } return PARES; }
  var GENERICAS = {}; 'proyecto accion plan comuna rengo municipalidad municipal programa hacer hace hicieron año ano persona gente lugar cosa nuevo'.split(' ').map(raiz).forEach(function (w) { GENERICAS[w] = 1; });
  function buscarTextos(base, pregunta, max) {
    var q = {}, dir = {}, P = pares();
    palabras(pregunta).forEach(function (w) { q[w] = GENERICAS[w] ? 0.35 : 1; dir[w] = 1; });
    Object.keys(dir).forEach(function (w) { (P[w] || []).forEach(function (x) { if (!q[x]) q[x] = 0.35; }); });
    var T = Object.keys(q); if (!T.length) return [];
    /* si preguntan qué se hará, primero las acciones del plan */
    var futuro = /\b(van? a|proyectos?|programas?|planea[n]?|plan para|hay (algo )?para|ayuda[s]?)\b/.test(normal(pregunta)) && !/\bcuant/.test(normal(pregunta));
    var df = {}, N = base.length, D = [], suma = 0;
    base.forEach(function (b, i) {
      var z = ficha(b), t = z.t, x = z.x, c = {}, hay = false;
      x.forEach(function (w) { if (q[w] != null) { c[w] = (c[w] || 0) + 1; hay = true; } });
      t.forEach(function (w) { if (q[w] != null) { c[w] = (c[w] || 0) + 2.5; hay = true; } });
      suma += x.length; if (!hay) return;
      Object.keys(c).forEach(function (w) { df[w] = (df[w] || 0) + 1; }); D.push([i, c, x.length]);
    });
    var med = suma / N;
    Object.keys(dir).forEach(function (w) { if ((df[w] || 0) < 6) (P[w] || []).forEach(function (x) { if (!dir[x]) q[x] = 0.9; }); });
    D.forEach(function (d) {
      var s = 0, n = 0;
      Object.keys(d[1]).forEach(function (w) { var f = d[1][w]; s += q[w] * Math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * f * 2.2 / (f + 1.2 * (0.35 + 0.65 * d[2] / med)); if (dir[w] || q[w] === 0.9) n++; });
      d[3] = s * (0.55 + 0.45 * Math.min(1, n / Object.keys(dir).length)) * (futuro && /^#accion/.test(base[d[0]][1]) ? 1.7 : /^Respuesta escrita/.test(base[d[0]][0]) && !futuro ? 1.3 : 1) * (base[d[0]][3].split(' | ').length > 12 ? 0.6 : 1);
    });
    D.sort(function (a, b) { return b[3] - a[3]; });
    var r = [], porPag = {}, largo = 0, acc = 0;
    for (var k = 0; k < D.length && r.length < (max || 12); k++) {
      var b = base[D[k][0]], u = b[1]; var ac = /^#accion/.test(u); if ((porPag[u] || 0) >= 3 || (ac && acc >= 5) || largo + b[3].length > 11000) continue;
      porPag[u] = (porPag[u] || 0) + 1; largo += b[3].length; if (ac) acc++; r.push(b);
    }
    return r;
  }
  /* el trozo del texto que más trata de la pregunta: líneas seguidas, hasta 340 caracteres */
  function extracto(b, pregunta) {
    var q = {}, P = pares(), num = /\b(cuant[oa]s?|cuanto|numero|porcentaje|precio|vale|cuesta)\b/.test(normal(pregunta)), cu = /\b(cuando|fecha|ano)\b/.test(normal(pregunta));
    palabras(pregunta).forEach(function (w) { q[w] = 3; }); Object.keys(q).forEach(function (w) { (P[w] || []).forEach(function (x) { if (!q[x]) q[x] = 1; }); });
    if (/^#accion/.test(b[1])) return { l: b[3].split('\n').slice(0, 2), p: 1 };
    var L = []; b[3].split('\n').forEach(function (r) { (r.length > 340 ? r.match(/[^.;]+(?:[.;](?!\s)[^.;]*)*[.;]?\s*/g) || [r] : [r]).forEach(function (x) { x = x.trim(); if (x) L.push(x); }); });
    var P0 = L.map(function (x) { var v = {}, s = 0; palabras(x).forEach(function (w) { if (q[w] && !v[w]) { v[w] = 1; s += q[w]; } }); if (s && (num && /\d/.test(x) || cu && /\b(1[6-9]|20)\d\d\b/.test(x))) s += 2; return s; });
    var mejor = 0, ini = 0, fin = 0;
    for (var i = 0; i < L.length; i++) { var s = 0, c = 0; for (var j = i; j < L.length && (j === i || c + L[j].length <= 340); j++) { c += L[j].length + 1; s += P0[j] / (1 + 0.15 * (j - i)); if (s > mejor + 0.01) { mejor = s; ini = i; fin = j; } } }
    if (!mejor) { ini = 0; fin = 0; } while (fin + 1 < L.length && L.slice(ini, fin + 2).join(' ').length <= 240) fin++;
    var s1 = L.slice(ini, fin + 1); if (ini && /^#historico-gestion/.test(b[1])) s1 = [L[0]].concat(L.slice(1).filter(function (x) { return palabras(x).some(function (w) { return q[w] === 3; }); }).slice(0, 3));
    return { l: s1, p: mejor };
  }
  /* preguntas frecuentes → la página y la frase del portal donde está el dato. Solo apunta: el texto que se muestra es el publicado */
  var FIJAS = [
    [/^(?!.*(requinoa|rancagua|otras comunas|malloa|san )).*(pobreza|gente pobre|personas pobres)/, "#censo", "• Pobreza por ingresos: 19,7%", 4],
    [/(grande|superficie|tamano|mide).*(comuna|rengo)/, "#censo", "• Superficie: 683,7"],
    [/cuant[oa]s (ninos|ninas|menores|adolescentes)( y ninas)?( hay| viven|$)/, "#censo", "• 0-17 años: 14.827"],
    [/(kilometros|km|cuantas).*ciclovia|hay ciclovias$/, "#matriz", "• Ciclovías: 0 km", 1],
    [/aguas servidas|alcantarillado/, "#censo", "• Alcantarillado: 78,3%", 1],
    [/(campo|rural).*(ciudad|urban)|(ciudad|urban).*(campo|rural)/, "#censo", "• Urbano: 50.823"],
    [/(cuant[oa]s?|numero).*(mujeres|hombres)( |$)(?!.*(program|accion))/, "#censo", "• Hombres: 30.925"],
    [/^cuant[oa]s? ?(gente|personas|habitantes)? ?(vive|viven|hay|tiene|somos)( en)?( rengo| la comuna| la comuna de rengo)?$/, "#censo", "La comuna de Rengo tiene 63.620"],
    [/cuant[oa]s?.*(adultos? mayores|tercera edad|viej|abuel|personas mayores)/, "#censo", "Las personas de 60 años y más (12.523)"],
    [/(aprob|vigente|oficial).*(plan|pladeco)|(plan|pladeco).*(aprob|vigente)/, "#estado-plan", "Sin constancia de aprobación.", 1],
    [/(quien|quienes) (hizo|hace|elabor|escrib|lider|esta a cargo).*(plan|pladeco)/, "#faq", "El PLADECO es liderado por la SECPLAC"],
    [/(plata|presupuesto|ingresos?|recursos).*(muni|ano)|(muni|municipalidad).*(plata|presupuesto|ingresos?)/, "#historico-gestion/comunas", "Ingresos municipales percibidos en Rengo"],
    [/(que es|significa|como se calcula).*\bicp\b/, "#glosario", "ICP significa"],
    [/(mas|mayor).*(necesidad|vulnerab|pobre|carencia)(?!.*requinoa)/, "#territorial-adv", "Ranking de vulnerabilidad territorial"],
    [/(delito|delincuencia).*(comun|frecuente|mas)|(mas|comun).*delito/, "#seguridad-publica", "Cinco categorías —amenazas"],
    [/(calor|temperatura).*(mas|antes|cambi)|mas calor|calentamiento/, "#clima-diagnostico", "+4,64 días por década"],
    [/^(?!.*(colector|aguas lluvias|obra)).*((cuanto|menos|mas).*(llovido|llovio|llueve|lluvia)|(llueve|lluvia).*(menos|mas|antes|cambi)|(faltar?|escasez).*agua)/, "#clima-diagnostico", "11 de 13 años entre 2010 y 2022"],
    [/(alumnos|estudiantes|matricula)(?!.*(computador|liceo))/, "#colegios", "establecimientos son municipales y reúnen"],
    [/cuant[oa]s? (colegios|escuelas|liceos|establecimientos)/, "#colegios", "Los 41 establecimientos"],
    [/(ninos|ninas|adolescentes|jovenes).*(dijeron|dicen|opinan|piensan|sienten|quieren)|(dijeron|dicen|opinan|piensan).*(ninos|ninas|adolescentes|jovenes)/, "#nna", "Rengo lidera los indicadores institucionales"],
    [/(cuant[oa]s?).*(voto|votaron|vota)\b|participacion electoral/, "#participacion-electoral", "de las personas inscritas votó"],
    [/(hicieron|ha hecho|avances|logros|han hecho).*(2026|este ano|muni)/, "#boletines-municipales", "Se encontraron 70 hechos de 2026"],
    [/(cuantas?|faltan).*(casas|viviendas).*falta|faltan.*(casas|viviendas)|deficit habitacional/, "#censo", "• Déficit habitacional"],
    [/cuantas (casas|viviendas) hay/, "#censo", "• Total viviendas: 25.124"],
    [/hospital/, "#compromisos", "El diagnóstico menciona $20.000 millones comprometidos"],
    [/(cuales|que) son los (seis |6 )?ejes|ejes del plan/, "#matriz", "Los 6 ejes son:"],
    [/(anos|cuanto).*(estudi|escolaridad)|escolaridad promedio/, "#censo", "• Escolaridad promedio"],
    [/(micro|bus|pasaje|colectivo).*(sale|cuesta|vale|precio|tarifa)|(sale|cuesta|vale|precio|tarifa).*(micro|bus|pasaje)/, "#como-moverse", "Desde Rengo a | General"],
    [/(hasta|cuando|cuant[oa]s? anos?).*(dura|termina|vence).*(plan|pladeco)|(plan|pladeco).*(dura|termina|vence)/, "#faq", "El PLADECO 2025-2035 es un instrumento"],
    [/cuant[oa]s juntas|juntas de vecinos hay/, "#participacion", "Junta de Vecinos — Inscríbete"],
    [/(cesant|desemple|desocupad)/, "#censo", "• Tasa desocupación"],
    [/(perro|gato|mascota)/, "#que-se-esta-haciendo", "Esterilización de perros y gatos, 2026. Lugar"]];
  function fija(base, pregunta) {
    var n = normal(pregunta).replace(/[^a-z0-9ñ ]+/g, ' ').replace(/\s+/g, ' ').trim(), r = [];
    /* «¿qué es X?»: primero el glosario */
    var g = n.match(/^(que es|que son|que significa|que quiere decir)( el| la| los| las| un| una)? ([a-z0-9]+)$/);
    if (g) base.some(function (b) { if (b[1] !== '#glosario' || normal(b[0]).split(':')[0] !== g[3]) return false; r.push({ b: b, e: { l: [b[3]] }, n: 1 }); return true; });
    FIJAS.forEach(function (f) { if (r.length || !f[0].test(n)) return; base.some(function (b) {
      if (b[1] !== f[1] || b[3].indexOf(f[2]) < 0) return false;
      var L = b[3].split('\n'), i = 0; while (i < L.length - 1 && L[i].indexOf(f[2]) < 0) i++;
      if (i && /^[+−\-]?[\d.,]+ ?(%|mm)?( de \d+)?$/.test(L[i - 1].trim())) i--;
      var o = [], c = 0; while (i < L.length && o.length < (f[3] || 99) && (!o.length || f[3] || c + L[i].length <= 340)) { c += L[i].length + 1; o.push(L[i].trim()); i++; }
      r.push({ b: b, e: { l: o }, n: 1 }); return true; }); });
    return r;
  }
  var BASE = null;
  function cargar() { if (!BASE) BASE = fetch('asistente/base.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { return d.b; }).catch(function () { BASE = null; return null; }); return BASE; }
  function responder(base, q) {
    /* datos personales y por quién votar: no se responden */
    if (/\b(rut|clave|telefono de|direccion de|domicilio de|donde vive)\b|por quien.*vot/.test(normal(q))) return { directa: false, r: [] };
    /* fuera: guiones para el Concejo y frases de personas, que sin su contexto se leerían como dato */
    base = base.filter(function (b) { return !/^#(faq-concejo|validacion-concejo|voz-institucional|suenos|testimonios|voces|voz)$/.test(b[1]); });
    var R = buscarTextos(base, q, 8), t = palabras(q).filter(function (w, i, a) { return a.indexOf(w) === i; }), u = t.filter(function (w) { return !GENERICAS[w]; }); if (u.length) t = u; var f = fija(base, q); if ((!R.length || !t.length) && !f.length) return null;
    var P = pares(), ya = {}, r = R.map(function (b, k) { var e = extracto(b, q), x = ficha(b).t.concat(ficha(b).x), n = t.filter(function (w) { return x.indexOf(w) >= 0 || (P[w] || []).some(function (y) { return x.indexOf(y) >= 0; }); }).length; return { b: b, e: e, n: n / t.length, k: k }; });
    r = r.filter(function (x) { var c = x.b[1] + '|' + x.b[0]; if (ya[c]) return false; ya[c] = 1; return true; });
    if (f.length) r = f.concat(r.filter(function (x) { return x.b !== f[0].b; }));
    /* la palabra menos común de la pregunta (o un sinónimo) debe estar en el texto: si no, no es una respuesta */
    var x = {}, cl = null, v = ficha(r[0].b).t.concat(ficha(r[0].b).x);
    t.forEach(function (w) { x[w] = 0; base.forEach(function (b) { var z = ficha(b); if (z.x.indexOf(w) >= 0 || z.t.indexOf(w) >= 0) x[w]++; }); if (cl === null || x[w] < x[cl]) cl = w; });
    var clave = [cl].concat(P[cl] || []).some(function (w) { return v.indexOf(w) >= 0; });
    return { directa: f.length > 0 || (clave && r[0].n >= 0.6), r: r.filter(function (x, i) { return x.n >= (i ? 0.6 : 0.5); }).slice(0, 3) };
  }
  /* nombre de la página: el que usan los demás textos de la misma dirección */
  function pagina(base, b) {
    if (!/^Respuesta escrita/.test(b[0])) return b[0];
    var o = base.filter(function (x) { return x[1] === b[1] && !/^Respuesta escrita/.test(x[0]); })[0];
    return o ? o[0].split(':')[0] : 'Ver la página';
  }
  function limpia(l) { return l.replace(/ \| /g, ' · ').replace(/ +([,.;:])(?=\s|$)/g, '$1'); }
  /* respuesta lista para el chat: el primer texto completo y los otros como enlaces */
  function preguntar(q) {
    return cargar().then(function (base) {
      var R = base && responder(base, q); if (!R) return null; if (!R.r.length) return { directa: false, cita: null, otras: [] };
      var b = R.r[0].b, ya = {}; ya[b[1]] = 1;
      return { directa: R.directa,
        cita: { l: R.r[0].e.l.map(limpia), t: pagina(base, b), u: b[1], f: !b[2] || /^Respuestas del asistente/.test(b[2]) ? '' : b[2] },
        otras: R.r.slice(1).filter(function (x) { if (ya[x.b[1]]) return false; ya[x.b[1]] = 1; return true; }).map(function (x) { return [pagina(base, x.b), x.b[1]]; }) };
    });
  }
  window.Textos = { cargar: cargar, buscar: buscarTextos, extracto: extracto, responder: responder, preguntar: preguntar };
})();
