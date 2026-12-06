# Synchronize or edit a branch

For a private branch, a rebase can place its commits on the current target branch. A rebase can change commit IDs that teammates use.
Before rewriting shared history, establish who depends on those IDs and whether the user authorized the rewrite.

## Update a feature branch

Fetch explicitly when you need to choose how to integrate changes. `git pull` fetches and then integrates by merge or rebase, according to its options and configuration. Use `git fetch --prune <remote>` if you also want to remove stale remote-tracking refs. Compare the local and remote-tracking branches with `git branch -va` and `git status --short --branch`.

Repeated target-to-feature merges can make a short feature's history difficult to follow. A later fast-forward preserves those merge commits. For a private branch, rebase when the team's workflow calls for a linear series. [Source graph before and after integration](../assets/branch-examples.md#read-a-feature-that-already-merged-main)

1. Fetch the target branch when a remote supplies it. Inspect both tips with `git log --graph --oneline --decorate <target> HEAD`.
2. Before a private rebase, save the old tip under an unused local ref. With `--update-refs` or `rebase.updateRefs` enabled, Git can move a backup branch along with the feature. A ref under `refs/backup/` keeps the old tip. [Backup example](../assets/history-examples.md#edit-or-sync-a-branch)
3. From the clean feature branch, run `git rebase <target>` if the repository uses this workflow.
4. If Git stops at a conflict, [resolve the affected paths](#prevent-and-resolve-conflicts).
5. After the rebase, compare the final diff with the target and run the checks for both changes.

## Prevent and resolve conflicts

Assign parallel work to separate components when possible. Sequence overlapping work and discuss schema or interface changes with their owners before integration. An existing extension point, such as a factory, can let contributors add behavior without editing the same implementation.

Use `git status` to identify the active operation. Inspect the affected path with `git ls-files -u -- <path>`. Stage 1 is the base, stage 2 is the current side, and stage 3 is the incoming side. During rebase, stage 2 contains the rebased history and stage 3 contains the commit being replayed.

| Conflict | How to resolve the path |
| --- | --- |
| Both sides edited the same lines | Compare the base and both versions. Select or combine the intended changes, then run `git add -- <path>`. **Accept Both** inserts both texts and can duplicate instructions or definitions. |
| One side deleted a file and the other edited it | The deleted side has no stage entry. Check the file's callers and confirm whether the deletion was intentional. To keep the file, edit it and run `git add -- <path>`. To accept the deletion, run `git rm -- <path>`. |

For a shared schema, confirm the field contract with the responsible contributor and regenerate any required bindings. If the intended result remains unclear, pause before continuing. [README conflict](../assets/history-examples.md#resolve-overlapping-readme-edits) · [Schema conflict](../assets/history-examples.md#inspect-a-schema-conflict)

Review the staged patch. Check that `git diff --name-only --diff-filter=U` lists no remaining paths. Use the command for the operation shown by `git status` to continue or abandon it.

| Operation | Continue after staging | Abandon the attempt |
| --- | --- | --- |
| Merge | `git merge --continue` | `git merge --abort` |
| Rebase | `git rebase --continue` | `git rebase --abort` |
| Cherry-pick | `git cherry-pick --continue` | `git cherry-pick --abort` |

When the operation finishes, test the behaviors that each contributor intended to preserve.

## Edit a private commit series

In a linear series, select the parent of the oldest commit you want to edit as the base for `git rebase -i <base>`. The todo list runs from oldest to newest. A message change gives that commit and its replayed descendants new IDs. [Three-commit example](../assets/history-examples.md#edit-the-last-three-commits)

Use `reword` to change a message and `edit` to amend a commit. Use `fixup` to fold a patch into the preceding commit and keep the preceding message. Use `squash` to combine the messages. Order a fixup after the commit it belongs to and keep prerequisites earlier in the series.

Inspect the final series and test it before any authorized push. For an existing remote branch, check who uses it before rewriting its published history.

If several local branches point into the series, inspect their tips and the output of `git worktree list`. With `git rebase --update-refs`, Git updates branches that point to commits it rebases. Git leaves branches checked out in another worktree at their existing refs. Branches with commits beyond the rebased range can need a separate rebase. Verify every expected branch tip afterward. See the [stack and rebase examples](../assets/history-examples.md#edit-or-sync-a-branch) and [Git's rebase documentation](https://git-scm.com/docs/git-rebase).

## Update a stacked review after feedback

If a review changes the base of a stack, record its old tip before amending it. Check the branches and reviews that depend on that tip. After the amend, replay each dependent branch's own commits from the old tip onto the new one. Retarget the dependent review if its base changed.

If collaborators need the published commit IDs, add a follow-up commit and preserve the old review state. A temporary fix commit can cause repeated conflict resolution if both commits change a section that the main branch also changed. When an authorized rewrite fits the workflow, fold the fix into its original commit and show reviewers the change since the prior version.

See the [amended-base example](../assets/history-examples.md#amend-the-base-of-a-stack).
