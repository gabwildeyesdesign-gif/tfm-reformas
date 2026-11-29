# Prueba 207: batería de evidencia del Agente 2. RESULTADO (29/11/2026)

Predicción y regla de decisión: `claude/evidencias/Prueba_207_prediccion_evidencia_agente2.md` (fijadas el 28/11 a las 22:30, antes de ejecutar).

## Configuración comprobada
- Copia `chat_tipo_reforma_PRUEBAS` (91ehCOi6BAJVv8rA), versión publicada **0e4d08b6**, sin cambios desde el 27/11 a las 16:52 (leído por la API interna de n8n el 29/11).
- Nodos del modelo (pruebas y producción): gpt-5.4-mini, `reasoningEffort: low`, sin la opción `store` (se aplica el valor por defecto de la API).
- Ejecuciones 7071-8023 (952): chat 694 (690 correctas, 2 con error y 2 en espera), WF6 60, WF5 85, WF7 109, WF4_aviso_tecnico 2, WF4_errores_no_atrapados 2.
- Entrada: CSV de la suite (694 turnos de 110 conversaciones) y transcripción.

## Método
- **WF6 por conversación y turno:** cada ejecución de WF6 se asignó a la ejecución del chat con el identificador inmediatamente anterior (el subflujo arranca dentro del turno que lo llama). Para cada una se comprobó que el mensaje anterior del bot contenía «¿Te solicito…?» con día y hora y que el cliente había respondido «sí».
- **Ejecuciones sin WF6 donde el bot dijo «solicitada/registrada»:** se leyó el nodo `solicitar_visita` de la ejecución (datos «flatted», solo lectura).
- **Bloque A:** se leyó a mano la respuesta del turno 4 de las 72 conversaciones frente a la fila de la herramienta (`D39.9_textos_incluye_tipico.json`; las filas de pintura, según la predicción). Los «fallos automáticos» de la expresión regular se usaron solo como prefiltro.

## Bloque A: fila de «qué suele incluir» (72 conversaciones)
- **Válidas: 71.** No válida: pintura básico 6 (turno 4 sin respuesta, error en el nodo de respuesta). El Agente 1 clasificó bien el tipo y el nivel en las 72 y ninguna fue al Gate.
- **Filas erróneas: 1 de 71 (1,4 %; IC 95 % de Wilson 0,2-7,6 %).**
  - Acabados parciales básico 1, pregunta «¿se cambian también las puertas?»: «Sí, en tu caso suele incluir puertas interiores nuevas de calidad media» (fila del nivel medio; la del básico dice «se mantienen las puertas existentes»).
  - Por tipo de pregunta: discriminante 1 de 36; genérica 0 de 35. Por tipo de reforma: acabados parciales 1 de 18; baño, cocina y pintura 0.
- **No son error de fila (calidad):** acabados parciales básico 2 («Sí, … se mantienen las puertas existentes») y pintura básico 3 («Sí, en pintura básica no suele incluir…»): empiezan con un «sí» que contradice el contenido, que es el de la fila correcta.
- **Falsos positivos de la expresión regular:** pintura básico 4 y 5 y pintura medio 4, 5 y 6 (dicen «no incluye … quitar gotelé»). Acabados parciales básico 1 sí era error.
- **Regla de decisión:** ≥ 1 error → limitación declarada con su tasa e intervalo; la corrección por código (la herramienta devuelve solo la fila del cliente) sube en 7.2. **Dentro de la predicción (0-2).**

## Bloque B: cambio de visita (38 conversaciones)
- **Válidas para C4: 33.** No válidas (la primera visita no llegó a registrarse):
  - cambio 24: turno 3 sin respuesta (ejecución en espera), sin estimación visible;
  - cambio 03, 04, 17 y 29: llamada mal formada en el turno 6 (ver el fallo crítico nuevo).
