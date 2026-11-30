# Documentación del TFM

Índice de la carpeta `docs/`. Reformas Integrales Amedida es una empresa **ficticia**: todos los datos que aparecen en estos documentos son ficticios.

## 1. PDD (Process Design Document)

- [`pdd/`](pdd/): el PDD de la fase N0, con su arquitectura, reglas de negocio, roles de los agentes, flujo paso a paso, ficha de cada flujo, excepciones y plan de pruebas.
  - [`PDD_Reformas_Amedida_N0.md`](pdd/PDD_Reformas_Amedida_N0.md): versión Markdown, con las figuras de [`pdd/figuras/`](pdd/figuras/).
  - [`PDD_Reformas_Amedida_N0.pdf`](pdd/PDD_Reformas_Amedida_N0.pdf): versión PDF.

## 2. Diagramas

[`diagramas/`](diagramas/), a tamaño completo:

- [`BPMN_AS-IS_proceso_manual.png`](diagramas/BPMN_AS-IS_proceso_manual.png): BPMN AS-IS, el proceso manual de captación, presupuesto y seguimiento.
- [`BPMN_TO-BE_fase_N0.png`](diagramas/BPMN_TO-BE_fase_N0.png): BPMN TO-BE, el proceso con la fase N0 implantada, de la solicitud a la visita técnica.
- [`Mapa_integracion_sistemas.png`](diagramas/Mapa_integracion_sistemas.png): mapa de integración de los sistemas (n8n, backend Python y servicios en la nube).
- [`Mapa_flujos_n8n.png`](diagramas/Mapa_flujos_n8n.png): mapa de los flujos de n8n y sus disparadores.
- [`Logica_turno_chat.png`](diagramas/Logica_turno_chat.png): lógica de un turno del chat (qué decide el código y qué decide cada agente).
- [`Matriz_impacto_esfuerzo.png`](diagramas/Matriz_impacto_esfuerzo.png): matriz impacto-esfuerzo de las fases N0, N1 y N2.
- [`Figura_4_2_logica_turno.png`](diagramas/Figura_4_2_logica_turno.png) y su fuente Graphviz [`Figura_4_2_logica_turno.dot`](diagramas/Figura_4_2_logica_turno.dot): versión anterior del diagrama de la lógica de un turno, ya en el repositorio antes del 30/11.

## 3. APIs

- [`api/openapi.json`](api/openapi.json): especificación OpenAPI 3 de la API REST del backend (generada desde FastAPI).
- [`api/mcp_tools.md`](api/mcp_tools.md): las herramientas del servidor MCP.
- [`api/APIs_externas.md`](api/APIs_externas.md): APIs propias y externas que usa la solución (OpenAI, Gmail, Google Calendar, Telegram, Supabase y ngrok), con su autenticación y su documentación oficial.

## 4. Base de datos

- [`schema_actual.sql`](schema_actual.sql): esquema actual, generado desde la base de datos real con `scripts/dump_schema.py`. Es la única fuente fiable del esquema. [`schema_n0_v2.sql`](schema_n0_v2.sql) es histórico y no refleja el esquema actual.

## 5. Evidencias de las pruebas finales

[`evidencias/`](evidencias/): predicción y resultado de cada prueba final.

- [`Prueba_206_prediccion_validacion_final.md`](evidencias/Prueba_206_prediccion_validacion_final.md) y [`Prueba_206_resultado_validacion_final.md`](evidencias/Prueba_206_resultado_validacion_final.md): validación final.
- [`Prueba_207_prediccion_evidencia_agente2.md`](evidencias/Prueba_207_prediccion_evidencia_agente2.md) y [`Prueba_207_resultado_evidencia_agente2.md`](evidencias/Prueba_207_resultado_evidencia_agente2.md): batería de evidencia del Agente 2 (asesor).
- [`Prueba_208_prediccion_verificar_visita.md`](evidencias/Prueba_208_prediccion_verificar_visita.md) y [`Prueba_208_resultado_verificar_visita.md`](evidencias/Prueba_208_resultado_verificar_visita.md): regresión del nodo de control `verificar_visita`.
- [`Prueba_209_resultado_humo_produccion.md`](evidencias/Prueba_209_resultado_humo_produccion.md): prueba de humo en producción.

## 6. Decisiones y planes de diseño

Estos documentos son el **registro de decisiones del desarrollo**: se escribieron durante el trabajo, bloque a bloque, y se conservan como estaban. Una decisión posterior puede revisar otra anterior; cuando es así, lo dice el documento nuevo.

**Decisiones**

- [`Decisiones_D16_Agente_Conversacional_Captura_n8n.md`](Decisiones_D16_Agente_Conversacional_Captura_n8n.md)
- [`Decisiones_D17_Cierre_MCP_Client_Gate_Determinista.md`](Decisiones_D17_Cierre_MCP_Client_Gate_Determinista.md)
- [`Decisiones_D18_Agente2_en_N0_Arquitectura_Post_Calculo.md`](Decisiones_D18_Agente2_en_N0_Arquitectura_Post_Calculo.md)
- [`Decisiones_D25_WF3_Seguimiento_y_Resultado_Llamadas.md`](Decisiones_D25_WF3_Seguimiento_y_Resultado_Llamadas.md)
- [`Decisiones_D26_Ficha_del_Cliente_en_la_Lista_Diaria.md`](Decisiones_D26_Ficha_del_Cliente_en_la_Lista_Diaria.md)
- [`Decisiones_D27_WF4_Avisos_Tecnicos_y_Pagina_Ficha.md`](Decisiones_D27_WF4_Avisos_Tecnicos_y_Pagina_Ficha.md)
- [`Decisiones_D28_Resumen_Conversacion_y_Enlace_Ficha.md`](Decisiones_D28_Resumen_Conversacion_y_Enlace_Ficha.md)
- [`Decisiones_D29_Me_Lo_Pienso_y_Ultima_Llamada.md`](Decisiones_D29_Me_Lo_Pienso_y_Ultima_Llamada.md)

