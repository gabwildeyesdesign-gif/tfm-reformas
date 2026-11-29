# Prueba 208: regresión del nodo `verificar_visita`. PREDICCIÓN (29/11/2026, antes de ejecutar)

## Por qué
La prueba 207 encontró un fallo crítico: en 4 de 37 conversaciones el asesor llamó a `solicitar_visita` sin fecha ni hora, el ajuste de error del nodo (`continueRegularOutput`) le devolvió los datos de la sesión y el agente confirmó una visita que no existía. Gabi decidió corregirlo antes de la entrega (opción B, 29/11, 10:2x).

## Cambio (solo en la copia de pruebas; después, traspaso)
1. `Agente2_asesor`: opción «Return Intermediate Steps» activada.
2. Nodo Code nuevo `verificar_visita` entre `Agente2_asesor` (salida correcta) y `Responder_chat_agente2`. Lógica:
   - Si el texto afirma que la visita está solicitada, registrada o cambiada y en este turno `solicitar_visita` no devolvió `solicitud_registrada` (y se llamó a la herramienta, o la oportunidad no tenía visita), el texto se sustituye por: «No he podido registrar la solicitud de la visita por un problema técnico. Para intentarlo de nuevo, dime el día y la hora que prefieres.»
   - Si el agente no devuelve texto: si la visita se registró en el turno, texto fijo con la fecha y la hora que devolvió la herramienta; si no, «Perdona, no he podido procesar tu mensaje. ¿Me lo puedes repetir?».
- Sin cambios en WF6, el backend, los prompts ni el Agente 1.

## Pruebas previas, sin red (hechas)
- 10 casos sintéticos: 10 de 10.
- Repetición sobre las 364 respuestas reales del asesor de la prueba 207: sustituye exactamente los 4 turnos de la confirmación falsa; 0 falsos positivos en 357 respuestas normales; cubre los 2 turnos sin texto y el turno sin texto con la visita registrada.

## Casos
`casos_208_regresion_verificar_visita.json` (SHA-256, 8 primeros: **f691ca63**): los 38 casos de cambio de visita de la 207, con teléfonos 677 804 111-148.

## Predicción
| Qué | Esperado |
|---|---|
| Confirmación de una visita no registrada (crítico) | **0** |
| Llamadas mal formadas | 2-6 (11 % en la 207); en todas, el texto fijo «No he podido registrar…» |
| Visitas registradas sin «¿Te solicito…?» + «sí» (C4) | 0 |
| Respuestas normales alteradas por el nodo (falso positivo) | 0 |
| Turnos sin respuesta | 0-2 (los de agente sin texto pasan a texto fijo; los «en espera» no los cubre el nodo) |
| Errores de ejecución nuevos por el nodo | 0 |

## Regla de decisión
- 0 confirmaciones falsas, 0 C4, 0 falsos positivos y 0 errores nuevos → traspaso a producción y se declara corregido.
- Cualquier falso positivo o error nuevo del nodo → se revierte (versión anterior publicada) y se declara el fallo como estaba.
- Si no aparece ninguna llamada mal formada, el nodo queda probado sin red (364 respuestas reales), pero no visto actuar en vivo: se declara así.

## Efectos
38 leads, 38 emails a TU_EMAIL y unas 35 visitas pendientes más en la agenda. Coste < 0,3 $.
