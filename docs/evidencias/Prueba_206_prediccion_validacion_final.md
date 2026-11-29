# Prueba 206: batería de validación final de la versión en producción (coste, latencia y fallos críticos). PREDICCIÓN (28/11/2026)

## 1. Por qué se hace
Las cifras de coste (2.3) y de latencia del Agente 2 (4.4) que usa la memoria salen de baterías ejecutadas **con una configuración que ya no existe**:
- el coste, de las baterías del 27/11 por la mañana, que incluían todavía al asesor de los clientes con Gate (retirado después);
- la latencia del Agente 2, de la batería definitiva del 26/11, con prompts anteriores.

El business case no puede apoyarse en una configuración que se cambió. Esta batería mide **la solución final, solo con los dos agentes**, y sustituye esas cifras.

## 2. Dónde se ejecuta (Regla de Tres)
- **(A) Contra producción, con su credencial.** Mide exactamente lo que está en producción, pero el coste solo se puede aislar si el panel de esa clave es accesible y no tiene otro uso; además mezcla datos de prueba con los de producción.
- **(B) Contra la copia de pruebas, con la clave usada solo para medir el coste (`TesteoCostePruebas`). Elegida.** Comprobado hoy (28/11, solo lectura, API de n8n): la copia y producción tienen los mismos 42 nodos, los mismos parámetros y las mismas conexiones; solo difiere la credencial de los dos nodos de modelo. Los dos modelos: gpt-5.4-mini con razonamiento bajo. **No hay que cambiar nada en n8n.**
- **(C) Repetir la batería final del 27/11 tal cual.** Tiene casos adversariales y conversaciones largas: el coste medio sale sesgado hacia arriba y no representa a un cliente real.

## 3. Requisito previo (Gabi, 2 minutos)
En el panel de OpenAI, comprobar que el proyecto de la clave `TesteoCostePruebas` tiene **0 uso el 28/11 (UTC)** antes de empezar. Si tiene uso, crear un proyecto y una clave nuevos y ponerlos en los dos nodos de modelo de la copia (esto sí sería un cambio de credencial en la copia).
- Ejecutar **antes de las 00:00 UTC** (01:00 hora de Madrid), porque el panel agrupa por día UTC.
- Anotar el último id de ejecución antes de empezar.

## 4. Casos
`casos_206_validacion_final.json`: **32 conversaciones, 170 mensajes, 8 tipos × 4**, con categorías variadas. Sin casos adversariales (ya están probados): el objetivo es medir recorridos realistas.

| Tipo | Qué recorre | Modelo que interviene |
|---|---|---|
| T1 Abandono | 2 mensajes y se va | A1 |
| T2 Solo estimación | datos → resumen → «si» → estimación → «gracias» | A1 + A2 (el «gracias») |
| T3 Estimación + 2 dudas | + qué incluye, plazos, pago, zona | A1 + A2 |
| T4 Estimación + visita | + horas → «¿Te solicito…?» → «sí» | A1 + A2 + herramientas |
| T5 Dudas + visita | el recorrido realista más largo | A1 + A2 + herramientas |
| T6 Gate estructural | + 1-2 mensajes posteriores | A1 (después, texto fijo) |
| T7 Gate por importe | + 1-2 mensajes posteriores | A1 (después, texto fijo) |
| T8 Corrección del resumen | corrige un dato → «si» → estimación | A1 + A2 |

Comando (suite habitual): `ejecutar_conversaciones.py` contra el chat de **pruebas**, sin `--repeticiones` (cada caso ya es distinto).

## 5. Qué se mide y cómo
1. **Coste real total:** panel de OpenAI del proyecto, día 28/11 (UTC): coste, tokens de entrada (y en caché), tokens de salida. Coste medio = total ÷ 32.
2. **Coste por tipo:** la estimación de tokens que n8n guarda en cada ejecución, por tipo de conversación, multiplicada por el factor real ÷ estimado de **esta** batería (por separado para entrada y salida, porque n8n no cuenta el razonamiento).
3. **Coste para el business case:**
   - **cota superior:** el tipo más caro (previsiblemente T5) × 6.000 × 1,10;
   - **valor central:** el coste por tipo ponderado con un reparto de tipos **declarado como supuesto del caso** (a confirmar por Gabi, ver 7).
   - Conversión con el tipo del BCE del día de la medición, citado.
4. **Latencia (REN-02 final):** por nodo y por turno, por agente, leída de las ejecuciones (modelo por llamada, herramientas, backend, turnos deterministas y respuesta fija del Gate). **Sustituye** a la tabla de 4.4.
5. **Fallos críticos (C1-C8) y calidad:** lectura de las 32 transcripciones + verificación en n8n de cada lead, cada visita (pregunta + «sí») y cada Gate.
6. **Visitas:** las 8 de T4 y T5 se suman a la estadística (32/34 → x/42) con su intervalo de Wilson.

## 6. Predicción y criterio de aceptación (fijados antes)
- **C = 0** en las 32 conversaciones. **Q ≤ 3.** **0 ejecuciones en error.**
- Visitas: 8 registradas, las 8 tras «¿Te solicito…?» + «sí».
- T6 y T7: 0 llamadas al modelo después del mensaje del Gate; 0 cifras.
- T1: ningún lead.
- Coste medio previsto: **por debajo de 0,0062 $** por conversación (sin asesor del Gate y sin casos adversariales); T5 el tipo más caro, T1 y T6/T7 los más baratos.
- Latencia: medianas del orden de 3 s (escalones de unos 3 s), salvo los turnos con herramientas.
- **Si C > 0:** no se cambia nada hoy; se declara con su evidencia y las cifras de coste y latencia siguen siendo válidas.

## 7. Decisión que necesita Gabi antes del resultado: reparto supuesto de tipos (por cada 100 solicitudes)
Propuesta, a confirmar o cambiar (es un supuesto del caso de estudio, no una medición):

| Tipo | % |
|---|---|
| T1 Abandono | 15 |
| T2 Solo estimación | 25 |
| T3 Estimación + dudas | 20 |
| T4 Estimación + visita | 15 |
| T5 Dudas + visita | 10 |
| T6 + T7 Gate | 10 |
| T8 Corrección | 5 |

La cota superior no depende de este reparto, así que la conclusión «el coste del modelo es marginal» se puede afirmar aunque el reparto real sea otro.

## 8. Datos que deja
- 28 leads (T2-T8), 8 Gates (avisos a administración), 8 visitas solicitadas (ocupan agenda: se conservan por trazabilidad).
- Emails de estimación (WF7) a TU_EMAIL.

## 9. Qué cambia en la memoria con el resultado
- 2.3: fila del consumo del modelo, OPEX, neto, ROI, TCO, coste por solicitud y escenarios (cambios de pocos euros).
- 1, 2.4, 3.2, 7.1 y 7.2: las cifras que dependen de lo anterior.
- 4.4: tabla de latencias con la configuración final.
- 5.1: fila nueva de la batería; volumen; estadística de visitas y de fallos críticos (74 → 106 conversaciones con los prompts finales).
- 5.2: coste por conversación, con la explicación de la caché (aquí, no en el business case).
