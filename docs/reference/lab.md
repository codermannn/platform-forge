# The lab machine

Measured on 29 December 2026. Ticket A02 repeats this inside the lab.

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