**Planes de cada bloque**

- [`Plan_calculate_estimate.txt`](Plan_calculate_estimate.txt)
- [`Plan_Fase1_Autenticacion_Webhook.txt`](Plan_Fase1_Autenticacion_Webhook.txt) (superado, lo dice su primera línea)
- [`Plan_Endpoint_Sesion_Lead.txt`](Plan_Endpoint_Sesion_Lead.txt)
- [`Plan_Endpoint_Visits.txt`](Plan_Endpoint_Visits.txt)
- [`Plan_Endpoint_Gate_Decisions.txt`](Plan_Endpoint_Gate_Decisions.txt)
- [`Plan_Endpoint_Aviso_Gate.txt`](Plan_Endpoint_Aviso_Gate.txt)
- [`Plan_Endpoint_Listado_WF3.txt`](Plan_Endpoint_Listado_WF3.txt)
- [`Plan_Endpoint_Create_Followup_Task.txt`](Plan_Endpoint_Create_Followup_Task.txt)
- [`Plan_Endpoint_Ficha_Oportunidad.txt`](Plan_Endpoint_Ficha_Oportunidad.txt)
- [`Plan_Resumen_Lista_Diaria.txt`](Plan_Resumen_Lista_Diaria.txt)
- [`Plan_Resultado_Llamadas.txt`](Plan_Resultado_Llamadas.txt)
- [`Plan_Agente2_Calendar.txt`](Plan_Agente2_Calendar.txt)
- [`Plan_Horario_Visitas_D32.txt`](Plan_Horario_Visitas_D32.txt)
- [`Plan_Fecha_Fin_Visita_D33.txt`](Plan_Fecha_Fin_Visita_D33.txt)
- [`Plan_Resumen_Solicitud_D28.txt`](Plan_Resumen_Solicitud_D28.txt)
- [`Plan_Direccion_Obra_D42.txt`](Plan_Direccion_Obra_D42.txt)
- [`Plan_Antelacion_Visitas_D45.txt`](Plan_Antelacion_Visitas_D45.txt)
- [`Plan_Cambio_Visita_D46.txt`](Plan_Cambio_Visita_D46.txt)
- [`Plan_Alternativas_Huecos_D62.txt`](Plan_Alternativas_Huecos_D62.txt)
- [`Plan_Ejecutor_Suite.txt`](Plan_Ejecutor_Suite.txt) (aplazado)

**Decisiones de arquitectura y resúmenes de sesión (TFM_\*)**

- [`TFM_Decisiones_Arquitectura_MCP_y_DB.txt`](TFM_Decisiones_Arquitectura_MCP_y_DB.txt)
- [`TFM_Decisiones_Modelo_Datos_Leads.txt`](TFM_Decisiones_Modelo_Datos_Leads.txt)
- [`TFM_Resumen_Sesion_Backend_N0.txt`](TFM_Resumen_Sesion_Backend_N0.txt)
- [`TFM_Resumen_Sesion_Leads_Endpoint.txt`](TFM_Resumen_Sesion_Leads_Endpoint.txt)
- [`TFM_Resumen_Sesion_Autenticacion_Webhook_y_Notas_N0.txt`](TFM_Resumen_Sesion_Autenticacion_Webhook_y_Notas_N0.txt)
- [`TFM_Resumen_Sesion_Contacto_e_Idempotencia_N0.txt`](TFM_Resumen_Sesion_Contacto_e_Idempotencia_N0.txt)
- [`TFM_Resumen_Sesion_Diseno_Calculate_Estimate.txt`](TFM_Resumen_Sesion_Diseno_Calculate_Estimate.txt)
- [`TFM_Resumen_Sesion_Timeouts_DB_N0.txt`](TFM_Resumen_Sesion_Timeouts_DB_N0.txt)

**Otros documentos de diseño**

- [`Informe_Decisiones_N0_TFM_Reformas.txt`](Informe_Decisiones_N0_TFM_Reformas.txt): esquema de datos y reglas de negocio.
- [`Adenda_Decisiones_N0_Endpoints_y_Excepciones.txt`](Adenda_Decisiones_N0_Endpoints_y_Excepciones.txt): contrato de los endpoints y tabla de excepciones.
- [`Contrato_Formulario_Llamadas.md`](Contrato_Formulario_Llamadas.md): lo que necesita la pantalla de llamadas de n8n para registrar el resultado de una llamada.
- [`Decision_RLS_N0.txt`](Decision_RLS_N0.txt), [`Notas_Tecnicas_N0.txt`](Notas_Tecnicas_N0.txt), [`EndPoint_Calculate_estimate_final.txt`](EndPoint_Calculate_estimate_final.txt) y [`Umbral_Gate_por_Categoria_D9_final.txt`](Umbral_Gate_por_Categoria_D9_final.txt).
- [`datos/`](datos/): datos de referencia de las migraciones de datos.
