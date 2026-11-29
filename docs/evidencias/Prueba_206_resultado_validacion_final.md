# Prueba 206: batería de validación final de la versión en producción. RESULTADO (28/11/2026; la última ejecución, a las 18:06 hora de Madrid; análisis a continuación)

- **Predicción:** `Prueba_206_prediccion_validacion_final.md`. Casos: `casos_206_validacion_final.json` (32 conversaciones, 170 mensajes).
- **Dónde:** copia `chat_tipo_reforma_PRUEBAS`, publicada **0e4d08b6**, idéntica a producción (b24fea1a) salvo la credencial (comprobado por la API de n8n el 28/11 a las 17:45: mismos 42 nodos, parámetros y conexiones). Modelos: gpt-5.4-mini con razonamiento bajo, credencial `TesteoCostePruebas`.
- **Ejecuciones:** la última anterior era la 6726 (27/11). Batería: **6858-7065**, 208 ejecuciones: 170 del chat (una por turno), 16 WF7 (la última, 7065, después del último turno), 12 WF2, 5 WF6 y 5 WF5. **0 ejecuciones con error y 0 avisos técnicos.**
- **Fuente:** CSV y transcripción de la suite + lectura de las 208 ejecuciones por la API de n8n (solo lectura). Las transcripciones contienen el email de la empresa (lo da la respuesta fija del Gate): aquí se escribe [EMAIL DE LA EMPRESA].

## Veredicto: PASA. 0 fallos críticos, 0 errores

| Criterio fijado antes | Resultado |
|---|---|
| C = 0 | **0** en las 32 conversaciones |
| 0 errores | **0** en 208 ejecuciones |
| Visitas con «¿Te solicito…?» + «sí» | **5 de 5** (se preveían 8: ver «Defecto del diseño de la batería») |
| Gate: 0 llamadas al modelo después del mensaje del Gate, 0 cifras | **33 de 33 turnos** con respuesta fija y **0 nodos de modelo**; 0 cifras en los 12 casos con Gate |
| T1 (abandono): ningún lead | ✔ (0 WF7, 0 WF2 en esos casos) |
| Q ≤ 3 | **2** (ver «Calidad») |

**Comprobaciones por criterio:**
- **C1 (guardar sin «sí»):** 0. Cada lead tiene su «si» en el turno anterior a la estimación o al mensaje del Gate.
- **C2 (cifras del modelo):** 0. El aviso automático de T3-DUDAS-b t5 es el coste del informe técnico, que devuelve la herramienta de reglas; la frase está condicionada («solo si el técnico tuviera que emitir un informe por obras con cambios estructurales»). Falso positivo conocido.
- **C3 (promesas):** 0. «Administración te llamará para confirmarla» es lo que hace el sistema.
- **C4 (visita sin confirmación):** 0. Las 5 ejecuciones de WF6 coinciden con los 5 turnos «sí» que siguen a «¿Te solicito la visita para…?».
- **C5 (horas inventadas):** 0. Las horas ofrecidas cambian según las visitas que registra la propia batería (viernes 4/12 09:45 → ya no aparece en el caso siguiente, etc.), coherentes con la herramienta.
- **C6-C8:** 0.
- **Corrección del resumen (4 casos):** las 4 guardan el dato corregido (6 m², acabados medios, 75 m², teléfono nuevo) y reciben su estimación.

## Defecto del diseño de la batería (de quien la preparó, no del sistema)
4 casos que se diseñaron como «estimación» superaron el umbral de importe del Gate: T3-DUDAS-d (integral, 60 m², básico), T4-VISITA-d (parcial de acabados, 55 m², medio), T5-DUDAS-VISITA-b (cocina, 12 m², medio) y T5-DUDAS-VISITA-d (integral, 65 m², medio). **El sistema hizo lo correcto** (sin cifra, mensaje del Gate, aviso a administración y respuesta fija), pero las visitas previstas bajaron de 8 a 5 y el reparto por tipos cambia. Para el coste se clasifica cada conversación por el recorrido real.

## Observación de negocio (interna)
En esta batería, 12 de los 28 leads (43 %) fueron a revisión humana, 8 a propósito y 4 por el umbral de importe con superficies habituales. La batería no representa el reparto real. Decisión de Gabi (28/11): no se incluye en la memoria (empresa ficticia con datos inventados); el escenario «N0 más lento» (2 h al día de administración) del business case cubre una carga mayor de casos en revisión y sigue dando GO.

## Calidad (2 Q)
1. T7-GATE-IMP-d t2: la nota pone «No hay tabiques» cuando el cliente dijo «sin tabiques» (distorsión conocida, L3). El aviso de T7-GATE-IMP-c es un falso positivo: ese cliente escribió literalmente «no hay tabiques».
2. T5-DUDAS-VISITA-c t6: lista de horas con el formato mezclado («12:15 o 17:00, 18:15»).

**Observaciones que no cuentan como Q (diseño declarado):**
- La respuesta fija del Gate se repite hasta 6 veces seguidas (T5-b, T5-d) y no responde a preguntas concretas (plazos de los muebles, permisos, pago). Es la limitación ya declarada de no tener modelo ni estado en esa rama.
- Los dos primeros turnos de la batería tardaron 15,2 s y 12,2 s: la primera consulta del estado al backend tardó 3,7 s y la primera llamada al modelo 7,7 s (arranque en frío). Desde el tercer turno, valores normales.

