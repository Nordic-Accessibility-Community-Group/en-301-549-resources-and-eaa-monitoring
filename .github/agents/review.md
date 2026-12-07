# Shared language and PR review

## Isolated source fidelity

After presentation, translated or meaning-sensitive new wording receives an independent source-to-wording check in every source language, including shortened wording. Start a separate reviewer with no conversation-history fork (`fork_turns="none"`). Give only [the neutral brief](language-verification.md), original passages with sufficient surrounding context/cross-references, source URLs/sections and exact proposed wording. Exclude workflow/research instructions, records, evidence statuses, conclusions, PR discussions and desired verdicts. The reviewer may retrieve necessary context within the remaining budget.

Record excerpts, literal renderings, exact reviewed wording, source references, Supported / Correction needed / Ambiguous verdicts, reviewer/date and limits. Recheck corrected final wording. Material ambiguity is a Before PR issue: resolve, narrow or omit the affected addition. Do not demand a fluent human by default. A Supported language verdict does not verify legal applicability, change evidence status or approve a PR. If isolation is unavailable, record not performed rather than a same-context self-review.

## Isolated readability

Sanctions and enforcement public wording receives a separate no-history B2 readability review. Give only the proposed public text and a neutral brief to identify exact unclear wording and suggest corrections without adding facts. Do not include research records or prior findings. Recheck corrections; meaning-sensitive changes return to source fidelity. Monitoring retains its source-fidelity requirement and concise presentation checks; this consolidation does not add a new mandatory reviewer to that workflow.

Source-fidelity/readability reviews are not applicable to process-only changes without public wording. Reviewers remain distinct even if their results share one version-bound report. Historical reports are not overwritten or combined into an implied current verdict.

## PR review and description

Open drafts against the testing repository unless the user explicitly authorises a live-repository PR; never write main directly. Before PR creation resolve accuracy blockers, or omit/narrow affected assertions. A tick requires evidence of resolution, not an AI approval claim.

Use these three headings, in this order, for every new or rewritten PR description:

### Reviewer, summary:

Briefly explain the problem and resulting change in plain language. Usually one short paragraph is enough. Include only scope, source links and qualifications that help the reviewer understand the change. Describe the final diff, not the work history.

### Reviewer, confirmation needed:

For every PR that changes public-facing content, list concise, concrete maintainer review checks before merge. Identify the affected page and country, the exact new or changed claim or route, and the scope or qualification the reviewer must confirm. Link the public diff and supporting official evidence where useful. Completed source-language, readability, agent PR reviews and automated checks do not replace human review of the proposed publication. Never use “None beyond ordinary review” for a PR with public-facing changes, even when all agent checks pass.

For research-only or process-only PRs with no public-facing changes, “None beyond ordinary review” is permitted when no concrete additional decision remains. Do not ask the reviewer to repeat completed technical checks or investigate unrelated known issues. Recheck this section against the final diff whenever scope changes and before handing off any PR. Human maintainer review remains required; preparation or agent review is not approval to merge or publish.

### Repository checks:

Summarise relevant validation and review results, CI status, known failures and remaining technical limits. Distinguish failures introduced by the PR from pre-existing failures. Link detailed reports, source-to-wording reviews and testing PRs instead of copying logs, hashes or long checklists into the description. Keep non-blocking follow-ups here, with a record link when useful; do not present them as required reviewer confirmation.

Keep all three sections concise and separate reader-facing changes, required reviewer actions and technical evidence. Scale detail to the change; avoid repeating facts across sections. Retain detailed file groups, source/publication languages, reviewer isolation, exact reviewed wording/version, corrections and rechecks in linked evidence or version-bound reports where applicable. Do not claim completed human review or CI from an AI result. Rewrite stale descriptions after scope changes. This structure replaces the former “Manual checks before merge” description heading without removing evidence or approval requirements.

Enforcement and sanctions require a separate no-history PR reviewer given the actual GitHub PR/head/diff, evidence records, this checklist, domain specification and completed review reports. It may read research conclusions and must be different from language reviewers. Check claim-to-evidence mapping, final wording, authorised scope, blockers, preserved history, tests and description. For infrastructure, check behaviour, fixtures, instructions and preservation; no new legal research. Monitoring follows its existing draft evidence/diff review and one-time post-draft check; do not silently add an independent-agent gate there.

Store version-bound reports with reviewer isolation, exact scope, findings/dispositions and unreviewed material. Existing monitoring comparisons live in review_note; sanctions reports and enforcement reviews retain their current locations until a storage migration. A completed review may return changes needed. Read the actual head again after publication; evidence/wording changes invalidate affected reviews, while a report-only follow-up does not require retranslating unchanged text. Human maintainer review remains required; never approve, merge or enable auto-merge.
