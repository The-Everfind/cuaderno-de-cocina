# Acta de cierre — Ronda del board: auditoría de bloqueo «sesión web de respaldo de la cuenta TBP en Buffer» (2026-12-01)

Expediente: expedientes/auditoria-bloqueo-sesion-buffer-tbp-2026-12-01.md
URL fijada: https://raw.githubusercontent.com/The-Everfind/cuaderno-de-cocina/c1bb3b81e1a092f3eab7f13210d461d7f35d8401/expedientes/auditoria-bloqueo-sesion-buffer-tbp-2026-12-01.md
SHA del HEAD obtenido por la API pública de GitHub: c1bb3b81e1a092f3eab7f13210d461d7f35d8401 (sin desviación)
FRASE-VERIFICACION: El llenado entrega el login del permiso más reciente, no el que se pide — el respaldo web de la cuenta de la revista se decide sin gesto nuevo.
Alcance: esta ronda solo dictamina; no se ejecutó ninguna alternativa. La adopción corresponde al frente de LinkedIn. Sergio fuera del flujo.

## Cobertura
Votaron 9: Cohere (API), Gemini, ChatGPT, Claude, DeepSeek, Qwen, GLM (web chat.z.ai, tras 429/1305 en su único intento por API), NotebookLM, Perplexity (texto completo pegado).
Sin voto 5: MiniMax, Mistral, Kimi, Grok, Copilot (ver sección final).

## Dictamen convergente por alternativa

### A) Restauración con account_hint — NO IDÓNEA para ejecutar hoy; idónea solo como pieza estacionada dentro de D
- Gemini: NO IDÓNEA · ChatGPT: NO IDÓNEA hoy · Claude: NO IDÓNEA hoy / idónea estacionada · DeepSeek: NO IDÓNEA hoy · Qwen: IDÓNEA CON AJUSTES (ajuste: quedar estrictamente estacionada, no ejecutada) · GLM: NO IDÓNEA hoy aislada · NotebookLM: NO IDÓNEA inmediata · Perplexity: NO IDÓNEA hoy · Cohere: IDÓNEA (voto divergente: afirma que no requiere autorización nueva, lo que contradice la evidencia y la restricción del expediente; se registra tal cual en su archivo y no altera la convergencia).
Motivo convergente: exige una tarjeta de autorización nueva que nombre el login TBP y la orden de hoy («no me pidan permisos») prohíbe pedirla; el hint por sí solo no está probado como remedio del llenado.

### B) Transferencia de sesión — NO IDÓNEA (unánime, 9/9)
Sin sesión viva de la cuenta en ningún perfil no hay nada que copiar. Cerrada para constancia.

### C) Diseño compensatorio sin gesto — IDÓNEA CON AJUSTES (8/9; Qwen: IDÓNEA sin ajustes; Cohere: IDÓNEA CON AJUSTES)
Ajustes propuestos (convergentes):
1. Disparador corregido: la restauración de fondo se dispara SOLO con una autorización que nombre el login de TBP — no «por cualquier motivo» (Gemini, Claude, GLM, Perplexity, ChatGPT en su condición de D). Autorizar otra cuenta entrega esa otra cuenta y la puerta detiene el intento.
2. Guardián con estados explícitos: API sana = publicación normal; API caída = pieza encolada, slot ABIERTO y aviso de escalación; el aviso no equivale a publicación ni cierra el slot; sin intentos de login web (ChatGPT, Gemini: bandera de respaldo web TBP inactivo).
3. Umbral y re-escalación definidos: número de fallos/tiempo de caída y plazo/destinatario del aviso; re-escalación si pasan N días sin restauración, para que la tarea de fondo no se degrade en bloqueo silencioso (Claude, DeepSeek, GLM, Perplexity).
4. Salud de la API vigilada: chequeo de validez del token/API de TBP, pues sin sesión web la API es la única vía (Gemini-E, Perplexity).

