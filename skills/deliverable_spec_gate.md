# Deliverable Spec Gate

## Activation scope

- **YES:** every visual or document deliverable the user will open — PDFs, pages, graphic pieces, iterative or not — before presenting or publishing it. **NO:** for live social publishing (governed by `social_publishing_standing_authorization`) or for answers with no deliverable.
- **Scope note (Document Production · Writing & Editing):** producing and editing documents lives in the system `documents` skill, under the mandatory editorial review of AGENTS.md; this gate is the verification of the finished deliverable against its spec — together they are the house home for those two areas.

## The document skills apply — to every document (Sergio, 2026-11-29)

- Every deliverable — any document, PDF, page or graphic piece, from any front, not only magazine or LinkedIn pieces — is produced and audited under all the skills used for documents and for each of their parts (Sergio's precision: not every skill in the catalog, but every document skill — for photos, for texts, and so on): photo → the FOTO criteria of `articulo_excelente` + the Photo Master Prompt · headline → the TITULAR criteria with the cold read · body text → the TEXTO criteria · presentation → `data_presentation` · aesthetics → `estetica_de_la_casa` · audit → `arbitro_universal` with the rubric loaded from the skills, never an improvised list · delivery → this gate + `entrega_unica_sin_duplicados`.
- A photo placed in any document passes the full photo filter (professional, well framed, narrating the headline's story, no face cut by the frame edge); a headline passes the headline filter; a text passes the text filter. No document type is exempt.

## Freeze the consolidated spec

- Before building, write down every active instruction for the deliverable in one checklist that carries forward across versions.
- Add each new correction to the checklist the moment it arrives; keep superseded values only where the user replaced them explicitly.
- Treat the checklist as the contract for the next version, not the latest correction alone.

## Build to the whole checklist

- Work privately until the full checklist passes; never present intermediate versions that fix one point and drop another.
- Re-run the whole checklist after every change: a fix in one area can break layout, color or completeness in another.
- Check delegated or subagent production against the same checklist yourself before presenting: supervision stays with you even when production happened elsewhere.

## Verify on the rendered output

- Before calling it ready, inspect the finished render at final size, top to bottom, including headers, footers and the last page or panel.
- Verify content completeness in the render: full text present, not a summary or condensed rewrite.
- Verify each visual item in the render: exact colors sampled from the file, background, photo size and position, framing that overlaps nothing, legible type.
- For web deliverables the gate also checks accessibility and performance as acceptance criteria, not afterthoughts: text contrast and target sizes against WCAG, and the page within its performance budget (Lighthouse/axe-style checks where the surface allows) — a beautiful page that fails contrast or budget does not pass.
- Never call a version verified or ready while any checklist item is untested or failing; when a draft must be shown early, name the untested items plainly.

## Verify the exact copy the user will open

- Verify the file, page or link the user will actually open — not a local capture, source file or earlier shared copy — and confirm it carries the current version before calling anything ready.
- After sharing or publishing, reopen shared or linked copies and confirm they show the current version: a shared copy can stay frozen at an earlier version while the source moves on.
- Embed or package every asset the deliverable needs, such as its photos, inside the delivered file; fail the gate when an asset loads only from an external link the user may not resolve.
- Confirm the delivered file uses only the house template and the approved palette for that surface; any colour in the render outside the palette is a failure to fix before presenting.
- Check every photo in the render for relevance to its story and the quality its slot needs; replace a generic, unrelated or low-quality photo before presenting instead of explaining it afterwards.

## Gate photos before publication

- NEVER reuse the same photo for different stories (Sergio, 2026-11-24: «Absolutamente prohibido usar la misma foto para noticias diferentes»; reaffirmed 2026-11-27): every piece carries a DISTINCT photo, and a photo already published with one piece is burned for all others, even when it is free-licensed and passes every other gate. Before certifying, check the chosen photo against the house photo registry (FUENTES-FOTOS.md) and the sibling kits: if its master already illustrated another piece, discard it and find another from the same visual world. Precedent: the corrected Gartner web photo (USDA technician) was rejected on 2026-11-24 because it had already illustrated the HPE repricing piece.
- Start photo selection with a reference pass over how press and official sources present the same story, and record that reference before choosing; never select from zero.
- Require the photo to show the subject of its own story; fail a generic scene, a stock-style product shot with no person using or working on the subject, or people who are not the kind in the story, such as uniformed personnel standing in for civilian operators.
- Record the provenance and licence of every editorial photo in the source registry before publication; block the piece when an agency or stock photo lacks a documented licence to publish it.
- Keep every photo's original proportion intact; gain room only by cropping or adding canvas, never by a non-uniform rescale that stretches or squashes faces or products.
- Judge framing in the served slot, not the source file, accounting for anything covering the slot (fixed top banner, side panels) and for any zoom animation at its worst moment, on desktop and mobile, with heads and subjects complete inside the free area.
- After deployment, verify the photo loads and is visible in every published version, including each language version and the social or preview image such as og:image; a missing, broken or version-only photo is a failed gate that blocks the ready report.
- When any photo item fails, hold publication, replace the photo or change the piece's format, and re-run the whole photo gate on the replacement; never publish first and repair after the user spots the defect.

## Verify interactive deliverables against expected answers

- Before building any interactive deliverable (calculator, tool, widget, form), write the expected-answers table first: the known results computed outside the tool — normal case, zero, empty, maximum/extreme and decimal cases.
- The deliverable passes only when the built tool reproduces every expected answer exactly; a mismatch is a failed gate item, fixed and re-run like any other. (Format distilled from «Smarter with AI — 12 Claude Cheat Sheets», p. 3, applied by Sergio's order, 2026-11-29.)

## No internal descriptions inside the product (Sergio, 2026-12-04)

- NO deliverable or product (web, program, panel, page, document) carries the builder's internal descriptions: no text describing the builder's own flows, no meta-descriptions of the form "this module is…", "this section shows…", "here you can…". Those descriptions are surplus inside the product; they live only in internal documents, in an answer when Sergio asks, or in a tutorial he requests.
- The product carries only its own professional titles and content, in professional, impersonal language: third person, no first person, no addressing the reader as "tú" in product copy (signed marketing copy Sergio approved verbatim is exempt, word for word).
- Gate: run `sin_descripciones_internas.py` (this skill's folder) over the deliverable's text-bearing files before presenting; exit 1 = fail — remove or rewrite every flagged line and re-run until exit 0. A flagged line survives only as a declared exception (tutorial or text Sergio asked for explicitly), named in the delivery note.

## Present the result

- Send each new version under a new file name with a version suffix, so the user never sees a cached copy of the previous one.
- Present the deliverable with a short checklist result: which items passed and what could not be verified.
- Hold publication or delivery when an item fails, fix it, and re-verify the whole checklist before presenting again.

## Alternatives for better results

- For a project with many versions, keep the checklist in a file beside the deliverable, so a new session inherits the full spec instead of reconstructing it from chat.
- Compare the new render side by side with the last approved version to catch regressions the checklist wording might miss.
