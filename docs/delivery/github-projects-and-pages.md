# GitHub Projects and Pages

The **repository** holds the work. The **Project** is a board that points at the work. **Pages** is a website built from the work.

```mermaid
flowchart TB
    account["Account: codermannn"]
    account -->|owns| repo
    account -->|owns| project

    subgraph repo["Repository: platform-forge"]
        issues["Issues and pull requests"]
        docs["docs/ folder"]
    end

    project["Project: the board"]
    site["Pages: the website"]

    project -.->|cards point at| issues
    docs -->|built and published as| site
```

Two things to notice:

- The Project sits **beside** the repository, not inside it. It belongs to the account.
- The Project and the website have no connection. Moving a card never changes the site.

## Is it part of the repository?

| Thing | Where it lives | Link to this repository |
|---|---|---|
| Issues, pull requests, milestones | In the repository | Part of it, but not files in Git |
| [The website](https://codermannn.github.io/platform-forge/) (Pages) | Published by the repository | Built from `docs/` on `main` |
| [The board](https://github.com/users/codermannn/projects/3) (Project) | In the account | Linked, so it shows in the repository's **Projects** tab |

One Project can hold cards from several repositories. Ours uses only this one. Each Project also has its own public or private setting, so a public repository does not make its board public.

## Projects: what a card can be

A card is called an **item**. There are three item types.

```mermaid
flowchart LR
    issue["Issue<br/>work to do"] --> board["Project board"]
    pr["Pull request<br/>a proposed change"] --> board
    draft["Draft issue<br/>a quick note"] --> board
    draft -.->|can be converted to| issue
```

| Item type | Where the real thing lives | Do we use it? |
|---|---|---|
| Issue | In the repository. The card points at it. | Yes, every card is an issue |
| Pull request | In the repository. The card points at it. | No, the issue tracks the work |
| Draft issue | Only on the board. It has no issue number. | No, a ticket should be a real issue |

Things join a board only when a person or an automation adds them. Removing a card for an issue leaves the issue in the repository.

### Item type is not issue type

These names are easy to mix up.

- **Item type** says what the card is: issue, pull request or draft issue.
- **Issue type** says what kind of work an issue is. A **Feature** here is a whole phase, such as `[A] First request`. A **Task** is one ticket inside it, such as `[A01]`. A **Bug** is something broken.

A Task is a **sub-issue** of its Feature. That is how a phase counts its finished tickets.

## Two sets of facts about one ticket

```mermaid
flowchart LR
    subgraph i["Stored on the issue"]
        state["Open or closed"]
        kind["Issue type"]
        release["Milestone"]
        parent["Parent issue"]
    end
    subgraph p["Stored on the board"]
        status["Status: the column"]
        hours["Estimate and Actual"]
        dates["Start and Target"]
    end
    i ---|same ticket| p
```

This split explains a common surprise: **closed** and **Done** are different facts. GitHub can keep them in step with an automation called "Item closed". On 29 December 2026 it was switched off on our board, so closing an issue did not move its card.

A **view** is another way to look at the same cards. Changing a filter does not change the work.

| Our view | Shows |
|---|---|
| Now | Tickets as columns, from Backlog to Done |
| Roadmap | Phases on a timeline |
| Retrospective | Finished tickets, to compare estimated and actual hours |

## Pages: how a file becomes a web page

```mermaid
flowchart TB
    edit["Edit a file in docs/"] --> pull["Open a pull request"]
    pull --> check["The check workflow<br/>tests that the site builds"]
    check --> merge["Merge into main"]
    merge --> build["The pages workflow<br/>turns Markdown into HTML"]
    build --> live["The website updates"]
```

- A pull request tests the site but does not publish it. Only `main` is published.
- The site contains only what is built from `docs/`. The rest of the repository is still public on GitHub.
- The HTML is not committed. A workflow builds it again each time.
- Pages serves ready-made files. It cannot run the shop or a cluster.

To preview the site before merging, run `make docs` and open <http://localhost:8000>.

## Check yourself

1. You move a card to **Done**. Is its issue closed?
2. You edit a page on a branch and push it. Does the website change?
3. You delete the whole board. Are the issues gone?

??? note "Answers"
    1. Not by the move alone. The column is stored on the board, and open or closed is stored on the issue.
    2. No. The website changes after the edit reaches `main`.
    3. No. The issues live in the repository. You would lose the columns, estimates and dates, because those live on the board.

Next, use both in [Work a ticket](work-a-ticket.md). GitHub's own guides cover more: [Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects) and [Pages](https://docs.github.com/en/pages).
