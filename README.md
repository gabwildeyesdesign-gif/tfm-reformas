# Reformas Integrales Amedida: hiperautomatización de una empresa de reformas

Sistema de hiperautomatización para una empresa de reformas **ficticia**, desarrollado como Trabajo Fin de Máster del
Máster en Agentes de IA e Hiperautomatización de Procesos (EBIS). Combina agentes conversacionales con lógica de
negocio determinista: **los agentes conversan y el código decide** (guardar los datos, calcular el precio, enviar un
caso a revisión humana, ofrecer horas libres y confirmar una visita).

> **Todos los datos de ejemplo son ficticios**: nombres, emails ficticios (`TU_EMAIL`, `example.com` y ejemplos de formato en las pruebas del backend), teléfonos y casos de
> prueba. Los flujos de `n8n/` están saneados: no llevan dominios, chats de Telegram, emails reales, identificadores
> de webhook ni ids de credenciales.

## Para el tutor: dónde está cada entregable

| Entregable del TFM | Dónde |
|---|---|
| Process Design Document (PDD) | [`docs/pdd/PDD_Reformas_Amedida_N0.pdf`](docs/pdd/PDD_Reformas_Amedida_N0.pdf) |
| Vídeo de demostración | [ENLACE AL VÍDEO] |
| Exportación de los flujos de n8n | [`n8n/`](n8n/) (11 flujos saneados y guía de importación) |
| Scripts y código | [`app/`](app/) (backend FastAPI + MCP), [`scripts/`](scripts/) (pruebas del backend), [`pruebas_conversacionales/`](pruebas_conversacionales/) (suite de Python), [`n8n/codigo/`](n8n/codigo/) |
| Prompts de los agentes | [`prompts/`](prompts/) |
| Documentación de las APIs | [`docs/api/`](docs/api/) |
| Diagramas (BPMN AS-IS y TO-BE, arquitectura) | [`docs/diagramas/`](docs/diagramas/) |
| Evidencias de las pruebas | [`docs/evidencias/`](docs/evidencias/) |

El índice completo de la documentación está en [`docs/README.md`](docs/README.md).

## Plataformas combinadas

| Plataforma | Para qué se usa |
|---|---|
| n8n | Orquestación: chat, agentes de IA, webhooks, subflujos, avisos y tareas programadas |
| OpenAI | Modelo de lenguaje de los dos agentes |
| Python (FastAPI y fastmcp) | Lógica de negocio determinista, con una API REST y un servidor MCP en el mismo proceso |
| Supabase (PostgreSQL) | Datos del negocio y reglas de negocio |
| Google (Gmail y Calendar) y Telegram | Emails, agenda de visitas y avisos |
| Lovable | Web pública de la empresa, con el enlace al chat y la política de privacidad |
| ngrok | Publicación de la instalación local |

## Qué hace, de extremo a extremo

- **Captura con un agente y confirmación por código.** En el chat público (n8n), el Agente 1 recoge los datos de la
  reforma y del contacto y los deja **pendientes**. El resumen que ve el cliente lo escribe el código con los valores
  exactos, y solo un «sí» de una lista cerrada crea el lead (`POST /leads`). Una negativa a guardar se atiende con un
  texto fijo y borra lo pendiente; lo no confirmado se borra a las 24 horas (WF8).
- **Estimación por código.** La horquilla de precio (con IVA) la calcula el backend con las tarifas y la superficie
  (`calculate_estimate`, tool MCP), y el texto lo escribe el código (`pintar_estimacion`). Ningún modelo toca un importe.
- **Gate con revisión humana.** Si la obra tiene cambios estructurales o el importe supera el umbral de su categoría,
  el cliente no recibe cifra: un texto fijo explica el motivo y lo que suele incluir su reforma, y administración
  recibe un aviso por email y Telegram (WF2). Después, el cliente recibe una respuesta fija, sin modelo. Administración
  le llama y registra el resultado en la pantalla de llamadas (`POST /resultados-llamada`).
- **Asesor y visitas.** Sin Gate, el Agente 2 resuelve dudas con las reglas del negocio y ofrece solo horas libres
  reales (`consultar_huecos_libres`, con los días siguientes si el pedido no tiene ninguna). Registra la visita solo
  tras preguntar «¿Te solicito…?» y recibir un «sí» (`POST /visits`, WF6), y la copia a Google Calendar (WF5).
  Administración la confirma por teléfono.
