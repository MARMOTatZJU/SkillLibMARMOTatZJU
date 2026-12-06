# Prepare a commit

Existing staged changes can enter the next commit. Unstaged changes can make an incomplete commit pass its tests.

- Group a behavior change with the tests and interface changes it requires. Separate independent changes that a teammate might need earlier.
- Keep each commit buildable and testable with its prerequisites. Small commits make selective transfer, interactive rebase, debugging, and review easier.

For a worked split of dataset, model, and loss changes, see the [research feature example](../assets/commit-examples.md#split-a-research-feature).

## Check what will enter the commit

1. Run `git diff --stat` to identify the modified tracked files. Run `git diff` to inspect their unstaged changes.
2. Run `git add -p` for mixed tracked changes. Split a hunk if it contains two purposes. Stage reviewed new files by path. [Interactive staging example](../assets/commit-examples.md#inspect-a-patch-before-committing)
3. Run `git status` to check staged, unstaged, and untracked files. Run `git diff --cached` to inspect the exact staged patch.
4. Inspect `git log --graph --oneline --decorate` to confirm the branch and its recent history.
5. Run the project's focused pre-commit checks.
6. Commit the intended patch. If unstaged changes could affect the checks, test the recorded commit in isolation. For a C++ change, verify that each intended commit builds with its recorded prerequisites.

An editor's Git panel can help inspect patches and stage hunks. Use the staged Git diff as the final check. If you use a stash to isolate edits, check for untracked inputs and record the stash entry. Restore that entry after the test and verify both the staged and unstaged changes. Prefer a clean worktree if other work must retain its checkout and index.
If you choose the source's stash workflow, see the [commit isolation example](../assets/commit-examples.md#test-a-commit-with-other-work-in-the-checkout).

## Write a message that works in a one-line view

Name the action and the affected component or behavior in the subject. Follow the repository's prefix or topic convention. The source team sometimes used an author and topic prefix such as `[xyd/train]`. Git also records authorship in the commit metadata.

Aim for a subject of at most 50 characters and body lines of at most 72 where the repository has no format. Separate the subject from the body with a blank line. Omit the body if the subject is sufficient. Otherwise cover the main changes and why they matter. Check the subject on its own as it will appear in `git log --oneline` and an interactive rebase list.

Apply the core ASD-STE100 writing practices to the message. Use a direct verb and a consistent name for each component. Preserve identifiers, units, and conditions that change the meaning.

If the body needs a hierarchy, put the core change and affected component, system, or dependency in the first two levels. Use at most three levels. Reserve the third for a detail that explains the behavior or its reason. Control total length by grouping related implementation details. Keep every significant change visible.

If you found a change through `git blame`, use its commit ID to read the subject and body with `git show`.

## Prepare a message file

1. Record one item per planned change. Update the items as you stage and inspect hunks.
2. Consolidate the body, then write the subject. Compare the message with the staged patch.
3. For a generated message file, save the result as `commit-message.txt` unless the user specifies another destination. If the user requests inline text, return it there.

The Word example uses `m.txt` as a personal scratch file. Keep scratch files outside the repository or use `.git/info/exclude`. Use a shared `.gitignore` rule if the team maintains one. When the task includes committing, run `git commit -F <message-file>` after checking the staged patch. To select an editor for one commit, use `git -c core.editor=vim commit`.

See the [message template](../assets/commit-message.txt) and [worked message](../assets/commit-examples.md#write-a-message-in-a-file). To prepare a message from several existing commits, use the [merge-message guide](merge-messages.md).
