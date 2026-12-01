# Acta — Evaluación de niveles del board (2026-12-01) · PARCIAL, ronda en curso

Expediente: `expedientes/consulta-niveles-board-2026-12-01.md` (publicado y verificado por el barrido el 2026-12-01 01:03 PT).
Nota de cita: la URL cruda fijada a commit no pudo construirse en esta corrida (la API de commits y la página del archivo devolvieron error de lectura); se trabajó con la URL cruda de la rama `main`, cuyo contenido coincide con el verificado por el barrido al subir el expediente.

## Votos recibidos (1)

### Cohere — por API (command-a-03-2025), con cita exacta de la FRASE-VERIFICACION

| Asiento | Nivel |
|---|---|
| GEMINI | 2 |
| CHATGPT | 2 |
| DEEPSEEK | 1 |
| QWEN | 1 |
| CLAUDE | 2 |
| NOTEBOOKLM | 2 |
| PERPLEXITY | 2 |
| COHERE | 1 |
| GLM | 2 |
| MINIMAX | 2 |
| MISTRAL | 3 |
| GROK | 3 |
| KIMI | 3 |
| COPILOT | 3 |

Titulares que propone: Investigación QWEN (contingencias GEMINI, DEEPSEEK) · Auditoría adversarial CHATGPT (GEMINI, CLAUDE) · Arbitraje CLAUDE (MINIMAX, GLM) · Código/razonamiento DEEPSEEK (COHERE, QWEN) · Síntesis/contexto largo KIMI (NOTEBOOKLM, PERPLEXITY) · Textos cortos GLM (MISTRAL, QWEN) · Referencia de skills NOTEBOOKLM (PERPLEXITY, GEMINI).
Desacuerdo declarado de Cohere: GLM debería ser Nivel 1, no 2 — su congestión inicial es observacional, no recurrente, y su lectura del repo es exacta.
Confianza declarada: 95.
Respuesta íntegra: `respuestas/niveles-cohere-2026-12-01.md`.

## Nivel resultante por convergencia

PENDIENTE: con un solo voto no hay convergencia. La tabla resultante se asienta cuando entren los votos de navegador.

## Asientos sin voto y su causa

- GLM — su único intento por API no devolvió respuesta (tiempo de espera agotado; segundo incidente de disponibilidad de su API en la jornada, tras el 429/1305 del alta). Sin reintento en caliente. Cobertura prevista: su web (chat.z.ai) en tarea de navegador, pendiente de delegación. Registro: `respuestas/niveles-glm-2026-12-01.md`.
- COPILOT — invitado, canal inoperante: 0 envíos logrados por la verificación humana de un tercero; el dueño ordenó no forzarlo. No se intentó.
- GEMINI · CHATGPT · CLAUDE · DEEPSEEK · QWEN · NOTEBOOKLM · MINIMAX · MISTRAL — su vía es tarea de navegador (URL del expediente + instrucción breve; a NotebookLM se le agrega el expediente como fuente). Pendientes de delegación al agente con navegador.
- PERPLEXITY — excepción vigente: recibe el TEXTO completo del expediente pegado en su sesión web. Pendiente de delegación al agente con navegador.
- KIMI — un intento por su web; si rebota por congestión queda «sin voto por congestión», sin forzar. Pendiente de delegación al agente con navegador.
- GROK — un intento por su web; si sigue bloqueado por su límite queda «sin voto por límite», sin forzar. Pendiente de delegación al agente con navegador.
