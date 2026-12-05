# Scheduled Job Rule Sync

## Activation scope

- **YES:** in the same turn a standing rule changes that one or more scheduled jobs execute from their bodies. **NO:** for creating new jobs or for rules no scheduled job executes.

## Find every affected job when a rule changes

- Before closing the turn that recorded a rule change, list every scheduled job whose body touches the changed domain, using `cron.list` and a text search over the bodies for the old rule, its tool names and its key phrases.
- Treat a rule living only in memory or a notes file as not yet applied: a scheduled worker executes its own body and never sees the note.
- Include sibling jobs sharing a copied body — the morning, midday, afternoon, night and weekly editions of one series — and check each separately; never assume one fix covered them all.

## Rewrite each body with the full current rule

- Copy the complete current rule text into each affected body with `cron.update` — never only the rule's name, a file path, or a phrase like "as agreed".
- The `.md` files under `crons/` (and `workspace/cron.d/`, `workspace/system-cron.d/`) are READ-ONLY PROJECTIONS of the saved definitions: editing them with file tools changes nothing the job executes, and a grep over those files proves only that the projection changed. The sync is done only when `cron.view` on the saved body shows the new text. (Verified the hard way on 2026-12-03: a night of file edits left all 12 TBP bodies stale; the next day's runs executed the superseded rule.)
- Remove the superseded wording in the same edit — old tool names, old formats, old closing lines, old fallback rules — so the body carries one version of each instruction.
- After the update, read each rewritten body back with `cron.list` and confirm the new text is present and the old text gone before reporting the sync done.
- After the last edit, search all bodies once more for the superseded terms; list any job still carrying them as an open item with its job name, never as done.

## Audit a run body before trusting its gates

- At the start of any repair or review of a scheduled run, compare its body against the current standing record and name every point where the body is older than the record.
- During the run, apply the current standing record over a conflicting body, and rewrite the body in the same turn so the next run does not repeat the conflict.
- Treat an audit, defender or certifier pass produced under a stale body as a pass against the wrong norm; rerun the gate under the current rule before reporting the piece verified.
- Check that two jobs with different names do not carry the same copied body by accident, and flag any body whose schedule, slot or edition does not match its own name.

## Version header standard

- Every body in a governed front (publication, audit, and any front the house later declares) opens with a version header naming its canonical rule document, the sync date and the short hash of that document — first 8 hex characters of its sha256 — in this exact form: `> VERSIÓN DE REGLAS: <documento canónico> · sincronizado <AAAA-MM-DD> · hash <8 hex>`.
- At the start of a run, the worker compares the header hash against the live canonical document; on any mismatch the body is stale: the current standing record governs that run and the body is resynced in the same turn, never the next one.
- The header is metadata, not a substitute for the rule: the body still carries the complete current rule text exactly as the rewrite section above requires — a header over stale text does not count as synced.
- The Monday audit job (`auditoria-semanal-ias-lunes`) samples at least one headered body per governed front each week and reports every hash mismatch as an open item with the job's name.

## Report the sync as a list

- Report the sync with the name of every job checked, rewritten and left pending, so the user sees the coverage instead of a summary claim.
- Name the superseded phrases that were removed and the current phrases that replaced them, one line per rule.
- Leave the report in the chat that owns the work, and carry the same list into any later run that reports on those jobs.

## Alternatives for better results

- Run the body search the moment a norm is dictated, while the old wording is still fresh; never wait for a scheduled run to fail against it.
- Keep one short list of current key phrases per recurring series, so the search for superseded wording has exact strings to look for.
