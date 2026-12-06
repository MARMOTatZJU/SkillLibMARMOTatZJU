# Prepare a commit

Existing staged changes can enter the next commit. Unstaged changes can make an incomplete commit pass its tests.

- Group a behavior change with the tests and interface changes it requires. Separate independent changes that a teammate might need earlier.
- Keep each commit buildable and testable with its prerequisites. Small commits make selective transfer, interactive rebase, debugging, and review easier.

For a worked split of dataset, model, and loss changes and a pre-commit sequence, see the [commit examples](../assets/commit-examples.md).

## Check what will enter the commit

1. Run `git diff --stat` to identify the modified tracked files. Run `git diff` to inspect their unstaged changes.
2. Run `git add -p` for mixed tracked changes. Stage reviewed new files by path. Use explicit paths or hunks when broad staging would capture unrelated work.
3. Run `git status` to check staged, unstaged, and untracked files. Run `git diff --cached` to inspect the exact staged patch.
4. Inspect `git log --graph --oneline --decorate` to confirm the branch and its recent history.
5. Run the project's focused pre-commit checks.
6. Commit the intended patch. If unstaged changes could affect the checks, test the recorded commit in isolation. For a C++ change, verify that each intended commit builds with its recorded prerequisites.

An editor's Git panel can help inspect patches and stage hunks. Use the staged Git diff as the final check. If you use a stash to isolate edits, check for untracked inputs and record the stash entry. Restore that entry after the test and verify both the staged and unstaged changes. Prefer a clean worktree if other work must retain its checkout and index.
If you choose the source's stash workflow, see the [commit isolation example](../assets/commit-examples.md#test-a-commit-with-other-work-in-the-checkout).

## Write a message that works in a one-line view

Name the action and the affected behavior in the subject. Follow any repository prefix or topic convention. The source team sometimes used an author and topic prefix such as `[xyd/train]`. Git records authorship separately, so use a prefix when the project expects it.

Aim for a subject of at most 50 characters and body lines of at most 72 where the repository has no format. Separate the subject from the body with a blank line. Omit the body if the subject is sufficient. Otherwise cover the main changes and why they matter. Check the subject on its own as it will appear in `git log --oneline` and an interactive rebase list.

If you found a change through `git blame`, use its commit ID to read the subject and body with `git show`. A clear subject still helps when the editor shows only the subject beside each blamed line.

If you use a message file, record one item per planned change. Update the items while staging hunks. Consolidate the body, then write the subject. Keep a personal scratch file outside the repository or exclude it through `.git/info/exclude`. If the team shares the convention, use its agreed `.gitignore` rule. Use `git commit -F <message-file>` after checking the staged patch. The source uses `m.txt` for this workflow.

If Git opens an editor you cannot use, select one for the command with `git -c core.editor=vim commit`. Change a broader editor setting only when requested.

Use the [commit message template](../assets/commit-message.txt) for a message with a body.
