# Hand off selected commits

Use a branch based on the teammate's target. This gives the reviewer the same starting point as the teammate.

1. Identify the target and experiment branch tips. Record their commit IDs.
2. List the candidate commits with `git log --reverse --topo-order <base>..<experiment>`.
3. Inspect each candidate with `git show <commit>`. Trace dependencies through imports, configuration, and tests.
4. If the requested change depends on an earlier commit, include that prerequisite first. If a commit mixes features, isolate the required hunks on the handoff branch.
5. Create the handoff branch from the target. If the original checkout contains ongoing work, create a separate worktree.
6. For each complete commit, run `git cherry-pick <commit>` in the handoff worktree. Use dependency order.
7. Inspect the handoff diff against the recorded target ID. Check that it contains only the requested change and its prerequisites.
8. Run the relevant test in the handoff worktree. If a dependency is missing, correct the handoff and repeat the test.

A cherry-pick preserves the author's identity and date. It usually creates a new commit ID and records a new committer. Copying files by hand loses the original commit boundary and makes later attribution harder.
After the handoff merges, fetch the target and compare the remaining patches before updating the experiment branch. Git can skip equivalent patches during rebase. Squashing, conflict resolution, and later edits can change equivalence.
Use `git cherry -v <target> <experiment>` to screen the remaining work. A minus sign marks a patch with an equivalent upstream patch. A plus sign marks a patch without a match. Open the diff when a squash merge or a conflict resolution could have changed the patch. After synchronization, rerun the experiment tests against the new base.

For a contiguous range, inspect `git log --reverse --topo-order <first>^..<last>` before using the same range with `git cherry-pick`. This form includes `<first>` and `<last>` in a linear series. A range that crosses a merge can select more commits than its endpoints suggest. Use explicit commit IDs if the range is ambiguous.

Use a patch when you need to transfer uncommitted tracked changes. Write the intended diff outside the checkout. Check it with `git apply --check` before applying it on the receiving branch. A plain diff carries file changes without author or commit-message metadata. Use `git diff --cached` to capture staged changes, and review untracked paths separately.

See the [history examples](../assets/history-examples.md#hand-off-a-tested-slice) for a dataset handoff, an inclusive range, and a patch transfer.
