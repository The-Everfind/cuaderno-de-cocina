# DEROGADA — gauntlet_prompt (2026-12-07)

**DEROGADA el 2026-12-07 — fusionada en `arbitro_universal` (tarea 230, Flujo Delta v1.0.0). NO INVOCAR.** Esta copia del repositorio queda solo como registro histórico; el texto original se conserva intacto debajo.

---

# Método Gauntlet: encargo autónomo con árbitro adversarial

Convierte un encargo en un prompt de 4 cajas que se ejecuta en bucle: un Constructor construye y un Árbitro adversarial intenta tumbar el resultado, corrigiendo en rondas hasta superar el listón fijado. Método de Xavier Mitjana («Gauntlet Prompt», video del 2026-11-27, youtu.be/sc6PJpFyrvY), adoptado por orden de Sergio el mismo día.

## Alcance de activación — POR DEFECTO EN TODO (orden de Sergio, 2026-11-27: «Úsalo siempre, para todo»)

- **Todo lo que se entrega pasa por el Árbitro:** ninguna pieza, documento, cifra o respuesta con sustancia sale sin una pasada adversarial contra su listón (la spec, la fuente primaria o el criterio del encargo). La pasada busca el fallo; no confirma que «está bien».
- **Bucle completo de rondas:** en todo encargo de construcción no trivial — webs, documentos con datos, tableros, piezas con spec, delegaciones — se arman las 4 cajas y corre el bucle Constructor/Árbitro con bitácora, sin que Sergio tenga que pedirlo.
- **Pasada rápida:** en respuestas y tareas de un solo paso, las 4 cajas se aplican en forma breve (tarea clara, listón = exactitud contra la fuente) y el Árbitro es una sola pasada de contraste antes de responder. Sin rondas: sería quemar tokens sin beneficio, y el protocolo de optimización de tokens manda sobre la forma, no sobre el principio.
- **No sustituye las compuertas de la casa:** la revisión final de Jarvis contra lo servido sigue vigente; el bucle es el piso, no el techo.
- **Hogar de Self-Audit / Quality Assurance de la casa:** esta skill es donde vive la autoauditoría de resultados — detectar errores, contradicciones y omisiones antes de entregar; la compuerta final sobre el entregable exacto es `deliverable_spec_gate`.

## Las 4 cajas (plantilla — se rellenan las cuatro antes de ejecutar)

- **TAREA (¿qué quieres?):** el encargo concreto: qué es, para quién, qué piezas contiene. Sin ambigüedad: si falta un dato que cambia el resultado, se pregunta antes, no se inventa dentro del bucle.
- **MÉTODO (¿cómo trabaja?):** se escribe literal en el encargo: «Trabaja de forma autónoma, sin detenerte a preguntar a cada paso. Trabaja en loop: planifica, construye, prueba, revisa y corrige, y repite. Usa un árbitro que emplee técnicas adversariales para auditar y criticar el trabajo hecho, y sigue mejorando hasta que el árbitro lo dé por bueno.»
- **LISTÓN (¿qué nivel tiene que alcanzar?):** el criterio de exigencia en forma de lista de requisitos objetivos y verificables, o una referencia concreta («al nivel de esta web», «sin ningún error grave de cálculo»). Un listón vago detiene el bucle antes de arrancar: se concreta primero, porque con listón impreciso el árbitro aprueba demasiado pronto (advertencia del propio autor).
- **ENTREGABLE (¿cuándo está acabado?):** el paquete final exacto y sus requisitos indiscutibles. Prohibidos los prototipos a medias y todo placeholder (texto, cifras o imágenes de relleno): lo que no exista se marca como faltante, nunca se rellena.

## El bucle

- **Roles separados:** el Constructor ejecuta; el Árbitro NO felicita: su trabajo es buscar el fallo — datos sin fuente, cálculos mal, requisitos de la spec sin cumplir, piezas a medias — y devolver la lista de fallos, no una opinión general. El Árbitro recibe la pieza y el listón, NO el razonamiento ni las notas del Constructor: juzga el resultado contra la spec, no la intención (aislamiento del crítico, patrón evaluador-optimizador de Anthropic).
- **Rondas con bitácora:** cada ronda cierra con una línea de registro: fallos hallados → corregidos → pendientes. El bucle termina solo cuando el Árbitro no encuentra ningún fallo contra el listón, o cuando se alcanza el tope de rondas.
- **Tope de rondas y aviso de consumo (adaptación de la casa, no del video):** antes de arrancar se declara el tope (por defecto 3 rondas; más rondas solo con aviso previo a Sergio, por el protocolo de optimización de tokens, cuyo análisis de rutas vive en la skill `token_efficient_flow`). Si el tope se alcanza con fallos abiertos, se entrega lo que hay con los fallos declarados, no se sigue quemando rondas en silencio.
- **Mismo fallo dos rondas seguidas = escalar:** si el Árbitro marca el mismo fallo en dos rondas, el problema está en la instrucción, no en la ejecución: se corta el bucle y se corrige la caja correspondiente (regla del becario: al segundo fallo se arregla el manual, no el resultado).
- **Reintento seguro (idempotencia):** ante un resultado incierto de una acción con efecto (publicar, enviar, pagar, despachar), antes de repetirla se verifica el estado real — si ya surtió efecto, no se repite: el duplicado es un fallo, no un reintento.
- **En código, la prueba del Árbitro es mecánica:** tests y linter corriendo sobre el resultado, no una lectura de que «se ve bien»; la salida real de las pruebas es la evidencia de la ronda.
- **Diagnóstico de fallas (Debugging & Root Cause Analysis):** ante la falla de un motor o servicio se lee el error crudo del proveedor, se identifica la causa y se aplica la solución al alcance antes de reportar (regla de AGENTS.md, no se reimprime aquí); el análisis formal de causa raíz — línea de tiempo, señal temprana ignorada y una regla nueva cableada — vive en el post-mortem obligatorio, regla 17 de la lista maestra.
- **Árbitro externo en piezas críticas (lo recomienda el propio autor):** cuando la pieza lleva el nombre de Sergio o sustenta una decisión, el Árbitro lo corre un modelo distinto del Constructor (en la casa: Gemini audita, por su rol de auditor; si está agotado o sin cuota, otro motor del panel hace de Árbitro y el relevo queda anotado — precedente del 2026-11-27: Groq cubrió la corrida del board) y Jarvis verifica además contra la fuente primaria. El bucle interno no sustituye esa verificación.
- **COMPUERTA DE PAQUETES (2026-12-04, estándar firmado del board de prompts):** todo encargo a otra IA desde esta skill pasa antes por ~/workspace/contexto-completo-prompts/validar_paquete.py; sin paquete válido, no hay despacho. El estándar íntegro vive SOLO en su sede única, la skill contexto_completo_prompts: esta línea es puntero y regla breve, no el texto. **DUPLICACIÓN_AUTORIZADA_MOTIVADA (L-10, 2026-12-04): autorizada solo para esta cita corta; el bloque completo vive únicamente en su sede, la skill `contexto_completo_prompts`.**

## Salida

- La pieza terminada que pasó el bucle, entregada por la vía de siempre (compuerta de spec incluida).
- Una línea de cierre para Sergio: rondas corridas, fallos graves corregidos en el bucle y qué quedó sin verificar, si algo.
