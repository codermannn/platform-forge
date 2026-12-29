# The lab machine

These figures describe the **host**, measured on 29 December 2026.

The host also has [Multipass](https://documentation.ubuntu.com/multipass/) 1.17.2, which runs Ubuntu virtual machines. The cluster will run in its own VM, named `forge`, so it can be deleted and rebuilt without touching other work. That VM does not exist yet. Ticket A02 creates it and repeats these measurements inside it.

| Item | Value |
|---|---|
| Architecture | x86-64 (`linux/amd64`) |
| CPU | 8 logical CPUs |
| Memory | 31 GiB, about 17 GiB available |
| Container runtime | Docker, shared with other projects |

## Names and ports

| Use | Value |
|---|---|
| Cluster | `forge` |
| kubectl context | `kind-forge` |
| Practice services | 18080 and 18081 |
| Cluster HTTP and HTTPS | 28080 and 28443 |

Port 8080 is already taken on this machine, so the cluster uses 28080.
