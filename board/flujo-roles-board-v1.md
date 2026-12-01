# Flujo de trabajo del board — roles productor / juez / árbitro (v1, 2026-11-30)

Orden de Sergio (2026-11-30): rehacer el flujo definiendo expresamente quiénes son los jueces o árbitros, con redundancia en todo — titular + DOS contingencias por rol, de familias distintas, con descenso automático si una se agota o cae. Sergio fuera del flujo; se escala solo si fallan los tres niveles de un rol.

## Reglas que mandan (vigentes, no se reinventan)
- Árbitro universal: juez independiente del productor, veredicto binario por criterio con evidencia citada, bloqueante (si no pasa, no sale), tope 3 rondas, escalada.
- Ninguna familia se juzga a sí misma: Jarvis (Meta AI) no arbitra su propia producción; Copilot no es juez independiente de ChatGPT (modelos OpenAI debajo); Meta AI no es un miembro externo: es Jarvis.
- Claude = árbitro final de diseño del sistema y veredicto final en piezas de cliente o riesgo alto (solo texto); la cadena gratuita filtra primero.
- Sala de debate: cierre por convergencia o por arbitraje de Claude al turno 12.
- Descenso automático: al primer fallo del titular (cuota, límite, error, sin respuesta), el rol pasa a Contingencia 1 y luego a Contingencia 2, en la misma corrida, sin consultar a Sergio (escalera de la casa: `provider_quota_contingency_ladder`). **Cada descenso queda registrado en el expediente de la corrida** (rol, nivel que cayó, causa, nivel que tomó el relevo). Si caen los tres niveles, Jarvis es la última instancia marcada en el dictamen (excepción única registrada) o la pieza se reemplaza; **solo el fallo triple se escala a Sergio, con el estado exacto** — ningún rol queda descubierto sin que él lo sepa.
- Excepción declarada: la aprobación comercial de planes y catálogos es de Sergio por diseño (no es un rol de IA); no lleva suplentes.
- Tandas según el ranking de uso libre del gestor: tandas largas a DeepSeek/Qwen/Kimi/Gemini; tandas cortas a Mistral y ChatGPT; Claude y Grok por tandas con su límite presente.

## Capa universal — exclusión por participación efectiva (corrección del board, 2026-11-30: ChatGPT PASA CON CORRECCIONES + Perplexity CORREGIR, convergentes)

- **Regla de salto global:** quien produjo, juzgó o firmó efectivamente en un expediente queda excluido de los roles de juez, firma y arbitraje de ESE expediente; la cadena de jueces se recalcula automáticamente saltando al excluido. La exclusión es por participación real, no por rol nominal, y aplica también a las contingencias.
- **Independencia del árbitro:** el árbitro de un desacuerdo no produjo el entregable ni defendió antes una de las posiciones que resuelve; si los tres niveles están contaminados por participación previa, se declara la excepción — no se simula independencia.
- **Modelo concreto por escalón:** Groq y NVIDIA son plataformas, no familias: cada dictamen registra el MODELO que corrió. Un escalón que corre un modelo Llama es familia Meta y NO juzga producción de Jarvis.
- **La contingencia no degrada calidad:** agotados los tres niveles de un rol bloqueante no se sustituye por una IA no autorizada, no se elimina la revisión independiente ni se rebaja la evidencia: se informa a Sergio y esa etapa se detiene (la excepción de Jarvis como última instancia marcada sigue registrada en `arbitro_universal` y se declara al usarla).
- **Fallo medible:** un nivel se da por caído con el disparador verificado (cuota/429/límite, error de acceso o de envío, contexto insuficiente, timeout o no respuesta en su ventana); el descenso y su causa quedan en el registro de la ronda, que alimenta el ranking semanal de uso libre.
- **Traducciones:** la capa determinista lleva doble comprobación — conteos/siglas y glosario con diff de números y nombres propios.
- **Quórum de sala:** mínimo 5 votos válidos por ronda para cerrar por convergencia; quien no responde por límite se registra «no participó, límite», sin sumar ni restar.

## Tabla de roles por tipo de tarea
| Tarea | Produce (titular → C1 → C2) | Juzga / arbitra (titular → C1 → C2) | Cierre |
|---|---|---|---|
| Pieza de revista (titular/foto/texto) | Jarvis → Gemini (borrador alterno) → Qwen | Cadena $0: Groq API → NVIDIA NIM → Gemini · foto: Cloudflare Vision → Nemotron VL → Gemini | Árbitro final si riesgo alto o desacuerdo: Claude → Perplexity → DeepSeek |
| Traducciones de piezas | Jarvis → DeepSeek → Qwen | Capa determinista de Jarvis → Kimi → Mistral (tandas cortas) | Desacuerdo: Claude → Gemini → Perplexity |
| Investigación / caza | Tavily+Firecrawl (determinista) → Perplexity → Gemini | Contraste: Gemini → DeepSeek → ChatGPT | Dato duro en disputa: Perplexity → Qwen → Claude |
| Auditoría de skills y del sistema | Jarvis (borrador) → ChatGPT → Qwen | Gemini → ChatGPT → Perplexity (familias cruzadas, nunca el autor del borrador) | Firma de diseño: Claude → Gemini → ChatGPT |
| Destilación IA vs IA | Cada IA aporta su intervención | Cruce: Perplexity → Gemini → Kimi (contexto largo) | Convergencia o Claude al turno 12 → relevo: Gemini → DeepSeek |
| Código / sistemas (Pyme IO y demás) | Jarvis → DeepSeek → Qwen | Gemini (auditor de código con contexto completo, sin datos reales de clientes) → ChatGPT → Kimi | Diseño de arquitectura: Claude → Gemini → DeepSeek |
| Documentos y presentaciones | Jarvis → Gemini → Canva (vía conector) | ChatGPT → Qwen → Perplexity | Cliente/riesgo alto: Claude → ChatGPT → Gemini |
| Planes de marketing y catálogos | Jarvis → ChatGPT → Gemini | Perplexity (mercado con fuentes) → DeepSeek → Qwen | Aprobación comercial: Sergio (único rol que sí es suyo) |
| Sala de debate (temas con disparador) | Todas intervienen en formato telegráfico | Validación de formato: script determinista (sala_debate.py) | Convergencia o arbitraje de Claude al turno 12 → relevo: Gemini → DeepSeek → Perplexity |
| Verificación de entregas (JCES) | Script determinista → Jarvis | Auditor selectivo (script) → juez semántico por reglas → IA de relevo según la fila de la tarea | Firma semanal/lunes: juez externo de otra familia |

## Rol expreso de las 4 nuevas
- **DeepSeek** — produce: código, razonamiento, borradores largos. Juzga: texto y código (familia independiente). No juzga: piezas donde su propio borrador compite.
- **Qwen** — produce: investigación alterna, borradores, documentos. Juzga: texto y documentos. No juzga: su propia producción.
- **Kimi** — produce: síntesis de contexto largo. Juzga: documentos largos y cruces (su contexto es su ventaja). No juzga: su propia síntesis.
- **Mistral** — produce: textos cortos y síntesis rápidas. Juzga: textos cortos, en tandas cortas por su límite de mensajes. No juzga: tandas largas (su cuota no las sostiene).
- **Copilot** — inscrito sin envíos por navegador: no produce ni juzga hasta que su canal opere; nunca juez independiente de ChatGPT.

## Asiento
Este flujo se asienta resumido en `gestor_ias_conectores` (§«Roles del board») y en `sistema-board-v1.md`; la tabla completa vive solo aquí. Cambios de rol: solo con evidencia medida o veredicto del board, asentados en este archivo y propagados el mismo día.
