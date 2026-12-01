# Job Vacancy Hard Filter

## Activation scope

- **YES:** vacancy sweeps and candidate evaluation against the recorded hard filters, before presenting any vacancy. **NO:** for maintaining portal profiles (`job_portal_profile_maintenance`), applying, or drafting recruiter messages (`recruiter_correspondence_from_strength`).

## Run the hard filters first

- Read the user's recorded job filters before searching, covering career lane, spoken English limit, written English allowance, location and Nevada eligibility, transport and distance, schedule exclusions, physical limits and excluded role types.
- Treat every recorded filter as a hard gate, not a preference to weigh against an otherwise attractive vacancy.
- Drop a vacancy on the first failed gate and record which gate it failed; never present it with a warning attached.
- When none pass, close the sweep with zero vacancies; never fill the list with near misses to make it look productive.

## Verify each candidate at the source

- Confirm the vacancy is still open on the employer's official portal or posting, and quote duties and requirements from that posting, not from an aggregator summary.
- Check the spoken work the role actually requires — phone closing, presentations, training, constant client calls — against the spoken English limit, and check applicant feedback sources when the posting understates that demand.
- Require a published salary or band, an identified employer and work site, and a verifiable distance from the user's home that fits the transport he actually has.
- Place a vacancy failing only on transport or one missing datum in a waiting state, labelled waiting; never present it in the same list as verified fits.

## Present only the passes

- Present each passing vacancy with what the job consists of, what it requires, hourly pay, estimated gross monthly pay, estimated net monthly pay with its assumptions shown, and distance from home. The net estimate procedure is fixed: run `scripts/sueldo_neto.py` with the vacancy's pay and hours and present the script's printed assumptions with the figure; never estimate the net freehand.
- When the task moves to applying, ask for the top of the published band, following the user's recorded practice.
- End every sweep with a one-line closure in the chat the user assigned to job search, stating the coverage checked and the result, even when the result is no news.
- Verify any candidate left waiting for a missing datum within the same delivery; never leave the datum pending without comment.

## Websites

- [Glassdoor](https://www.glassdoor.com/) for applicant interview feedback that reveals spoken English demand a posting does not state. Carry the employer and role into `browser.browse` and verify the feedback against the official posting.
- [LinkedIn](https://www.linkedin.com/) for career lane vacancies and employer pages. Carry the role title and location into `browser.browse` and verify openness and salary on the employer portal before presenting.

## Alternatives for better results

- Search the employer's own portal before aggregators: aggregator copies keep closed or altered vacancies alive longest.
- Re-run a waiting vacancy once its missing datum is published; never re-present it on hope in the next sweep.