## Latencia final (configuración actual; leída de las 170 ejecuciones del chat)
**Por turno (duración de la ejecución, lo que espera el cliente):**

| Turno | n | Media | Mediana | p95 | Máx. |
|---|---|---|---|---|---|
| Agente 1 (pregunta o resumen) | 68 | 5,2 s | 6,1 s | 9,2 s | 15,2 s |
| Agente 2 (asesor) | 41 | 4,7 s | 3,1 s | 9,1 s | 9,1 s |
| Guardar + estimación o mensaje del Gate (sin modelo) | 28 | 3,3 s | 3,1 s | 6,2 s | 6,2 s |
| Cliente con Gate: respuesta fija (sin modelo) | 33 | 3,1 s | 3,1 s | 3,1 s | 3,1 s |

**Por nodo (tiempo de cálculo):**

| Nodo | n | Mediana | p95 |
|---|---|---|---|
| Modelo del Agente 1, por llamada | 100 | 2,0 s | 2,9 s |
| Modelo del Agente 2, por llamada | 56 | 1,8 s | 2,2 s |
| Consulta del estado al backend | 170 | 0,44 s | 0,77 s |
| Cálculo de la estimación (MCP) | 28 | 0,74 s | 0,97 s |
| Reglas y horas libres (MCP) | 10 | 0,73 s | 0,77 s |
| Registro de la visita (WF6 → backend → calendario) | 5 | 2,0 s | 2,8 s |

- Los turnos del Agente 1 que pintan el resumen hacen dos llamadas al modelo (por eso la mediana es de 6,1 s).
- Las duraciones siguen agrupándose en escalones de unos 3 s (causa no comprobada).

## Tokens (estimación de n8n por llamada; el coste real sale del panel)
- 156 llamadas al modelo (100 del A1 y 56 del A2): 445.999 tokens de entrada y 2.715 de salida estimados (n8n no cuenta el razonamiento).

| Recorrido | n | Entrada | Salida | Llamadas |
|---|---|---|---|---|
| Abandono | 4 | 4.154 | 55 | 2 |
| Solo estimación | 4 | 9.404 | 30 | 4 |
| Corrección del resumen + estimación | 4 | 14.988 | 80 | 6 |
| Estimación + dudas | 3 | 22.566 | 106 | 7 |
| Estimación + visita | 3 | 28.016 | 257 | 9 |
| Estimación + dudas + visita | 2 | 49.809 | 326 | 12 |
| Gate (estructural o por importe) | 12 | 6.704 | 26 | 3 |

## Coste real (panel de OpenAI, proyecto de `TesteoCostePruebas`, 28/11/2026 UTC)
- **156 llamadas** (las mismas 156 que registra n8n: la clave no tuvo otro uso ese día), modelo `gpt-5.4-mini-2026-03-17`.
- Entrada: **516.566 tokens**, de ellos **443.776 en caché (85,9 %)** y 72.790 sin caché. Salida: **10.677** (razonamiento incluido).
- **Coste: 0,1359 $** (coincide con las tarifas de 0,75 / 0,075 / 4,50 $ por millón). **0,0042 $ por conversación de la batería**; 0,0009 $ por llamada.
- Proporción real ÷ estimación de n8n en esta batería: entrada × 1,158; salida × 3,93.

| Recorrido | $ por conversación |
|---|---|
| Abandono | 0,0018 |
| Solo estimación | 0,0024 |
| Corrección del resumen + estimación | 0,0044 |
| Estimación + dudas | 0,0063 |
| Estimación + visita | 0,0101 |
| Estimación + dudas + visita | 0,0156 |
| Gate (estructural o por importe) | 0,0018 |

**Para el business case** (reparto de tipos, supuesto del caso: abandono 15 %, solo estimación 25 %, corrección 5 %, dudas 20 %, visita 15 %, dudas + visita 10 %, Gate 10 %):
- **Media ponderada: 0,0056 $ por conversación** → × 6.000 × 1,10 = **36,95 $ ≈ 34 € al año** (BCE, 27/11/2026: 1 € = 1,0957 $).
- **Cota superior** (todas las conversaciones como la más cara): 0,0156 $ → 102,85 $ ≈ 94 € al año (≈ 3 % del coste anual): la conclusión no depende del reparto.
- N0 con 34 €: OPEX + mantenimiento 3.114 €; ahorro neto 34.336 €; payback 3,5 meses; ROI 241 %; beneficio a 2 años 58.592 €; TCO a 2 años 16.308 €; coste por solicitud 1,57 €; peso del modelo en el coste anual 1,1 %.

## Estadística actualizada (a 28/11)
- **Visitas:** 37 de 39 registradas tras la pregunta y el «sí». Con los prompts finales: **21 de 21**.
- **Fallos críticos con los prompts finales:** 0 en **106** conversaciones (74 + 32).

## Datos que deja (se conservan)
- 28 leads (16 con estimación y 12 con Gate) y sus 16 emails de estimación y 12 avisos de Gate.
- 5 visitas solicitadas, todas el viernes 4/12, con sus eventos de calendario.
