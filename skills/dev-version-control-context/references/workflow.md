# Choose a repository workflow

## Pick a branch model

Choose a workflow that fits the release process, the number of contributors, and the cost of review. Use short feature branches and regular integration as the default. Base each branch on the target it must merge into. Use a fork when the contributor needs a separate remote repository.

A team with parallel releases or production fixes can use Gitflow. Keep released code on `main` and integrate features on `develop`. Use release branches to prepare releases and hotfix branches to repair released versions. These extra branches add integration and review work. Adopt them when the release process needs that separation.

Favor a readable graph. A clear commit subject and an intentional merge commit help a new contributor understand how the repository changed. Adapt practices from well-maintained projects such as PyTorch, Detectron2, and Waymax to the work of the research team.

Review long-lived branches with their owners. Find a tested slice to integrate or agree on the remaining work. If the team uses an inactivity deadline, confirm its policy and check for unpublished commits before removing a branch.
The source mentions a one-month inactivity deadline as an example from stricter teams. Use it as a prompt to review stale work when it matches the project policy.

For a short feature branch and a Gitflow branch table, see the [branch examples](../assets/branch-examples.md). To push or check previous development branches across several repositories, use the [batch procedure](repository-batches.md).

## Inspect Git state

A commit identifies a snapshot and its place in the commit graph. It records parent IDs, author information, dates, and a message. The working tree contains files on disk. The index contains the planned contents of the next commit. The local repository stores the commit and its objects.
The commit points to a root tree. Trees map names to file blobs and other trees. An annotated tag has its own object and can point to a release commit. Use these distinctions when you trace a file version or release.

`git add` updates the index. `git commit` records the index. `git fetch` updates the remote-tracking refs without integrating them into the current branch. `git push` updates refs on a remote.

Use `git log --graph --oneline --decorate --all` to inspect history across branches. Omit `--all` to focus on listed refs or the current branch. Inspect a reachable commit with `git show <commit>`. Use a detached worktree when you need to run that snapshot and preserve the current checkout.

## Keep large files out of ordinary history

Git presents snapshots and reuses unchanged content objects. A packfile can store related objects as deltas. A deleted working-tree file can still occupy space in reachable history. Keep large datasets, model weights, and generated artifacts in a store managed for that purpose. If another Git repository owns a dependency, read the [submodule guide](submodules.md).

For the underlying storage model, see [Git snapshots](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F) and [packfiles](https://git-scm.com/book/en/v2/Git-Internals-Packfiles).
