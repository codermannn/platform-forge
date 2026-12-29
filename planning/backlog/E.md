# E · Trusted releases

**Exit test** — Deliver a signed digest to the local cluster and revert to the previous verified release without rebuilding.

**Revisit** — HOPS VIII and X supply chain

## [E01] Choose what image identity the cluster will trust

2 h · Hard · Delivery · Needs D07

Record ADR 0004 documenting the approved GHCR repository, scoped reader access, issuer, trusted workflow identity, retained evidence (scan, matching SBOM, signature, attestation subject and platform), rollback window, private pull credentials, storage costs and signing metadata exposure. Default to direct GHCR pulls for signed workloads. Keep the C02 lab registry for local bootstrap experiments.

- [ ] **Pass** — An isolated reader can fetch an approved sample by immutable digest. Document approved repository, reader access, identity, retained evidence, rollback window, index versus platform manifest and where signatures are stored.
- [ ] **Challenge** — A mismatched target architecture, mutable tag or mirror without verification material is rejected by the design review.
- [ ] **Evidence and recovery** — Keep the decision and trust diagram. Revoke sample credentials and retain the working local release.

## [E02] Publish verified baseline A from trusted main

3 h · Hard · Delivery · Needs E01

Separate PR checks from a guarded default-branch publish workflow. Scope package write to publishing. Use the D03 initial-build path to publish a known-good main revision of catalog as baseline A to the approved GHCR repository, push once and scan the exact registry digest with a matching SBOM and correct platform.

- [ ] **Pass** — A known-good main commit produces baseline A in the approved GHCR repository with amd64 platform, scan result, matching SBOM and immutable subject. Deployment-only edits do not republish.
- [ ] **Challenge** — Run a failing fixture. A failed scan, wrong platform or wrong branch cannot reach signing or promotion.
- [ ] **Evidence and recovery** — Save the run ID, commit, repository, platform and baseline A digest. Mark failed artifacts ineligible and leave the current deployment intact.

## [E03] Sign and independently verify baseline A provenance

3 h · Hard · Security · Needs E02

Grant OIDC signing rights only to the trusted job. Sign baseline A's accepted digest and attest its matching SBOM with Cosign. Independently validate scan, matching SBOM, signature, issuer, full workflow identity, repository, main ref, correct platform and immutable subject.

- [ ] **Pass** — Independent verification of baseline A succeeds from a separate environment with read access, confirming issuer, trusted workflow identity, repository, platform and immutable SBOM subject match.
- [ ] **Challenge** — An unsigned candidate, wrong platform and mismatched workflow identity all fail. Distinguish missing registry access from invalid evidence.
- [ ] **Evidence and recovery** — Keep redacted verification results for baseline A. Quarantine rejected candidates and retain the current running deployment.

## [E03a] Migrate catalog reference to verified GHCR baseline A

3 h · Hard · GitOps · Needs E03

Configure scoped GHCR reader access separately and migrate the full catalog image reference (repository and digest) from the local lab registry to verified baseline A in a reviewed change. Keep the pre-migration configuration available until acceptance and never exempt the migration from the new promotion policy.

- [ ] **Pass** — After reviewed migration of repository and digest, a cold pull of baseline A succeeds, live image identity matches the verified GHCR digest and a synthetic purchase passes.
- [ ] **Challenge** — Simulate a failed migration pull or policy rejection; stop without exempting the change and confirm the pre-migration approved configuration remains restorable under the migration procedure.
- [ ] **Evidence and recovery** — Record the exact commit, pre-migration reference, repository, baseline A digest, attestation subject, platform, reader-access setup and purchase outcome. Restore the pre-migration configuration if migration fails.

## [E04] Promote distinct candidate B through a digest-only PR and revert to A

3 h · Hard · GitOps · Needs E03a

Build a distinct candidate B through the same trusted pipeline in the same approved GHCR repository. Recheck retrievability and full proof (scan, SBOM, signature, workflow identity, issuer, platform, immutable subject) for both A and B. Change only the digest from A to B in a reviewed PR; deployment edits must trigger no new image build.

- [ ] **Pass** — Only the digest changes in the same repository. Tie commit, workflow, digests, Git revision, node manifest and live image to a successful purchase on B, then revert to A without building, verify the actual running image is A and prove purchase again.
- [ ] **Challenge** — Reject missing A, missing evidence, identical A/B, a mutable tag or an unexpected repository before rollout. Confirm the deployment edit triggers no new image build.
- [ ] **Evidence and recovery** — Record full evidence chain for both A and B, purchase outcomes on B and after revert to A, and keep B quarantined if later faulted.

## [E05] Roll out the initial migration and release contract to remaining contexts

4 h · Hard · Delivery · Needs E04

Apply the same verified initial migration (baseline build, verification, scoped reader access and reviewed full-reference migration) per remaining context in small team batches. Test the disabled load generator's pull without generating traffic. Keep upstream Redis and later platform images separate. Bound concurrency and Actions spend. Split further by team batch if work exceeds four hours.

- [ ] **Pass** — All nine contexts have verified GHCR baselines, corresponding locks and successful cold pulls, including the disabled load generator with traffic kept at zero. A full synthetic purchase works after promotion, and local developer builds cannot promote unsigned artifacts.
- [ ] **Challenge** — Make one matrix leg fail in a test plan. A partial set cannot silently appear as a complete release; verify Redis stays tracked separately.
- [ ] **Evidence and recovery** — Record exact commit, repository, digests, attestation subjects, platform and purchase outcomes per batch plus an exception register. If a batch fails, stop and restore the last verified batch.

## [E06] Recover service and source separately, then tag v0.2

3 h · Hard · GitOps · Needs E05

Prepare an isolated synthetic fault disabled by default that passes readiness and artifact verification. Define an abort timer. Use synthetic orders only. If faulty source reached main, require a reviewed source revert or repair. Keep service recovery timing separate from clean source rebuild validation.

- [ ] **Pass** — Restore service by reverting the deployed digest without rebuilding, capturing the abort timer, live identity, three successful purchases and elapsed recovery time, while quarantining the bad candidate. Separately prove source health by removing fault activation and testing a clean build of the exact proposed tag commit in isolation with default settings (regression and purchase checks).
- [ ] **Challenge** — Show why signature, readiness and schema checks passed for the faulted digest, and prove the release fails if the clean tag-commit build breaks even while the running lab is healthy. Confirm the candidate tag resolves to the owner-approved commit and never move a published tag silently.
- [ ] **Evidence and recovery** — Save separate service-recovery and source-health records, owner release approval for the exact commit, tag-resolution check and clean default-settings test replay from the tag. Stop on commit/tag mismatch.
