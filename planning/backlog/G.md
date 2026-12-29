# G · Workload protection

**Exit test** — Reject untrusted workloads and unauthorised callers while legitimate purchases still work.

**Revisit** — HOPS X and XII

## [G01] Test admission rules before enforcing them

3 h · Hard · Security · Needs F09

Start Kyverno with narrow test scope. Add positive and negative policy fixtures to CI for digests, allowed registries, resources, security context and debug images. Document exceptions.

- [ ] **Pass** — A known good Pod passes CI and admission. A dry-run bad Pod fails with an actionable rule name after scoped enforcement.
- [ ] **Challenge** — Test a lookalike registry prefix, excessive limits and an invalid debug image. Check Pod admission even if a Deployment was accepted.
- [ ] **Evidence and recovery** — Record the fixture matrix. Restore audit mode only for the trial scope if a legitimate rollout is blocked.

## [G02] Enforce signatures where the Pod is admitted

4 h · Hard · Security · Needs G01

Teach the verifier to read the private package and check the actual signing identity. Start in a disposable namespace. Compare controller capacity, replicas and webhook failure behaviour in ADR 0007.

- [ ] **Pass** — A trusted digest is admitted. Demonstrate rejection of an unsigned image even outside the promotion workflow.
- [ ] **Challenge** — Simulate unavailability only in the disposable scope. Verify the intended failure mode and that recovery controllers can still start.
- [ ] **Evidence and recovery** — Preserve rejection events and exception owners. Restore the webhook and repeat an approved deployment before broadening scope.

## [G03] Add a WAF without breaking checkout

3 h · Hard · Network · Needs G02

Put a pinned WAF between Gateway and frontend. Review the bypass paths, client identity, rules and default backend. Keep load generation deliberate.

- [ ] **Pass** — The intended browser route traverses the WAF and two purchases succeed. The frontend has no unintended external route.
- [ ] **Challenge** — A benign lab-only header fixture triggers a deterministic block with a matching rule event. A normal request still passes.
- [ ] **Evidence and recovery** — Keep sanitised status and rule ID. Remove the test rule and restore the last good WAF config.

## [G04] Test ambient mesh compatibility in isolation

3 h · Hard · Network · Needs G03

Check pinned Cilium, Istio CNI and kind support. Start base, control plane, CNI and ztunnel in order and enrol only a rehearsal namespace. Measure overhead.

- [ ] **Pass** — Two test workloads communicate over verified mesh transport, DNS works and liveness and readiness probes remain healthy.
- [ ] **Challenge** — Repeat default deny and inspect probe traffic and HBONE separately. Keep the allowed sources and ports narrow and documented.
- [ ] **Evidence and recovery** — Save before and after flow records. Remove test enrolment and recheck unmeshed connectivity if probes regress.

## [G05] Authorise checkout by workload identity

4 h · Hard · Security · Needs G04

Assign service accounts, derive mesh authorisation from the call graph and enrol one team at a time. Require mTLS on protected backends. Document any ingress exceptions.

- [ ] **Pass** — Show an approved frontend identity calling checkout through the mesh. Full purchase, DNS, readiness and WAF still pass.
- [ ] **Challenge** — Use a control client with an allowed network path but wrong identity. Correlate denial with mesh evidence and separately test a network drop.
- [ ] **Evidence and recovery** — Record both denial layers. Revert the last enrolment and matching policies together if the shop breaks.

## [G06] Correlate a runtime event with an API user

3 h · Hard · Security · Needs G05

Choose Falco or Tetragon for a bounded test. Limit event scope, review required privileges and redact arguments. Map the API audit actor to the runtime process.

- [ ] **Pass** — An approved harmless diagnostic command yields a correlated timestamp, namespace, Pod and synthetic user. Measure incremental overhead.
- [ ] **Challenge** — A normal request creates no diagnostic alert. Account for any missing process or API event and explain coverage gaps.
- [ ] **Evidence and recovery** — Keep a sanitised sample. Disable the trial sensor if over budget and record the repeatable diagnostic profile.
