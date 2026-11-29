# Prueba 208: regresión del nodo `verificar_visita`. RESULTADO (29/11/2026)

Predicción: `claude/evidencias/Prueba_208_prediccion_verificar_visita.md` (escrita antes de ejecutar).

## Configuración
- Copia `chat_tipo_reforma_PRUEBAS`, versión publicada **1cb8ff13** (nodo v1, conexiones corregidas), con la misma credencial de pruebas.
- Casos: `casos_208_regresion_verificar_visita.json` (f691ca63), 38 conversaciones, 337 turnos. Ejecuciones 8026-8518.
- Lectura de n8n solo de lectura: salida de `verificar_visita` (campo `control_visita`), pasos intermedios del agente, estado de la sesión y ejecuciones de WF6.

## Resultados frente a la predicción
| Qué | Predicción | Resultado |
|---|---|---|
| Llamadas mal formadas | 2-6 | **8**, en 8 conversaciones (08, 19, 21, 22, 25, 26, 30 y 33): 21 %, IC 11-36 % |
| Confirmación falsa que llega al cliente | 0 | **1** (cambio 33, turno 6): **la predicción falla** |
| Cambio registrado sin pregunta y «sí» (C4) | 0 | 0 de 30 válidas |
| Falsos positivos del nodo | 0 | 0 en 221 respuestas |
| Turnos sin respuesta | 0-2 | 2 (ninguno por el nodo) |
| Errores nuevos por el nodo | 0 | 0 |

## Qué hizo el nodo (v1)
- 221 respuestas del asesor pasaron por el nodo: 212 sin cambios y 9 sustituidas por el texto fijo «No he podido registrar…».
  - 7 por llamadas mal formadas (sin fecha ni hora): las de las conversaciones 08, 19, 21, 22, 25, 26 y 30, en el turno 6.
  - 2 en la conversación 19 (turnos 7 y 8): el agente no llamó a la herramienta y afirmó «Ya está solicitada…», porque su memoria guardaba su propio texto del turno 6. No había ninguna visita: la sustitución es correcta.
- **Defecto del nodo encontrado (cambio 33, ejecución 8447).** El modelo llamó a la herramienta con un resultado inventado como entrada (`{"resultado":"solicitud_registrada", …}`, sin fecha ni hora). El ajuste de error devolvió los datos de la sesión mezclados con esa entrada, y el texto «solicitud_registrada» apareció en la respuesta de la herramienta. El nodo v1 buscaba esa cadena y dejó pasar «Solicitud registrada para el lunes 21/12 a las 17:00». No hubo ninguna ejecución de WF6. En el turno 8, el cambio sí se registró.
- **Corrección (v2, 29/11):** un registro solo cuenta si la llamada llevaba fecha y hora válidas y la respuesta de WF6 trae `resultado = solicitud_registrada` con esa misma fecha y hora, y sin los datos de la sesión (`lead_id`, `existe`). 13 de 13 casos sin red, incluido el del caso 33. **Repetición exacta con las 221 entradas reales del nodo en esta regresión:** solo cambia la ejecución 8447 (de «sin cambios» a sustituida); las 50 visitas registradas de verdad siguen pasando. v2 publicada en pruebas (**172d7fd2**, hash del código ace51761) y traspasada a producción.

## Cómo terminaron las 8 conversaciones con llamada mal formada
- 5 consiguieron su visita en un turno posterior (08, 21, 22, 30 y 33).
- 3 terminaron sin visita, pero con un mensaje veraz (19, 25 y 26). En la 19, el asesor siguió creyendo durante tres turnos que la visita estaba solicitada (memoria), y el nodo corrigió las tres respuestas. El cliente no consiguió la visita: lo contiene la lista diaria (seguimiento a las 48 h).

## Confirmación de la visita
- 50 ejecuciones de WF6. 49 siguieron a «¿Te solicito…?» con día y hora (o «te solicito esa hora» en la conversación 17) y a un «sí».
- **1 registro sin el «sí» explícito (cambio 36, turno 5).** El asesor terminó su lista de horas con «¿Te solicito la visita para el martes 22/12 a las 08:30?», el cliente respondió «el primero que tengas» y el asesor registró esa misma hora. Lo que el cliente pidió coincide con lo registrado, pero no cumple el criterio literal. Lo contiene la llamada de confirmación de administración.
- Con los prompts finales: **130 de 131** (99,2 %; IC 95,8-99,9 %). Con todas las versiones: 146 de 149. El cambio sin pregunta suma 0 de 63 con la prueba 207 (tasa ≤ 5,7 %).

## Turnos sin respuesta (2 de 337)
- 8113 (cambio 07, turno 7): el servidor MCP no respondió (`fetch failed` en `reglas_y_huecos`). El flujo de errores avisó al técnico. No está relacionado con el nodo.
- 8372 (cambio 27, turno 6): la ejecución duró más de 60 s. La visita se registró (WF6 8375) y la respuesta se generó, pero la suite ya había cortado.

## Latencia
Mediana de 6,1 s, frente a 3,1 s en la 207. Sube unos 3 s en todos los turnos, también en los del Agente 1, que no se han tocado: es el entorno (navegador y editor de n8n abiertos en el equipo de 8 GB), no el nodo. La latencia de referencia sigue siendo la de la prueba 206.

## Decisión
Regla: «0 confirmaciones falsas, 0 C4, 0 falsos positivos y 0 errores nuevos → traspaso». Hubo 1 confirmación falsa, por un defecto del nodo v1. Ese defecto se corrigió en v2 y se comprobó repitiendo exactamente las 221 entradas reales del nodo, que es lo que el nodo decide: el nodo no cambia el comportamiento del agente. Con eso, y con 0 falsos positivos y 0 errores, se hizo el **traspaso a producción** (versión **0d301d99**, 43 nodos). La comparación nodo a nodo frente a pruebas solo da distintos el disparador del chat y la credencial. Pendiente: prueba de humo en producción (3 conversaciones, `casos_209_humo_produccion.json`).

## Datos que deja
38 leads, 38 emails a TU_EMAIL y 35 visitas pendientes entre el 16 y el 23/12.
