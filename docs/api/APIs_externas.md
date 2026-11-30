# APIs conectadas

Este documento resume las APIs con las que se comunica la solución: las dos propias (la API REST del backend y su servidor MCP) y las de los servicios externos. Para cada una indica quién la usa, para qué, cómo se autentica y dónde está su documentación oficial.

Los datos de esta tabla salen de los flujos exportados (`n8n/`): tipo de cada nodo, operación y tipo de credencial. Ningún secreto está en este documento ni en los flujos: n8n guarda las credenciales aparte, y al importar los flujos hay que asignarlas de nuevo.

## 1. APIs propias

| API | Quién la usa | Para qué | Autenticación | Especificación |
|---|---|---|---|---|
| **API REST del backend** (FastAPI) | Flujos de n8n por HTTP: chat, `WF2`, `WF3`, `WF6`, `WF7`, ficha y pantalla de llamadas | Crear el lead, consultar el estado de la sesión, registrar visitas, cambios y resultados de llamadas, lista diaria, ficha y horas libres | Cabecera secreta: una para las rutas del chat y otra distinta para las de administración. Sin ella, 401 | `openapi.json` (OpenAPI 3, generado desde FastAPI) |
| **Servidor MCP** (fastmcp, en el mismo proceso que FastAPI, ruta `/mcp/`) | Nodos MCP Client del chat (estimación y herramientas del Agente 2) y de `WF7` | Tres herramientas: `calculate_estimate`, `get_business_rules` y `consultar_huecos_libres` | Token Bearer | `mcp_tools.md` |

## 2. APIs externas

| Servicio | Nodo de n8n | Flujos | Qué se usa | Autenticación | Documentación oficial |
|---|---|---|---|---|---|
| **OpenAI** | OpenAI Chat Model (`lmChatOpenAi`) | `chat_tipo_reforma` (los dos agentes) | Modelo `gpt-5.4-mini` con razonamiento bajo, a través de la Responses API | Clave de API | https://platform.openai.com/docs/api-reference/responses |
| **Gmail** | Gmail | `WF2` (aviso del Gate), `WF3` (lista diaria), `WF4` (aviso técnico), `WF7` (emails al cliente) | Envío de mensajes | OAuth 2.0 de Google | https://developers.google.com/gmail/api |
| **Google Calendar** | HTTP Request con credencial de Google | `WF5_calendario_visita` | API v3 de eventos (`calendars/{id}/events`): crear (POST), consultar, cambiar (PATCH) y borrar (DELETE) el evento de cada visita | OAuth 2.0 de Google | https://developers.google.com/calendar/api/v3/reference/events |
| **Telegram** | Telegram | `WF2` (aviso del Gate a administración), `WF4` (aviso técnico) | Envío de mensajes en modo HTML, sin datos personales del cliente | Token del bot | https://core.telegram.org/bots/api |
| **Supabase (PostgreSQL)** | — (no la llama n8n) | Solo el backend | Conexión directa de servidor a PostgreSQL; la API pública de Supabase no da acceso a ningún dato (seguridad a nivel de fila activada en todas las tablas, sin políticas) | Usuario y contraseña de la base de datos, en variables de entorno del backend | https://supabase.com/docs |
| **ngrok** | — | — | Publica la instalación local de n8n (chat, ficha y pantalla de llamadas) con un dominio fijo | Token de la cuenta de ngrok | https://ngrok.com/docs |

## 3. Recursos internos de n8n

| Recurso | Nodo | Flujos | Para qué |
|---|---|---|---|
| Tabla `pendientes_por_confirmar` (Data Table) | Data Table Tool (herramienta del Agente 1) y Data Table | Chat y `WF8` | Guardar los datos que el cliente todavía no ha confirmado y borrarlos a las 24 h |
| Chat público | Chat Trigger | `chat_tipo_reforma` | Página del chat a la que enlaza la web de la empresa |
| Webhooks con autenticación básica | Webhook | Ficha y pantalla de llamadas | Páginas de administración protegidas con contraseña |
| Disparadores programados | Schedule Trigger | `WF3` (días laborables a las 8:00) y `WF8` (cada hora) | Lista diaria y limpieza de los datos sin confirmar |
| Flujo de errores | Error Trigger | `WF4_errores_no_atrapados` | Avisar de cualquier fallo no previsto |
