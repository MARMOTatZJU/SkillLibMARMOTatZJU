# Commit examples

## Split a research feature

| Commit | Content | Independent check |
| --- | --- | --- |
| Add the dataset reader | Reader and input-format test | Load a representative sample |
| Add the model | Model and its interface test | Run a forward pass |
| Add the loss function | Loss implementation and test | Verify a known input and result |

If the model and loss can proceed independently, use separate branches. Otherwise put the dependent commit after its prerequisite.

## Inspect a patch before committing

In the source's V2Xverse example, the author stages API documentation edits in five tracked files and leaves an unrelated training script untracked.

```sh
git diff --stat
git diff
git add -p
```

At the prompt, use `y` for a hunk that belongs in the commit and `n` to leave a hunk for later. If one hunk mixes two changes, use `s` when Git offers to split it. For adjacent edits that still share a hunk, `e` lets you edit the patch to stage. Use `?` for the available choices.

```sh
git status --short
git diff --cached
git diff
git log --graph --oneline --decorate
```

The staged diff should describe the API documentation change. Check the unstaged diff for deferred tracked edits. In this example, `git status --short` should still show `?? scripts/train_planner-single_gpu.sh`. Once the staged patch is correct, commit it.

## Test a commit with other work in the checkout

The source stashes remaining work before testing the new commit. Use this sequence only when there are remaining staged, unstaged, or untracked changes to save. Check the status and stash list first. Confirm that the push created the expected stash before using its ID.

```sh
git status --short
git stash list -1
git stash push --include-untracked -m 'local edits before commit test'
git stash list -1
saved_stash=$(git rev-parse --verify refs/stash)
git status --short
```

Run the project's test against the clean checkout. Restore the saved entry even if the test fails. If the test writes files into the working tree, inspect the changes before restoring the stash.

```sh
git stash apply --index "$saved_stash"
git status --short
git diff --cached
git diff
```

Verify both patches and the untracked files. Keep the stash if restoration needs conflict resolution.

## Write a message in a file

The Word example uses `m.txt` to collect notes. The local draft calls the generated message file `commit-message.txt`. This example assumes the staged patch adds a training script and its input check.

```text
[xyd/train] Add the training script

- Training script
  - Load the dataset reader before model initialization.
  - Reject samples with a missing label.
    - Report the sample ID so the author can correct the dataset.
```

```sh
git diff --cached
git commit -F commit-message.txt
```

For a small change, a subject can stand alone. One example is `Reject dataset rows with missing labels`.
