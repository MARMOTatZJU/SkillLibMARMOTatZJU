# Source notes

Use this reference when checking whether the skill reflects the Word exports. The filenames identify the source artifacts. The guides contain the procedures to use during normal Git work.

| Source | Topic | Skill guide |
| --- | --- | --- |
| `基于 Git 的协作讨论.docx` | Snapshots, the index, Gitflow, and short-lived branches | [Repository workflow](workflow.md) |
| Same document | Atomic commits, staged patch review, 50/72 format, and the `m.txt` workflow | [Commits](commits.md) |
| Same document | Urgent feature handoff, cherry-pick, and patch transfer | [Handoffs](handoff.md) |
| Same document | Review scope, draft requests, review submission, and merge methods | [Reviews](reviews.md) |
| Same document | Rebase, conflicts, interactive editing, and stacked changes | [Branch history](branch-history.md) |
| Same document | GitLab assignee and reviewer roles, blocked first push, and project deletion | [GitLab troubleshooting](gitlab.md) |
| Same document | Reflog, blame, and release tags | [History and releases](history.md) |
| `关于 git submodule.docx` | Dependency URLs and commits, shallow checkout, pin review, and interrupted add | [Submodules](submodules.md) |

## Interpret project conventions

Treat the source's 500-line review target, 50/72 message format, author/topic prefix, and merge-commit preference as team practices. Follow the target repository when it specifies a different convention.

## Check command behavior

The source uses branch renaming as a backup idea. Create a second ref at the old tip so the existing branch name still identifies the branch to rebase. A rebase can skip patch-equivalent changes and can still encounter conflicts after a handoff. A release tag still points to the original object after a rebase. For a forced submodule checkout, scope the operation to the selected path and check what local work it can affect.
