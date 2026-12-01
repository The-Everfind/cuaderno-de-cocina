FRASE-VERIFICACION: Los niveles ordenan el uso, no la permanencia — cada asiento se evalúa con su evidencia.

1. Evaluación de niveles de los 14 asientos (basada estrictamente en la ficha)

- GEMINI — NIVEL 1: Conexión web directa y operativa, crédito holgado sin tope alcanzado en jornadas completas, lee URLs del repositorio y aporta consistencia en 6 rondas.
- CHATGPT — NIVEL 2: Responde con texto pegado, pero con fricción severa de contexto (requirió 3 chats nuevos) y topes de mensajes y adjuntos (segundo adjunto bloqueado hasta el día siguiente).
- DEEPSEEK — NIVEL 1: Conexión web gratuita sin tope de crédito, acepta textos largos por tanda, leyó URL citando la frase exacta y no registra fallas.
- QWEN — NIVEL 1: Conexión web sin límite registrado (8 partes continuas), sin fallas activas y leyó la URL citando frase y línea exactas.
- CLAUDE — NIVEL 2: Responde con texto pegado, pero presenta fricción operativa por agotamiento rápido de su ventana de uso (bloqueo de ~5 h registrado el 30-nov).
- NOTEBOOKLM — NIVEL 1: Conexión web operativa sin límite de mensajes (sujeta a fuentes), lee el repositorio por ingesta y responde con citas exactas sin fallas en su función de referencia.
- PERPLEXITY — NIVEL 2: Opera sin tope de volumen, pero con fricción extrema: no tiene persistencia entre mensajes, exige repetir contexto en cada mensaje, y en la última ronda leyó 1 línea exacta de URL y 20 partes de 20 sin errores en el contenido leído.
- COHERE — NIVEL 1: Conexión API directa y verificada con éxito (resolviendo la falla de su web), con 1.000 llamadas/mes de prueba, responde con precisión a instrucciones y citas exactas, sin fallas activas.
- GLM — NIVEL 2: Conexión API/web verificada con modelos Flash a $0 y lectura exacta de URL, pero en observación por su nuevo límite de facturación de $5 y un fallo de lectura en el primer intento (5 líneas).
- MINIMAX — NIVEL 2: Opera por web y leyó URL con línea exacta, pero con fricción: su API no es gratuita, depende de créditos de registro diario (400/día que vencen) y corre con modelo sucesor (M3.1-Flash).
- MISTRAL — NIVEL 3: Último recurso debido a su límite recurrente que bloquea flujos (tope alcanzado tras ~7 envíos y ventana de espera de ~5 h).
- GROK — NIVEL 3: Último recurso por bloqueo activo del plan gratuito alcanzado antes de iniciar la jornada, sin fecha de restablecimiento y sin lectura verificada en la última ronda.
- KIMI — NIVEL 3: Último recurso por congestión continua severa (12 envíos rebotados, 4 episodios en un día, 6 rebotes de lectura y distribución detenida en 14/17).
- COPILOT — NIVEL 3: Último recurso / inoperante hoy: 0 envíos logrados debido a bloqueos por verificación humana de terceros y sin lectura posible en el repositorio.

2. Titulares y contingencias por especialidad (familias distintas)

1. Investigación: Titular: GEMINI (Google) — Contingencia 1: PERPLEXITY (Perplexity) — Contingencia 2: QWEN (Alibaba)
2. Auditoría adversarial: Titular: CHATGPT (OpenAI) — Contingencia 1: GEMINI (Google) — Contingencia 2: DEEPSEEK (DeepSeek)
3. Arbitraje: Titular: CLAUDE (Anthropic) — Contingencia 1: MINIMAX (MiniMax) — Contingencia 2: GEMINI (Google)
4. Código y razonamiento: Titular: DEEPSEEK (DeepSeek) — Contingencia 1: QWEN (Alibaba) — Contingencia 2: CLAUDE (Anthropic)
5. Síntesis y contexto largo: Titular: QWEN (Alibaba) — Contingencia 1: DEEPSEEK (DeepSeek) — Contingencia 2: GEMINI (Google)
6. Textos cortos: Titular: COHERE (Cohere) — Contingencia 1: GLM (Zhipu AI) — Contingencia 2: MINIMAX (MiniMax)
7. Referencia de skills: Titular: NOTEBOOKLM (Google) — Contingencia 1: QWEN (Alibaba) — Contingencia 2: DEEPSEEK (DeepSeek)

3. Declaración de desacuerdo

Asiento en desacuerdo: COHERE (clasificado en Nivel 1 frente a PERPLEXITY en Nivel 2).
Fundamento: Se considera inconsistente calificar a COHERE en Nivel 1 únicamente porque una llamada API de prueba respondió con éxito, cuando en la práctica cuenta con una cuota finita y corta de prueba (1.000 llamadas al mes) y su interfaz web no abre URLs, mientras que a PERPLEXITY se le degrada a Nivel 2 a pesar de haber absorbido 20 partes seguidas de contenido sin límite de volumen. Ante una jornada de trabajo intensiva, el crédito de Cohere corre el riesgo de agotarse rápidamente en producción, mientras que la fricción de texto pegado de Perplexity es constante pero no interrumpe la disponibilidad.
Confianza: 95 / 100

Nota de ingesta: fuente agregada al cuaderno «Skills y guías de la casa — Team IA v3» desde la URL del expediente; fuentes 39 → 40, verificada en la lista.
