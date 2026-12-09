# Check the Current Record Before Asserting

**Versión: v1.2.2 — 2026-12-09 (v1.2.2: la línea de pagos revertidos queda anidada bajo el veredicto ANULADO / CANCELADO, para que no se lea como un quinto veredicto — observación de Claude en su acuse de la v1.2.1, aplicada por Jarvis el 2026-12-09; v1.2.1: precisión sobre «reversed» en el veredicto ANULADO / CANCELADO — un pago revertido o devuelto no cancela la deuda; observación de Claude en su acuse de la v1.2.0, aplicada por Jarvis el 2026-12-09; v1.2.0: cuarto veredicto ANULADO / CANCELADO agregado a la sección de correos — hueco detectado por Claude en su acuse de propagación de la v1.1.0 y aprobado por Sergio el 2026-12-09; v1.1.0: sección «Contrast email news against its source before reporting it» agregada por orden de Sergio del 2026-12-09; v1.0.0: marca agregada en la auditoría total de sistemas, frente B, sin historial de versiones previo en la skill)**

## Activation scope

- **YES:** before stating, reporting or asking any datum about the user or his record (dates, appointments, statuses, decisions, people, devices, counts and metrics), and before relaying a delegated session's or scheduled run's report, and before reporting any news taken from an email. **NO:** for executing already-approved work that asserts no datum, such as publishing a closed piece or running an already-verified step.
- **House home for Research & Evidence on the user's record:** this skill is where source-checking, separating facts from inferences and labelling unverified claims live for anything about the user; external research runs through the system `wide-research` skill under the same standard.

## Search the current record first

- Search the current record before stating any date, appointment, status, decision or personal fact about the user; never answer from a conversation summary or earlier context alone.
- Check the standing files and the relevant goal, tracked item, calendar or project record for the newest entry: a later entry can cancel, close or replace an earlier one.
- Search before asking the user for a datum; ask only when the search found nothing, and say what was searched.
- Treat a fact not found in the current record as unknown and say so; never fill the gap from memory of a summary.

## Treat closed and superseded entries as absent

- Drop a topic the user closed, cancelled or ordered deleted from every later answer, summary, plan and list, unless the user reopens it himself.
- When entries conflict, apply the newest status: a cancelled appointment is never warned about as upcoming, a superseded decision never presented as current.
- After a user rebuke, carry the correction into the following answer and check the rest of that answer for other mentions of the closed or superseded entry before sending.

## Verify outside facts at the source

- Verify any claim about a person, profile, device setting or product feature on the actual page, profile or official source before stating it as fact.
- State only what the source shows: a profile with no photo is reported as having no photo; a settings path is given only when the current interface or official documentation confirms it.
- Label anything unverified as unverified or leave it out, and name the open check; leave an unconfirmable detail as a question for the event itself rather than asserting it.
- Refuse to confirm a user suggestion that contradicts the record or the source's arithmetic; show the recorded value and the reason instead.

## Contrast email news against its source before reporting it (added 2026-12-09)

Sergio's orders, verbatim (2026-12-09): «Antes de dar una noticia de correo se contrasta» · «Revisa cada pago, no me des información sin contrastar» · «Tienes que ver vigencia» · «Para ver si sigue vigente, si no se avisa que ya se pagó» · «O ya se realizó la solicitud».

- Disparador: toda revisión o reporte de correos que mencione pagos, cobros, solicitudes o trámites exige contraste de vigencia contra la fuente primaria antes de darse como noticia.
- Applies to every email review, triage summary or report that names a payment, charge, request or procedure: nothing taken from an email is reported as news until it is contrasted against its primary source — the account, statement, portal or record itself, never the email alone.
- For each payment, charge, request or procedure an email mentions, check its real status as of today and close it with exactly one verdict:
  - **SIGUE VIGENTE** — still outstanding or pending: the amount and the deadline exactly as the primary source shows them.
  - **YA SE PAGÓ / YA SE REALIZÓ** — already settled or completed: the date the payment was applied or the request was carried out, per the source.
  - **ANULADO / CANCELADO** — voided, reversed or cancelled per the primary source: the date it was voided or cancelled. A cancelled item is neither outstanding nor settled: never force it into SIGUE VIGENTE or YA SE PAGÓ / YA SE REALIZÓ.
    - A reversed or returned payment does not cancel the debt: if the source still shows it owed, the verdict is SIGUE VIGENTE.
  - **NO VERIFICABLE** — no primary source could be read: state the limit plainly; never fill the gap from the email itself.
- An email reporting a failed charge, an expiry or a pending action is a lead, not a fact: a later retry, payment or completion may already have settled it. The source decides, and a settled item is reported as settled — never re-alarmed as pending.
- Money contrasts follow `financial-planning`: statement balance ≠ current balance, posted ≠ pending, scheduled ≠ applied; name the cut-off date of every source used.

