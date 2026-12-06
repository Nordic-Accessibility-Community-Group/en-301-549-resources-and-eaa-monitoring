# EU27 watcher rollout validation — 6 December 2026

Process-only expansion authorised by the maintainer. The existing cloud watcher is to run Monday–Friday at 09:00 Europe/Stockholm; the original five remain on Friday. Country batches are in schedule.json. No country assertions or public pages are edited.

## Checks

- Exact 27-country EU set, each assigned once; all country record paths exist.
- 323 sources registered; all 76 original source entries retained unchanged. Existing operational discoveries and manual-pass source IDs retained where the same URL is not already registered. Registration is not source verification.
- Unique source IDs, valid source tiers and HTTP(S) destinations.
- Existing state comparator accepts the expanded inventory. A local no-observation simulation preserves every existing source, event, discovery record, run history and manual EU27 pass; new source slots remain pending with no last-good baseline. The simulated state was not published.
- All nine existing watcher regression tests pass. Whitespace validation passes.

## Limits and ongoing review

No fresh legal research or source-access checks occurred during configuration. Weekly priority is provisional for new countries; the runner must check authority relevance and use current records. The 30-minute research budget may leave deferred pages, which remain explicitly unfinished. A bounded monthly pass can disclose accepted access exceptions without claiming those pages were read. ASAE remains such an exception; its content is unknown. Historical five-country cycles and manual EU27 observations remain distinct from future recurring EU27 cycles.

The monthly independent five-page sample still requires maintainer review. Publication continues through country draft PRs and human review. The infrastructure draft may be used for configuration during rollout; it is not permission to merge it or write main. The cloud automation/state activation is verified separately after publication of this branch.
