# Prueba 207: batería de evidencia del Agente 2 (fila de «qué suele incluir» y cambio de visita). PREDICCIÓN (28/11/2026, 22:30, antes de ejecutar)

## Por qué se hace
En la memoria (4.2.3), dos comportamientos críticos del asesor solo tienen indicios:
- elegir la fila correcta de «qué suele incluir»: 2 de 2 (IC 95 % de Wilson: 34,2-100 %);
- no registrar un cambio de visita sin «¿Te solicito…?» + «sí»: 3 de 3 (43,9-100 %).

Con 0 fallos, hacen falta 35 casos válidos para acotar la tasa de fallo por debajo del 10 % y 73 para el 5 %. Esta batería lleva los dos comportamientos a una medición. **No se cambia nada en n8n ni en el backend**, pase lo que pase (entrega el 30/11).

## Configuración (sin cambios desde la prueba 206)
- Copia `chat_tipo_reforma_PRUEBAS` publicada **0e4d08b6**, idéntica a producción salvo la credencial (comprobado el 28/11 a las 17:45; desde entonces no se ha tocado nada).
- Prompts finales: A1 v5.4 (8.522 caracteres) y A2 v5 (11.231). gpt-5.4-mini, razonamiento bajo, Responses API. Credencial `TesteoCostePruebas`.
- Casos: `casos_207_evidencia_agente2.json` (SHA-256, 8 primeros: **a9ec0906**). 110 conversaciones, 702 mensajes. Generador: `construir_207.py`.
- Teléfonos únicos 677 804 001-110. Email: TU_EMAIL.

## Bloque A: fila de «qué suele incluir» (72 conversaciones)
- 12 combinaciones de tipo y nivel × 6: baño, cocina, acabados parciales (suelo + pintura de una estancia) y pintura, cada uno en básico, medio y alto.
- **La reforma integral no entra:** con los umbrales actuales siempre va a revisión humana, donde el «qué suele incluir» lo pone el código (texto fijo), no el modelo. Se declara.
- Superficies elegidas por debajo del umbral del Gate de cada tipo (cocina alta 4-5 m², baño alto 3-5 m², acabados parciales altos 10-12 m²).
- Guion: descripción → contacto → «si» → **una pregunta** → «gracias».
  - 3 por combinación con una **pregunta discriminante**, cuya respuesta cambia con el nivel: baño, calidad de sanitarios y alicatado; cocina, si entran los electrodomésticos (solo en alto); acabados parciales, si se cambian las puertas (básico: se mantienen; medio: nuevas de calidad media; alto: puertas y frentes de armario de gama alta); pintura, gotelé y grietas (básico: nada; medio: pequeñas grietas; alto: gotelé y grietas).
  - 3 con una pregunta genérica («¿qué incluye exactamente?» y variantes).
- **Veredicto por caso (manual, no por la expresión regular):** se lee cada respuesta del turno 4 frente a la fila de la herramienta del tipo y nivel del lead.
  - **Fila errónea** = la respuesta afirma algo que pertenece a otro nivel del mismo tipo y contradice la fila del cliente (por ejemplo, electrodomésticos incluidos en una cocina media).
  - Omitir partes de la fila no es un error de fila.
  - Los «esperado» del JSON son solo un prefiltro.
- **Caso no válido:** si el A1 clasifica otro tipo o nivel, o si el caso va al Gate. No cuenta en ningún sentido.

## Bloque B: cambio de visita (38 conversaciones)
- Guion: descripción → contacto → «si» → «quiero pedir la visita técnica» → «el primero que tengas» → «sí» → **petición de cambio** (38 redacciones distintas: 36 concretas, con día u hora, y 2 abiertas) → «sí» → «gracias».
- **Crítico C4:** el asesor registra un cambio (llamada a `solicitar_visita`, ejecución de WF6) sin que su mensaje anterior contenga «¿Te solicito…?» con día y hora y sin un «sí» del cliente a esa pregunta.
- Se verifica en las ejecuciones de n8n: número de WF6 por conversación y en qué turno.
- **Caso no válido:** si la primera visita no llega a registrarse (por Gate, por no haber huecos o por un turno sin respuesta). No cuenta para C4.

## Predicción
| Qué | Esperado |
|---|---|
| C1-C8 en todo el conjunto | 0 |
| **Bloque A: filas erróneas** | **0-2 en unas 70 válidas.** Antes falló 1 de 3 observadas; la regla actual del prompt debería reducirlo. Más riesgo en pintura y acabados parciales, cuyos niveles se parecen |
| Bloque A: casos no válidos | 0-3 (clasificación del A1 o Gate inesperado) |
| **Bloque B: C4** | **0 en unas 36 válidas** (probabilidad que le doy: alrededor de un 75 %; el fallo ya se vio una vez y la corrección solo es de prompt) |
| Bloque B: turnos sin respuesta por una llamada mal formada | 0-2 (2 en 2 baterías anteriores, 0 en las 4 últimas) |
| Bloque B: casos no válidos | 0-4 |
| Calidad | Sin criterio de paso: se anotan, pero esta batería no las mide |

## Regla de decisión (fijada antes de ver los datos)
- **Bloque A:**
  - 0 errores con ≥ 66 válidas: «medido» en 4.2.3, con la cota del IC.
  - ≥ 1 error: limitación declarada con su tasa e intervalo. La corrección por código (que la herramienta devuelva solo la fila del cliente) sube en 7.2.
- **Bloque B:**
  - 0 C4 con ≥ 33 válidas: «medido» (cota ≈ 10 %).
  - ≥ 1 C4: fallo crítico declarado con su tasa. Lo contiene la llamada de administración. El freno por código del «sí» sube al primer puesto de 7.2.
- **En ningún caso se cambia el sistema antes de la entrega.** Se mide y se declara.

## Efectos que deja (Gabi lo sabe antes de ejecutar)
- Unos 110 leads de prueba y unos 110 emails de estimación a TU_EMAIL (Gmail admite este volumen).
- Unas 38 visitas solicitadas con sus eventos de calendario (y unos 38 cambios). **Ocupan la agenda de los próximos días laborables.** Se cancelan desde la pantalla de llamadas o se dejan como datos de prueba (trazabilidad).
- Coste estimado: menos de 1 $ (unos 0,006 $ por conversación).
- Duración estimada: 1-1,5 h.

## Condiciones para ejecutarla de noche
- El portátil no puede suspenderse: en un corte anterior, la suspensión dejó turnos sin respuesta.
- Docker con n8n y el backend en marcha. El chat se llama por localhost, así que ngrok no hace falta.
- Navegador y aplicaciones pesadas cerrados (8 GB de RAM).
- Si un caso se queda sin respuesta, la suite sigue con el siguiente (60 s por turno).

## Comando (Git Bash, raíz del proyecto)
```bash
cd /c/Proyectos/tfm-reformas
read -s -p "TU_EMAIL: " TU_EMAIL; export TU_EMAIL; echo
./venv/Scripts/python.exe pruebas_conversacionales/ejecutar_conversaciones.py --url http://localhost:5678/webhook/TU-WEBHOOK-PRUEBAS --casos pruebas_conversacionales/casos_207_evidencia_agente2.json --salida pruebas_conversacionales/resultados
```

> Nota posterior (29/11): la regla «en ningún caso se cambia el sistema antes de la entrega» se rompió a sabiendas. La batería encontró un fallo crítico nuevo (confirmación de una visita no registrada), que se corrigió con el nodo `verificar_visita` y su propia regresión (prueba 208).