### D) C + A estacionada — RECOMENDADA HOY (unánime entre votantes)
- Gemini: IDÓNEA CON AJUSTES (86) · ChatGPT: IDÓNEA, adoptar D + controles de E (97) · Claude: IDÓNEA CON AJUSTES (75) · DeepSeek: IDÓNEA (88) · Qwen: IDÓNEA (95) · GLM: IDÓNEA CON AJUSTES (88) · NotebookLM: IDÓNEA (95) · Perplexity: IDÓNEA CON AJUSTES (78) · Cohere: IDÓNEA (90)
Ajuste convergente que condiciona la adopción: reemplazar el disparador «primer momento en que el dueño autorice cualquier ingreso» por «cuando la autorización nombre la entrada de login de TBP», con verificación de identidad previa (la credencial entregada debe ser la de TBP, puerta de cuenta activa, abortar y limpiar si resuelve a otra cuenta) y sin que el agente presente tarjeta por iniciativa propia.

## Alternativas E planteadas y su evaluación
- Gemini: retiro definitivo del respaldo web y redundancia sobre la API (chequeo diario de token, reintentos espaciados, escalación con paquete listo). Costo bajo, riesgo medio si cae solo la API, sin gesto. Evaluación: útil como refuerzo de C, no sustituye la restauración futura de A.
- ChatGPT: protocolo API-first formalizado con verificación de identidad. Costo bajo hoy, gesto futuro sí. Evaluación: coincide con el ajuste convergente de D; se incorpora como control de D.
- Claude: tarjeta TBP agendada como punto de la auditoría semanal del lunes. Costo una tarjeta en sesión ya agendada, riesgo bajo, gesto sí pero fuera de hoy. Evaluación: vía de cierre plausible si el disparador orgánico no ocurre; su adopción excede esta ronda (la decide el frente de LinkedIn, sin pedir nada hoy).
- DeepSeek: D + runbook mínimo de contingencia. Costo casi nulo, riesgo bajo, sin gesto hoy. Evaluación: complemento documental de D.
- Qwen: limpieza forzada de cookies del perfil para forzar selección desde cero. Costo bajo, riesgo medio, gesto SÍ hoy — contradice la orden vigente; no se recomienda.
- GLM: D + reloj de 7 días / degradación de API → una escalación consolidada única. Costo bajo, riesgo bajo, gesto solo si se cruza el umbral. Evaluación: acota la ventana indefinida de D; ajuste candidato para el frente.
- NotebookLM: contingencia solo-API con reintentos exponenciales y refresco de credenciales. Costo menor, riesgo ante revocación total, sin gesto. Evaluación: refuerzo de C, misma familia que Gemini-E.
- Perplexity: prueba de la tarea de fondo con verificación de identidad antes de restaurar. Costo bajo, riesgo bajo, sin gesto extra. Evaluación: es el ajuste convergente de D, ya incorporado arriba.
- Cohere: no planteó E.

## Recomendación final del board
Adoptar hoy la alternativa D (C + A estacionada) CON el ajuste convergente del disparador: C activa ya (slot ABIERTO + aviso si cae la API, sin intentos web) y A preparada y estacionada, ejecutable solo cuando una autorización nombre el login de TBP, con verificación de identidad previa. Incorporar los controles E de verificación de identidad (ChatGPT/Perplexity) y valorar el reloj de escalación de GLM y el runbook de DeepSeek como refuerzos. Confianzas de los votantes: 75–97 (mediana 88).

## Sin voto, con causa
- MiniMax: sin voto — el envío redirigió a account.minimax.cn y ningún login guardado entra a ese dominio; sin respuesta en el único intento.
- Mistral: sin voto por límite — «You've used your messages for now»; se libera hoy 12:56 PM PT; único intento a las ~03:10 PT.
- Kimi: sin voto — congestión («Too many people are chatting with Kimi…») en el único intento en kimi.ai.
- Grok: sin voto — grok.com devolvió «Your request was blocked.» en el único intento.
- Copilot: sin voto — no se intentó; canal inoperante, orden vigente.
- GLM-API: consta además su 429/1305 en el único intento por API; su voto llegó por su web chat.z.ai.

Archivos de esta ronda: respuestas/bloqueo-tbp-<ia>-2026-12-01.md (cohere, gemini, chatgpt, claude, deepseek, qwen, glm, notebooklm, perplexity, minimax, mistral, kimi, grok, copilot) y esta acta.
