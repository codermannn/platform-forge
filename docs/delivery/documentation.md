# How the docs are organised

Pages are grouped by what the reader is trying to do.

```mermaid
flowchart LR
    reader["What do you need?"]
    reader --> delivery["Delivery<br/>how work is planned and shipped"]
    reader --> architecture["Architecture<br/>how it fits together and why"]
    reader --> guides["Platform guides<br/>how a team uses it"]
    reader --> operations["Operations<br/>how to run and recover it"]
    reader --> security["Security<br/>who and what is trusted"]
```

## What each section will hold

A section appears in the menu when it has its first real page. We do not publish empty pages.

| Section | Main reader | Here now | Planned, with the ticket or phase that proves it |
|---|---|---|---|
| Delivery | Anyone doing the work | Plan, ticket guide, GitHub basics | Release evidence (I07) |
| Architecture | Anyone changing the design | Decisions | Request path (A01), shop map (C01), GitOps trust boundary (D04) |
| Platform guides | A team using the platform | Nothing yet | Read-only diagnostics (F08), onboarding (I02) |
| Operations | Whoever fixes it at 3 a.m. | The lab machine | Rebuild (B07), alert runbooks (H03, H06), first incident review (H07), backup and restore (I04) |
| Security | Anyone reviewing trust | Nothing yet | Image signing (phase E), access and secrets (phase F), workload protection (phase G) |

## Rules for a page

1. **One job per page.** It gives steps, lists facts, explains an idea or records a decision.
2. **It changes with the work.** The pull request that changes the platform also changes its page.
3. **Steps are run before they are merged.** Commands are copied from a real run, and so is any output shown.
4. **A runbook starts from the symptom.** Then it gives the check, the fix, how to confirm recovery and how to undo the fix.
5. **It says what is not proven.** Planned work is labelled as planned.
6. **Nothing private.** No credentials, personal details, machine addresses or raw logs.

## How we will know the docs are good

The test is whether someone can use them without help. Ticket I02 onboards a team using only the guide. I05 rebuilds the platform from the documented steps, and I06 handles an incident using only the runbooks. Wherever the reader gets stuck, the page is fixed.
