He leído el expediente completo desde la URL (incluidas las 14 fichas, las reglas que no se votan y el bloque "Qué se pide a cada IA"). Respondo en el formato solicitado.

1. CITA — FRASE-VERIFICACION
"Los niveles ordenan el uso, no la permanencia — cada asiento se evalúa con su evidencia."

2. NIVEL POR ASIENTO (14/14)
GEMINI 2 — Lee URL y cita la frase ancla, pero "sin API gratuita usable" y "respuestas largas a veces se cortan": fricción de canal y formato.
CHATGPT 2 — Solo texto pegado, con topes de mensajes y adjuntos y ventana de contexto llena (3 chats nuevos).
DEEPSEEK 1 — Web gratuita que leyó la URL y citó la frase exacta, sin tope alcanzado y sin fallas registradas.
QWEN 1 — Leyó la URL con frase y línea exactas, 8 partes seguidas sin señal de límite y ninguna falla registrada.
CLAUDE 2 — Lee URL y vota en rondas, pero su ventana de uso se agota tras pocas tandas (fuera ~5 h) y no ejecuta.
NOTEBOOKLM 2 — Responde solo desde sus 32 fuentes verificadas y no ejecuta tareas conversacionales; su límite es por fuentes.
PERPLEXITY 2 — Sin tope de volumen (20 partes en un hilo), pero su lector no abre URL (8 rutas, 0 lecturas) y no persiste entre sesiones.
COHERE 1 — API directa conectada y verificada, llave de prueba 1.000 llamadas/mes y 20 req/min; la falla de su web quedó resuelta por la API.
GLM 2 — API directa a $0 que leyó la URL con cita literal exacta, pero su primera llamada devolvió 429 por congestión y corre con concurrencia 1.
MINIMAX 2 — Leyó la URL con frase y línea exactas, pero su API nace con saldo $0 y su crédito depende del registro diario (400/día); corre con M3.1-Flash tras desaparecer M2.
MISTRAL 3 — Límite recurrente tras ~7 envíos con renovación ~5 h, y sus pasos finales de distribución quedaron bloqueados por ese mismo tope.
GROK 3 — Límite del plan gratuito alcanzado antes de empezar la jornada del 2026-11-30, sin fecha de restablecimiento y sin lectura verificada.
KIMI 3 — Congestión continua: 4 episodios, 12 envíos rebotados, distribución detenida en 14/17 y prueba de lectura rebotada 6 veces.
COPILOT 3 — 0 envíos logrados — la verificación humana de un tercero bloquea todo intento automático y el dueño ordenó no forzarlo; hoy no lee el repo.
Recuento: N1 = 3 (DEEPSEEK, QWEN, COHERE) · N2 = 7 · N3 = 4 (MISTRAL, GROK, KIMI, COPILOT).

3. TITULARES POR ESPECIALIDAD
Investigación: GEMINI | QWEN | PERPLEXITY
Auditoría adversarial: CHATGPT | GEMINI | DEEPSEEK
Arbitraje: CLAUDE | MINIMAX | GLM
Código / razonamiento: DEEPSEEK | CHATGPT | GEMINI
Síntesis / contexto largo: KIMI (titular operativo alterno: QWEN) | QWEN | DEEPSEEK
Textos cortos: MISTRAL (titular operativo alterno: GLM) | GLM | QWEN
Referencia de skills: NOTEBOOKLM | PERPLEXITY | GEMINI

4. DESACUERDO DECLARADO
GEMINI: su ficha lo hace parecer un titular de primera línea y en la práctica es N2. Es el único asiento que trabaja fotos y PDF por web, con crédito holgado y sin tope en jornadas completas — por eso la lectura espontánea lo pone en N1. Pero la misma ficha dice "sin API gratuita usable" y "respuestas largas a veces se cortan": no hay vía directa completa, hay que trabajar con rondas web cortas y pegado. Mi nivel 2 significa orden de uso, no descarte: no debe ser la llamada por defecto para documentos largos, pero sí debe ser el titular de investigación por su capacidad única de fotos/PDF, con QWEN y PERPLEXITY cubriendo el resto.

5. CONFIANZA: 87 / 100
