# Work a ticket

1. Take the top ticket in **Ready** and move it to **In progress**. Work on one at a time.
2. Write a prediction on the issue: what will happen, and why.
3. Create a branch named after the ticket, such as `b06-block-caller`.
4. Make the change and run `make check`.
5. Open a pull request that says `Refs #12`. Avoid `Closes #12`, which would finish the ticket before it is tested live.
6. Merge, then move the ticket to **Verify**.
7. Test the three criteria on the issue: it works, it fails safely, and it recovers.
8. Post the output and actual hours, then close the issue. The board moves it to **Done**.

## The columns

| Column | A ticket belongs here when |
|---|---|
| Backlog | It is not ready to start |
| Ready (at most 3) | Its blockers are closed and the result is clear |
| In progress (at most 1) | Someone is working on it |
| Verify (at most 1) | It is merged and being tested |
| Done | The evidence is on the issue |
