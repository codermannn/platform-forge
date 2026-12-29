# Working on Platform Forge

We are building a Kubernetes platform around Google's Online Boutique, on one local machine, to learn how to plan, deliver, document and run an enterprise-grade platform. The owner is learning Kubernetes, so understanding counts as much as working code.

## Where things live

| What | Where |
|---|---|
| Tasks, order and status | GitHub issues and the Project board. This is the only task list. |
| Ticket text not yet on GitHub | `planning/backlog/` |
| Decisions and their reasons | `docs/decisions/` |
| Where a docs page belongs | `docs/delivery/documentation.md` |
| Private session notes (Keel) | `design-log/`, never committed |

Keel holds the current objective and lessons. Its objective names the GitHub issue in progress. Do not copy tasks into its TODO files.

## Starting a session

Read the open issues in progress, then say in a few lines: where we are, the one next step, and why.

## Doing a ticket

1. Read the issue and its blockers. One ticket at a time, on its own branch.
2. Explain the idea in plain words and ask the owner to predict the result.
3. Agents write routine code, tests and first drafts of docs. The owner runs the key commands, diagnoses failures, makes the decisions and merges.
4. Open a pull request with `Refs #n`. Do not use `Closes`: a ticket closes only after its result is shown live.
5. Test all three criteria: Pass, Challenge, and Evidence and recovery. Post real output and actual hours on the issue.
6. Update the docs in the same pull request as the change.

After two failed fixes for the same problem, stop and lay out the options.

## Explaining things

Short sentences and plain words. Show the map before the detail. Give a reason for every flag, number and tool. Show the real command with its real output, and never invent output. Repeat setup commands where they are needed.

## Safety

- The cluster is `forge`, its context is `kind-forge`. Name the context in every cluster command, including inside scripts and make targets.
- This machine runs other containers. Only touch ones whose names start with `forge`.
- This repository is public. Never commit credentials, personal details, addresses of the lab machine or raw logs.
- Merging, releasing, changing access and spending money are the owner's decisions.

## Checks

`make check` runs what CI runs.
