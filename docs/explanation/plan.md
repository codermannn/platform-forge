# The plan

The application is Online Boutique, a small shop made of many services. The platform is everything around it.

The first two phases use a pair of tiny services instead of the shop. When something breaks, there are only two places to look.

| Phase | It is finished when | Release |
|---|---|---|
| A · First request | Two containers answer a request and handle a failure within two seconds | |
| B · Networked cluster | The cluster can be rebuilt and refuses an unwanted caller | v0.1 |
| C · Working shop | A real purchase works in the browser | |
| D · Reviewed GitOps | A bad change is reverted through Git | |
| E · Trusted releases | A signed image is promoted and rolled back | v0.2 |
| F · Team access and trust | People log in, and temporary access expires | |
| G · Workload protection | An unsigned image and an unwanted caller are refused | |
| H · Observable operations | An alert is traced to its cause | v0.3 |
| I · Independent release | The platform is rebuilt and recovered without hints | v1.0 |

The estimate is 195 hours, or about 25 weeks at 8 hours a week. It leaves out reading time. Actual hours go on each issue so the forecast can improve.

One machine cannot prove production reliability or independent approval. The docs claim only what was demonstrated here.
