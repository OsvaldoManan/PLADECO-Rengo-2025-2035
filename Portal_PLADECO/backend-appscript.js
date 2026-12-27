/*
 * ════════════════════════════════════════════════════════════════
 *  PLADECO Rengo 2025-2035 — Backend Google Apps Script
 * ════════════════════════════════════════════════════════════════
 *
 *  INSTRUCCIONES DE INSTALACIÓN:
 *  1. Crear una Google Spreadsheet nueva (ej: "PLADECO Backend")
 *  2. Ir a Extensiones → Apps Script
 *  3. Pegar TODO este código en el editor
 *  4. Clic en "Implementar" → "Nueva implementación"
 *  5. Tipo: "Aplicación web"
 *  6. Ejecutar como: "Yo" (tu cuenta)
 *  7. Acceso: "Cualquier persona"
 *  8. Copiar la URL generada
 *  9. Pegar la URL en index.html → variable BACKEND_URL
 *
 *  PARA ACTUALIZAR UNA INSTALACIÓN QUE YA EXISTE (así la URL no cambia):
 *  1. Abrir la planilla → Extensiones → Apps Script
 *  2. Reemplazar todo el código por este archivo y guardar
 *  3. Implementar → Administrar implementaciones → lápiz → Versión: "Nueva versión" → Implementar
 *
 *  Hojas que usa (las crea solas si faltan):
 *  - "Votos": votos de la encuesta
 *  - "Visitas": visitas al sitio
 *  - "Lugares": respuestas a «¿Desde dónde nos visitas?»
 *  - "Utilidad": respuestas a «¿Te sirvió esta sección?» (solo para el equipo; no se publica)
 */

// ══════════════════════════════════════
// CONFIGURACIÓN
// ══════════════════════════════════════
var TIMEZONE = 'America/Santiago';

// v45.440 · seguridad · todo texto que llega de internet se recorta y se neutraliza antes de escribirlo en la hoja:
// un valor que empieza con = + - @ se guardaría como FÓRMULA; se le antepone un apóstrofo.
var MAX_CUERPO = 4000; // caracteres máximos aceptados por solicitud
function textoSeguro(v, max) {
  var t = String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').substring(0, max || 150);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}

// ══════════════════════════════════════
// HANDLER GET — Leer datos
// ══════════════════════════════════════
function doGet(e) {
  var action = (e && e.parameter && e.parameter.action) || 'all';
  var result = { ok: true };

  try {
    if (action === 'votes' || action === 'all') {
      result.votes = getVoteCounts();
    }
    if (action === 'visits' || action === 'all') {
      result.visits = visitasEnCache();
    }
  } catch (err) {
    result.ok = false;
    result.error = err.message;
  }

  return ContentService.createTextOutput(JSON.stringify(result))
    .setMimeType(ContentService.MimeType.JSON);
}

// ══════════════════════════════════════
// HANDLER POST — Registrar datos
// ══════════════════════════════════════
function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);

  try {
    if (!e || !e.postData || !e.postData.contents || e.postData.contents.length > MAX_CUERPO) {
      return ContentService.createTextOutput(JSON.stringify({ ok: false, error: 'solicitud no válida' }))
        .setMimeType(ContentService.MimeType.JSON);
    }
    var data = JSON.parse(e.postData.contents);
    var result = { ok: true };

    // v45.440 · solo se acepta un eje entero de 0 a 5; cualquier otro valor se descarta sin escribir
    var eje = (typeof data.eje === 'number' || /^[0-5]$/.test(String(data.eje))) ? Number(data.eje) : NaN;
    var ejeOk = eje === Math.floor(eje) && eje >= 0 && eje <= 5;
    if (data.action === 'vote' && !ejeOk) { result.ok = false; result.error = 'eje no válido'; }
    if (data.action === 'vote' && ejeOk) {
      var sheet = getOrCreateSheet('Votos', ['Timestamp', 'Fecha', 'Hora', 'EjeIndex', 'EjeName']);
      var ejeNames = ['Social y Salud', 'Económico', 'Educación', 'Urbano y M.A.', 'Seguridad', 'Gestión Municipal'];
      var now = new Date();
      sheet.appendRow([
        now,
        Utilities.formatDate(now, TIMEZONE, 'dd/MM/yyyy'),
        Utilities.formatDate(now, TIMEZONE, 'HH:mm:ss'),
        eje,
        ejeNames[eje] || 'Desconocido'
      ]);
      result.votes = getVoteCounts();
    }

    if (data.action === 'visit') {
      var sheet = getOrCreateSheet('Visitas', ['Timestamp', 'Fecha', 'Hora', 'Página', 'Referrer', 'UserAgent', 'País']);
      var now = new Date();
      sheet.appendRow([
        now,
        Utilities.formatDate(now, TIMEZONE, 'dd/MM/yyyy'),
        Utilities.formatDate(now, TIMEZONE, 'HH:mm:ss'),
        textoSeguro(data.page || '/', 200),
        textoSeguro(data.referrer || '', 300),
        textoSeguro(data.ua || '', 150),
        (data.pais === 'Chile' || data.pais === 'Otro país') ? data.pais : ''
      ]);
      if (sheet.getRange(1, 7).getValue() === '') sheet.getRange(1, 7).setValue('País');
    }

    // v45.463 · respuestas voluntarias; solo se aceptan los valores de estas listas
    if (data.action === 'lugar') {
      if (LUGARES.indexOf(data.lugar) < 0) { result.ok = false; result.error = 'lugar no válido'; }
      else getOrCreateSheet('Lugares', ['Timestamp', 'Lugar']).appendRow([new Date(), data.lugar]);
    }
    if (data.action === 'util') {
      if (!/^[a-z0-9][a-z0-9-]{0,59}$/.test(String(data.seccion)) || typeof data.util !== 'boolean') { result.ok = false; result.error = 'respuesta no válida'; }
      else getOrCreateSheet('Utilidad', ['Timestamp', 'Sección', 'Le sirvió', 'Motivo']).appendRow([
        new Date(), data.seccion, data.util ? 'Sí' : 'No', MOTIVOS.indexOf(data.motivo) >= 0 ? data.motivo : ''
      ]);
    }

    return ContentService.createTextOutput(JSON.stringify(result))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: err.message }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

