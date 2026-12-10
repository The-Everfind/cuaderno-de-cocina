# Spanish Social Copy QA

**Versión: v1.0.0 — 2026-12-09 (marca agregada en la auditoría total de sistemas, frente B; sin historial de versiones previo en la skill)**

## Alcance de activación

- **SÍ:** toda versión en español de copy social (post, primer comentario, carrusel, PDF social, texto dentro de imágenes) antes de aprobarla, publicarla o programarla. **NO:** para piezas sin versión en español ni para la corrección mecánica de una pieza ya publicada (procedimiento en `social_publishing_standing_authorization`).

## Interpret, do not translate literally

- Treat every Spanish version as an interpretation for the reader, not a word-by-word rendering of the English source.

- Rewrite any sentence whose structure only makes sense in English, even when each word is translated correctly.

- Keep the original's meaning, figures and source; change the wording freely when natural Spanish says it better.

## Apply the channel terminology

- Keep the terms the IT channel uses in English, such as backup, storage, cluster, host, switch, on-premise, downtime, ransomware, live migration, plug-in, cross-stack, sockets and cores.

- Write licenciamiento for licensing and costo de licenciamiento for licensing cost, in post text, comments and media alike. This is the one standing exception to the rule above: in LatAm channel Spanish, «licenciamiento» is the standard professional form used by vendors and wholesalers (verified usage), unlike the terms above, which the channel keeps in English.

- Check the finished Spanish text once for the word licensing and remove every occurrence the exception covers.

## Run the readability pass

- Read every Spanish sentence once as a channel reader meeting it for the first time; rewrite any sentence that reader would not understand at first reading.

- Hunt for calques of English idioms and phrasal verbs — a literal rendering of go lean, the clock is public — and replace each with the plain Spanish statement of the same fact.

- Give every title and opening line a clear, strong claim, kept only when a verified figure or source in the piece supports it. A flat translated description is not a title.

- Run this pass on every surface before approval: post text, first comment, each carousel or PDF page, any text inside images.

## Correct a published post that fails the pass

- Esta skill solo decide QUÉ se corrige: el término o calco que no pasó la pasada. El procedimiento de corrección vive en `social_publishing_standing_authorization`, sección «Correct a published piece that fails a gate».

## Conectores

- La selección, el alta y la verificación de conectores e IAs externas rigen por su sede única: `gestor_ias_conectores` (matriz viva). Ningún conector se busca ni se instala por fuera de esa matriz.

## Websites

- [LinkedIn](https://www.linkedin.com/) for publishing, editing and deleting the user's posts. Carry the exact approved Spanish text and media into `browser.browse` and verify the live post there after publishing.

## Alternatives for better results

- When a piece exists in both languages, draft the Spanish version from the facts and sources rather than from the English sentences: each language carries its own angle better that way.

- Ask the user to judge only the phrases you flagged as doubtful; never send the whole piece back for another full review.
