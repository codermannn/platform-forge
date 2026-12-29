# 0001 · Public monorepo and a local cluster

**Accepted** · 29 December 2026

## What forced the choice

One person is learning by building, about 8 hours a week, on a machine with 31 GiB of memory. The work needs real GitHub checks and a cluster that is free to break.

## Options

| Option | For | Against |
|---|---|---|
| One public repository, local kind cluster | Branch rules and Pages on the free plan, and no cloud bill | Everything committed is visible |
| One private repository | Mistakes stay private | Branch rules and Pages need a paid plan |
| An organisation with several repositories, or a cloud cluster | Closer to a large company | Much more setup before anything runs |

## Decision

Use one public repository and a kind cluster named `forge`.

## What it costs

- Secrets, personal details and raw logs must stay out of Git.
- One person cannot give an independent approval, so branch rules require checks, not a second reviewer.
- All cluster nodes share one machine. This shows recovery, not high availability.

## What would change our mind

The platform no longer fits in memory after trimming, or the goal grows to include real cloud access.
