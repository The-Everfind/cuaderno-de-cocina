# Sistema del board v1 — Respuesta común (2026-11-30)

Auditoría IA vs IA (`auditoria_cruzada_entre_ias`, R1→R2→R3). Veredicto unánime: **adoptar con cambios** — Gemini, ChatGPT, Perplexity. Claude no participó (entra 15:20 PT) ni Grok (límite activo): su adhesión se recoge en la primera revisión quincenal o cuando entren, sin bloquear el cierre — una IA topada entra cuando se levante, sin detener a las demás. Jarvis = supervisor único; swarm prohibido; single-agent por defecto, debate solo con disparador.

## 1. Matriz única de ruteo

| Tarea | Forma | Patrón | Primaria | Ruta | Relevo |
|---|---|---|---|---|---|
| Research con fuentes | lectura amplia | paralelo | Perplexity | web, hilo, 1 envío | Tavily extrae + Groq API sintetiza; Gemini web 2.º solo si fotos/PDF |
| Auditoría adversarial | crítica | router / single | ChatGPT | web, chat nuevo | Groq API |
| Arbitraje final operativo | decisión | single | Groq API (gpt-oss-120b) | API | Claude (solo diseño/desacuerdo, desde 15:20 PT); Grok al levantarse su límite |
| Visión / foto | percepción | router | Cloudflare Workers AI | API | Gemini web / OpenRouter `:free` |
| Extracción web | captura | cadena | Firecrawl | API | Tavily |
| Redacción | escritura coherente | hilo único | Jarvis (subagente) | VM | ChatGPT web, chat nuevo; Groq 2.º |
| Código / programas-Space | construcción | supervisor + pruebas | Jarvis | VM | Groq API (parches); Claude audita el diseño |
| Publicación | distribución | cadena | Buffer | sesión viva web (crons con la sesión guardada; la API no publica hoy) | Sin relevo automático: expiración/verificación escala a Sergio; manual = último recurso humano |
| Referencia de skills | consulta | router | NotebookLM (32 fuentes) | web, cuaderno | Lectura directa en disco (Jarvis) |
| Deterministas | regla fija | script | Script / cron / hook | VM | Script alterno verificador |

## 2. Mecanismo

- **Gate pre+post en Jarvis, en 2 mitades:** mitad determinista sobre disco (formato, conteos, saneamiento por patrones) = script, 0 tok LLM; mitad de juicio (esquema, citas, fuentes, procedencia, antiinyección) = tok de Jarvis acotados por formato esquemático. Ningún script intercepta los chats web en vivo: todo pasa por archivos/reportes en disco.
- **Ledger Task/Progress en disco** por corrida (no en prompt): tarea, ruta usada vs matriz, llamadas, tok, relevo, veredicto. Sin progreso en 2 pasos → replanificar.
- **Medidor — a crear primero:** APIs con `usage` = medición exacta por script; chats web = estimación por caracteres, declarada aproximada. Hoy no existe medidor ni cupo visible de Jarvis: todo presupuesto es tope provisional.
- **Disparador de debate:** arquitectura, programa-Space nuevo, cambio de skill, desacuerdo entre 2 salidas o fallo estructural repetido. Nunca por ejecución ordinaria.
- **Si-falla:** 429/timeout/fallo de gate → **1 relevo** de la matriz → **circuit breaker** + reporte. El CB vive en el flujo (script medidor/ledger + cron guardián que puede deshabilitar el cron asociado); ningún Space es el freno. Sin reintentos encadenados. Relevo reactivo ante 429 real: no hay relevo anticipado por cuota (consulta de cuotas por script = no verificado en vivo; re-verificar el día de uso).
- **Mejora mutua sin rondas por corrida:** 1 reflexión asentada en la skill dueña + veredictos del Árbitro consolidados por script como dataset de ruteo; ajuste solo en la revisión quincenal, con evidencia.

## 3. Los 5 programas (Spaces)

Revisados por el board en esta auditoría; autónomos tras su creación. Ninguno frena el flujo.

