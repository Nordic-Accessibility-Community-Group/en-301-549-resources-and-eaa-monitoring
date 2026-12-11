# Event-driven EAA Privacy Gate

PR creation, updates, reopening, readiness, edits and closure trigger `EAA privacy PR signal`.
It has no secrets, token permissions, checkout, artifacts or caches. Its completion
starts the trusted dispatch workflow from the default branch, even if the signal
fails. A push to main also starts dispatch so open PRs are checked against the new
base. Manual dispatch remains available for recovery. No timer is required.

The dispatch workflow executes only its fixed inline code from main. It does not
load PR code, files, artifacts, caches, event strings or result reports. It sends a
fixed request to the controller's `trusted-privacy.yml` on main. The controller
re-fetches every open PR in its configured repositories and publishes the actual
check from App 6166888. A successful signal or dispatch is never merge approval.

## Protected setup

Before enabling these workflows, create environment `privacy-gate-dispatch` in
each monitored repository. Select deployment branches and tags: allow **branch
main only**, no tag rules and no PR refs. Do not select all protected branches.
No required environment reviewers are needed for unattended dispatch.

Store `EAA_GATE_DISPATCH_TOKEN` only in that environment, never as a repository
secret. Use a fine-grained token owned by `erikgustafsson`, selected repository
`eaa-privacy-gate-control` only, with Actions read/write and mandatory metadata
read. No Contents, Workflows, Checks, Administration or other repository access
is needed. GitHub's Actions permission also permits other Actions operations;
it is not a dispatch-only permission. Set and track an expiry and rotate before
expiry. Never put the value in chat, logs, files, PRs or command arguments.

The App private key `KONTROLLKOD` stays only in the controller's existing
main-restricted environment. The dispatch token cannot write checks or code.
Keep the required `EAA Privacy Gate` check bound to App 6166888, strict base
updates and existing human merge requirements. Do not enable `pull_request_target`
or change fork workflow approval policies for this setup.

## Activation and verification

1. Configure and verify the environments before merging the workflow PRs.
2. The maintainer merges testing first. A workflow PR cannot activate its own
   trusted dispatcher: that file must already be on default main.
3. Open a harmless test PR, then push another harmless commit and reopen it.
   For each current head verify automatic signal, dispatch, controller run and
   successful EAA Privacy Gate from App 6166888 without manual controller start.
   Confirm the App check uses the current head/base, not just a green dispatch.
4. Also verify two simultaneous PRs, a PR closing or changing during scanning,
   a fork awaiting platform approval, and a PR altering/removing the signal.
   Confirm unrelated PRs continue to be checked and no bypass creates approval.
   Repeat for live after its separately approved merge. Close fixtures unmerged.
   Check a new main push refreshes open PR checks; no automatic merging.
5. Only after both repositories pass, merge the controller PR removing cron.
   Keep manual controller dispatch for recovery; retain all backups.

Platform approval for first-time fork contributors can delay the signal. Suppressing the signal cannot create or forge an App approval. It may delay
checking until another controller run. Any approval still requires the separate
controller to scan the current candidate. A failed/missing dispatch or expired credential must be investigated;
never substitute a same-named GitHub Actions job for the dedicated App check.
If the controller run fails, recover after fixing the cause using manual dispatch.
Concurrent signals can be coalesced because each controller run reads all open
PRs afresh. A PR updated during scanning fails closed and its new signal retries.

## Changes to this setup

Changes to trusted dispatch code or credentials require maintainer review on
main. A PR cannot alter the dispatcher used to check itself. This does not defend
against an administrator intentionally changing already-trusted main or rules.
Do not migrate old repository history or touch correspondence/public content.
