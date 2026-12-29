# B · Networked cluster

**Exit test** — Recreate a disposable kind cluster and serve the lookup through a Gateway while denying a third caller.

**Revisit** — HOPS V, VII and XII

## [B01] Lock a compatible cluster toolchain

2 h · Hard · Lab · Needs A06

Include the Linux yq implementation and version if used. Check kind node releases, kubectl skew, Helm, Cilium support, Gateway API CRDs and future ambient requirements. Record hashes, architecture, source and update policy in ADR 0002.

- [ ] **Pass** — A Linux preflight prints the chosen version matrix and validates a cached artifact against the reviewed checksum.
- [ ] **Challenge** — A changed checksum in a fixture fails before installation. A missing binary identifies its exact stage.
- [ ] **Evidence and recovery** — Commit the matrix and verifier. Discard the corrupted fixture and return to the last verified lock.

## [B02] Create a guarded kind cluster with audit logging

3 h · Hard · Lab · Needs B01

Use a unique name such as forge, dedicated kubeconfig and explicit context. Start with one control plane and one worker, no default CNI or kube-proxy. Bind 28080 and 28443 to loopback, because 8080 is already used on the lab machine. Mount an audit policy directory.

- [ ] **Pass** — API readyz succeeds, nodes exist, an API read produces a metadata audit record and the normal kubeconfig stays unchanged.
- [ ] **Challenge** — A fake wrong context is refused. Explain the expected NotReady nodes before installing the CNI.
- [ ] **Evidence and recovery** — Keep a redacted audit sample and topology. On failure remove only the named disposable cluster after checking its identity.

## [B03] Bootstrap Cilium before workloads

3 h · Hard · Network · Needs B02

Install compatible Gateway CRDs, then pinned Cilium with API endpoint, kube-proxy replacement, Gateway and Hubble. Give bootstrap components one owner.

- [ ] **Pass** — Every node is Ready, CoreDNS resolves kubernetes.default and an in-cluster Service probe works. Record Cilium status.
- [ ] **Challenge** — Check a nonexistent name separately from an unreachable port and identify their different symptoms.
- [ ] **Evidence and recovery** — Save the bootstrap order and status output. Restore known values or recreate the empty cluster if networking fails.

## [B04] Deploy the rehearsal pair and prove readiness

3 h · Medium · App · Needs B03

Load native images into kind. Define two namespaces, Kustomize bases and dev overlays with probes, resource requests, limits and named Services.

- [ ] **Pass** — An in-cluster request succeeds. Match Service selector, ready EndpointSlice address and Pod IP.
- [ ] **Challenge** — Break the catalog selector in the disposable overlay. Show healthy Pods, no matching endpoint and a bounded failure.
- [ ] **Evidence and recovery** — Save the three observations. Restore the selector and verify the same request passes.

## [B05] Expose one delegated HTTP route

2 h · Medium · Network · Needs B04

Create a platform-owned Cilium Gateway with a loopback host mapping and namespace selector. Delegate a hostname to the rehearsal client namespace.

- [ ] **Pass** — A host request with the intended Host header succeeds and the route reports Accepted and ResolvedRefs.
- [ ] **Challenge** — A route from an unlabelled namespace cannot attach. Distinguish that result from a backend with no endpoints.
- [ ] **Evidence and recovery** — Save listener status and curl response. Remove the negative route and verify the valid one again.

## [B06] Prove the policy boundary with a control caller

3 h · Hard · Network · Needs B05

Start with a working third client. Add ingress and egress default deny in rehearsal namespaces, then allow DNS, Gateway traffic and the specific caller and target port.

- [ ] **Pass** — Normal lookup and DNS still work. The control client reached catalog before enforcement.
- [ ] **Challenge** — The same client still resolves the service but cannot connect. Correlate a Hubble drop with its source and port.
- [ ] **Evidence and recovery** — Save the allow/deny matrix. Reapply the known good policy set and remove temporary clients.

## [B07] Rebuild the small cluster and tag v0.1

3 h · Hard · Lab · Needs B06

Automate the successful order with resumable stages and bounded waits. Verify identity before deleting only this disposable cluster. Rebuild it from a clean checkout.

- [ ] **Pass** — Time to first successful request is recorded and the denial test still passes. Repeat bootstrap without duplicate resources.
- [ ] **Challenge** — Interrupt after Cilium and resume. A deliberately missing workload fails the health gate by name.
- [ ] **Evidence and recovery** — Keep timings, resource delta and a three-minute demo. Restore the workload, rerun and tag the passing commit.
