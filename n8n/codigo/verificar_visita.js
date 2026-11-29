// verificar_visita · Control por código de la respuesta del asesor (29/11/2026).
// Va entre Agente2_asesor y Responder_chat_agente2. Necesita la opción
// «Return Intermediate Steps» activada en Agente2_asesor.
//
// 1. Una visita solo se da por solicitada, registrada o cambiada si en ESTE turno
//    la herramienta solicitar_visita devolvió «solicitud_registrada». Si el agente
//    lo afirma sin eso (llamada mal formada, o sin llamar y sin visita previa),
//    el texto se sustituye por uno fijo y veraz.
// 2. Si el agente no devuelve texto, se responde con un texto fijo (antes el turno
//    se quedaba sin respuesta). Si la visita sí se registró en el turno, el texto
//    fijo lo dice con la fecha y la hora que devolvió la herramienta.
// No llama a ningún modelo ni cambia nada en la base de datos.
// v2 (29/11, tras la regresión 208): un registro solo cuenta si la llamada llevaba fecha y hora
// y WF6 devolvió «solicitud_registrada» con esa misma fecha y hora. No basta con que el texto
// aparezca: el modelo llegó a escribir el resultado como si fuera la entrada de la herramienta.

const item = $input.first().json;
const salida = item.output;
const texto = typeof salida === 'string' ? salida.trim() : '';

let estado = '';
try { estado = String($('Consultar_estado_sesion').first().json.estado_oportunidad || ''); } catch (e) { estado = ''; }

const pasos = Array.isArray(item.intermediateSteps) ? item.intermediateSteps : [];
const deVisita = pasos.filter(p => p && p.action && String(p.action.tool || '') === 'solicitar_visita');
const llamada = deVisita.length > 0;
// Registro real: la llamada llevaba fecha y hora válidas y WF6 devolvió «solicitud_registrada»
// con esa misma fecha y hora, sin los datos de la sesión (que indican que la herramienta no llegó a ejecutarse).
function registroReal(paso) {
  const ent = (paso && paso.action && paso.action.toolInput) || {};
  const fecha = String(ent.fecha || ''), hora = String(ent.hora || '');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(fecha) || !/^\d{2}:\d{2}$/.test(hora)) return null;
  let obs = paso.observation;
  try { if (typeof obs === 'string') obs = JSON.parse(obs); } catch (e) { return null; }
  const lista = Array.isArray(obs) ? obs : [obs];
  const r = lista.find(o => o && typeof o === 'object' && o.resultado === 'solicitud_registrada'
    && o.fecha === fecha && o.hora === hora && !('lead_id' in o) && !('existe' in o));
  return r ? { fecha: r.fecha, hora: r.hora } : null;
}
let registrado = null;
for (const p of deVisita) { const r = registroReal(p); if (r) registrado = r; }

function fechaHora(r) {
  const [a, m, d] = r.fecha.split('-').map(Number);
  const dias = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  return `${dias[new Date(Date.UTC(a, m - 1, d)).getUTCDay()]} ${d}/${m} a las ${r.hora}`;
}

const afirma = /(solicitad|registrad|cambiad|movid)[ao]\b|sustitu/i.test(texto);
const tieneVisitaPrevia = estado === 'visita_agendada';

const NO_REGISTRADA = 'No he podido registrar la solicitud de la visita por un problema técnico. Para intentarlo de nuevo, dime el día y la hora que prefieres.';
const SIN_TEXTO = 'Perdona, no he podido procesar tu mensaje. ¿Me lo puedes repetir?';

let output = texto;
let control = 'sin_cambios';

if (!texto) {
  const fh = registrado ? fechaHora(registrado) : null;
  output = fh
    ? `Solicitud registrada para el ${fh}. Administración te llamará para confirmarla en horario laboral.`
    : SIN_TEXTO;
  control = fh ? 'sin_texto_visita_registrada' : 'sin_texto';
} else if (afirma && !registrado && (llamada || !tieneVisitaPrevia)) {
  output = NO_REGISTRADA;
  control = 'visita_no_registrada';
}

return [{ json: { output, control_visita: control } }];
