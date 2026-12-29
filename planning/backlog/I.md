# I · Independent release

**Exit test** — Onboard a team, restore real test state, rebuild and defend v1.0 without the reference open.

**Revisit** — HOPS VI recovery, VIII–XI and final review

## [I01] Generate a complete tenant from one declaration

4 h · Hard · Platform · Needs H07

Combine teams, roles, AppProjects, ApplicationSet conventions, access policy, quota and network defaults. Add a cost and capacity estimate per tenant. Document the platform-controlled inputs and who may change them.

- [ ] **Pass** — A new team produces deterministic reviewed diffs and a valid empty destination. Existing teams show no unintended changes.
- [ ] **Challenge** — A collision, unknown owner, arbitrary destination or over-budget request fails validation. Prove regeneration preserves WAF and seccomp settings.
- [ ] **Evidence and recovery** — Keep the golden diff and fixtures. Remove the synthetic tenant in dependency order and re-render twice.

## [I02] Onboard another team using the guide alone

3 h · Hard · Platform · Needs I01

Use a fresh synthetic developer and the guide to add a small signed service by PR. Separate platform approval from a developer’s allowed actions and disclose any role-play.

- [ ] **Pass** — The service is healthy, reachable only as designed, visible to the team and observable. Record time, steps and every manual intervention.
- [ ] **Challenge** — Attempt a forbidden cross-team change. Confirm existing purchases remain healthy while adding and removing the service.
- [ ] **Evidence and recovery** — Record a demo and edit the guide where you hesitated. Revoke access and retire only the test resources.

## [I03] Test resource resilience before the final build

3 h · Hard · Lab · Needs I02

Use observed demand to tune requests, limits and rollout surge. If headroom permits add a second worker for this drill. Use spread and disruption budgets only for selected replicated workloads.

- [ ] **Pass** — Demonstrate a controlled voluntary disruption or rolling restart with measured request impact. Account for scheduling capacity and API health.
- [ ] **Challenge** — Show a fixture where a single replica and strict budget block eviction. Distinguish node redundancy from VM failure.
- [ ] **Evidence and recovery** — Save the capacity sheet and trade-off. Restore scheduling and stop temporary replicas before the next test.

## [I04] Back up something Git cannot recreate

3 h · Hard · Operations · Needs I03

Write ADR 0009 classifying disposable, generated, externally held and persistent state. Set numeric recovery time and data loss objectives before the drill. Start with a proposed 90-minute rebuild and at most one missed synthetic write, then justify any adjustment from measured timings. Back up a synthetic persistent record outside kind.

- [ ] **Pass** — A fresh disposable volume or database recovers the recorded value and checksum. Record the exact snapshot time, duration and restore prerequisites.
- [ ] **Challenge** — A corrupted copy fails validation. Show which newer record would be lost and what would happen to keys and credentials.
- [ ] **Evidence and recovery** — Retain a verified protected backup outside Git and the VM where feasible. Remove scratch data only after successful comparison.

## [I05] Prove a cold rebuild from documented inputs

4 h · Hard · Lab · Needs I04

From a fresh clone and an empty named lab, run staged bootstrap from pinned inputs. Inventory required remote packages, separately held secrets and any warm caches. Restore the I04 record.

- [ ] **Pass** — Time API, networking, GitOps, login, first purchase, alert path and data recovery. Compare actual loss and recovery time to ADR 0009.
- [ ] **Challenge** — Interrupt one stage and resume. An absent required application or unavailable digest must fail explicitly. Test expired access after restore.
- [ ] **Evidence and recovery** — Save timings and any manual intervention. Return to the last working stage, fix the scripts and rerun failed gates before closure.

## [I06] Run the full release incident without hints and separate source recovery

3 h · Hard · Operations · Needs I05

Deploy the isolated synthetic fault (disabled by default) under bounded traffic. Use only runbooks and documented interfaces to diagnose. Capture the last good digest first. If faulty source reached main, require a reviewed source revert or repair separately from service rollback.

- [ ] **Pass** — Restore service by reverting the deployed digest without rebuilding: capture the user symptom, actual notification, abort timer, live identity, three successful purchases, elapsed recovery time and alert resolution while quarantining the bad candidate. Separately remove fault activation and pass a clean isolated build of the exact proposed tag commit with default regression and purchase checks.
- [ ] **Challenge** — Check a healthy readiness probe during failure, prove recovery restores purchases, access isolation and the expected running digest, and show the release fails if the clean tag-commit build breaks while the running lab is healthy.
- [ ] **Evidence and recovery** — Attach separate service-recovery and source-health records, timeline and regression test. Remove fault controls and traffic, verify no stale grants and assign any remaining risk.

## [I07] Publish the internal v1.0 evidence pack and close the lab

3 h · Medium · Delivery · Needs I06

Assemble a diagram, decision index, bootstrap guide, card-to-proof index, five-minute demo and limitations. Check links and secrets. Require owner release approval for the exact tag commit before tagging. Review actual hours, blockers and deferred ideas.

- [ ] **Pass** — An unaided walkthrough covers onboarding, a denied caller, recovery and rebuild evidence. Every release gate has a commit and observed result. Confirm the v1.0 tag resolves to the owner-approved commit and replay the clean build/default-settings test from the tag before declaring success.
- [ ] **Challenge** — Audit for leaked secrets, unsupported claims of high availability or independent review, leftover containers, credentials, lab DNS and unbounded storage. Stop on any commit/tag mismatch and never move a published tag silently.
- [ ] **Evidence and recovery** — Record owner approval, tag-resolution and tag-replay proof, teardown, retained backups and revoked temporary access. Close the milestone and archive completed work after the retrospective.
