# F · Team access and trust

**Exit test** — Use a trusted HTTPS endpoint, human sign-in, isolated tenants and expiring diagnostic access.

**Revisit** — HOPS VIII–X

## [F01] Resolve one lab name from host and cluster

3 h · Hard · Network · Needs E06

Choose an Ubuntu resolver strategy for shop, auth and Argo under capstone.test. Start with curl --resolve on the VM. Route pod DNS to a reachable Gateway address. Record ADR 0005 on DNS and CA custody.

- [ ] **Pass** — Browser host and a test Pod both reach the intended listener under the same name. Explain the VM boundary and port mapping.
- [ ] **Challenge** — Prove a Pod resolving the host to loopback reaches the wrong place. Check unrelated DNS still works.
- [ ] **Evidence and recovery** — Keep the two resolution paths. Restore the prior resolver config if needed and remove temporary overrides.

## [F02] Issue and renew the shop certificate

4 h · Hard · Security · Needs F01

Create a separate lab-only offline root for application TLS and issuing intermediate, pin cert-manager and distribute only public trust via trust-manager. Serve the correct SAN on 8443. Keep signing keys outside Git.

- [ ] **Pass** — Host and pod clients validate the chain without insecure flags. Force a test renewal and observe the new serial actually served.
- [ ] **Challenge** — A wrong name and a client missing the root both fail. Confirm the browser Host header with port routes correctly.
- [ ] **Evidence and recovery** — Save public fingerprints and expiry only. Restore a working certificate and confirm HTTPS purchase.

## [F03] Prove secret rotation reaches a consumer

3 h · Hard · Security · Needs F02

Use External Secrets with a scoped lab source. Separate bootstrap exceptions from tenant material. Trace a synthetic value through source, Secret, reload and process.

- [ ] **Pass** — A canary exposes a nonsecret version identifier that changes after rotation within a documented interval.
- [ ] **Challenge** — A second namespace cannot read or request the first value. A stale process is detected separately from successful sync.
- [ ] **Evidence and recovery** — Save timestamps and versions only. Rotate the test value back, remove access and confirm reload.

## [F04] Generate two bounded tenant environments

3 h · Hard · Access · Needs F02

Start a validated team inventory. Generate namespaces, scoped roles, quotas, LimitRanges, restricted Pod Security labels and project constraints. Test current workloads against defaults before enforcement.

- [ ] **Pass** — Two successive renders match. Both teams can run their desired replica count plus rollout surge within budget.
- [ ] **Challenge** — A synthetic excessive request is rejected, and an unknown team fails generation before deployment.
- [ ] **Evidence and recovery** — Save the quota arithmetic and events. Remove fixtures and restore the last safe quota if rollout stalls.

## [F05] Bring up Keycloak and test a real login

3 h · Hard · Access · Needs F03 F04

Serve a lab realm over trusted HTTPS. Verify the issuer URL from the browser, API server container and Argo before connecting any client. Generate groups from the team inventory. Use browser-based PKCE, synthetic users and off-repo credentials. Decide which state is rebuilt and which is backed up.

- [ ] **Pass** — A storefront user receives the expected group and issuer. Recreate the realm from a sanitised definition and check the login again.
- [ ] **Challenge** — A wrong redirect URI fails. Verify no password-grant test client is available for normal use.
- [ ] **Evidence and recovery** — Keep only claims needed for the access matrix. Revoke test sessions and restore the prior realm version.

## [F06] Prove the human boundary at the Kubernetes API

4 h · Hard · Access · Needs F05

Preserve a tested independent admin recovery route. Configure issuer trust, audience and group mapping for the API server. Use separate contexts for actual users.

- [ ] **Pass** — A real storefront login reads its own workloads. A metadata audit event shows the expected identity.
- [ ] **Challenge** — The same user cannot read checkout Secrets, grant roles or start privileged workloads. Separate unauthenticated from forbidden responses.
- [ ] **Evidence and recovery** — Save a redacted permission matrix. Test recovery access in a second session before restoring any prior API configuration.

## [F07] Limit Argo CD by team and source

3 h · Hard · Access · Needs F06

Bind Keycloak groups to project-scoped Argo permissions. Review project destinations, Git path controls, cluster resources and app editing permissions together.

- [ ] **Pass** — The intended user sees the correct application. A reviewed change reaches only that team’s namespace.
- [ ] **Challenge** — A cross-team sync, a namespace override and a RoleBinding request fail at named controls. Document solo Git owner powers.
- [ ] **Evidence and recovery** — Save a user/action/result table. Undo test changes and restore the last known SSO policy.

## [F08] Offer narrowly scoped developer diagnostics

3 h · Hard · Access · Needs F07

Provide one approved diagnostic path using matching proto files and explicit permissions. Bound the lab namespace, debug image, profile and who can request access.

- [ ] **Pass** — A developer diagnoses a named RPC and can attach only where intended. Identify permissions for port-forward, ephemeral containers and attach separately.
- [ ] **Challenge** — Cross-team debug, a disallowed image and a privileged request fail at documented controls before closure.
- [ ] **Evidence and recovery** — Record audit metadata. End sessions, recycle the disposable target if required and verify the old path is closed.

## [F09] Expire grants without Git recreating them

4 h · Hard · Access · Needs F08

Model request ID, reason, user, scope, expiry and owner in reviewed data. Reconcile only unexpired grants, using a controllable test clock. Record ADR 0006 on expiry and emergency access.

- [ ] **Pass** — Show denial, allowed action during the window and denial after expiry. Tie the audit event to the request and repeat after a fresh sync.
- [ ] **Challenge** — An expired grant stays absent on rebuild. Simulate a delayed expiry job and detect overdue access. Test open-session behaviour separately.
- [ ] **Evidence and recovery** — Remove the test grant and end any lingering session. Keep timestamps, residual risks and an independent recovery drill.
