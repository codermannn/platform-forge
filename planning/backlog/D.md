# D · Reviewed GitOps

**Exit test** — Reject broken changes in CI and recover a healthy, working shop through Git.

**Revisit** — HOPS VII 08b–08e and VIII

## [D01] Validate what actually gets deployed

3 h · Medium · Delivery · Needs C09

Extend the existing check target. Combine unit tests, YAML duplicate-key detection, JSON parsing, actionlint, Kustomize builds, schema checks and generated-file drift in one entry point. List missing CRD schemas.

- [ ] **Pass** — A clean clone passes without cluster access. A repeated generation leaves no changed or unexpected files.
- [ ] **Challenge** — Introduce a bad field, duplicate key and stale generated policy separately. Each fails for the expected reason.
- [ ] **Evidence and recovery** — Commit regression fixtures and outputs. Remove temporary faults and verify clean status.

## [D02] Guarantee one conclusive PR result

3 h · Hard · Delivery · Needs D01

Run the local gate on every PR with read-only permissions and SHA-pinned Actions. Use an always-evaluated aggregate check. Configure main protection where supported.

- [ ] **Pass** — A passing change and a docs-only change both report the named result. No pull request job needs deployment secrets.
- [ ] **Challenge** — A failed job or unexpected skip cannot produce a green gate. Check a cancelled run and rerun the latest revision.
- [ ] **Evidence and recovery** — Keep PR links and ruleset evidence or a manual checklist. Restore the working workflow before requiring it.

## [D03] Build and scan only affected services

3 h · Hard · Delivery · Needs D02

Map paths to all nine contexts. Include shared proto, common build files, workflow changes and a deliberate initial-build mode for unchanged services (so E02–E05 can establish verified baselines without dummy code edits). Build native images, run a reviewed pinned scanner and generate a matching CycloneDX SBOM with immutable subject metadata, platform, signature/attestation readiness.

- [ ] **Pass** — A frontend-only change selects one job, shared inputs select all consumers, a docs-only change has a deliberate empty plan and the explicit initial-build path selects all requested unchanged services.
- [ ] **Challenge** — A failing scan fixture blocks the aggregate. A scanner outage is distinguishable from a finding and does not pass; an SBOM subject or platform mismatch is rejected.
- [ ] **Evidence and recovery** — Save the selection matrix, initial-build invocation and SBOM subject location. Revert to building every service if selection is unreliable.

## [D04] Draw the GitOps trust boundary

2 h · Hard · GitOps · Needs D02

Write ADR 0003. Assign kind, Cilium and Argo CD bootstrap to pinned scripts, and in-cluster desired state to Argo. Define repository, revision, protected configuration paths and team destinations.

- [ ] **Pass** — Every managed object has one writer. A preflight detects foreign owner URLs and names all credentials needed to rebuild.
- [ ] **Challenge** — Review a proposed tenant edit targeting platform namespaces or the Argo namespace. Identify which check will prevent it.
- [ ] **Evidence and recovery** — Commit the ownership table and revoke any temporary credential. Keep the last manual deployment procedure.

## [D05] Sync one harmless app with read-only access

3 h · Hard · GitOps · Needs D04

Bootstrap Argo with verified values, repository read access and a restricted AppProject. Start manual sync in a test namespace. Control who edits the parent source.

- [ ] **Pass** — Argo reports the expected Git revision, Synced and Healthy. The running test reflects the revision.
- [ ] **Challenge** — A test Application aimed at an unauthorised destination is rejected. Confirm the deploy credential has no Git write scope.
- [ ] **Evidence and recovery** — Save project and sync evidence with secrets removed. Delete only the probe application after checking cascading behaviour.

## [D06] Transfer the shop without competing writers

4 h · Hard · GitOps · Needs D05

Adopt namespace prerequisites, registry secrets, policies, routes and team overlays in order. Use an ApplicationSet over approved paths and per-team AppProjects. Decommission manual apply for owned objects.

- [ ] **Pass** — The expected inventory by name matches live applications and revision, each is healthy and a purchase succeeds.
- [ ] **Challenge** — A missing child fails the inventory gate even if the others are healthy. A tenant RoleBinding or foreign project request fails review or enforcement. Check that a tenant cannot choose a privileged project through a directory name.
- [ ] **Evidence and recovery** — Save desired-versus-live inventory. Pause the affected reconciliation before restoring the last known ownership boundary.

## [D07] Prove self-healing, pruning and Git rollback

3 h · Hard · GitOps · Needs D06 D03

Enable automated sync deliberately after inspecting diffs. Limit prune experiments to a disposable object. Include explicit replica ownership where appropriate.

- [ ] **Pass** — An out-of-band change to a managed field heals. An obsolete disposable ConfigMap is pruned without deleting shared data.
- [ ] **Challenge** — Merge a valid selector regression in the isolated lab. Show why schema and sync alone miss lost endpoints.
- [ ] **Evidence and recovery** — Revert through a PR. Time first failure to three successful probes and attach revision, endpoint and recovery evidence.
