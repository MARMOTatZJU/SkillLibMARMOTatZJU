# Push or check several repositories

Use the repository set from the request. Identify each repository root, its remote, and its intended branch. Count linked worktrees of one repository once. Include a nested repository or submodule only when it belongs to that set.

## Push the requested branches

For each repository, verify the push destination and the local commit to publish. Push the intended local branch to its named remote branch. Record success or rejection for each repository. A rejection in one repository leaves the others' results intact. On retry, check which pushes already succeeded. [Push example](../assets/repository-batch-example.md#push-one-branch-per-repository)

## Check the previous development branch

1. Record the previous development branch and its tip before changing checkouts. Check the working tree for pending edits or operations.
2. Fetch the selected remote with pruning in each repository. For the draft's `origin/main` workflow, use `git fetch -p origin` with a fetch refspec that updates `refs/remotes/origin/main`. With the usual branch refspec, pruning removes stale local remote-tracking branches. If the fetch fails or the expected ref is absent, retain the development branch and report the failure.
3. Resolve the fetched target to a commit ID. If checkout is requested, check out that commit with detached HEAD in the clean, idle checkout. If other work occupies it, use a separate detached worktree. A comparison alone can read both commits directly.
4. Compare the root tree IDs of the two commits. This compares the complete committed snapshots, including file modes and submodule pins. Uncommitted changes require a separate working-tree check.

| Result | Action for this repository |
| --- | --- |
| Different trees | Keep the development branch. Report both tips and the changed paths. |
| Identical trees | Report the match. If local branch removal is requested, follow the steps below. |
| Missing ref or comparison error | Keep the branch. Report which operation failed. |

### Remove a matching local branch

Check that the candidate is the previous development branch and that no worktree still uses it. Recheck both tips before removal. If a tip moved, repeat the comparison. Coordinate with any other writer before deleting the branch.

Check whether the development tip is an ancestor of the fetched target. A squash can produce equal trees with different histories. If the target lacks the development tip, preserve the tip under an unused recovery ref before removing the branch name. Use ordinary local branch deletion when Git accepts it. If Git refuses for an unmerged history, only force the local deletion when the verified recovery ref preserves that tip and the requested cleanup includes it. Report the recovery ref.

Report the repository, development branch, fetched target, content comparison, and action for each repository. [Comparison and cleanup example](../assets/repository-batch-example.md#compare-the-two-committed-trees) · [Git branch deletion](https://git-scm.com/docs/git-branch)
