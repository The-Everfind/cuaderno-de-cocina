# Expediente — Evaluación de niveles del board (2026-12-01)

FRASE-VERIFICACION: Los niveles ordenan el uso, no la permanencia — cada asiento se evalúa con su evidencia.

## La pregunta

El dueño del board ordena: con la ficha de evidencia de cada IA (conexión, crédito, fallas, comunicación con este repositorio, especialidad e inteligencia observada), asignen a cada asiento su nivel de uso y sus titulares por especialidad.

- NIVEL 1 = titular: conexión directa que responde, crédito utilizable, sin falla activa.
- NIVEL 2 = responde, pero con fricción: solo texto pegado, sin API usable, o cuota corta que exige tandas breves.
- NIVEL 3 = último recurso: congestión recurrente, bloqueos o canal inoperante hoy.

## Reglas que no se votan

1. Costo $0 siempre. Ninguna ruta paga entra.
2. Nadie sale del board: el nivel ordena el uso, no la permanencia.
3. Cada especialidad necesita titular + 2 contingencias de familias distintas.
4. Ninguna familia se juzga a sí misma. Jarvis gestiona y no compite por niveles.
5. Se evalúa a TODAS, incluida una misma: cada respuesta asigna nivel a los 14 asientos.

## Fichas de evidencia (verificadas en la casa, 2026-11-30 y 2026-12-01)

- GEMINI — Conexión: web (única que trabaja fotos y PDF por web); sin API gratuita usable. Crédito: holgado, sin tope alcanzado en jornadas completas. Fallas: respuestas largas a veces se cortan. Repo: lee URL y cita la frase ancla. Especialidad: investigación y auditoría externa; construcción con agentes. Inteligencia: veredictos consistentes en 6 rondas del board.
- CHATGPT — Conexión: web, texto pegado. Crédito: plan gratuito con topes de mensajes y de adjuntos (el 2.º adjunto se rechaza hasta el día siguiente). Fallas: la ventana de contexto se llena (su distribución exigió 3 chats nuevos). Repo: lee URL y cita la frase ancla. Especialidad: auditoría adversarial.
- DEEPSEEK — Conexión: web gratuita; rutas API gratuitas por verificar modelo a modelo. Crédito: sin tope alcanzado; acepta textos largos por tanda. Fallas: ninguna registrada. Repo: leyó la URL y citó la frase exacta (su línea iba corrida por uno). Especialidad: código y razonamiento; juez de texto y código.
- QWEN — Conexión: web gratuita. Crédito: sin tope alcanzado; 8 partes seguidas sin señal de límite. Fallas: ninguna registrada. Repo: leyó la URL y citó frase y línea exactas. Especialidad: investigación alterna; juez de texto y documentos.
- CLAUDE — Conexión: web, texto pegado. Crédito: ventana de uso que se agota (tope alcanzado el 2026-11-30 tras pocas tandas; fuera ~5 h). Fallas: agotamiento de ventana, no de calidad. Repo: lee URL y vota en rondas. Especialidad: árbitro final de diseño y de piezas de riesgo alto; no ejecuta.
- NOTEBOOKLM — Conexión: web, cuaderno de fuentes (32 verificadas). Crédito: su límite es por fuentes, no por mensajes. Fallas: no ejecuta tareas conversacionales; responde solo desde sus fuentes, con cita. Repo: lo consume por ingesta de fuentes. Especialidad: referencia consultable de las skills.
- PERPLEXITY — Conexión: web. Crédito: sin tope de volumen (20 partes en un hilo). Fallas: SIN persistencia entre sesiones; su lector NO abre URL (8 rutas probadas, 0 lecturas) — trabaja solo con texto pegado. Repo: no lo lee; excepción de texto pegado aprobada solo para ella. Especialidad: research con fuentes.
- COHERE — Conexión: API directa conectada y verificada (llamada de chat cerrada con éxito); su web no abre URL. Crédito: llave de prueba, 1.000 llamadas/mes, 20 req/min por modelo. Fallas: la de su web quedó resuelta por la API. Repo: por API recibe el texto de Jarvis. Especialidad: chat y embeddings; contingencia que subió al frente por API.
- GLM — Conexión: API directa conectada, llave verificada por lectura de modelos; web operativa. Crédito: modelos Flash a $0 (4.7-Flash y 4.5-Flash); concurrencia 1 en 4.7-Flash. Fallas: su primera llamada de chat devolvió 429 por congestión del proveedor (en observación, sin forzar). Repo: leyó la URL directa y citó la frase literalmente exacta. Especialidad: contraste y juez de textos cortos; hereda el asiento de Mistral.
- MINIMAX — Conexión: web (su plataforma de agente); su API nace con saldo $0, no es vía gratuita. Crédito: créditos de registro diario (400/día; 1.000 los días 4 y 7; vencen a los 30 días). Fallas: depende del registro diario; el modelo votado (M2) ya no existe, el asiento corre con su sucesor M3.1-Flash. Repo: leyó la URL y citó frase y línea exactas. Especialidad: árbitro de artículos; hereda el asiento de Grok.
- MISTRAL — Conexión: web. Crédito: tope de mensajes alcanzado tras ~7 envíos; renovación ~5 h después. Fallas: límite recurrente (su distribución se completó, pero los pasos finales quedaron bloqueados por el mismo tope). Repo: lee URL cuando su límite lo permite. Especialidad: textos cortos y juez de textos cortos, en tandas cortas.
- GROK — Conexión: web. Crédito: límite del plan gratuito alcanzado antes de empezar la jornada del 2026-11-30, sin fecha de restablecimiento. Fallas: bloqueo por límite vigente. Repo: sin lectura verificada en la última ronda. Especialidad: árbitro de artículos; veredictos sólidos, aritmética y evidencia débiles (contrastar siempre).
- KIMI — Conexión: web. Crédito: plan gratuito con congestión continua. Fallas: 4 episodios en un día — 12 envíos rebotados, distribución detenida en 14/17, prueba de lectura del repo rebotada 6 veces, excusa recurrente «demasiada gente conversando». Repo: lectura no verificada por congestión. Especialidad: síntesis y contexto largo, cuando responde.
- COPILOT — Conexión: web, inscrito con sesión guardada. Crédito: plan gratuito. Fallas: 0 envíos logrados — la verificación humana de un tercero bloquea todo intento automático; el dueño ordenó no forzarlo. Repo: sin lectura posible hoy. Especialidad: ninguna activa; sus modelos son de la familia de ChatGPT (no cuenta como familia independiente).

## Qué se pide a cada IA

1. Nivel (1, 2 o 3) para cada uno de los 14 asientos, con una razón de una línea por asiento basada SOLO en la ficha.
2. Titular por especialidad (investigación · auditoría adversarial · arbitraje · código/razonamiento · síntesis/contexto largo · textos cortos · referencia de skills), nombrando también las 2 contingencias por especialidad.
3. Un desacuerdo declarado: el asiento cuya ficha crean mal nivelada en la práctica y por qué.

Formato de respuesta: esquema compacto. Primero la cita de la FRASE-VERIFICACION de este expediente (prueba de lectura), después las dos listas y el desacuerdo. Cierre con su nivel de confianza (0-100).
