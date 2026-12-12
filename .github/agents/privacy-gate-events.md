# Event-driven EAA Privacy Gate

PR creation, updates, reopening, readiness, edits and closure trigger a secret-free
`EAA privacy PR signal`. Its completion starts `eaa-privacy-check.yml` from default
main, even if the signal fails. A push to main also starts a check of open PRs.
No timer is needed for normal operation.

## Trusted execution

The main-only job checks out a reviewed full-SHA-pinned version of
`erikgustafsson/eaa-privacy-gate-control`, never the candidate repository. It runs
that release's `event.py`, which validates workflow/repository context and obtains
a short-lived token from the existing EAA Privacy Gate App. The token is limited
to the current repository with Contents read, Pull requests read and Checks write.
No new App permission, personal token or external server is required.

The scanner and policy stay in the separately protected controller. PR objects
are fetched as data, never checked out or executed. No PR artifacts or caches are
loaded. The App key is exposed only to the trusted check step, not the checkout
step or signal. The event payload cannot select code, policy, refs or installation.

Keep the required `EAA Privacy Gate` check bound to App 6166888, strict base updates
and existing human merge requirements. A green signal or Actions job does not
replace the App result. A PR changing this workflow cannot change the default-main
workflow checking itself; a signal removed by a PR cannot forge App approval.
This does not defend against an administrator changing already-trusted main/rules.

## Existing-key setup

The prepared environment `privacy-gate-dispatch` now hosts the App check directly;
its name is retained to avoid replacing already-configured protection. It must
allow **branch main only**, no tags or PR refs, no administrator bypass, and no
required environment reviewers for unattended checks. Never allow all branches.

The maintainer must store the existing App PEM as environment secret `KONTROLLKOD`
in each monitored repository. Do not create a personal dispatch token. GitHub does
not share secrets across these repositories or reveal an existing encrypted value.
Enter the saved PEM privately; never show it in chat, logs or command arguments.
Do not put the key in repository-wide secrets. The App key can authenticate both
configured installations, so trusted main/environment administrators in both
repositories are within the credential trust boundary. The original controller
key and restricted App installations/permissions remain unchanged.

## Activation order

1. Maintainer merges the controller runner first, with the old timer temporarily
   retained. Finalize both workflow pins to that reviewed release on main. If
   squash merging changes the commit ID, update and re-review the pins first.
2. Verify the main-only environment rules and install `KONTROLLKOD` in each.
3. Maintainer merges testing. Open a harmless PR, push a harmless commit and
   reopen it. Verify automatic signal and App checks on each current head with
   no manual controller start. The workflow PR cannot activate its own trusted
   checker until it is on default main.
4. Verify simultaneous PRs, closure/change during scanning, main changes, a fork
   awaiting platform approval and a PR altering/removing the signal. Unrelated
   PRs must still be checked. Never run PR code with credentials to unblock one.
5. Repeat for live after its separate maintainer merge. Close fixtures unmerged.
   Only after both event paths are verified remove the controller timer in a
   separate reviewed change. Manual recovery remains. Keep all backups.

Every event checks current open PRs in its repository, so coalesced queued events
still cover current candidates. Exceptions are isolated and incomplete operations
fail visibly. If no later event occurs, recover a technical failure manually after
fixing its cause. Fork contributor approval can delay the signal. Suppressing a
signal may delay checking until another event but cannot create or forge an App
approval. Do not change fork-approval policies or enable pull_request_target.

The workflow verifies that its pinned controller commit is an ancestor of the
controller main fetched at checkout before exposing the App key. An unmerged
controller commit or an obsolete pin after squash merge fails this release gate.
