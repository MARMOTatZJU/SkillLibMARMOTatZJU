# Hand off selected commits

Use a branch based on the teammate's target. This gives the reviewer the same starting point as the teammate.

## Prepare the handoff branch

1. Identify the target and experiment branch tips. Record their commit IDs.
2. List the candidate commits with `git log --reverse --topo-order <base>..<experiment>`.
3. Inspect each candidate with `git show <commit>`. Trace dependencies through imports, configuration, and tests.
4. If the requested change depends on an earlier commit, include that prerequisite first.
5. Create the handoff branch from the target. If the original checkout contains ongoing work, create a separate worktree.
6. For each complete commit, run `git cherry-pick <commit>` in the handoff worktree. Use dependency order. If a commit mixes independent features, isolate the required hunks before committing the handoff.
7. Inspect the handoff diff against the recorded target ID. Check that it contains only the requested change and its prerequisites.
8. Run the relevant test in the handoff worktree. If a dependency is missing, correct the handoff and repeat the test.
9. If publication is part of the task, open a review for the tested handoff against the teammate's target. Identify the slice and its test result. [Review procedure](reviews.md#prepare-the-review)

A cherry-pick preserves the author's identity and date. It usually creates a new commit ID and records a new committer. Copying files by hand loses the original commit boundary and makes later attribution harder.

## Choose what to transfer

| Available change | Selection |
| --- | --- |
| One complete commit at a branch tip | A branch name selects its tip commit. Record the ID before transferring it. [Protobuf example](../assets/handoff-examples.md#transfer-one-tip-commit) |
| Several complete commits | Pick their IDs in dependency order. For a contiguous linear range, preview the endpoints and included commits. A range across a merge can include other ancestors. [Dataset example](../assets/handoff-examples.md#hand-off-a-tested-slice) · [Range example](../assets/handoff-examples.md#transfer-a-contiguous-series) |
| Uncommitted tracked edits | Write the intended diff outside the checkout. Use `git diff` for unstaged edits or `git diff --cached` for staged edits. Review untracked files separately. [Patch example](../assets/handoff-examples.md#transfer-an-unstaged-patch) |

A plain diff carries file changes without the original commit metadata. Before applying it, use `git apply --check` in the receiving worktree.

## Update the experiment after integration

After the handoff merges, fetch the target and compare the remaining patches before updating the experiment branch. Git can skip equivalent patches during rebase. Squashing, conflict resolution, and later edits can change equivalence.
Use `git cherry -v <target> <experiment>` to screen the remaining work. A minus sign marks a patch with an equivalent upstream patch. A plus sign marks a patch without a match. Open the diff when a squash merge or a conflict resolution could have changed the patch. After synchronization, rerun the experiment tests against the new base.
