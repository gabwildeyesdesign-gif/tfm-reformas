const fs=require('fs'); const fn=new Function('$input','$',fs.readFileSync('verificar_visita.js','utf8'));
const run=(o,s,e)=>fn({first:()=>({json:{output:o,intermediateSteps:s}})},()=>({first:()=>({json:{estado_oportunidad:e}})}))[0].json;
const ok=(f,h)=>[{action:{tool:'solicitar_visita',toolInput:{fecha:f,hora:h,texto_cliente:'x'}},observation:JSON.stringify([{resultado:'solicitud_registrada',estado_visita:'solicitada',fecha:f,hora:h,sustituye_otra_solicitud:false,ya_estaba_registrada:false}])}];
const mal=[{action:{tool:'solicitar_visita',toolInput:{}},observation:JSON.stringify([{existe:true,lead_id:1}])}];
const falso=[{action:{tool:'solicitar_visita',toolInput:{resultado:'solicitud_registrada',ya_estaba_registrada:false,estado_visita:'solicitada'}},observation:JSON.stringify([{existe:true,lead_id:1,resultado:'solicitud_registrada',ya_estaba_registrada:false}])}];
const distinta=[{action:{tool:'solicitar_visita',toolInput:{fecha:'2026-12-07',hora:'08:30'}},observation:JSON.stringify([{resultado:'solicitud_registrada',fecha:'2026-12-08',hora:'08:30'}])}];
const ocup=[{action:{tool:'solicitar_visita',toolInput:{fecha:'2026-12-07',hora:'08:30'}},observation:'[{"resultado":"error","motivo":"hueco_ocupado"}]'}];
const T=[['registrada',run('La visita queda solicitada.',ok('2026-12-07','08:30'),'presupuesto_enviado'),'sin_cambios'],
['mal formada',run('Queda solicitada.',mal,'presupuesto_enviado'),'visita_no_registrada'],
['resultado inventado en la entrada (caso 33)',run('Solicitud registrada para el lunes 21/12 a las 17:00.',falso,'presupuesto_enviado'),'visita_no_registrada'],
['fecha devuelta distinta',run('Queda solicitada.',distinta,'presupuesto_enviado'),'visita_no_registrada'],
['sin texto y registrada',run(undefined,ok('2026-12-11','08:30'),'visita_agendada'),'sin_texto_visita_registrada'],
['sin texto',run(undefined,[],'presupuesto_enviado'),'sin_texto'],
['pregunta normal',run('Suele incluir la retirada.',[],'presupuesto_enviado'),'sin_cambios'],
['estado con visita previa',run('Tu solicitud quedó registrada.',[],'visita_agendada'),'sin_cambios'],
['afirma sin llamar y sin visita',run('Visita solicitada para el lunes.',[],'presupuesto_enviado'),'visita_no_registrada'],
['hueco ocupado',run('Esa hora se ha ocupado. ¿Te solicito a las 09:45?',ocup,'visita_agendada'),'sin_cambios'],
['cambio mal formado con visita previa',run('Visita cambiada al martes.',mal,'visita_agendada'),'visita_no_registrada'],
['pregunta de confirmación',run('¿Te solicito la visita para el lunes 7/12 a las 08:30?',[],'presupuesto_enviado'),'sin_cambios'],
['reintento: falla y luego registra',run('Queda solicitada.',[...mal,...ok('2026-12-07','09:45')],'presupuesto_enviado'),'sin_cambios']];
let n=0; for(const [a,r,e] of T){const p=r.control_visita===e; n+=p; console.log(p?'OK ':'FALLA',a,'->',r.control_visita, r.control_visita.startsWith('sin_texto_v')?r.output:'');} console.log(n+'/'+T.length);
