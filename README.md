# Platform Forge

Building a Kubernetes platform around a real application, one proven step at a time.

The application is Google's [Online Boutique](https://github.com/GoogleCloudPlatform/microservices-demo), a small shop made of many services. The platform is everything that runs it safely: the cluster, networking, deployments, logins, security and monitoring. All of it runs on one local machine.

> **Status: just started.** The plan and tickets are in place. Nothing is deployed yet.

## The route

| Release | Phases | What it will show |
|---|---|---|
| v0.1 | A, B | A cluster that can be rebuilt and refuses an unwanted caller |
| v0.2 | C, D, E | The shop taking orders, with signed releases that can be rolled back |
| v0.3 | F, G, H | Team access, enforced security and an alert traced to its cause |
| v1.0 | I | The whole platform rebuilt and recovered without hints |

## Find your way

- [Documentation](https://codermannn.github.io/platform-forge/)
- [Issues](https://github.com/codermannn/platform-forge/issues) and [releases in progress](https://github.com/codermannn/platform-forge/milestones)
- [Decisions](docs/decisions/index.md) and why they were made
- [Ticket drafts](planning/backlog/) for later phases

Run `make check` to test the repository. It needs Python 3 and [uv](https://docs.astral.sh/uv/).

Licensed under [Apache 2.0](LICENSE).