- **Control de la respuesta del asesor.** El nodo de código `verificar_visita` comprueba que, si el asesor dice que
  una visita está solicitada o cambiada, la herramienta la registró de verdad en ese turno; si no, el cliente recibe un
  texto fijo y veraz.
- **Avisos.** Emails al cliente (estimación, visita confirmada y recordatorio; WF7) y avisos técnicos de errores por
  Telegram y email, sin datos del cliente (WF4).
- **Lista diaria.** De lunes a viernes a las 8:00, WF3 envía a administración las llamadas del día (última llamada,
  Gates sin resolver, visitas por confirmar o del día siguiente y seguimientos a 48 h), con enlaces a la ficha y a la
  pantalla de llamadas, desde la que también se cambia o cancela una visita confirmada (`POST /cambios-visita`).

## Arquitectura y stack

| Pieza | Papel |
|---|---|
| **n8n** (2.16.1, Docker) | Orquestación: chat, agentes, webhooks, subflujos, avisos y tareas programadas (11 flujos) |
| **OpenAI** (`gpt-5.4-mini`, razonamiento bajo, Responses API) | Modelo de los dos agentes |
| **FastAPI + servidor MCP** (`fastmcp`) | Lógica de negocio determinista: API REST para n8n y tools MCP para los agentes, en el **mismo proceso** |
| **Supabase / PostgreSQL** | 12 tablas con RLS; acceso síncrono con `psycopg2` (pool de 2 a 10 conexiones) por el Session pooler |
| **Google Calendar y Gmail** | Calendario de visitas técnicas y emails |
| **Telegram** | Avisos a administración y al responsable técnico |
| **ngrok** | Dirección pública de la instalación local (chat, ficha y pantalla de llamadas) |

**Diseño ligero para 8 GB de RAM.** Todo corre en un portátil de 8 GB junto con Docker y n8n. Lo pesado (modelos y
base de datos) se usa como servicio en la nube; el servidor MCP va dentro del proceso de FastAPI (un solo proceso y
un solo pool de conexiones), y el acceso a la base de datos es síncrono, una decisión consciente de escala con un
plan de migración documentado (`docs/TFM_Decisiones_Arquitectura_MCP_y_DB.txt`, sección 7.8).

**Dos puertas, una lógica.** `app/services/` es la única capa con lógica de negocio y no importa ni FastAPI ni
fastmcp; `app/api/` (REST) y `app/mcp_server/` (MCP) son adaptadores delgados que llaman a las mismas funciones.

- **REST**: `/leads`, `/leads/session/{lead_token}`, `/calculate-estimate`, `/visits`, `/gate-avisos/{id}`,
  `/llamadas-del-dia`, `/create-followup-task`, `/oportunidades/{id}/ficha`, `/resultados-llamada`,
  `/huecos-libres`, `/cambios-visita`, `/health` y `/health/db`.
- **Tools MCP**: `calculate_estimate`, `get_business_rules` y `consultar_huecos_libres`.

**Las reglas de negocio son datos.** Tarifas, margen, IVA, umbrales del Gate, plazos y reglas de las visitas están en
tablas de Supabase y se leen en cada consulta: cambiarlas no exige tocar el código, los flujos ni los prompts.

Documentación de la API REST en `docs/api/openapi.json` y de las tools MCP en `docs/api/mcp_tools.md`.

## Estructura de carpetas

```
app/                      backend: main.py, config.py, api/, mcp_server/, services/, db/, schemas/
scripts/                  verificación (check_*.py), migraciones, volcado del esquema y saneado de los flujos
docs/                     decisiones, contrato de los endpoints, esquema (schema_actual.sql), evidencias/ y diagramas/
n8n/                      flujos exportados y saneados (con su README de importación), codigo/ (nodo verificar_visita
                          y sus pruebas) e historico/
prompts/                  system prompts de los dos agentes
pruebas_conversacionales/ casos guionizados, generadores de casos y ejecutor de la suite conversacional
```

## Puesta en marcha

1. `pip install -r requirements.txt` (Python 3.12).
2. Copiar `.env.example` a `.env` y rellenar `DATABASE_URL`, `WEBHOOK_SECRET`, `MCP_SECRET` y `GATE_SECRET` (tres
   secretos distintos: el servidor no arranca si falta alguno o si dos coinciden).
