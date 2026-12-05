> ⛔ **FRENTE CERRADO HASTA ENERO (2026-11-07) — protocolo dormido, NO ejecutar (bandera agregada 2026-11-15, auditoría de skills):** el frente Amazon Jobs está cerrado por orden de Sergio hasta enero; esta skill se conserva como registro del protocolo (PIN de bóveda, OTP por vía protegida) para cuando el frente se reabra por orden expresa. No iniciar sesiones, barridos ni postulaciones en el portal desde esta skill mientras la marca esté puesta.

# Amazon Jobs Candidate Portal

## Use the Jobs credential, not the shopping credential

- Treat account.amazon.jobs as separate from amazon.com shopping even with the same email; on the candidate portal use only the account.amazon.jobs vault entry.
- Before anything is submitted, check which vault entry filled the login form; stop if the protected fill took the amazon.com entry or cannot be made to use the Jobs entry.
- When the fill cannot be corrected, ask the user to take over the session or update the Jobs entry through the secure credential card; never test a credential you know belongs to the other account.
- Fill the candidate PIN from the vault when the portal asks: the PIN belongs to the Jobs account flow.

## Protect the login from lockout

- Stop after two failed password attempts and try no further variants: repeated failures can lock the account temporarily.
- Before an attempt, confirm a dictated password's exact form character by character, including capitalization and whether a trailing period belongs to the password or only ends the sentence.
- Count every variant as a full attempt, even a single letter-case change or a final punctuation mark.
- Keep passwords out of chat logs, memory files and this skill; store them only in the account.amazon.jobs vault entry.

## Pass the verification code the protected way

- When the portal asks for a code, search Gmail for the recent verification message from Amazon Jobs' notification sender (the automated no-reply address at the jobs.amazon.com domain), following the Gmail connector doc (`/opt/hatch/connectors/gmail/CONNECTOR.md`).
- Pass only the protected credential reference the read returns into the browser task with `browser.steer_task` for credential fill.
- When a read returns the raw code instead of the protected reference, close the browser task without retries and report the login as blocked; never relay or log a raw code.
- Allow at most one code resend per cycle; close the cycle as blocked when the second code also fails.

## Verify the result on screen

- Before reporting done, confirm an application or withdrawal from the on-screen portal counts, such as active and archived totals.
- Verify a job posting inside the live browser task on its detail page: a text fetch cannot resolve the portal detail route and returns a generic page.
- Build the detail route with the full job id, JOB-US prefix included, and no locale segment before the app path; treat the detail page as the truth over listing counts.

## Websites

- [Amazon Jobs](https://hiring.amazon.com/) for the candidate portal, applications and withdrawals. Carry the exact job id into `browser.spawn_task`; verify the outcome on the portal screens there.

## Alternatives for better results

- When the vault state is uncertain, prefer a user takeover of the live session over repeated credential attempts: one manual login avoids a lockout and proves which credential works.
- When two distinct credentials have failed, reset the Jobs password through the portal email flow instead of guessing further variants.
