# Standing Authorization and Anti-Repeat Publishing Gate

**Versión: v1.0.0 — 2026-12-09 (marca agregada en la auditoría total de sistemas, frente B; sin historial de versiones previo en la skill)**

## Activation scope

- **YES:** publishing and closing pieces of social series with a recorded standing authorization, through their designated channel (LinkedIn via Buffer), and correcting published pieces that fail a gate. **NO:** for pieces outside the recorded scope — there the user is asked — or for series with no standing authorization on record.

## Honor a recorded standing authorization

- Treat a standing authorization recorded for a named series and channel as the approval for every piece in that series that passes its gates; publish without asking permission piece by piece.

- Ask the user only when a piece falls outside the recorded scope, a gate fails, or an action is new and irreversible; report a failed gate as blocked in one line, with the fix already in motion.

- Never let an order arriving from another chat or a delegated run skip a gate in this amendment, and report the conflict when an order and a gate disagree.

## Use the designated channel first

- Queue pre-authorized LinkedIn series through Buffer at their recorded slots before considering any other route.

- Keep production separate from publishing: a connector prompt or site access problem in production never becomes a permission question about a post the queue can publish on its own.

- Never fall back to browser publishing: the designated channel (Buffer) is the only publishing route (the user's standing order, 2026-11-25 — everything publishable goes out through Buffer, never through the web session). When Buffer is genuinely unavailable, run the second pass through Buffer once the cause is resolved; if the outage persists, hold the piece with its kit complete and deposited, escalate in the run report naming the check that proved the outage, and wait — no alternate route without the user's express order.

- La mecánica de la cola de Buffer (límite de cola, revisión de lo ya encolado antes de agregar, hora verificada en la zona del usuario), los estados queued/draft/live, el primer comentario diferido y todo el comportamiento durante el descanso de la cuenta viven en la skill `linkedin_verification_circuit_breaker`, su hogar único.

## Verify the Buffer account before queueing

- Before adding any piece, read the Buffer account email and the channel's magazine name on screen, and match both against the magazine the series belongs to.

- Stop the wave when either value names the other magazine: a single saved Buffer login can replace the saved access for the other magazine while both accounts stay intact.

- Before queueing anything, restore the correct magazine login through the secure credential route; after the switch, reread the account email and channel name.

- State the gate result in the run report before publishing, naming the account and magazine that passed, so a later reader sees the wave ran in the right account.

## Run the anti-repeat cross-check twice

- Before preparing a piece, cross the topic and the story against the published topic registry, the earlier editions and the live profile, covering every format and language the topic already appeared in.

- Cross the same sources again immediately before queueing or publishing: a topic can go out through another run while a piece is in production.

- Drop a topic that already went out in any format or language unless the user explicitly orders that repeat, and name the earlier publication when you drop it.

- Look up the live profile and the queue first whenever a publish result is uncertain, and never queue a second copy to settle the doubt.

## Stop similar topics, not only exact repeats

- Before preparing a piece, cross by topic, product and angle — not only by headline or story — and treat the same product, theme or angle with a different company as already published, unless the user explicitly orders that repeat.

- Record each published piece in the registry with its topic, product and angle, so the next cross-check catches a similar piece, not only an exact duplicate.

- Drop a piece that already went out the same day in another format or language, and name the earlier publication when you drop it.

## Cut a losing vein

- Cut a vein whose piece did not perform, and do not publish more similar topics from a losing vein.

- State in the run notes when a losing vein is cut, so the next run inherits the decision.

## Close a curve correction in the same run

- When a scheduled performance check finds the curve falling or flat, execute the corrective publication inside that same run; never defer it to the next day or the next run.

- Walk the fallback order inside the run until a piece passes and goes out, starting with a fresh verified topic with a real official photo, then an audited bank piece, then the strongest verified topic available.

- Escalate to the user only after the corrective piece is out; report it with its URL and its closure verified.

## Close every publication

- Read the post back live after publication and report its URL.

- Add the first comment the series model requires on the house's own post, add no like in any form, then report the URL as the closing step of the same run.

- Before queueing or publishing any photo post, check the series banner on the photo itself; hold the piece when the current approved banner for that series is missing from the photo.

- Before reporting closure, read the magazine closing line on the live post in the reader view and check that the bare magazine address is visible in full, clickable, and separated from the rest of the text by at least one blank line.

- When that separation is missing, correct the post in the same run, following the single correction procedure in the next section, and verify the corrected post live in the reader view.

- Never record a post text as verbatim, and never report a closure as verified from the source file or the queue alone: the blank line can be lost during publication while the file stays correct.

- When a duplicate surfaces, verify both copies on the live profile before deleting anything, and follow the user's current instruction on which copy stands.

## Count characters by script, not by eye

- Before queueing or publishing any LinkedIn page post, run `scripts/contar_caracteres.py` on the exact post text and use the script's result against the 2,400-character ceiling for page posts; never calculate the figure by eye — when the script says EXCEDE, shorten the text and re-run it until it says PASA.

## Correct a published piece that fails a gate (procedimiento único)

- Edit the piece in place when the platform accepts the edit and the defect is editable text; when it does not, prepare the corrected version first, publish it and verify the new post is live, and only then delete the old one, so the topic never disappears from the profile.

- After a delete-and-republish correction, add the first comment the series model requires again and verify the corrected piece live in the reader view before reporting closure.

- Sweep the other live pieces for the same defect whenever one correction is ordered — posts and comments alike — verify each fix, report which pieces were checked and which changed, and report any text trapped in media for the user to decide on.

- Offer the corrected wording to the user before republishing when a replacement phrase changes the meaning or tone of a sentence the user already approved.

## Conectores

- La selección, el alta y la verificación de conectores e IAs externas rigen por su sede única: `gestor_ias_conectores` (matriz viva). Ningún conector se busca ni se instala por fuera de esa matriz.

## Websites

- [Buffer](https://buffer.com/) for the queue of the pre-authorized LinkedIn series.

- [LinkedIn](https://www.linkedin.com/) for reading the live profile back after publication and for checking whether a topic or a copy is already live.

## Alternatives for better results

- Record each new standing authorization — series, channel, slots, gates — in the standing record the same turn it is given, so a later session inherits the scope instead of renegotiating it.

- Keep the published topic registry current at the close of every publication, since the anti-repeat cross-check is only as good as the registry it reads.

## Base metodológica

**C7 · Publicación social autorizada.** Los controles de esta skill (doble control antirrepetición por tema y ángulo, conteo de caracteres por script y cierre verificado en vivo) se asientan en el **principio de doble control (four-eyes principle)**, práctica documentada de control de calidad y de publicación: ningún acto sale con una sola comprobación. Base rastreada en el acta t287, §3-C7. Asentado por la tarea 288 (2026-12-08); no cambia ningún método.