3. Crear el esquema con `docs/schema_actual.sql`. El repositorio no incluye un script de datos iniciales: las
   tarifas, los umbrales del Gate y las reglas de negocio se cargaron en Supabase con las migraciones de
   `scripts/migraciones_ejecutadas/` y con archivos locales que no se publican.
4. `uvicorn app.main:app` (sin `--reload`: en Windows cuelga el apagado).
5. Importar los flujos en n8n en el orden de `n8n/README.md` y asignar las credenciales.

## Cómo se prueba

- **Suite `check_*.py`** (65 scripts en `scripts/`): pruebas con ejecución real (uvicorn propio en un puerto de
  pruebas y peticiones HTTP o MCP reales contra la base de datos), que solo crean y borran sus propios datos. Cada
  bloque se valida también **en negativo**, con versiones rotas a propósito (mutantes) que tienen que fallar.
- **Suite conversacional** (`pruebas_conversacionales/`): conversaciones guionizadas contra una copia publicada del
  chat, turno a turno, con comprobaciones automáticas y una transcripción. Cada batería tiene una predicción y un
  criterio de aceptación escritos antes de ejecutarla, y tolerancia cero a los fallos críticos.
- **Pruebas sin red del código de n8n**: simuladores locales de los nodos de código con errores sembrados (por
  ejemplo, `probar2.js` para `verificar_visita`).
- **Pruebas de seguridad**: autenticación (`/leads` y `/mcp/` responden 401 sin credencial o con una falsa), RLS en
  todas las tablas y revisión de que todas las consultas SQL son parametrizadas (`scripts/seg01_seg04_fase2.sh`).

**Resultados principales** (detalle en la memoria del TFM):
- Más de 550 conversaciones de prueba del Agente 1 y unas 390 del Agente 2.
- Ningún lead guardado sin la confirmación del cliente desde que la confirma el código.
- Visita registrada tras la pregunta y el «sí» en 130 de 131 casos con los prompts finales.
- Estimación en unos 3 s tras la confirmación; coste medido del modelo, unos 0,0056 $ por conversación.

## Seguridad y privacidad

- Tres secretos separados (webhook de n8n, servidor MCP y administración), comparados en tiempo constante.
- RLS activado en las 12 tablas (cierra la Data API pública de Supabase) y consultas SQL siempre parametrizadas.
- El Agente 2 no ve importes ni tiene la llave de administración; los textos libres rechazan emails y teléfonos.
- La nota interna y el texto para el técnico se filtran por código (salud, familia y contacto); cada mensaje del
  cliente se corta a 2.000 caracteres.
- La dirección de la obra solo aparece en la ficha de administración, nunca en otra ruta, tool ni aviso.
- Aviso de IA y primera capa de información de protección de datos en el mensaje inicial del chat (RGPD y art. 50 del
  Reglamento de IA).

## Estado y limitaciones

**Estado:** fase N0 (de la solicitud a la visita técnica) terminada el 29/11/2026 y funcionando como **piloto
supervisado**: toda visita la confirma administración por teléfono. N1 (presupuesto detallado y su seguimiento) y
N2 (facturas de proveedores, condicionada a su business case) quedan como siguientes fases.

Limitaciones principales (detalle en la memoria y en `docs/Adenda_Decisiones_N0_Endpoints_y_Excepciones.txt`):

- La confirmación de la visita la exige el prompt, no el código; la contiene la llamada de administración.
- El asesor a veces llama a la herramienta de visitas sin fecha ni hora; el código impide que confirme una visita
  inexistente, pero el técnico no recibe aviso.
- Sin idempotencia frente a los reintentos de n8n (limitación asumida en N0).
- La agenda no tiene en cuenta los festivos, y el operador de administración no queda identificado.
- Acceso síncrono a la base de datos; su concurrencia bajo carga a través del pooler no está medida.
- No hay suite de pytest ni integración continua: la verificación son los scripts `check_*.py`.
- No hay un script de datos iniciales: el sistema no se puede reproducir desde cero sin cargar antes las tarifas y las reglas.
- Probado solo en una instalación local (Windows, Git Bash y n8n en Docker).

## Licencia y autoría

Autora: Gabriela Gomez Martin · Trabajo Fin de Máster, EBIS, noviembre de 2026.
Código publicado con licencia **MIT** (ver `LICENSE`). La empresa, los datos y los casos de prueba son ficticios.
