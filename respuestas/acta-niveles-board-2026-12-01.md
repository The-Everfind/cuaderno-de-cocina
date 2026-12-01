# Acta — Ronda de niveles del board (2026-12-01)

Expediente: consulta-niveles-board-2026-12-01.md (commit fe23c0cf404910e929bcbe85fb2106dfe6090d6a)
FRASE-VERIFICACION: «Los niveles ordenan el uso, no la permanencia — cada asiento se evalúa con su evidencia.»

Votos recibidos: 10 de 13 despachados — Cohere (API, ya publicado), Gemini, ChatGPT, Claude, DeepSeek, Qwen, NotebookLM, MiniMax, GLM web (cobertura de su API sin voto por timeout) y Perplexity (texto pegado, excepción aprobada).
Sin voto: Mistral (límite), Kimi (congestión), Grok (bloqueo del sitio). Copilot no se intentó (canal inoperante, orden de no forzarlo).

## Tabla de niveles por asiento (voto de cada IA y nivel resultante por convergencia)

| Asiento | Cohere | Gemini | ChatGPT | Claude | DeepSeek | Qwen | NotebookLM | MiniMax | GLM web | Perplexity | RESULTANTE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GEMINI | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | **1** (7×1, 3×2) |
| CHATGPT | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **2** (unánime) |
| DEEPSEEK | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | **1** (unánime) |
| QWEN | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | **1** (unánime) |
| CLAUDE | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **2** (unánime) |
| NOTEBOOKLM | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 2 | 1 | **2** (6×2, 4×1) |
| PERPLEXITY | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | **2** (9×2, 1×3) |
| COHERE | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | **1** (9×1, 1×2) — con reserva repetida: ver desacuerdos |
| GLM | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **2** (unánime) |
| MINIMAX | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | **2** (unánime) |
| MISTRAL | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 2 | **2** (6×2, 4×3) — dividido |
| GROK | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3** (unánime) |
| KIMI | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3** (unánime) |
| COPILOT | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3** (unánime) |

## Titulares y contingencias por especialidad — resultantes por convergencia

| Especialidad | Titular | Contingencia 1 | Contingencia 2 |
|---|---|---|---|
| Investigación | GEMINI | QWEN | PERPLEXITY |
| Auditoría adversarial | CHATGPT | GEMINI | DEEPSEEK |
| Arbitraje | CLAUDE | MINIMAX | GEMINI |
| Código / razonamiento | DEEPSEEK | QWEN | GLM |
| Síntesis / contexto largo | QWEN (operativo; KIMI es la especialidad nominal pero N3) | DEEPSEEK | GEMINI |
| Textos cortos | GLM | MISTRAL | COHERE |
| Referencia de skills | NOTEBOOKLM | QWEN | DEEPSEEK |

## Desacuerdos declarados

- Cohere (Gemini, Claude, NotebookLM, GLM web): su N1 es frágil en la práctica — llave de prueba de 1.000 llamadas/mes (~33/día), web que no abre URL y (Claude) posible restricción de términos de prueba a uso no productivo por verificar; en la práctica operaría como N2 / titular provisional.
- Perplexity: Cohere en N2 por cuota corta frente a su propio volumen sin tope en N2.
- ChatGPT: MiniMax merecería N1 mientras sus créditos diarios estén disponibles.
- DeepSeek y Cohere: GLM rendiría como N1; su único 429 fue congestión puntual en observación, no fricción estructural.
- Qwen: Kimi en N3 deja síntesis/contexto largo sin titular operativo; debería mantenerse en N2 por cobertura funcional.
- MiniMax y Perplexity: Gemini en la práctica es N2 — sin API gratuita usable y con cortes en respuestas largas (Perplexity: queda fuera de flujos automáticos).
- Claude (adicional): conflicto regla 4/5 en su autoevaluación; NotebookLM y Gemini comparten familia Google y no pueden ser titular+contingencia en la misma fila; concentración de puestos en Gemini/Qwen/DeepSeek.

## Sin voto, con causa

- MISTRAL — sin voto por límite: un intento (01:41 PT); Le Chat mostró «You've used your messages for now», desbloqueo anunciado a las 12:56 PM. Archivo: niveles-mistral-2026-12-01.md
- KIMI — sin voto por congestión: un intento (01:50 PT); kimi.ai devolvió «Too many people are chatting with Kimi» y redirigió a portada sin respuesta. Archivo: niveles-kimi-2026-12-01.md
- GROK — sin voto por bloqueo: un intento (01:51 PT); grok.com cargó solo «Your request was blocked» (bot wall), sin chat ni inicio de sesión; su límite no pudo comprobarse. Archivo: niveles-grok-2026-12-01.md
- GLM por API — sin voto previo por timeout (registrado en el cuerpo de la ronda); cubierto por GLM web en esta pata.
- COPILOT — no intentado: canal inoperante, orden de no forzarlo.

## Confianzas declaradas

Cohere 95 · Qwen 95 · NotebookLM 95 · ChatGPT 88 · MiniMax 87 · GLM web 86 · Gemini 85 · DeepSeek 78 · Perplexity 72 · Claude 70

Cierre de la pata de navegador: 2026-12-01, despachos entre 01:16 y 01:52 PT, ritmo anti-límite respetado (un intento en Mistral/Kimi/Grok, sin reintentos en caliente).
