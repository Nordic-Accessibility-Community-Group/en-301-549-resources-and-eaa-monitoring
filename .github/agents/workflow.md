# Shared EAA workflow

## Scope and stages

Use only erikgustafsson/en-301-549-resources-and-eaa-monitoring-testing unless the user explicitly authorises another repository. Read current main, open PRs and pending branches before work and immediately before publication. Coordinate overlapping files; never overwrite another project's branch or discard its changes to resolve a conflict.

1. **Research:** capture existing assertions, provenance and uncertainties, then record actual source material and unresolved questions. Apply the relevant page checklist. Do not edit the public page at this stage.
2. **Verification:** independently compare each proposed claim against its evidence under [evidence.md](evidence.md). Separate source access from support for the claim. Record scope and incomplete checks; do not imply every item was checked.
3. **Presentation:** propose only supported changes using the applicable page specification. Keep essential qualifications visible and research narration in records.
4. **Review:** apply [review.md](review.md), including isolated source fidelity, readability where applicable and independent review of the actual PR.
5. **Delivery:** run common and page-specific checks, open or update a draft, correct findings and report the final actual head and check limits. Keep the same draft for corrections. Human maintainer approval remains required; never approve, merge, enable auto-merge, send correspondence or submit forms without authorisation.

Record important evidence in relevant research files and assess monitoring, sanctions, enforcement and future registered destinations under [evidence.md](evidence.md). Public scope and necessary research handoffs are distinct. A missing public result never means a missing research record should be silently discarded.

## Live review and sync-back

Live review corrections stay in their live PR. After every merge into `Nordic-Accessibility-Community-Group/en-301-549-resources-and-eaa-monitoring:main`, compare current live and testing main. Delivery is complete only when testing contains that live merge, or a reviewed no-change disposition records why no content transfer is needed. An open sync-back PR is pending, not completed delivery.

Before starting new testing work, check for live merges not yet incorporated and open sync-back PRs. Prepare or reuse the sync-back first; keep dependent work pending or base it explicitly on that branch. Unrelated work may continue without overwriting overlapping changes.

The existing PR-event automation may create and check one draft sync-back PR into testing under [the sync-back procedure](evidence-routing/README.md#live-merge-sync-back). Preserve both histories with a merge of live main into a branch based on current testing main; do not copy files wholesale, reset testing to live, or squash/rebase away the live ancestry. Preserve testing-only evidence, changes and pending work. Resolve mechanical conflicts from evidence; flag any substantive choice for maintainer review instead of silently choosing a side. Equal content alone does not establish shared ancestry.

Sync-back preparation is authorised; merging is not. Never approve, merge, enable auto-merge or write either main branch automatically. The maintainer must explicitly approve merging each sync-back PR. No new research, publication, schedule changes or correspondence is authorised by a live merge.

## Presentation formatting

In HTML tables embedded in Markdown, do not put an empty or whitespace-only line immediately before a `<p>` tag. Keep the paragraph directly after the preceding HTML line: a blank line can end the HTML block and cause indented markup to display as plain text/code. Check the rendered GitHub preview after editing table paragraphs. This rule applies to monitoring, sanctions, enforcement and future pages.

## Budgets and access

Unless the user specifies otherwise, research and verification share ten minutes per country and thirty minutes per multi-country run, at most two attempts per failing URL and two targeted follow-up searches per unresolved question. Stop at the first applicable limit. Record start time, remaining budget and attempt history in handoffs; reviewers and retries do not reset them. Record unfinished checks as unknown with the reason and next useful step. Presentation, validation and PR preparation may continue after research ends; fresh research waits for a newly authorised pass.

Use an ordinary browser for relevant reader/session failures when authorised; never submit a report, create an account, bypass access restrictions or infer success from a search snippet. Download needed reasonably sized documents within user authorisation; inspect relevant pages and disclose extraction/access limits.

The monitoring post-draft route check is an explicit separate bounded pass defined in [monitoring.md](monitoring.md). The watcher adds its per-run selection and browser-attempt limits. Neither exception creates an automatic new-country rollout.

## Blockers and scope

Classify issues as Before PR (could make a proposed assertion inaccurate), Before merge (supported assertion requiring a concrete remaining review), or Follow-up (does not affect supported additions). Surface Before PR issues immediately, specifying country/claim, consequence, needed action/evidence, owner and observable resolution. Resolve, narrow or omit affected additions before publication; continue unrelated supported work. Do not defer accuracy blockers as ordinary merge checks or manufacture blockers for every unknown.

Preserve contributor entries when public confirmation is missing; record their provenance limits. Keep infrastructure changes separate from new factual research/publication. Multi-country content work needs explicit scope. Monitoring normally uses one country per research PR and at most one monitoring country PR open; unrelated projects are not blocked unless files overlap. Other page-specific coverage and title conventions remain in their specifications.

## Validation

Run existing content checks and applicable domain validators/tests; record commands, results, reviewed versions and limits. Structural checks do not establish legal accuracy, readable prose or live-link reachability. The events-calendar verification-date script is a repository content check, not research verification; do not modify it for this work. Do not change GitHub Actions or operational state as an incidental part of content work. Report CI only from actual runs, and report unavailable checks honestly.

All public links follow the shared [presentation rules](presentation.md), including destination-language `hreflang` and visible-text `lang`.

Run `python3 .github/scripts/check-link-languages.py` for public link-language coverage. The audit records unresolved destinations explicitly; structural success is not proof that those destinations were verified. Recheck affected evidence when links or language versions change.