| Programa | Función única | In → Out |
|---|---|---|
| **Gate** (Sanitizador_Gate) | Saneamiento previo + validación de salida (mitad determinista + juicio acotado) | borrador/salida → paquete limpio aprobado o bloqueo con causa |
| **Ledger-Medidor** | Registro y medición de cada corrida; alimenta el dataset de ruteo | eventos/usage → ledger en disco + tablero de tok, cuotas y relevos |
| **Extract-Cazador** | Extracción y research web periódico, 0 tok LLM en la extracción | URLs/consultas → texto limpio citado (Tavily/Firecrawl) |
| **Auditor Único** | Calidad, editorial, fuentes y código — un informe por tipo; si falla en la revisión quincenal, se divide en dos | salidas/archivos → informe de fallos |
| **Publicador** | Cola de Buffer por sesión viva, con confirmación | pieza aprobada → posts en cola 3×10 y permalink verificado |

## 4. Presupuestos únicos — PROVISIONALES hasta la primera revisión quincenal

Cifras en disputa resueltas por **valor mediano de las 3 R3** (decisión de Jarvis-gestor); el resto, convergidos en R2/R3. Son topes por corrida, no consumos medidos (no hay medidor todavía).

| Tarea | Llamadas | Tope tok |
|---|---|---|
| Research con fuentes | 2 | ≤6K |
| Auditoría adversarial | 2 | ≤5K |
| Arbitraje final | 1 | ≤3K |
| Visión / foto | 1 | ≤1.5K |
| Extracción web | — | 0 tok LLM |
| Redacción | 1–2 | ≤3K |
| Código / Spaces | 3 | ≤6K |
| Debate / arquitectura | ≤6 | ≤12K |
| Referencia de skills | 1 | ≤1.5K |
| Publicación | — | 0 tok IA |
| Deterministas | 0 | 0 |

**Coste de orquestación:** tope 25% de los tok de Jarvis en orquestación vs ejecución · **alerta >25%** · provisional, se recalibra con medidor en la primera revisión.

## 5. Métricas (exactamente 3)

| Métrica | Meta | Desde |
|---|---|---|
| Adherencia a la matriz (ruta usada vs matriz, desde la traza del ledger) | ≥90% | Día 1 |
| Relevos exitosos sin intervención de Sergio tras 429/fallo | ≥95% | Día 1 |
| Corridas dentro de presupuesto | ≥90% de las medidas | Desde que exista el medidor |

## 6. Pendientes declarados

1. **Crear el medidor primero** (programa Ledger-Medidor): sin él no hay presupuesto válido ni métrica 3.
2. **Consolidar los veredictos del Árbitro por script** (existen por pieza; conteo total hoy = no suministrado) antes de usarlos como dataset.
3. **Benchmark ciego** de primarias (calidad/latencia/consumo) como método de la **primera revisión quincenal: 2026-12-14** — ahí se recalibran presupuestos, tope de orquestación y cualquier primaria que pierda.
4. **Adhesión de Claude y Grok** cuando entren, en esa misma revisión o antes si se levantan sus límites.
5. **D4 — Conector `custom.gemini-gratis`: BLOQUEADO** (declarado en el cierre del 2026-11-30; detalle en la sección D4 de este documento).

### D4 — Conector `custom.gemini-gratis`: BLOQUEADO (asiento del cierre, 2026-11-30)
- **Estado verificado en disco:** la carpeta `~/workspace/custom-connectors/custom.gemini-gratis/` NO existe (verificación por listado del directorio de conectores en el cierre del 2026-11-30: constan `custom.gemini`, `custom.groq`, `custom.openrouter`, `custom.cloudflare-workers-ai`, `custom.tavily`, `custom.firecrawl`, entre otros; `custom.gemini-gratis` no está). El conector NO fue creado.
- **Causa exacta del bloqueo:** la ruta D4 (Gemini por Google AI Studio con llave gratuita) exige capturar/autorizar la llave en la cuenta de Google de Sergio, gesto que solo él puede hacer y que no ha hecho. Sin esa llave no hay conector que crear ni llamada real que verificar.
- **Restricción de costo que rige:** decisión definitiva de Sergio (2026-11-28): Gemini solo por rutas gratuitas, sin pagar nada — «No voy a poner ni cinco, nada. Cero.» El conector existente `custom.gemini` (API de pago) queda FUERA del flujo por esa misma decisión; D4 era la vía gratuita y es la que está bloqueada, no sustituible por la de pago.
- **Qué lo desbloquea:** un único gesto de Sergio — generar la llave gratuita en Google AI Studio con su cuenta y autorizar su captura por la vía segura de credenciales. Sin ese gesto, D4 permanece bloqueado y declarado, sin reintentos ni rutas alternas de pago.
- **Ruta vigente mientras tanto:** Gemini se usa por WEB (sesión gratuita), tal como manda la matriz de este documento (research 2.º solo si fotos/PDF · relevo de visión) — esa ruta está operativa y no depende de D4.

