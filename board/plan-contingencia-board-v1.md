# Plan de contingencia del board — v1 (2026-11-30)

Orden de Sergio (2026-11-30): redundancia en todo, para cada rol — si el titular falla (cuota agotada, límite 429, caída o no respuesta), hay DOS planes de contingencia por rol, de familias distintas, con descenso automático. Este plan es la pieza cerrada de esa orden; la doctrina madre es la skill `provider_quota_contingency_ladder` y la tabla de roles vive en `flujo-roles-board-v1.md`.

## Disparador de descenso
Cuota agotada · error 429 o límite de mensajes · verificación o caída del canal · no respuesta en la ventana de la corrida · sesión muerta sin restauración posible. Al primer disparador: se detienen las llamadas al nivel caído (nada de reintentos en ráfaga) y el rol desciende en la MISMA corrida.

## Registro del descenso
Cada descenso se anota en el expediente de la corrida: rol · tarea · nivel que cayó · causa verificada · nivel que tomó el relevo · hora. El reporte de cierre declara qué nivel cargó cada pieza.

## Escalada
Solo si caen titular + contingencia 1 + contingencia 2 del mismo rol se escala a Sergio, con el estado exacto. Una sola caída nunca detiene el flujo ni llega a Sergio. Si ni con el tercer nivel se completa un juicio bloqueante, Jarvis actúa como última instancia marcada en el dictamen (excepción única) o la pieza se reemplaza por otra que pase todas las compuertas.

## Tabla rol × tarea (titular → contingencia 1 → contingencia 2)
| Tarea | Produce | Juzga | Árbitro final |
|---|---|---|---|
| Pieza de revista | Jarvis → Gemini → Qwen | Cadena $0: Groq API → NVIDIA NIM → Gemini | Claude → Perplexity → DeepSeek (solo riesgo alto/desacuerdo) |
| Traducciones | Jarvis → DeepSeek → Qwen | Capa determinista → Kimi → Mistral | Claude → Gemini → Perplexity |
| Investigación / caza | Tavily+Firecrawl → Perplexity → Gemini | Gemini → DeepSeek → ChatGPT | Perplexity → Qwen → Claude |
| Auditoría de skills/sistema | Jarvis → ChatGPT → Qwen | Gemini → ChatGPT → Perplexity (nunca el autor) | Claude → Gemini → ChatGPT (firma de diseño) |
| Destilación IA vs IA | Cada IA aporta | Perplexity → Gemini → Kimi | Convergencia o Claude (turno 12) → Gemini → DeepSeek |
| Código / sistemas | Jarvis → DeepSeek → Qwen | Gemini → ChatGPT → Kimi | Claude → Gemini → DeepSeek (arquitectura) |
| Documentos / presentaciones | Jarvis → Gemini → Canva | ChatGPT → Qwen → Perplexity | Claude → ChatGPT → Gemini (cliente/riesgo) |
| Planes de marketing | Jarvis → ChatGPT → Gemini | Perplexity → DeepSeek → Qwen | Aprobación comercial: Sergio (por diseño, sin suplentes) |
| Sala de debate | Todas en formato telegráfico | Script determinista (formato) | Convergencia o Claude (turno 12) → Gemini → DeepSeek |
| Verificación JCES | Script → Jarvis | Auditor script → juez por reglas → IA de relevo de la fila | Juez externo semanal (otra familia) |

## Reasignación de pausadas (2026-11-30, aplicación inmediata de este plan)
- **Claude (límite hasta 15:20 PT)** — su firma JCES desciende a Gemini → ChatGPT (ya adoptaron la convergencia; auditan lo construido como suplentes); su voto de leads desciende a los tres votos ya emitidos (Gemini/ChatGPT/Perplexity) y deja de bloquear; su distribución 5–18 no desciende (el destinatario es él) y se retoma a las 15:20 PT sin bloquear ningún otro frente.
- **Grok (límite sin fecha)** — su cobertura del paquete desciende a Gemini 17/17 · ChatGPT 18/18 · Perplexity 20/20 (ya recibidos); su voto en la auditoría del problema desciende a la ronda ya cerrada 3/3; su distribución propia queda en espera de su límite, sin bloquear.
- **Mistral (límite de mensajes ~5 h)** — sus tandas descienden a Kimi → Qwen mientras se renueva; su distribución sigue en su conversación al renovarse.
- **Destilación ronda 2** — se corre con los miembros disponibles, incluidas Qwen, DeepSeek y Kimi como miembros plenos; Claude y Grok se suman al volver, sin reabrir lo convergente.

## Evidencia por peldaño (regla de la skill: plan efectivo = verificado en vivo; sin evidencia se declara suposición)
Verificados en vivo el 2026-11-30 con sesión y respuesta real: Gemini · ChatGPT · Perplexity · Qwen · DeepSeek · Mistral · Kimi · Claude (respondió hasta su límite de las 10:23 PT). Verificados en el flujo vigente (2026-11-28): Tavily · Firecrawl · Groq API · Cloudflare Workers AI. **Con salvedad declarada**: NVIDIA NIM — su función gratuita no respondió en la prueba del conector; como juez de revista es contingencia y se re-verifica con una llamada real antes de su primera corrida en ese rol, o desciende. Canva — conector conectado, no ejercido hoy; se verifica en su primer uso como productor. Grok — límite alcanzado (evidencia de hoy): figura solo como participante en espera, no como peldaño obligado.

## Capa universal (corrección del board, 2026-11-30)
Exclusión por participación efectiva: quien produjo, juzgó o firmó en un expediente no juzga, firma ni arbitra ese expediente; la cadena se recalcula saltándolo. Cada escalón registra el modelo concreto que corrió (un Llama es familia Meta y no juzga producción de Jarvis). La contingencia nunca degrada la calidad: sin niveles disponibles no se improvisa un sustituto no autorizado. Texto completo en `flujo-roles-board-v1.md`.

## Asiento
Resumido en `gestor_ias_conectores` (§«Roles del board») y en `sistema-board-v1.md` (§«Roles del board — triple nivel»). La tabla cambia solo con evidencia medida o veredicto del board, y el cambio se propaga el mismo día.
