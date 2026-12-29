# H · Observable operations

**Exit test** — Detect a bad release through a real receiver, identify the failing hop and verify recovery.

**Revisit** — HOPS XI, XII and the reference CPU incident

## [H01] Measure success as the customer sees it

3 h · Hard · Operations · Needs G06

Define the eligible checkout attempt and good outcome. Add a low-rate synthetic probe, Prometheus and bounded retention. Write ADR 0008 covering the indicator, objectives, alerting and evidence cost. Start with a lab target of at least 99 successful purchases per 100 attempts and a separate alert on three consecutive failures. Revisit both after measuring normal traffic.

- [ ] **Pass** — A controlled 20-attempt run with one known failure yields 19 good outcomes. The panel distinguishes no traffic and missing telemetry.
- [ ] **Challenge** — Compare HTTP 200 with a missing confirmation against the content-aware probe. Do not create per-request metric labels.
- [ ] **Evidence and recovery** — Save the query, counts and chosen window. Remove fault injection and return traffic to idle.

## [H02] Make Grafana useful during an incident

3 h · Medium · Operations · Needs H01

Provision Grafana via Git with team sign-in. Show request rate, errors and latency, plus CPU throttling, available memory, restarts, API responsiveness and Git sync status.

- [ ] **Pass** — Starting at a failed probe, identify the affected service and revision. Dashboards survive a restart. Viewer permissions work.
- [ ] **Challenge** — A removed test scrape target produces a visible gap or alert. A viewer cannot edit the managed dashboard.
- [ ] **Evidence and recovery** — Save dashboard definitions, a redacted screenshot and resource delta. Restore the target and verify fresh data.

## [H03] Deliver firing and resolved notifications

3 h · Hard · Operations · Needs H01

Use promtool fixtures for healthy, sustained failure and no-data cases. Route alerts via Alertmanager to a local webhook with runbook link, impact and owner.

- [ ] **Pass** — Observe pending, firing, receiver delivery and a resolved message for the same alert. Record each timestamp.
- [ ] **Challenge** — A brief blip does not page. A missing probe raises a separate actionable condition. Exercise receiver failure in the lab.
- [ ] **Evidence and recovery** — Keep sanitised webhook records. Restore the receiver, clear the fault and verify alert delivery again.

## [H04] Query application and audit logs after restart

3 h · Hard · Operations · Needs H02

Feed selected logs through Alloy to Loki. Bound labels, retention and volume size. Redact sensitive fields and avoid duplicating shared-kernel events.

- [ ] **Pass** — Find a synthetic failed order and a redacted access event by time and workload after restarting a collector.
- [ ] **Challenge** — A harmless synthetic redaction marker never appears downstream. Check for duplicate records after restart.
- [ ] **Evidence and recovery** — Save queries and counts. Remove the marker and revert high-volume sources if disk growth exceeds budget.

## [H05] Follow a slow request across two services

4 h · Hard · Operations · Needs H04

Instrument a path with propagated trace context and send spans via Alloy to Tempo. Allow only required telemetry traffic. Measure startup, memory and retention.

- [ ] **Pass** — Join a client latency spike to the actual slow child span and matching logs. Show a trace after a collector restart.
- [ ] **Challenge** — Use bounded delay on one backend. Compare a missing trace due to sampling with a genuine missing call and inspect readiness.
- [ ] **Evidence and recovery** — Record the redacted timeline. Remove the delay and check that latency returns to the measured baseline.

## [H06] Watch the mechanisms that can silently fail

3 h · Hard · Operations · Needs H03 H05

Alert on certificate time remaining as served, stale secret sync, overdue access, telemetry loss and a stuck GitOps application. Tie each to the smallest useful runbook.

- [ ] **Pass** — Rule fixtures exercise every alert. Deliver one near-expiry test certificate warning and one stale reconciliation notification.
- [ ] **Challenge** — Prove that a newly issued but unserved certificate does not clear the served-certificate warning.
- [ ] **Evidence and recovery** — Keep test results and runbook links. Rotate the test certificate into service, restore sync and verify resolution.

## [H07] Handle an unfamiliar failure and tag v0.3

3 h · Hard · Operations · Needs H06

Prepare a bounded fault with automatic cleanup and a hidden choice among selector, policy and delay. Start with the symptom. Keep an incident timeline and note help received.

- [ ] **Pass** — Receive an alert, state two hypotheses, find a discriminating signal and recover within the declared drill budget.
- [ ] **Challenge** — Explain why the other hypothesis was wrong. Reproduce the cause as a regression test and ensure the old checks would miss it.
- [ ] **Evidence and recovery** — Keep impact, detection and recovery times, follow-up owner and resolved notice. Verify a healthy shop before tagging.
