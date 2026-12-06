# Repository batch example

## Push one branch per repository

In this example, the requested branch for one repository is `dev/reader` and its destination is `origin`. Run from that repository's root. Use the appropriate branch and destination for each other repository in the batch.

```sh
git remote get-url --push origin
git log -1 --oneline refs/heads/dev/reader
git push origin refs/heads/dev/reader:refs/heads/dev/reader
```

## Compare the two committed trees

Here the previous local branch is `dev/reader`. The remote tracks `main` under the usual fetch refspec. Run the following in a shell for this repository. Stop this repository's comparison if a command fails.

```sh
dev_tip=$(git rev-parse --verify 'refs/heads/dev/reader^{commit}') &&
git fetch -p origin &&
main_tip=$(git rev-parse --verify 'refs/remotes/origin/main^{commit}') &&
dev_tree=$(git rev-parse --verify "${dev_tip}^{tree}") &&
main_tree=$(git rev-parse --verify "${main_tip}^{tree}") &&
printf 'development tree %s\ntarget tree      %s\n' "$dev_tree" "$main_tree"
```

For a requested checkout in a clean, idle worktree, use `git switch --no-overwrite-ignore --detach "$main_tip"`. If the current checkout is busy, use `git worktree add --detach <unused-path> "$main_tip"`.

If the tree IDs differ, keep the branch and report the file-level differences.

```sh
git diff --ignore-submodules=none --name-status "$dev_tip" "$main_tip" --
```

If the tree IDs match and cleanup is requested, inspect ancestry and worktree use.

```sh
git worktree list --porcelain
git merge-base --is-ancestor "$dev_tip" "$main_tip"
```

Exit status `0` means the target contains the development tip. Status `1` means the tip is outside the target history. For any other status, retain the branch and report the error.

If the target lacks the tip, choose an unused recovery ref and save it before deletion.

```sh
git update-ref refs/backup/reader-before-cleanup "$dev_tip" '' &&
git rev-parse --verify refs/backup/reader-before-cleanup
```

Confirm the printed recovery ID matches `dev_tip`. With stable tips and the branch free in every worktree, try `git branch -d -- dev/reader`. Git checks the configured upstream, or HEAD when the branch has no upstream. If that check refuses the deletion, use the [local cleanup conditions](../references/repository-batches.md#remove-a-matching-local-branch).
