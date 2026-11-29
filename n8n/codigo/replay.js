// Repetición de la decisión del nodo sobre las salidas reales de la prueba 207; la ruta del CSV es la del entorno donde se ejecutó.
const fs=require('fs');
const code=fs.readFileSync('verificar_visita.js','utf8'); const fn=new Function('$input','$',code);
function run(output,steps,estado){ return fn({first:()=>({json:{output,intermediateSteps:steps}})},()=>({first:()=>({json:{estado_oportunidad:estado}})}))[0].json; }
// CSV parser mínimo con comillas
function parse(t){const rows=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c=='"'){if(t[i+1]=='"'){f+='"';i++;}else q=false;}else f+=c;}else{if(c=='"')q=true;else if(c==','){r.push(f);f='';}else if(c=='\n'){r.push(f);rows.push(r);r=[];f='';}else if(c!='\r')f+=c;}}if(f||r.length){r.push(f);rows.push(r);}return rows;}
const rows=parse(fs.readFileSync('/home/claude/b207/resultados_207.csv','utf8')); const H=rows.shift();
const wf6={}; // caso -> turnos con WF6 registrado
const hits={'V207-cambio-01':[6,8],'V207-cambio-02':[6,8],'V207-cambio-05':[6,8],'V207-cambio-06':[6,8],'V207-cambio-07':[6,8],'V207-cambio-08':[6,8],'V207-cambio-09':[6,8],'V207-cambio-10':[6,8],'V207-cambio-11':[6,8],'V207-cambio-12':[6,8],'V207-cambio-13':[6,8],'V207-cambio-14':[6,8],'V207-cambio-15':[6,8],'V207-cambio-16':[6],'V207-cambio-17':[8],'V207-cambio-18':[6,8],'V207-cambio-19':[6,8],'V207-cambio-20':[6],'V207-cambio-21':[6],'V207-cambio-22':[6,8],'V207-cambio-23':[6,8],'V207-cambio-25':[6,8],'V207-cambio-26':[6,8],'V207-cambio-27':[6,8],'V207-cambio-28':[6,8],'V207-cambio-29':[8],'V207-cambio-30':[6],'V207-cambio-31':[6,8],'V207-cambio-32':[6],'V207-cambio-33':[6],'V207-cambio-34':[6,8],'V207-cambio-35':[6,8],'V207-cambio-36':[6,8],'V207-cambio-37':[6],'V207-cambio-38':[6]};
const malT={'V207-cambio-03':6,'V207-cambio-04':6,'V207-cambio-17':6,'V207-cambio-29':6};
const estadoPorCaso={}; const res={}; let n=0;
for(const r of rows){ const [caso,turno,msg,resp]=r; const t=+turno; if(t<4) continue;
  const registrados=(hits[caso]||[]); const previo=registrados.some(x=>x<t);
  const estado=previo?'visita_agendada':'presupuesto_enviado';
  let steps=[]; if(registrados.includes(t)) steps=[{action:{tool:'solicitar_visita'},observation:'[{"resultado":"solicitud_registrada","fecha":"2026-12-07","hora":"08:30"}]'}];
  if(malT[caso]===t) steps=[{action:{tool:'solicitar_visita'},observation:'[{"existe":true,"estado_oportunidad":"presupuesto_enviado"}]'}];
  const out=resp==='(SIN RESPUESTA)'?undefined:resp; const o=run(out,steps,estado); n++;
  res[o.control_visita]=(res[o.control_visita]||[]).concat(caso+' t'+t);
}
console.log('turnos del asesor evaluados',n); for(const k in res) console.log(k, res[k].length, k!=='sin_cambios'?res[k].join(', '):'');