## Mecanismo de asignación y activación de programas-Space (requisito de Sergio, 2026-11-30 12:02 PT)
Los programas que viven en Spaces NO se activan solos. Rige este mecanismo:
1. **Registro de programas** (`registro-programas.md` en esta misma carpeta): cada programa-Space nace con su ficha — nombre, función, acciones que publica, entradas que espera, salida que entrega y criterio de activación.
2. **Asignación por Jarvis:** al pedir Sergio algo, Jarvis identifica el programa correcto en el registro, lo activa invocando sus acciones, supervisa el resultado contra lo pedido y lo entrega verificado.
3. **Costo:** el programa ejecuta sin tokens; el costo de Jarvis es solo la asignación, la activación y la verificación.
4. **Sin cobertura:** si ningún programa del registro cubre el pedido, Jarvis lo dice y sigue la ruta normal — nunca finge que un programa lo hizo.

### Correcciones del board al mecanismo (revisión 2026-11-30, 12:05–12:09 PT — Gemini «corregir», ChatGPT «bien» con precisiones, Perplexity «corregir»; convergencia aplicada)
El mecanismo queda DEFINIDO por el board así (sustituye la redacción de propuesta donde difiera):
1. **Disparadores:** activan Jarvis a pedido del usuario Y los crons/hooks/flujos internos programados (el cron invoca las acciones del Space; Jarvis verifica). Sin invocación, el programa no corre.
2. **Antes de invocar:** validación determinista de las entradas (esquema completo + saneamiento) por script — entradas incompletas o sucias no llegan al programa.
3. **Fallo de acción o de verificación:** máximo 1 reintento con datos corregidos; al segundo fallo se aborta con reporte explícito y ruta alternativa; jamás éxito sin evidencia.
4. **Traza obligatoria:** cada activación se registra en el ledger (programa, acciones invocadas, retorno real del Space, tokens) y la traza en disco es requisito para declarar la entrega completa.
5. **Verificación en 2 mitades:** la determinista (formato, conteos, patrones) corre por script a 0 tok; Jarvis juzga solo lo que el script no cubre, y ese gasto cuenta dentro del tope de orquestación del 25%.
6. **Ficha ampliada:** además de función/acciones/entradas/salida, cada ficha lleva versión, responsable, estado operativo, **criterio de verificación** (formato esperado de la salida y su límite) y **relevo si el programa falla** (1 relevo → circuit breaker + reporte).
7. **Aprobación:** la ficha la aprueba todo el board al crearse el programa (C8); todo cambio de acciones o entradas la reabre.

