# Acta — Ronda «Solución definitiva: amplificación del perfil personal» (2026-12-01)

Pata de navegador ejecutada el 2026-12-01 (01:20–01:33 PT). Paquete: expediente + cinco adendas, URLs crudas fijadas al commit `6c58aa26cf6f6acefce610009cdb293fa2930994`. Cada IA recibió el paquete en chat nuevo; Perplexity por su excepción de texto pegado; NotebookLM con las 6 piezas como fuentes nuevas de su cuaderno (33 → 39 fuentes).

## Marco de decisión (fijado, no se reabre)

Sergio aprobó construir la **Alternativa 2**: publicación por la API de Buffer, llave personal postsWrite por cuenta, **tres conectores separados**, **sin sesión web en la ruta de publicación**, **puerta de cuenta en el programa con verificación de `account { email }`**, orden de construcción 1-4, 2FA de complemento; **gesto único = crear y pegar cada llave en su página segura**. La construcción la ejecuta el frente de LinkedIn; esta ronda solo recoge veredictos y los **contrasta** contra la Alternativa 2.

## Quién respondió a cada alcance

| IA | (a)-(d) | (a')-(c') | Adenda 2 (opciones) | Adenda 3 (barrido) | Adendas 4-5 (intervención) | Confianza |
|---|---|---|---|---|---|---|
| Gemini | Sí | Sí | Sí | Sí (6 alternativas) | Sí | 82 |
| ChatGPT | Sí* | Sí* | Sí | Sí (8 alternativas) | Sí | 82 (final, tras revisión adversarial; antes 94) |
| Claude | Sí | Sí | Sí | Sí (A1-A7) | Sí | 70 |
| DeepSeek | Sí | Sí | Sí | Sí (6 alternativas) | Sí | 88 |
| Qwen | Sí | Sí | Sí | Sí (3 alternativas) | Sí | 95 |
| GLM (web) | Sí | Sí | Sí | Sí (6 alternativas) | Sí | 88 |
| NotebookLM | Sí | Sí | Sí | Sí (3 alternativas) | Sí | 98 |
| Perplexity | Sí | Parcial (plegado en (a)-(c) y el barrido) | Sí | Sí (7 alternativas) | Sí (formato adenda 5) | 72 |
| Cohere (API, previo) | **INVÁLIDO** | Sí | Sí | Sí | Sí (adenda 4: 90 · adenda 5: 95) | 85-95 por pieza |

\* ChatGPT: su voto sustantivo es completo, pero las FRASE-VERIFICACION que atribuyó al expediente y a las adendas 1 y 2 en su primera votación **no coinciden con las frases reales** (paráfrasis presentadas como citas), y la de la adenda 3 también difiere; solo las de las adendas 4 y 5 coinciden literalmente. Su prueba de lectura inicial queda marcada **no verificada** en esas tres citas (mismo patrón por el que el voto (a)-(d) de Cohere fue inválido, aunque en Cohere la fabricación fue total en ese alcance).

**Cohere — constancia previa:** votó los complementos por API con texto pegado (`amplificacion-cohere-adendas-2026-12-01.md`, `amplificacion-cohere-adenda4-2026-12-01.md`, `amplificacion-cohere-adenda5-2026-12-01.md`, ya en el repo). Su voto **(a)-(d) fue INVÁLIDO por citar frases fabricadas — no cuenta en (a)-(d)**. Sus votos de (a')-(c'), evaluación de opciones, barrido y adendas 4-5 sí cuentan: recomienda publicación por API con credenciales por cuenta (elimina la causa raíz), con perfiles dedicados + scripts como contingencia.

## Convergencia por pregunta

**(a) Sesión viva y verificable** — Convergencia total (8/8 votos válidos): no se «mantiene viva» la sesión de navegador; se **saca la publicación del navegador**. La sesión deja de ser infraestructura de publicación (Gemini: «intentar mantener viva una sesión de navegador para siempre es una premisa frágil»; Claude: «sin sesión, no hay sesión que muera»). GLM añade como medida única complementaria retirar la entrada de la bóveda para buffer.com, para que el relleno de contingencia nazca del gestor por cuenta.

**(b) Ruta inmune al multicuenta, puerta intacta** — Convergencia total (8/8): **API de Buffer con llave por cuenta**; la puerta de cuenta pasa de lectura de pantalla a **verificación determinista en código**: identidad de la llave (`account { id, email }`, organizationId/channelId) contra la cuenta esperada antes de cada envío; cualquier discrepancia aborta sin publicar.

