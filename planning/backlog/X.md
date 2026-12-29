# X · Optional experiments

**Exit test** — Choose an experiment only after v1.0 and compare its value to measured cost.

**Revisit** — Separate from the local forecast

## [X02] Compare optional runtime instrumentation

3 h · Hard · Operations · Needs I07

Test Beyla or a second runtime sensor on one bounded workload. Define the unanswered question and collect a baseline first.

- [ ] **Pass** — Identify one additional useful signal and quantify CPU, memory and event volume relative to G06 or H05.
- [ ] **Challenge** — Repeat a known event and check for duplicate or missing evidence. Verify the VM remains responsive.
- [ ] **Evidence and recovery** — Uninstall the trial, verify normal traffic and record adopt or defer with measurements.

## [X03] Design a staged rollout experiment

3 h · Hard · Delivery · Needs I07

Use a second overlay and a small synthetic canary. Decide on traffic control and a failure metric before choosing a controller. Time-box the feasibility test.

- [ ] **Pass** — The same verified digest and a healthy baseline are visible in isolation. Document promotion and abort criteria.
- [ ] **Challenge** — A deliberately failing sample stops advancement. If automation is absent, record that limit and size a follow-up.
- [ ] **Evidence and recovery** — Restore the stable route, remove the experimental overlay and record whether automation merits another issue.

## [X04] Scope a separate EKS portability project offline

2 h · Medium · Lab · Needs I07

Use the adjacent AWS for EKS labs to list identity, network, storage, image, DNS, budget and teardown differences. Keep the local release unchanged.

- [ ] **Pass** — Draft a separate decision and first three cloud tickets with owner, spending limit, stop time and cleanup checks.
- [ ] **Challenge** — Flag every localhost address, local volume and laptop trust assumption that cannot carry over unchanged.
- [ ] **Evidence and recovery** — Save the comparison only. No AWS resources or credentials are needed for this exercise.
