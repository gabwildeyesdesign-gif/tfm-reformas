# Tools MCP

Las tools se sirven en `/mcp/`, en el mismo proceso que la API REST, y exigen la cabecera secreta del servidor MCP (`Authorization: Bearer <MCP_SECRET>`).

Nombre, descripción y esquema de entrada sacados del código (`app/mcp_server/server.py`) con `mcp.list_tools()` (fastmcp 4.0.3), sin arrancar el servidor; la descripción es el texto literal que recibe el agente.

## calculate_estimate

**Descripción**

```text
Calcula el presupuesto orientativo de una oportunidad a partir de su
identificador. Devuelve un rango en euros
(importe_min_con_iva - importe_max_con_iva) con el IVA ya incluido:
es el precio final que se le puede comunicar al cliente tal cual, sin
sumarle nada.

Solo necesita oportunidad_id. Todos los datos de la reforma (tipo,
metros, acabados, cambios estructurales) los obtiene el sistema por
su cuenta: no los pidas al cliente para esta herramienta ni intentes
pasarlos.

Llamarla varias veces para la misma oportunidad es seguro: devuelve
siempre el mismo presupuesto (creado=false a partir de la segunda).

Cómo interpretar la respuesta:
- requiere_aprobacion=false: se puede comunicar el rango al cliente.
- requiere_aprobacion=true: una persona del equipo debe revisarlo
  antes; motivo_gate indica el motivo.
- importe_min_con_iva e importe_max_con_iva llegan a null cuando la reforma incluye
  cambios estructurales (motivo_gate 'cambios_estructurales' o
  'ambos'): la cifra depende de un informe técnico. NO estimes ni
  inventes ningún importe; comunica que un técnico lo revisará.
- status='requiere_revision': no se ha podido calcular; el equipo lo
  revisará. No hay importe que comunicar.
```

**Esquema de entrada**

```json
{
  "additionalProperties": false,
  "properties": {
    "oportunidad_id": {
      "description": "Id de la oportunidad del cliente",
      "exclusiveMinimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "oportunidad_id"
  ],
  "type": "object"
}
```

## get_business_rules

**Descripción**

```text
Devuelve las reglas generales de la empresa que puedes contar al
cliente. No necesita ningún dato.

- visita: días, franjas de mañana y de tarde y duración de la visita
  técnica. La visita debe EMPEZAR y TERMINAR dentro de una franja.
  Para OFRECER horas al cliente, usa SIEMPRE consultar_huecos_libres:
  las visitas empiezan a horas fijas y solo esa tool sabe cuáles
  quedan libres (D32).
- recargo_informe_tecnico_con_iva: la visita técnica es gratuita; solo
  se cobra este importe, con el IVA incluido, si el técnico tiene que
  emitir un informe (obras con cambios estructurales).
- incluye_tipico: lo que suele incluir cada tipo de reforma según su
  nivel de acabados. Es ORIENTATIVO: preséntalo siempre así, nunca
  como un compromiso.

No contiene precios por metro ni el presupuesto del cliente: no los
calcules ni los estimes.
```

**Esquema de entrada**

```json
{
  "additionalProperties": false,
  "properties": {},
  "type": "object"
}
```

## consultar_huecos_libres

**Descripción**

```text
Dice qué horas de visita técnica están LIBRES. Úsala SIEMPRE antes de
ofrecer horas al cliente: ofrece solo las que devuelve, tal cual.

- Sin fecha: los próximos días laborables (desde la primera fecha
  posible) con al menos una hora libre, cada uno con sus horas de
  mañana y de tarde.
- Con fecha (AAAA-MM-DD): las horas libres de ese día, por franja, y
  "horas" con todas juntas. Si ese día no tiene ninguna,
  sin_horas_motivo dice por qué (fecha_pasada, antelacion_insuficiente,
  fin_de_semana o dia_completo) y "alternativas" trae los próximos días
  con horas libres desde esa fecha: ofrece solo esas.

Las visitas empiezan a horas fijas; nunca propongas una hora que no
esté en la respuesta. No contiene datos de otros clientes.
```

**Esquema de entrada**

```json
{
  "additionalProperties": false,
  "properties": {
    "fecha": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Opcional. Un día concreto, AAAA-MM-DD. Sin ella, los próximos días con huecos."
    }
  },
  "type": "object"
}
```
