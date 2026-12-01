# LinkedIn Verification Circuit Breaker

## Activation scope

- **YES:** before every LinkedIn task — manual, delegated or scheduled — that touches the web session (profile, comments, invitations, likes, direct browser publishing), and to publish pre-authorized series through Buffer while the account rests. **NO:** for work outside LinkedIn; and it never holds the Buffer queue.

## Check the account state before starting

- Before any LinkedIn task — manual, delegated or scheduled — read the shared rest state at `~/workspace/linkedin-daily/account-rest-state.md`.
- Start LinkedIn browser and session work only when the rest state is clear or the user has said he cleared the check and asked for a retry.
- When the rest state is active, end a browser or session task at the starting check, record it as skipped for the same episode and send no new alert for that episode.
- While the account has shown any verification in the current episode, run LinkedIn browser tasks one at a time; never two in parallel on the same account.
- Treat the rest state as a hold on the flagged web session only — profile work, comments, invitations, likes, direct browser publishing — never as a hold on the Buffer queue described below.

## Publish pre-authorized series through Buffer while the browser route rests

- Queue every piece of a pre-authorized series through Buffer at its recorded slot even while the rest state is active: the Buffer queue is the designated channel for those series and does not operate the flagged web session.
- Before adding a piece, check the Buffer queue limit and the already queued posts, and verify the queued time in the user timezone inside Buffer before leaving the run.
- Never report a pre-authorized piece as blocked by a LinkedIn verification, nor hold it for per-piece permission, until the Buffer queue has been tried and a check inside Buffer itself proves the queue cannot take it.
- Report a Buffer-queued piece as queued with its slot, and as published only after it goes out: queued, draft and live are three different states in every report.
- Defer only the steps needing the live session, such as the first comment, until the rest state clears, and state plainly in the closure report that they are pending the clear instead of holding the publication itself. (The circuit is publish → first comment → report URL.)
- Keep every other alternate route, including any browser workaround, subject to the rest state unless the user designates that route for the series in the standing record.

## Pause at the first verification and cut at the second

- Pause the browser or session task at the first security check, reCAPTCHA, robot challenge or message that the site needs an action only the user can take.
- Never solve, reload or retry past the challenge by automation inside the same task, and never hand the blocked work to a second parallel task to get around the pause.
- Report the pause at once in one short line and wait for the user to clear the check in person.
- Continue the same task once, cautiously, after the user says he cleared the check in person: that in-person clear is the path that let the Daily Pulse task complete and publish.
- Cut the task at the second verification in the same episode, whether it appears in the same task after the in-person clear or in a later task in that episode.
- Before ending the turn after the cut, write the episode into the rest state: date and time, the task that found the second challenge, and the action the user must take to clear it.
- Treat the second verification as proof the account is still flagged; do not test the account again in the same episode.

## Report the block once per stage

- Report the first pause once and the cut once, each in the chat that owns the blocked task, in one short line naming what was blocked, the account state and what resumes it.
- Give the solution already in motion and its state instead of a long explanation of why the challenge appeared.
- Keep working on off-platform preparation during the pause and the rest — drafts, research, files — and say plainly which part is ready and waiting on the check.
- State in the same report which pre-authorized pieces went into the Buffer queue during the pause, so a paused session never reads as a stopped series.

## Resume through one cautious run

- Resume browser and session work after a cut only after the user says he passed the check in person or asks for the task to be retried.
- Treat the user passing the check in person as permission to test the automated route once, not as proof that the automated browser is cleared.
- Clear the rest state only when that single resume run finishes its LinkedIn work with no new verification.
- Inside the resume run, work the queued LinkedIn actions in priority order, starting with the one the user asked for most recently, and add any first comment deferred while the Buffer pieces went out.
- Apply the same pause-and-cut rule inside the resume run: pause at its first verification for an in-person clear, restore the rest state at its second.

## Human-paced operation (Sergio's standing order, 2026-11-21)

- Every LinkedIn browser run — manual, delegated or scheduled — moves at a human pace: look at the page first, pause between actions, scroll naturally, read before acting; never chain rapid actions or open many pages in quick succession. Rapid, repeated web-session activity is what escalated into the account's 48-hour restriction (record of 2026-11-07).
- Nothing in a LinkedIn run may look faster than a person doing it by hand; when in doubt, slow down and do less per run.
- Every browser brief for LinkedIn must carry this pacing instruction explicitly, together with the rest-state check.

## Websites

- [Buffer](https://buffer.com/) for the queue of the pre-authorized LinkedIn series.
- [LinkedIn](https://www.linkedin.com/) for posts, comments, invitations and profile work through `browser.browse`; the task returns the exact point where a verification stopped it.

## Alternatives for better results

- Prepare the full text, media and target list before the resume run, so the single cautious run spends its time publishing, not drafting.
- Drop the blocked action to the end of the queue when another queued LinkedIn action matters more to the user, and confirm that order in the episode report.
