# C · Working shop

**Exit test** — Serve an actual Online Boutique purchase from Ubuntu, with the service graph and resource use accounted for.

**Revisit** — HOPS V–VII and the gRPC and Redis primers

## [C01] Map the real shop and preserve provenance

2 h · Medium · App · Needs B07

Inventory the eight shop contexts and load generator in apps/services.txt, plus Redis. Trace source, upstream tag, patches, Apache licence and NOTICE. Draw caller, Service port and Pod port separately.

- [ ] **Pass** — Each required address maps to a real owned endpoint. Identify where currency, cart and shipping cross team boundaries.
- [ ] **Challenge** — Reconcile stale ad and recommendation entries against active manifests and actual frontend behaviour. Check mandatory environment variables even for optional backends.
- [ ] **Evidence and recovery** — Keep the port map, origin record and exclusions. Revert incomplete imports before building.

## [C02] Prove the local private registry rehearsal on amd64

3 h · Hard · Delivery · Needs C01

Keep this card as the local registry rehearsal. Set up a lab-only authenticated registry reachable by kind with appropriate TLS trust. Establish separate writer and reader access off Git. Build catalog and push one native artifact.

- [ ] **Pass** — A fresh Pod pulls the intended digest from the local lab registry. Show the host and node registry endpoints, architecture and manifest identity.
- [ ] **Challenge** — A new uncached private pull without credentials fails. Distinguish auth failure from DNS or certificate failure.
- [ ] **Evidence and recovery** — Record redacted events and hashes, noting this local registry is not the GHCR signed rollback target established in E01–E03a. Revoke the temporary writer and remove the test Pod.

## [C03] Serve a real product over gRPC

3 h · Medium · App · Needs C02

Build catalog and currency with the inventory, restrict runtime permissions and deploy to storefront-dev. Pin images and supply matching protobuf descriptors for direct calls.

- [ ] **Pass** — ListProducts returns the demo product and a currency RPC succeeds through the intended Services.
- [ ] **Challenge** — Probe a wrong port and compare with a valid RPC. Check whether reflection is available before relying on it.
- [ ] **Evidence and recovery** — Save a sanitised RPC transcript and the exact proto revision. Restore the correct address and retest.

## [C04] Verify the Redis-backed cart

3 h · Medium · App · Needs C02

Put Redis and cartservice in checkout-dev. Use a Redis instance isolated with the cart and handle the nested .NET build context. Pin Redis separately. Set requests and readiness from measured startup.

- [ ] **Pass** — Add one item and retrieve it through a new cart RPC using the same synthetic user. Another user has an empty cart.
- [ ] **Challenge** — Interrupt only cart-to-Redis connectivity in the isolated lab. Observe the error and distinguish process health from a usable cart.
- [ ] **Evidence and recovery** — Record the result and whether data survives a cart restart. Restore connectivity and clear test carts.

## [C05] Stand up the simulated fulfilment services

3 h · Medium · App · Needs C02

Build payment, email and shipping as separate restricted workloads. Use only mock data and no external payment or mail endpoints.

- [ ] **Pass** — All three Services have ready endpoints. A synthetic shipping quote and safe mock transaction produce expected results.
- [ ] **Challenge** — A wrong targetPort on one Service breaks that RPC while the other two remain reachable.
- [ ] **Evidence and recovery** — Keep the health and RPC matrix. Restore the Service and remove synthetic output.

## [C06] Complete a backend order across namespaces

3 h · Hard · App · Needs C03 C04 C05

Wire checkoutservice to cart, product, currency, mock payment, shipping and email. Resolve names from checkout-dev and test fresh synthetic carts with mock endpoints only. Follow the reference contract at apps/checkout/checkoutservice/main.go, function PlaceOrder: return an error on payment failure and log a warning on email failure.

- [ ] **Pass** — An order ID is returned and the purchased cart empties. Trace at least one cross-namespace RPC.
- [ ] **Challenge** — Run two separate failure cases on fresh synthetic carts: (1) make mock payment unavailable before any charge and verify a failed order, no shipping call, no cart clearing and no confirmation email, inspecting recorded side effects before retrying; (2) fail only mock confirmation email and verify a successful order with an ID, a cleared cart and a warning log, never retrying a successful purchase to resend email.
- [ ] **Evidence and recovery** — Save the call trace, recorded mock side effects and retry caveat. Restore both mock payment and email endpoints and prove a new synthetic purchase succeeds.

## [C07] Route the browser and automate a real purchase

3 h · Hard · App · Needs C06

Deploy frontend with the correct peer addresses. Remove the upstream external LoadBalancer, attach a shop HTTPRoute and script home, product, cart and checkout with a fresh cookie jar and mock endpoints only.

- [ ] **Pass** — Two fresh sessions each prove order confirmation and a cleared cart. Check content beyond HTTP 200 and validate a fresh session without cookies from earlier tests.
- [ ] **Challenge** — Break mock payment (not confirmation email) in a test overlay so PlaceOrder returns an error. The purchase test must fail even if the homepage works, with no shipping, cart clearing or confirmation recorded.
- [ ] **Evidence and recovery** — Keep sanitised test results and side-effect checks. Restore the good overlay, remove the rehearsal routes and retest a fresh synthetic purchase.

## [C08] Derive shop isolation from the call graph

4 h · Hard · Network · Needs C07

Translate the reviewed graph into ingress and egress rules for both teams. Include DNS, Gateway identity and an explicit test client. Keep the generator deterministic.

- [ ] **Pass** — A fresh checkout passes and two renders agree. Each allowed cross-team edge has a business reason.
- [ ] **Challenge** — Remove one required edge in a fixture. Locate the drop, then show a third client is still denied after repair.
- [ ] **Evidence and recovery** — Attach the graph diff, Hubble evidence and purchase result. Restore the last good policy set and delete the tester.

## [C09] Measure the shop under bounded traffic

2 h · Medium · Lab · Needs C08

Build the ninth context, loadgenerator, in platform-dev. Set a small user limit, stop timer and a default of zero replicas. Record idle and loaded VM metrics.

- [ ] **Pass** — Sustain a ten-minute test with successful purchases, responsive API and no new OOM kills. Capture latency and resource peaks.
- [ ] **Challenge** — Show the stop mechanism works early and the load generator cannot call a backend directly.
- [ ] **Evidence and recovery** — Scale traffic to zero through configuration, repeat smoke and record the budget for the next layer.
