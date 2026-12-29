# A · First request

**Exit test** — From a clean checkout, run two native containers, correlate a request and recover from dependency failure.

**Revisit** — HOPS I–IV and VII probes

## [A01] Define the demo and test the GitHub workflow

2 h · Medium · Delivery · Needs -

Give a second team a concrete promise. Walk one small change through the public repo and its linked board, review ADR 0001, draw browser → shop → checkout and list non-goals in README.

- [ ] **Pass** — A01 appears once, the draft PR referencing it stays off the board and the roadmap parent shows this child.
- [ ] **Challenge** — Try to describe each demo step as a pass or fail. Replace any vague goal and check project visibility separately.
- [ ] **Evidence and recovery** — Link the README, decision and board. Correct mistaken links or visibility before adding more issues.

## [A02] Measure Ubuntu and isolate the lab

2 h · Medium · Lab · Needs A01

Record CPU, available memory, disk, ports, Docker context and server architecture. Check Git, gh, Make, Python, curl and Buildx. Plan verified Linux installs for missing tools.

- [ ] **Pass** — The ordinary user runs a disposable native container and reads its architecture. The Docker server is the intended VM.
- [ ] **Challenge** — The preflight refuses a simulated remote endpoint or a mismatched platform before creating anything.
- [ ] **Evidence and recovery** — Save a redacted version table and resource baseline. Remove only the test container and restore the shell environment.

## [A03] Specify one catalog lookup and its failure budget

2 h · Easy · App · Needs A01

Design a tiny rehearsal pair under examples/lookup. Specify storefront GET /items/1 → catalog GET /items/1, ports 18080 and 18081, one synthetic product and request ID propagation. Confirm the two-second limit before building against it.

- [ ] **Pass** — Fixtures define a 200 response with expected product and request ID plus a distinct 404 example, and specify how each delayed request is correlated at a five-second delay fixture.
- [ ] **Challenge** — Define three stopped-catalog calls and three five-second delayed-fixture calls: each must yield an actual storefront HTTP 503 within two seconds on a client monotonic clock, with an outer timeout longer than the budget so a client exception or timeout fails and a removed upstream deadline fails the slow case. Name the timer owner and draw the failed hop.
- [ ] **Evidence and recovery** — Commit contract fixtures and the sequence diagram showing restoration to healthy 200 without restarting storefront. Revert fixture changes together if the contract changes.

## [A04] Trace a lookup across two processes

2 h · Medium · App · Needs A02 A03

Use a familiar language, two loopback listeners and a configurable catalog URL. Log the same request ID on both sides. Keep databases out.

- [ ] **Pass** — Baseline 200 returns the expected product and joins both log lines on the same request ID; a missing item returns the distinct 404.
- [ ] **Challenge** — Run three calls against a stopped catalog and three against a fixture that accepts each request and delays its response for five seconds (correlating each delayed request at the fixture). Measure each with a monotonic clock at the client, keep the outer test timeout longer than two seconds, require an actual storefront HTTP 503 within two seconds (client exceptions/timeouts fail), and prove a variant with the upstream deadline removed fails the slow case.
- [ ] **Evidence and recovery** — Save redacted timings, request correlation and deadline-removed counterexample. Restore the healthy catalog after each scenario and prove a 200 without restarting storefront.

## [A05] Move the same test into native containers

3 h · Medium · App · Needs A04

Write minimal Dockerfiles with pinned bases and non-root users. Run on a named bridge with service DNS and expose only storefront on loopback.

- [ ] **Pass** — The unchanged A03/A04 suite (baseline 200, distinct 404, stopped catalog and five-second delay fixture with monotonic HTTP 503 timing) passes from the host. Inspect UID, listening address and image platform.
- [ ] **Challenge** — Set the peer to localhost inside storefront and confirm the failure using network namespaces. Verify the removed-deadline variant still fails the slow case in containers, then restore the peer name and deadline.
- [ ] **Evidence and recovery** — Keep build and test commands with redacted timings and before/after responses. Restore healthy 200 without restarting storefront after each fault scenario, then tear down just the rehearsal network and containers.

## [A06] Make the rehearsal repeatable from a clean clone

2 h · Medium · Delivery · Needs A05

Provide a Makefile with check, demo and cleanup targets in the build repo. Run the same A03–A05 suite (baseline 200, 404, three stopped calls, three five-second delayed fixture calls, monotonic two-second HTTP 503 check and removed-deadline failure check) plus the bad-host test. Review actual time against estimates.

- [ ] **Pass** — In a second checkout the documented commands pass without local config or tracked credentials, proving healthy 200 recovery without restarting storefront after each scenario.
- [ ] **Challenge** — Run cleanup twice. An unrelated test file or unrelated container is unchanged and an occupied port produces an actionable error.
- [ ] **Evidence and recovery** — Save the transcript, redacted timings, correlation evidence and measured duration. Release the ports and close the parent after the replay.