// ══════════════════════════════════════
// FUNCIONES DE DATOS
// ══════════════════════════════════════

function getOrCreateSheet(name, headers) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
    sheet.appendRow(headers);
    sheet.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function getVoteCounts() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName('Votos');
  if (!sheet || sheet.getLastRow() < 2) return [0, 0, 0, 0, 0, 0];

  var data = sheet.getRange(2, 4, sheet.getLastRow() - 1, 1).getValues();
  var counts = [0, 0, 0, 0, 0, 0];
  data.forEach(function(row) {
    var idx = parseInt(row[0]);
    if (idx >= 0 && idx < 6) counts[idx]++;
  });
  return counts;
}

// v45.463 · versión 2 de las estadísticas: descarta pruebas del equipo y robots, y agrega el origen de las visitas
var RUTA_PUBLICA = '/PLADECO-Rengo-2025-2035/'; // las pruebas en un computador quedan registradas con la página "/"
var LUGARES = ['rengo', 'rosario', 'otra-localidad', 'ohiggins', 'otra-region', 'otro-pais'];
var MOTIVOS = ['no-encontre', 'no-se-entiende', 'dato-con-error', 'no-funciono'];

function visitaPublica(pagina, ua) {
  return String(pagina).indexOf(RUTA_PUBLICA) === 0 &&
    !/Claude\/|bot\b|bot\/|crawl|spider|headless|externalhit|lighthouse/i.test(String(ua));
}
function origenDe(ref) {
  var m = String(ref).toLowerCase().match(/^https?:\/\/([^\/]+)/), h = m ? m[1] : '';
  if (!h || h === 'osvaldomanan.github.io') return 'Enlace directo o compartido';
  if (/(^|\.)(facebook|instagram)\.com$/.test(h)) return h.indexOf('instagram') >= 0 ? 'Instagram' : 'Facebook';
  if (/(^|\.)(google\.[a-z.]+|bing\.com|yahoo\.com|duckduckgo\.com|ecosia\.org)$/.test(h)) return 'Buscadores';
  if (/(^|\.)(municipalidadrengo|munirengo)\.cl$/.test(h)) return 'Sitio municipal';
  return 'Otros sitios';
}
function dispositivoDe(ua) {
  ua = String(ua);
  if (/iPad|Tablet/i.test(ua)) return 'Tableta';
  return /Mobi|iPhone|Android/i.test(ua) ? 'Celular' : 'Computador';
}
function sumar(o, k) { o[k] = (o[k] || 0) + 1; }