**(c) Verificación previa al primer slot** — Convergencia total (8/8): **preflight automático que corre Jarvis/el programa** (30-60 min antes del primer slot; NotebookLM propone cron 06:00 PT), de solo lectura, con alerta inmediata si algo falla. El dueño no la corre.

**(d) Recuperación automática en la misma corrida** — Convergencia (8/8) con un matiz honesto compartido: reintentos acotados con espera creciente e **idempotencia** (máx. 3 en Gemini/Claude/DeepSeek/ChatGPT); si el fallo es de autorización (401, llave revocada, canal desconectado), **no hay recuperación automática honesta**: el programa detiene, deja el slot abierto, retiene el texto certificado y alerta en el minuto (Claude y GLM lo declaran expresamente; el guardián de ausencia a +15 min con doble permalink sigue como red).

**(a') Contenedor por cuenta** — Convergencia total (8/8 + Cohere): tres contenedores aislados **fuera del navegador y fuera de la bóveda única**: una llave/variable por cuenta (personal · TBP · ABP) con mapa fijo llave → organización/canal. Los perfiles de navegador aislados quedan solo como contingencia.

**(b') Identidad previa a publicar** — Convergencia total (8/8 + Cohere): doble candado en código — alias objetivo declarado + coincidencia exacta de identidad de la llave (email/organización/canal) — aborta ante cualquier desvío. Publicar en la cuenta equivocada exigiría dos fallas independientes (GLM).

**(c') Chequeo diario de las tres** — Convergencia total (8/8 + Cohere): el mismo preflight en bucle sobre las tres cuentas, corrido por el sistema, con reporte de estado por cuenta.

## Evaluación de opciones (adenda 2) — convergencia

Las cuatro opciones de la adenda salen igual en todos los votos válidos:

1. **Guardián de sesiones (heartbeat + alerta):** construible hoy, $0, gesto único ninguno — **solo detecta**; descalificado como principal (adendas 4-5: el rescate seguiría cayendo en el dueño o en la restauración frágil).
2. **Verificación previa al primer slot:** construible, $0 — **solo detecta**; vale como módulo dentro de la ruta API, no como solución.
3. **Publicación por API con credenciales separadas por cuenta:** construible hoy, $0, gesto único = generar/entregar la llave por cuenta — **elimina la causa raíz**. Es la recomendada por los 9 votos válidos (incluido Cohere, 85).
4. **Otras arquitecturas** (perfiles aislados con automatización de navegador, contenedores sin API): mitigan el cruce pero **no eliminan** la muerte de sesión ni su restauración; quedan como contingencia.

## Barrido de alternativas (adenda 3) — sección central, ordenada, con intervención (formato corregido de la adenda 5)

Consolidación de los barridos de Gemini (6), ChatGPT (8), Claude (A1-A7), DeepSeek (6), Qwen (3), GLM (6), NotebookLM (3), Perplexity (7) y Cohere (4). Orden por convergencia del board:

| # | Alternativa | Qué elimina / qué NO | Costo | Riesgo | única inicial: <gesto> · recurrente: ninguna |
|---|---|---|---|---|---|
| 1 | **Programa propio sobre la API de Buffer, llave por cuenta (PRINCIPAL — 9/9 votos)** | Elimina: sesión muerta, relleno cruzado, pisado de bóveda, ausencia no detectada (con preflight + doble permalink). NO elimina: revocación de llave ni desconexión del canal social dentro de Buffer (se detectan en minutos, no se auto-curan) | $0 | Bajo (canal oficial) | única inicial: crear y entregar la llave postsWrite de cada cuenta (3, una por cuenta) en los ajustes de API de Buffer · recurrente: ninguna |
| 2 | Variante de implementación de la 1: CLI / servidor MCP oficial de Buffer (Claude A4) | Lo mismo que la 1; misma autenticación | $0 | Bajo | única inicial: la misma de la 1 · recurrente: ninguna |
| 3 | Una sola llave de un usuario miembro de las tres organizaciones (Claude A2) | Lo mismo que la 1 con un solo login. NO: una llave abre las tres cuentas; un error de configuración publica en la organización equivocada | Incierto (no confirmado si Free permite invitar) | Medio | única inicial: invitar al usuario desde Settings/Team en dos cuentas, aceptar y generar una llave · recurrente: ninguna |
| 4 | OAuth con scope posts:write y cliente registrado (Claude A3) | Elimina sesión y relleno. NO: agrega rotación de refresh token de un solo uso — reutilizar uno viejo revoca la concesión y exige reautorizar | $0 + servidor de callback | Medio | única inicial: consentir la app en cada cuenta · recurrente: **no garantizada ninguna** → descalificada como principal |
| 5 | Contenedores/perfiles de navegador aislados + guardián (contingencia endurecida) | Elimina el cruce de cookies/relleno (con bóveda limpia, GLM). NO elimina la caducidad de sesión ni la restauración frágil | $0 | Medio-alto (señales de automatización, MFA) | única inicial: iniciar sesión una vez por perfil (y retirar la entrada de bóveda de buffer.com) · recurrente: ninguna en el diseño, **no garantizable** → contingencia, no principal |
| 6 | Consolidar las tres cuentas en una sola cuenta de Buffer (Gemini 4 · GLM 3) | Elimina el choque multicuenta en Buffer. NO elimina la muerte de sesión en modo navegador; punto único de fallo; rompe la separación del 50/50 (GLM) | $0 si ≤3 canales; costo por canal extra no verificado | Medio | única inicial: reconectar los 3 canales en la cuenta única · recurrente: ninguna declarada (riesgo de reconexiones) → descalificada como principal |
| 7 | Orquestador externo / middleware (Make, Zapier, n8n) | Elimina el navegador y la bóveda. NO elimina la desconexión OAuth del integrador; las llaves salen de la casa (GLM); pierde control granular de la puerta | $0 solo en capas gratuitas limitadas; probable suscripción al escalar | Bajo-medio | única inicial: conectar las 3 cuentas en el integrador · recurrente: ninguna (si la llave es permanente) |
| 8 | API nativa de LinkedIn sin Buffer (Gemini 2) | Elimina Buffer. NO elimina la renovación de tokens (60 días; refresh restringido a socios) ni la aprobación de permisos w_member_social / w_organization_social | $0 en licencias; alto en tiempo administrativo | Bajo técnico, alto de cumplimiento | única inicial: crear app en LinkedIn Developers y autorizar OAuth en las 3 cuentas · recurrente: reautorización periódica probable → descalificada como principal |
| 9 | Guardián de sesiones solo / preflight solo sobre navegador | Solo elimina la ceguera (detecta). NO elimina causa alguna | $0 | Bajo-medio | única inicial: ninguna · recurrente: ninguna — pero el rescate recae en el dueño → solo contingencia de monitoreo |
| 10 | Retirar el ingreso de buffer.com de la bóveda, sin API (Claude A6) | Quizá elimina el relleno forzado (no verificado). NO elimina las sesiones que mueren | $0 | Bajo | única inicial: borrar la entrada · recurrente: aprobación en el gestor por restauración → descalificada como principal |
| 11 | Rescate manual del dueño | No elimina nada | $0 en dinero; el dueño como cuello de botella | Bajo para las cuentas | única inicial: ninguna · recurrente: **publicación manual en cada falla** → descalificada (adenda 4); solo emergencia humana |

**Arquitectura recomendada del board (convergencia):** la alternativa 1 — programa propio sobre la Alternativa 2 — con preflight diario de las tres cuentas, puerta de cuenta determinista por identidad de llave, reintentos idempotentes en la misma corrida, captura del permalink para el cierre de doble enlace, y la alternativa 5 como contingencia endurecida declarada. La parte que elimina la causa raíz es la capa API por cuenta: sin sesión y sin relleno en la ruta de publicación, la cadena de falla del 29/30-nov queda sin eslabones.

## Contraste de cada veredicto contra la Alternativa 2 aprobada

- **Gemini (82):** ratifica. La Alternativa 2 define el canal y la autenticación; el programa propio es el motor que la hace operar (puerta dura por organizationId/channelId, preflight, reintentos, permalink). Deja tres verificaciones abiertas: vigencia de la llave postsWrite, soporte de repost nativo en el perfil, y caducidad del vínculo interno Buffer↔LinkedIn.
- **ChatGPT (82 final):** ratifica con endurecimiento. Su revisión adversarial bajó la confianza de 94 a 82 y condiciona la implementación a **diez pruebas de aceptación** (identidades, publicación ×3, renovación sin intervención, reinicio, persistencia atómica del refresh token, sesión inválida, duplicados, permalink, fallo externo, autonomía). Aporta el dato técnico de que la llave de API actúa en nombre del usuario y puede alcanzar todas sus organizaciones — la segregación es de credenciales, no necesariamente de permisos por organización.
- **Claude (70):** coincide en el fondo con una **corrección de vocabulario que el acta registra**: la llave personal de Buffer no lleva scopes (acceso total a su cuenta); `posts:write` es scope de OAuth para clientes registrados, y esa vía OAuth introduce rotación de refresh token de un solo uso con riesgo de reautorización recurrente — por eso su A1 (tres llaves personales) **supera** a la Alternativa 2 si esta se leyera como OAuth. Si «Alternativa 2» significa llave personal por cuenta, coincide plenamente. Huecos que comparte con la Alternativa 2: repost sin soporte confirmado, canal social desconectado, y almacén de secretos por variable fuera de la bóveda por confirmar en el entorno de Jarvis.
- **DeepSeek (88):** la Alternativa 2 es **necesaria pero no suficiente**: la mantiene como núcleo y le suma preflight, heartbeat, reintentos idempotentes y detección de ausencia; mismo gesto único y cero recurrente.
- **Qwen (95):** contraste altamente favorable: la Alternativa 2 es el «qué» y su Alternativa A el «cómo» blindado (gestión de refresh token, puerta por account_id, guardián matutino).
- **GLM web (88):** ratificación expresa, con la misma corrección de vocabulario que Claude: en la documentación oficial el alcance es `posts:write` y la llave es **personal por cuenta** (plan gratis: 5 llaves por cuenta; límites 150 llamadas/15 min y 600/24 h, sobrados). La Alternativa 2 es la capa de transporte dentro del programa; ninguna de las dos mitades cumple sola las adendas 3-5.
- **NotebookLM (98):** convergencia plena: la recomendación «eleva la Alternativa 2 a estándar estructural único», con imposibilidad práctica de publicación cruzada por verificación de profile_id contra constante antes de emitir.
- **Perplexity (72):** coincide y no sustituye: refuerza la Alternativa 2 con puerta de identidad, preflight, recuperación anti-duplicados y doble permalink. Su confianza es condicional: no verificó en documentación vigente que el plan permita la API ni que la llave publique en el perfil personal.
- **Cohere (85-95 por pieza):** su recomendación (API con credenciales por cuenta + verificación) converge con la Alternativa 2; su alcance (a)-(d) no cuenta por invalidez de citas.

**Divergencia real a consolidar:** ninguna IA contradice la Alternativa 2. La única tensión es terminológica y de implementación — llave personal sin scopes (Claude/GLM) vs. lectura OAuth de «postsWrite» (ChatGPT/Qwen) — y dos huecos compartidos: **soporte de repost nativo** en la pata del perfil y **desconexión del canal social dentro de Buffer**, que ninguna ruta por Buffer auto-cura.

## Sin voto, con causa

- **Mistral** — límite de mensajes del plan gratuito alcanzado al enviar (desbloqueo indicado por la plataforma: 12:56 PM del 2026-12-01). Sin reintento, por ritmo anti-límite. Constancia: `amplificacion-mistral-2026-12-01.md`.
- **Grok** — grok.com bloqueado («Your request was blocked.»; la vía x.com/i/grok devolvió 403). El mensaje nunca se envió. Sin voto por límite. Constancia: `amplificacion-grok-2026-12-01.md`.
- **Kimi** — un intento; rebotó por congestión («Too many people are chatting with Kimi»). Sin voto por congestión. Constancia: `amplificacion-kimi-2026-12-01.md`.
- **MiniMax** — la interfaz de agent.minimax.io no cargó el área principal (solo la barra lateral) en todos los intentos, sin mensaje de error ni de límite visible; el mensaje nunca se envió. Constancia: `amplificacion-minimax-2026-12-01.md`.
- **GLM por API** — sin voto previo (429/1305); su voto entró por la vía web en esta pata y sí cuenta.
- **Copilot** — no se intentó (canal inoperante, cierre de Sergio del 2026-11-30).

## Cierre

Votos válidos: **8 completos por navegador** (Gemini, ChatGPT, Claude, DeepSeek, Qwen, GLM web, NotebookLM, Perplexity) **+ los complementos válidos de Cohere por API**. Convergencia: **9/9 a favor del programa propio sobre la Alternativa 2 aprobada**, $0, gesto único por cuenta y recurrente ninguna. Confianzas: 70-98 (mediana 82-88).

**Declaración expresa: este acta queda pendiente de consolidación con la investigación técnica del frente de LinkedIn antes de presentarse.**
