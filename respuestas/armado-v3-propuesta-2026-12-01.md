# Armado v3 — propuesta (2026-12-01)

**Estado: APROBADO por Sergio el 2026-12-01 15:41 PT («Apruebo: aplica el armado v3») y APLICADO el mismo día en la skill `board_cinco_principales` («Armado vigente — v3»), en la matriz del gestor y en `flujo-roles-board-v1.md`.**

Base: el bloque «Decisiones de Sergio para el armado v3» de la skill `board_cinco_principales` (decisiones del 2026-12-01 tras el análisis del mini board, 3/3 aprobar con observaciones) + las correcciones consolidadas de la ronda (`acta-mini-board-diseno-cinco-2026-12-01.md`) + los puntajes corregidos (MiniMax 8,13 tras la corrección de su factor Conexión).

## La doble lógica, declarada

La **función** nombra a las cinco principales (producción, auditoría, arbitraje, razonamiento/código, frente API). El **puntaje** ordena los reemplazos dentro de cada cadena y la cobertura cruzada. Cuando puntaje y especialidad difieren por menos de la histéresis (0,30), manda la especialidad acreditada, y la razón queda escrita en la cadena.

## Puntajes vigentes (2026-12-01, corregidos)

| IA | Puntaje | Nivel |
|---|---|---|
| DeepSeek | 9,03 | 1 |
| Gemini | 8,95 | 1 |
| Qwen | 8,62 | 1 |
| Muse | 8,52 | 1 |
| MiniMax | 8,13 | 1 |
| ChatGPT | 7,72 | 2 |
| Cohere | 7,62 | 2 |
| NotebookLM | 7,17 | 2 — solo biblioteca, no es asiento de cadena |
| Perplexity | 7,08 | 2 — sin persistencia: en trabajo de continuidad se trata como fondo |
| Claude | 6,50 | 2 |
| Mistral | 5,85 | 3 |
| Grok | 4,12 | 3 |

Groq entra a la cadena 5 por decisión expresa de Sergio como relevo API $0; **su verificación de seis puntos y su puntaje se ejecutan antes de su primera operación como relevo** (la skill exige la verificación para todo asiento de cadena; hasta entonces opera bajo la autoridad de la decisión, no de un puntaje).

## Las cinco cadenas v3

| # | Principal (función) | Nivel 1 | Nivel 2 | Razón del orden |
|---|---|---|---|---|
| 1 | **Gemini** — producción general | DeepSeek (9,03) | Qwen (8,62) | Sin cambio: puntaje y especialidad coinciden. |
| 2 | **ChatGPT** — auditoría adversarial | Gemini (8,95) | DeepSeek (9,03) | Gemini es el sustituto acreditado de la auditoría en la casa (respaldo permanente de ChatGPT) y la diferencia con DeepSeek (0,08) está dentro de la histéresis: manda la especialidad. **Muse sale de esta cadena** (corrección de independencia: sustituye en ejecución, jamás certifica; fuera de la cadena de auditoría cuando la pieza es de Jarvis). Claude queda para arbitrajes puntuales por cobertura, solo sobre piezas que no sean de Jarvis ni de Muse. |
| 3 | **Claude** — árbitro final de diseño | Gemini (8,95) | ChatGPT (7,72) | El orden por puntaje (el v1 traía ChatGPT primero). DeepSeek no entra aquí: ya carga las cadenas 1 y 2 (ver concentración). |
| 4 | **DeepSeek** — razonamiento y código | Qwen (8,62) | Muse (8,52) | Orden por puntaje; es cadena de ejecución, no de arbitraje — Muse sustituye sin certificar (toda certificación de su trabajo va a otra familia). MiniMax pasa al pool. |
| 5 | **Cohere** — frente por API | **Groq** (relevo API $0, decisión de Sergio) | Muse (8,52) | Groq releva la RUTA automatizada por API con uso restringido (votos y consultas cortas que suman; prohibido para bloques pesados). MiniMax NO reemplaza la ruta API: encabeza el pool para el trabajo de volumen de esta cadena. Muse es la otra conexión de clase API. |

## Cobertura cruzada

- **Precedencia inequívoca:** nivel 1 → nivel 2 → cobertura cruzada → Sergio. La cobertura elige a la disponible con el puntaje más alto que acredite la especialidad necesaria, venga de la cadena que venga; el pool es **preferente, no exclusivo**.
- **Pool por puntaje:** MiniMax 8,13 · Perplexity 7,08 · Claude 6,50 (con los límites de independencia) · Mistral 5,85 · Grok 4,12 (cuando su bloqueo se levante). NotebookLM: solo biblioteca.
- **Independencia:** ninguna familia se juzga a sí misma; Muse jamás certifica producción propia ni del Jarvis director.
- **Concentración y cascada:** Gemini y DeepSeek cargan tres roles cada uno. Si Gemini cae: la cadena 1 desciende a DeepSeek, y las cadenas 2 y 3 descienden a su nivel 2 en la misma corrida; si DeepSeek también cae, la cobertura se sirve del pool por puntaje. Ninguna caída espera a la siguiente.
- **Autoridad provisional:** toda IA nueva entra con puntaje, nivel y lugar desde el primer día; no entra en cadenas de arbitraje (2 y 3) hasta completar las piezas de prueba que fije el frente. En producción y cobertura opera según su puntaje.
- **Protección de cuota:** las conexiones valiosas con cuota escasa (la API gratuita de Cohere, Groq) se reservan para funciones que suman — votos y consultas cortas —; lo pesado va por repo o por cuota amplia.

## Reglas que el v3 deja operando

- Metodología de puntajes publicada: el libro mayor por factor (anexo del acta de propuesta de niveles) y el registro fechado del gestor son la fuente; la normalización por factor y la confiabilidad como fallas sobre tareas expuestas, con clases de falla (aislada, repetida, crítica), quedan como la mecánica declarada de la skill.
- **Histéresis quincenal ≥ 0,30:** en la reevaluación, una cadena solo se reordena si la diferencia de puntaje supera 0,30; diferencias menores no mueven asientos.
- **Sonda del tope de Claude:** se cierra antes del 2026-12-14; hasta entonces su factor Tope se puntúa conservador.
- Cada descenso de cadena se registra en la matriz con fecha y causa.
- Fuera de toda cadena: Copilot y GLM (bajas del 2026-12-01). El asiento de Kimi sigue vacante hasta que una candidata pase los seis puntos.

## Qué cambia contra el armado vigente (v1)

1. Cadena 2: Claude sale; Gemini sube a nivel 1 y DeepSeek entra de nivel 2.
2. Cadena 3: el orden se invierte por puntaje — Gemini nivel 1, ChatGPT nivel 2.
3. Cadena 4: MiniMax sale del nivel 2; entra Muse.
4. Cadena 5: Groq entra de nivel 1 (nuevo, por decisión); Muse de nivel 2; MiniMax pasa a encabezar el pool y Mistral sale de la cadena.
5. La cobertura queda con precedencia y pool ordenados por puntaje (antes: lista sin orden).
6. Entran como reglas escritas: la doble lógica, la independencia de Muse, la autoridad provisional, la histéresis y la cascada por concentración.

## Al aprobarse

Se reemplaza el armado en la skill `board_cinco_principales`, en la matriz del gestor y en `flujo-roles-board-v1.md` en el mismo acto, y se distribuye SOLO la skill modificada (`board_cinco_principales`) por el proceso óptimo — nunca el paquete entero.