// Guarda el resultado 60 segundos para no recorrer toda la hoja en cada apertura del portal
function visitasEnCache() {
  var cache = CacheService.getScriptCache(), v = cache.get('visitas-v2');
  if (v) return JSON.parse(v);
  var r = getVisitStats();
  cache.put('visitas-v2', JSON.stringify(r), 60);
  return r;
}

function getVisitStats() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), ahora = new Date(), dia = 24 * 60 * 60 * 1000;
  function clave(d) { return Utilities.formatDate(d, TIMEZONE, 'yyyy-MM-dd'); }
  var hoy = clave(ahora), hace7 = clave(new Date(ahora.getTime() - 6 * dia));
  var r = { v: 2, total: 0, today: 0, week: 0, month: 0, desde: '', daily: [], hourly: [],
            origenes: {}, dispositivos: {}, paises: {}, lugares: {} };
  var porDia = {}, porHora = {}, d, h;
  for (d = 29; d >= 0; d--) porDia[clave(new Date(ahora.getTime() - d * dia))] = 0;
  for (h = 0; h < 24; h++) porHora[h] = 0;

  var hoja = ss.getSheetByName('Visitas');
  if (hoja && hoja.getLastRow() > 1) {
    hoja.getRange(2, 1, hoja.getLastRow() - 1, 7).getValues().forEach(function (f) {
      var t = new Date(f[0]);
      if (isNaN(t.getTime()) || !visitaPublica(f[3], f[5])) return;
      var k = clave(t);
      r.total++;
      if (!r.desde || k < r.desde) r.desde = k;
      if (porDia.hasOwnProperty(k)) { porDia[k]++; r.month++; if (k >= hace7) r.week++; }
      if (k === hoy) { r.today++; porHora[parseInt(Utilities.formatDate(t, TIMEZONE, 'HH'), 10)]++; }
      sumar(r.origenes, origenDe(f[4]));
      sumar(r.dispositivos, dispositivoDe(f[5]));
      if (f[6]) sumar(r.paises, String(f[6]));
    });
  }
  var lug = ss.getSheetByName('Lugares');
  if (lug && lug.getLastRow() > 1) {
    lug.getRange(2, 2, lug.getLastRow() - 1, 1).getValues().forEach(function (f) {
      if (LUGARES.indexOf(f[0]) >= 0) sumar(r.lugares, f[0]);
    });
  }
  r.daily = Object.keys(porDia).sort().map(function (k) { return { date: k, count: porDia[k] }; });
  for (h = 0; h < 24; h++) r.hourly.push({ hour: h, count: porHora[h] });
  return r;
}

// ══════════════════════════════════════
// UTILIDAD: Limpiar datos antiguos (opcional)
// Ejecutar manualmente si la spreadsheet crece mucho
// ══════════════════════════════════════
function cleanOldVisits() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName('Visitas');
  if (!sheet || sheet.getLastRow() < 2) return;

  var cutoff = new Date();
  cutoff.setMonth(cutoff.getMonth() - 6); // Mantener últimos 6 meses

  var data = sheet.getRange(2, 1, sheet.getLastRow() - 1, 1).getValues();
  var rowsToDelete = [];

  for (var i = data.length - 1; i >= 0; i--) {
    if (new Date(data[i][0]) < cutoff) {
      rowsToDelete.push(i + 2);
    }
  }

  rowsToDelete.forEach(function(row) {
    sheet.deleteRow(row);
  });

  Logger.log('Eliminadas ' + rowsToDelete.length + ' visitas antiguas');
}
