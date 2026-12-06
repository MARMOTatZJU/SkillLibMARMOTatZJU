# Synchronize or edit a branch

For a private branch, a rebase can place its commits on the current target branch. A rebase can change commit IDs that teammates use.
Before rewriting shared history, establish who depends on those IDs and whether the user authorized the rewrite.

Fetch explicitly when you need to choose how to integrate changes. `git pull` fetches and then integrates by merge or rebase, according to its options and configuration. Use `git fetch --prune <remote>` if you also want to remove stale remote-tracking refs. Compare the local and remote-tracking branches with `git branch -va` and `git status --short --branch`.

Repeated target-to-feature merges can make a short feature's history difficult to follow. For a private branch, rebase when the team's workflow calls for a linear series. A merge keeps the existing commits and may add a two-parent merge commit.

1. Fetch the target branch when a remote supplies it. Inspect both tips with `git log --graph --oneline --decorate <target> HEAD`.
2. Before a private rebase, create a local backup branch at the old tip. Choose an unused name.
3. From the clean feature branch, run `git rebase <target>` if the repository uses this workflow.
4. If Git reports a conflict, use `git status` to identify the operation and affected files.
5. Inspect both changes and their common base. For a shared interface, establish the intended behavior with its owner when the code is ambiguous.
6. Edit each affected file to preserve the intended behavior. Check the callers of any changed interface.
7. Stage the resolved paths. Inspect the staged patch. Continue the active operation with `git rebase --continue` or `git merge --continue`.
8. Compare the final diff with the target. Run the tests for both affected behaviors.

During a rebase, Git uses “ours” for the rebased history and “theirs” for the commit it is replaying. Inspect the content before choosing a side.
If the resolution is uncertain, pause the operation. To abandon the attempt, use the abort command for the active operation.

## Prevent and resolve conflicts

Assign parallel work to different components or sequence related changes in the same component. Communicate schema, interface, and architecture changes before integration. Where the design supports it, use stable extension points so contributors can add new behavior without editing the same code. A factory can provide that boundary when a project already uses it.

Distinguish overlapping edits from a modify/delete conflict. Inspect the common base and both changes. Keep the current change, keep the incoming change, or combine the two according to the intended behavior. An editor's **Accept Both** action inserts both texts. Review the resulting code for duplicate definitions and invalid combinations.

If a conflict affects a shared schema or interface, consult the responsible contributor. Regenerate derived files if the project requires it. Test behavior on both sides after the integration. For a cherry-pick, continue with `git cherry-pick --continue` after staging the resolved paths.
Use `git ls-files -u -- <path>` if the editor labels are ambiguous. Stage 1 is the common base, stage 2 is the current side of the active operation, and stage 3 is the incoming side. A stage can be absent if that side lacks the file. See the [schema conflict example](../assets/history-examples.md#inspect-a-schema-conflict).

## Edit a private commit series

Create a backup ref at the old tip before an interactive rebase. Verify the target and inspect the todo list for `git rebase -i <base>`. Use `reword` to change a message and `edit` to amend a commit. Use `fixup` to fold a patch into the preceding commit without retaining the patch's message. Use `squash` to combine the messages. Order a fixup after the commit it belongs to and keep prerequisites earlier in the series.

Inspect the final series and test it before any authorized push. For an existing remote branch, check who uses it before rewriting its published history.

If several local branches point into the series, inspect their tips and the output of `git worktree list`. With `git rebase --update-refs`, Git updates branches that point to commits it rebases. Git leaves branches checked out in another worktree at their existing refs. Branches with commits beyond the rebased range can need a separate rebase. Verify every expected branch tip afterward. See the [stack and rebase examples](../assets/history-examples.md#edit-or-sync-a-branch) and [Git's rebase documentation](https://git-scm.com/docs/git-rebase).

## Update a stacked review after feedback

If a review changes the base of a stack, record its old tip before amending it. Check the branches and reviews that depend on that tip. After the amend, replay each dependent branch's own commits from the old tip onto the new one. Retarget the dependent review if its base changed.

If collaborators need the published commit IDs, add a follow-up commit and preserve the old review state. A temporary fix commit can cause repeated conflict resolution if both commits change a section that the main branch also changed. When an authorized rewrite fits the workflow, fold the fix into its original commit and show reviewers the change since the prior version.

See the [amended-base example](../assets/history-examples.md#amend-the-base-of-a-stack).
