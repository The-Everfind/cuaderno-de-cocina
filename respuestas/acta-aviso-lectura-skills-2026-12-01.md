# Acta — Aviso de lectura de skills actualizadas (2026-12-01)

Orden de Sergio (2026-12-01): las actualizaciones van primero al repositorio; la unidad es la skill cambiada completa, sin deltas ni paquete total. Aviso enviado a cada asiento SOLO con el comando «cambié estas dos skills, actualízalas» y las dos URLs, pidiendo confirmación con el ancla = título exacto de la sección nueva de cada skill. Un «recibido» sin ancla no cuenta como leído.

## Skills avisadas (publicadas y verificadas en el repo antes del aviso)

1. `skills/provider_quota_contingency_ladder.md` — https://github.com/The-Everfind/cuaderno-de-cocina/blob/main/skills/provider_quota_contingency_ladder.md
   - Ancla: «Paso final de la escalera — reemplazar o excluir, en ese orden»
2. `skills/propagacion_actualizaciones_skills.md` — https://github.com/The-Everfind/cuaderno-de-cocina/blob/main/skills/propagacion_actualizaciones_skills.md
   - Ancla: «Actualizaciones: primero el repositorio, después el comando de lectura»

Corrida del aviso: 2026-12-01, 11:57–12:28 PT (tanda web por navegador) + llamada API de Cohere previa. Ritmo anti-límite aplicado: tandas cortas con pausas; ante límite/congestión en un asiento se detuvo ese asiento y se siguió con el siguiente, sin reintentos forzados.

## Tabla por asiento

| Asiento | Vía | Estado | Evidencia / causa |
|---|---|---|---|
| ChatGPT | Web, conversación «Auditoría adversarial Jarvis (3)» | LEÍDO Y CONFIRMADO | Citó ambas anclas exactas (con el sufijo «(orden de Sergio, 2026-12-01)», tal como figura en los encabezados). |
| DeepSeek | Web | LEÍDO Y CONFIRMADO | Citó ambas anclas exactas. |
| Mistral (Le Chat) | Web, un solo envío consolidado | LEÍDO Y CONFIRMADO | Citó ambas anclas exactas. |
| MiniMax | Web, MiniMax Code | LEÍDO Y CONFIRMADO | Citó ambas anclas exactas e instaló ambas skills. Observación suya: considera que en la skill 2 lo nuevo es el bloque de topes utilizables; la cita del ancla coincide con el encabezado vigente en disco. |
| Perplexity | Web, excepción de texto pegado | LEÍDO Y CONFIRMADO | Su lector no abre URLs (verificado): recibió las DOS skills completas nuevas en 2 bloques y citó ambas anclas exactas. Sin persistencia entre sesiones: se recarga en cada encargo. |
| NotebookLM | Web, cuaderno «Skills y guías de la casa — Team IA v3» | LEÍDO Y CONFIRMADO | Fuentes viejas individuales de ambas skills eliminadas; agregadas las dos URLs del repo como fuentes nuevas (40 fuentes, seleccionadas); el cuaderno citó ambas anclas exactas desde las fuentes nuevas. Advertencia: el paquete consolidado «ACTUALIZACIÓN COMPRESIÓN 2026-11-29 — 13 skills» sigue en el cuaderno y contiene los textos viejos de ambas skills entre otras 11; no se eliminó por ser un paquete de 13 — las fuentes individuales nuevas lo reemplazan para estas dos skills. |
| Gemini | Web | PENDIENTE CON CAUSA | En la conversación usada («Board de IA y herramientas gratuitas») respondió que no tiene acceso para abrir ni leer enlaces externos de GitHub en esa sesión y pidió el texto pegado; declaró ambas skills no leídas. No se le pegó texto: la orden para este asiento era solo comando con URLs. |
| Claude | Web, conversación «Auditoría de skills de Jarvis» | PENDIENTE CON CAUSA | Comando entregado, pero la respuesta falló por límite de mensajes gratuitos («You are out of free messages until 2:40 PM»). La sesión quedó abierta, sin cerrar. |
| Qwen | Web | PENDIENTE CON CAUSA | Pared de login: la URL de su conversación redirigió a la página principal sin sesión («Iniciar sesión»). No se intentó iniciar sesión en esta corrida. |
| Kimi | Web | PENDIENTE CON CAUSA | Sesión no autenticada en el navegador («Log in»). Un intento, sin reintento. |
| GLM | Web, chat.z.ai | PENDIENTE CON CAUSA | Comando entregado; respuesta no generada por cuota diaria agotada («Quota exhausted — Your daily usage quota for this feature has been exhausted»). |
| Grok | Web | PENDIENTE CON CAUSA | Único intento permitido: «Your request was blocked.» Sin reintento, como se ordenó; queda tratado como excluido de esta ronda. |
| Cohere | API (conector custom.cohere, modelo command-a-03-2025) | PENDIENTE CON CAUSA | Comando con URLs enviado por API; respondió textualmente que no puede acceder directamente a URLs externas ni leer repositorios como GitHub, por lo que no pudo citar las anclas. Coincide con su limitación ya registrada: por API/web no abre URLs; su ruta de cierre es texto pegado, como Perplexity. |
| Copilot | — | NO ENVIADO | Excluido de la operación por la regla reemplazar-o-excluir (2026-12-01). No se le contactó ni se le espera. |

## Resumen

- Confirmados con ancla exacta: 6 de 13 asientos avisados (ChatGPT, DeepSeek, Mistral, MiniMax, Perplexity, NotebookLM).
- Pendientes con causa: 7 (Gemini, Claude, Qwen, Kimi, GLM, Grok, Cohere).
- No enviado: Copilot (excluido por orden).
- Ningún asiento se marcó leído sin cita exacta del ancla.