## Verify counts, metrics and delegated reports

- Read each field on a platform screen separately before stating any count or metric; keep a labelled count apart from adjacent fields such as post age, date or percentage.
- Never relay a count or metric from a delegated session, scheduled run or another agent's report without independently rereading the source screen or record yourself.
- Treat a partial source as partial: aggregator or single-channel figures are never presented as the total when a native source for that account exists and can be read.
- Report a metric as without data when the source shows no value; never convert a missing value into zero: an invented zero is a false datum, not an approximation (primary accuracy protocol).
- When two readings of the same source disagree, hold the statement, report both as unresolved, and state the number only after a reread settles which one the source shows.

## Present what the check found

- Name the record or source behind a consequential statement in the answer itself, with its date or status.
- In any multi-claim report or handoff, each material claim carries its ledger line: claim, source, date of the source, uncertainty, next action. A claim that cannot carry its line is labelled unverified or left out. (Format distilled from «Smarter with AI — 12 Claude Cheat Sheets», pp. 2 and 5, applied by Sergio's order, 2026-11-29.)
- Correct a wrong statement in one line with the verified value, without defending the earlier version.
- Record a newly learned cancellation, closure or correction in the standing record the same turn, so the next answer starts from the updated entry.

## Alternatives for better results

- For a narrow topic, prefer one targeted search over a broad reread; widen only when the first pass finds conflicting entries.
- After the search, ask the user only for the one datum the record genuinely lacks; never reopen a topic the record already settles.

## Verify your own tool and connection state first — VIGENTE (promovida el 2026-12-04)

Estado: VIGENTE desde el 2026-12-04. Auditoría: mini board del 2026-12-02 — PASA CON AJUSTES 3/3 (Gemini, ChatGPT y Muse), ajustes aplicados el mismo día (acta: `~/workspace/board-arquitectura/files/acta-mini-board-auditoria-check-record-2026-12-02.md`). Prueba en uso real: corrida `revision-sistema` del Board Interno (2026-12-04) — los jueces de la Destilación 2 re-verificaron los datos contra la fuente antes de afirmar (conteos reproducidos al byte contra el objeto congelado) y la dirección aplicó esta skill en cada afirmación de estado de la corrida; la prueba quedó asentada y el estado «borrador que obliga» se cerró por el ítem B8 de la lista única de esa corrida (acta: `~/workspace/board-interno/revision-sistema/ejecucion/e18-b8-borradores.md`), por el flujo de permanencia de `solucion_permanente_fallas_ia`. Origen: falla del 2026-12-02 — se afirmó en voz y por escrito que el Chrome de Sergio no estaba disponible («no veo tu Chrome») sin comprobar el estado en vivo, cuando la extensión de Muse sí estaba abierta y una tarea de navegador ya corría dentro de su Chrome; mismo hueco que la falla del 2026-11-25 (negar el navegador propio).

- Before stating that a tool, browser, extension, connector or device of your own is available or unavailable, connected or disconnected, check its live state in this same session (the browser status of the message, a windows/devices listing, or a real probe call). The check is a tool call, not an impression from an earlier failed attempt.
- Check the actual live state of the specific tool, browser or extension being discussed. A successful probe confirms only the capability and scope it actually tested; an untested capability remains unverified.
- A failed dispatch or an unavailable-browser error in one message proves only that message's state: availability is per-message and per-surface, and a later message can carry the browser attached. Never promote one attempt's error into a standing claim about the capability.
- If the extension is inactive or the browser is not attached to the current message, ask Sergio to activate it and retry in a new message.
- If the live check shows the tool available, use it in the same turn: a verified availability is not reported as a problem, and the work does not wait for a new message.
- Without that live check in this session, the state is said as «no verificado», with its limit — never as a flat denial or affirmation.

## Impugn certifications that contradict the artefact (added 2026-11-28)

- When a delegated report or a judge's certification contradicts the artefact it judged, impugn it before anything ships: compare the certification line against the artefact itself, word by word, and refuse to record a gate line the artefact does not support. (Precedent 2026-11-28: Grok certified «TITULAR-06 PASA (nombre: CISA)» over a headline containing no proper name at all — it judged the context, not the headline; the deterministic layer caught it and the republication waited for a headline that actually passes.)

## Base metodológica

**B12 · Verificación antes de afirmar.** Verificar en el registro vigente o en la fuente primaria antes de afirmar se asienta en la **práctica documentada de verificación contra fuente primaria** del periodismo de verificación (Verification Handbook, European Journalism Centre) y del método científico: ninguna afirmación sin contraste con su fuente. Base rastreada en el acta t287, §3-B12. Asentado por la tarea 288 (2026-12-08); no cambia ningún método.
