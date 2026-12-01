# Acta — Mini board: análisis del diseño de cinco principales (2026-12-01)

Orden de Sergio (llamada, chat principal, 2026-12-01 15:18 PT): el mini board analiza el diseño completo del board de cinco principales; el resultado se le presenta antes de aplicar el armado.

## Votos — 3/3 APROBAR CON OBSERVACIONES

- **Muse** (miembro): diseño sólido y autocorregible. Observaciones: doble lógica no declarada (función vs puntaje); concentración de Gemini y Muse en tres cadenas cada uno; Muse en N1 con la confiabilidad más baja de la banda (6,0), empujado por cuota y conexión de la casa — propone piso de confiabilidad; cadena 3 con dos reglas; evidencia blanda (tope de Claude provisional, inteligencia de Grok sin verificar).
- **Gemini** (miembro): contradicciones con normas del corpus — Muse en la cadena de auditoría sobre piezas de Jarvis; cadena 5 sin relevos API (MiniMax no tiene API gratuita); pool inconsistente (omite a Qwen, duplica a Claude); discrepancia factual sobre MiniMax (ver verificaciones); ingreso inmediato sin prueba de criterio (propone autoridad provisional); volatilidad quincenal sin histéresis (≥0,30). Propone cadenas 2 y 3 reequilibradas con DeepSeek y relevos API $0 (Groq, Cloudflare Workers AI, OpenRouter :free) para la cadena 5.
- **ChatGPT** (miembro; votó en conversación nueva — la suya, «Auditoría adversarial Jarvis (3)», tenía la ventana de contexto llena): aprueba estructura, funciones y pesos sin cambios. Pide: Muse puede sustituir pero nunca certificar su propio trabajo; precedencia N1 → N2 → cobertura por puntaje entre quienes acrediten la especialidad → Sergio; pool preferente, no exclusivo; normalización documentada de los factores; confiabilidad con denominador (fallas/tareas) y clases de falla; trazabilidad de cada cambio. Cierre: «el puntaje determina quién merece prioridad; la especialidad determina quién puede intervenir; la independencia determina quién puede juzgar».

## Verificaciones del gestor (con evidencia de la casa)

- (a) MiniMax SÍ leyó el repo: acta de distribución del 2026-12-01 — piezas 10–16 y pasos 3–5 acusados «vía lectura del repo» (13:21 y 13:24 PT) en su sesión de MiniMax Code; acta del aviso de skills — confirmado con anclas exactas por la misma vía. El libro mayor («solo texto pegado») estaba incompleto. Matiz: la lectura ocurrió en su entorno de agente, no en su chat web común.
- (b) Cohere no tiene «una sola llamada probada»: cerró por API la distribución de 20 piezas y dos llamadas de skills el 2026-12-01, todas verificadas. (Desmiente un subpunto de Gemini, que trabajó con el resumen.)
- (c) La baja de GLM sí tiene trazabilidad completa: orden de Sergio (2026-12-01 15:02 PT), evidencia y registro en el gestor, MEMORY.md y el repo. (Desmiente el punto 5 de Gemini, por la misma causa.)
- (d) El libro mayor completo por factor sí existe (acta de la propuesta) y los totales se verificaron por script; falta publicarlo en el repo.

## Evaluación del director — cierre de la ronda

**Fallo sobre MiniMax:** Conexión 4 → 7 (valor de todo lector de repo verificado). Nuevo total: 7,83 + 0,30 = **8,13 → Nivel 1**. Ninguna cadena del v2 se mueve (en la 5 sigue N2 tras Muse 8,52; en la 4 no desplaza a Muse); pasa a encabezar el pool de cobertura. Las principales se nombran por función: su banda sube sin cambiarle el rol.

**Correcciones consolidadas (base del armado v3):**
1. Independencia de Muse: puede sustituir, jamás certificar su propio trabajo; fuera de la cadena 2 cuando la pieza es de Jarvis. (3/3 en sustancia.)
2. Doble lógica declarada en la skill: la función nombra a las principales; el puntaje ordena reemplazos y cobertura.
3. Precedencia de cobertura: N1 → N2 → cobertura por puntaje entre quienes acrediten la especialidad (elegibilidad) → Sergio; pool preferente, no exclusivo.
4. Cadena 5: el N2 MiniMax no reemplaza la ruta API de Cohere; evaluar relevos API $0 verificados (Groq, Cloudflare Workers AI, OpenRouter :free).
5. Metodología de puntajes documentada: normalización por factor, confiabilidad como fallas/tareas con clases de falla, subpuntajes publicados en el repo.
6. Concentración e histéresis: tope de carga por IA o cascada explícita ante la caída de Gemini; diferencia mínima (≥0,30 sugerida) para que la reevaluación quincenal mueva una cadena.
7. Ingreso con autoridad provisional en arbitraje (solo Gemini): puntaje y plaza inmediatos, cadenas 2 y 3 solo tras piezas de prueba — **a decisión de Sergio** (tensiona su orden de ingreso inmediato).
8. Evidencia blanda: cerrar la sonda del tope por mensaje de Claude antes del 2026-12-14; la inteligencia de Grok queda marcada como de clase, sin verificar.

**Recomendación a Sergio:** aprobar el diseño (estructura, escala, bandas, reevaluación quincenal) con las correcciones 1–6 y 8 como base de un armado v3, incluido el puntaje corregido de MiniMax (8,13, N1). Para su decisión expresa: la corrección 7 y si la cadena 5 suma un relevo API $0 verificado. **El armado v2 no se aplica tal como está.**