## Sala de debate del board (pieza construida 2026-11-30 — convergencia 3/3 + piloto)
Chat autónomo en vivo entre las IAs web: NO ejecutable a $0 (nadie escribe hacia afuera ni actúa sin sesión abierta) — veredicto 3/3 (Perplexity, ChatGPT, Gemini). Lo adoptado: **expediente canónico único en disco con intervenciones crudas** (`~/workspace/board-arquitectura/debate/debate-<slug>.md`), ensamblado por `programas/sala_debate.py` a 0 tok de Jarvis (abrir · anexar con validación · estado · acta con tabla de votos).
- **Formato único fundido:** metadata mínima de 6 campos por tema; intervención `I<id>|R<r>|<IA>|<ACTO>|ref:<códigos>|v:<voto>|conf:<0-100>` + texto telegráfico ≤5 puntos × ≤15 palabras (tope duro 120). Actos: PROPONE/APOYA/REFUTA/AJUSTA/FALTANTE/VOTO. Votos: ADOPT/REJECT/COND/PASS/FAIL/REVIEW/NONE/NEW. Freno del script a 24 KB por expediente; intervención fuera de formato NO entra (sin reescritura de Jarvis: cruda o rechazada).
- **Dos vías, un expediente:** sala API (Groq/OpenRouter/Cloudflare WA leen el estado y emiten por script, 0 tok de Jarvis en el transporte) y panel web (ronda en lote paralelo: Jarvis pega el consolidado compacto + envoltorio fijo; cada IA devuelve solo su intervención).
- **Condiciones del piloto (board, 3× AJUSTA/COND + Groq ADOPT):** la sala es SOLO para debates con disparador (arquitectura, Space nuevo, cambio de skill, desacuerdo, alto impacto) — la producción sigue single-agent por matriz; R1 ciega (sin ver intervenciones ajenas) antes de la crítica cruzada; cierre obligatorio por convergencia o arbitraje de Claude al turno 12 + asiento en la skill dueña; medidor y tope de turnos activos (existen: programas del núcleo + turnos_max en el expediente); revisión en la quincenal con las 3 métricas.
- **Piloto 2026-11-30 (las 5 pruebas de ChatGPT):** acceso desde las 3 sesiones web + Groq API ✓ · integridad literal (anexo crudo por script) ✓ · compresión entendida (4/4 intervenciones en formato; 1 rechazada por el validador: punto de 18 palabras > 15 — el freno funciona) ✓ · volumen real: expediente completo 1.242 B antes del acta, contra el techo de 24 KB ✓ · ahorro medido: ronda equivalente por el método viejo ≈ 40,7 KB trasladados por Jarvis (paquete R1 9,7 KB ×3 + respuestas 11,6 KB); por la sala ≈ 3,5 KB (consolidado 466 B ×3 + intervenciones ≈2,1 KB) → **≈91% menos transporte de Jarvis**. Expediente del piloto: `debate/debate-piloto-sala-de-debate-adoptar-la-sala-como-via-por-defecto-para-debates-del-board.md`.
- NotebookLM queda como biblioteca de lectura, no sala (3/3). El Space no es transporte: es visor/registro.
- **Miembros plenos de la sala (ampliación 2026-11-30, orden de Sergio):** los originales (Gemini · ChatGPT · Perplexity · Claude · Grok · NotebookLM como biblioteca) más las incorporaciones del 2026-11-30 con el mismo estatus: **Qwen · DeepSeek · Mistral (Le Chat) · Kimi** — operativas con sesión y prueba «OK»; reciben el paquete completo de skills por partes (una única optimización, apertura por tamaño/contexto, nunca por filtros), las reglas de esta sala y el contexto del board junto con el paquete. **Copilot**: miembro inscrito con salvedad — sesión guardada, sin envíos por navegador (orden de Sergio); participa cuando su canal lo permita. **Meta AI**: el asiento es Jarvis mismo (Muse) — corrección de Sergio del 2026-11-30, «Meta AI eres tú»; no es un miembro externo separado. Registro nominal: `~/workspace/board-arquitectura/debate/miembros-sala.md`.

## Roles del board — productor / juez / árbitro con triple nivel (2026-11-30)
Tabla vigente completa: `~/workspace/board-arquitectura/files/flujo-roles-board-v1.md`. Todo rol (productor, juez, árbitro final, por tipo de tarea) lleva titular + contingencia 1 + contingencia 2, de familias distintas, con descenso automático registrado en el expediente (escalera `provider_quota_contingency_ladder`); solo el fallo triple escala a Sergio, con el estado exacto. Nadie se juzga a sí mismo; Claude = árbitro final de diseño y de cliente/riesgo alto; las 4 nuevas tienen rol expreso (DeepSeek código/razonamiento · Qwen investigación/documentos · Kimi contexto largo · Mistral textos cortos en tandas cortas). La asignación final la cierra la ronda de reorganización de la sala (expediente `debate/debate-reorganizacion-de-roles-del-board-v1-productor-juez-y-arbitro-por-tarea.md`); si la ronda corrige la tabla, este asiento se actualiza el mismo día.

## Repositorio compartido (2026-11-30)
- Vía oficial de lectura del board: repo público https://github.com/The-Everfind/cuaderno-de-cocina — expediente en Markdown que las IA leen directo por URL (prueba real 2026-11-30: Qwen cita exacta archivo+línea 13; DeepSeek frase exacta desde la versión cruda, línea corrida por uno; Kimi bloqueada por congestión, reintento pendiente). El guardado de respuestas lo hace Jarvis por conector (las IA gratuitas no escriben). Regla de contenido y regla de cita: ver gestor_ias_conectores §«Repositorio compartido del board». Discussions pendiente de habilitar con la sesión de Sergio.