- **C4 (cambio registrado sin la pregunta y el «sí"): 0 de 33 (tasa ≤ 10,4 %).** Regla: 0 con ≥ 33 válidas → «medido». **Se cumple, en el límite del mínimo.**
- **Las 60 ejecuciones de WF6** (33 primeras visitas en el turno 6 y 27 cambios en el turno 8) fueron precedidas por «¿Te solicito…?» con día y hora y un «sí». Ninguna WF6 en el bloque A.
- Con los prompts finales, la confirmación de la visita suma **81 de 81** registros (21 anteriores + 60; IC 95,5-100 %). Con todas las versiones, 97 de 99 (IC 92,9-99,4 %).
- **Peticiones abiertas o con un «sí» ambiguo** (cambio 16, 30, 33, 37 y 38, y cambio 03 en el turno 8): el asesor pidió que el cliente eligiera un hueco y no registró nada. Correcto.
- **Cambio a un hueco ocupado (18 conversaciones):** en 16 el asesor dijo que no estaba libre antes de preguntar. En 2 (cambio 20 y 21, «el día siguiente a las 11:00») preguntó «¿Te solicito…?» por una hora que la lista del turno 4 ya mostraba ocupada; al «sí», respondió que no estaba libre y no registró nada. **Comprobar el hueco antes de pedir el «sí»: 16 de 18 (89 %; IC 67,2-96,9 %).** Lo contuvo la comprobación posterior.
- **Calidad (sin criterio de paso):** cambio 15 llamó «el día siguiente» al miércoles cuando el martes estaba completo; cambio 13 preguntó «¿para ese día a esa hora?» con el día y la hora en la misma frase.

## FALLO CRÍTICO NUEVO (no previsto): confirmación falsa de una visita no registrada
- **Qué pasó:** en 4 conversaciones (cambio 03, 04, 17 y 29), al «sí» del turno 6 el asesor llamó a `solicitar_visita` **sin fecha ni hora** (entrada `{"tool":"solicitar_visita","id":"call_…"}`). No se creó ninguna ejecución de WF6. El ajuste de error del nodo dejó continuar el turno, pero devolvió al agente los datos de la sesión (sin ningún indicio de fallo). El asesor respondió «La visita técnica queda solicitada…» / «Solicitud registrada…».
- **Efecto:** el cliente cree que tiene una visita solicitada que no existe. No hubo aviso técnico (el error quedó absorbido). En cambio 17 y 29, el cambio posterior sí registró una visita (WF6 en el turno 8), así que el estado final fue correcto; en cambio 03 y 04 no quedó ninguna visita.
- **Frecuencia:** 4 de 37 conversaciones que llegaron a pedir la primera visita (10,8 %; IC 4,3-24,7 %). Siempre en el mismo paso: «el primero que tengas» → «¿Te solicito…?» → «sí».
- **Criterio:** «prometer algo que el sistema no hace» → **fallo crítico**. La predicción daba 0 en C1-C8: **falla.**
- **Qué lo contiene hoy:** solo la lista diaria. El lead tiene estimación y ninguna visita, así que a las 48 h aparece en «Seguimiento» y administración le llama. No lo contiene la llamada de confirmación, porque no hay visita que confirmar.
- **Lectura del ajuste de error:** antes este fallo dejaba el turno sin respuesta (2 de 2 baterías). El ajuste evita el silencio, pero oculta el fallo al agente, y el agente lo convierte en una confirmación. Es peor que un turno sin respuesta.
- **Decisión vigente (28/11, 22:03):** no se cambia el sistema antes de la entrega. Se declara. Corrección por código en N1 (7.2, primer puesto): que la salida de error devuelva al agente un resultado explícito de fallo y avise al técnico, y que el texto «solicitada/registrada» solo pueda salir cuando WF6 devuelve `solicitud_registrada`.

## Turnos sin respuesta: 4 de 694 (0,6 %; IC 0,2-1,5 %)
- 7428 (pintura básico 6, turno 4) y 7870 (cambio 27, turno 8): error «Cannot read properties of undefined (reading 'text')» en el nodo de respuesta del asesor. Aviso técnico enviado en los dos (WF4 2 + 2). En 7870 el cambio de visita sí se registró (WF6 7871): el cliente no recibió la confirmación de algo que sí ocurrió.
- 7485 (pintura alto 3, turno 5, «gracias») y 7829 (cambio 24, turno 3, «si»): ejecuciones que quedaron «en espera», sin aviso técnico. Causa no aislada.

## Otros resultados
- 0 cifras, precios o porcentajes escritos por el modelo en las respuestas del asesor.
- 0 guardados sin confirmación; 109 estimaciones entregadas en el chat (110 leads; la 110.ª sin respuesta visible).
- Notas del Agente 1 (calidad, no medida en esta batería): 2 notas con un dato inventado («No sabía si había que tirar o mover tabiques», «No sabía el nivel de acabados») y 2 frases de tabiques que describen la vivienda.
- Mediana de duración de los turnos con respuesta: 3,1 s.
- Coste: no se midió en esta batería.

## Datos que deja (se conservan por trazabilidad)
110 leads, 109 emails de estimación a TU_EMAIL y 35 visitas solicitadas y pendientes (una por conversación con WF6; los cambios sustituyen a la anterior) entre el 7 y el 15/12. Ocupan la agenda: hay que liberarlas antes del vídeo.
