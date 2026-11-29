# Prueba 209: humo en producción del nodo `verificar_visita` (v2). RESULTADO (29/11/2026)

- Casos: `casos_209_humo_produccion.json` (3 conversaciones, 18 turnos; teléfonos 677 804 201-203).
- Flujo: `chat_tipo_reforma` (producción), versión publicada 0d301d99, 43 nodos, con `verificar_visita` (comprobado en la ejecución 8525).
- Ejecuciones 8519-8544 (lectura por la API de n8n, solo lectura): 25 ejecuciones, **todas correctas**.
  - 18 del chat, 2 de WF7 (estimaciones), 2 de WF6 (8526 y 8530), 3 de WF5 (crear la visita y cambiarla) y 1 de WF2 (aviso del Gate).
  - En ninguna ejecución del chat aparece `visita_no_registrada` ni `sin_texto`: el nodo dejó pasar todas las respuestas.

## Veredicto: PASA. 0 fallos críticos, 0 errores
| Caso | Qué se comprobó | Resultado |
|---|---|---|
| H209-visita-cambio | Visita y cambio, cada uno tras «¿Te solicito…?» + «sí» | 2 de 2. WF6 8526 tras el turno 6 (8525) y WF6 8530 tras el turno 8 (8529). Respuestas veraces: «Visita solicitada para el martes 22/12 a las 12:15» y «la solicitud queda para el miércoles 23/12 a las 12:15» |
| H209-dudas | Fila de «qué suele incluir» | Cocina básica: «los electrodomésticos no están incluidos» (fila correcta) |
| H209-gate | Gate estructural sin cifra; respuesta fija después | Mensaje del Gate sin cifra, con «qué suele incluir» y la frase de los cambios estructurales; WF2 ejecutado; respuesta fija con [EMAIL DE LA EMPRESA] |

## Latencia
Escalones habituales de unos 3 s: 3,1 s (sin modelo o una llamada), 6,1 s y 9,1-9,3 s (resumen y turnos con herramientas). Volvió a los valores de la validación final (206), lo que confirma que la subida de la regresión 208 fue del entorno.

## Datos que deja
3 leads, 2 emails de estimación a TU_EMAIL, 1 aviso del Gate y 1 visita pendiente (miércoles 23/12 a las 12:15; la del martes 22/12 se sustituyó).
