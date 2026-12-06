---
name: dev-version-control-context
description: Use for collaborative Git work, including commit and merge messages, branch handoffs and reviews, conflicts, history recovery, release tags, submodules, and operations across repositories.
license: MIT
---

# Version control for collaboration

Use the repository, target branch, and output path specified in the request. Follow project conventions for the remaining choices.

## Prepare a change or a message

Before changing the checkout, inspect `git status --short --branch`. Choose a change a teammate can test and review independently. Use a separate worktree if the change would disrupt existing work.

| Requested outcome | Guide |
| --- | --- |
| Choose a branch model or inspect repository state | [Repository workflow](references/workflow.md) |
| Split, stage, test, or describe an individual commit | [Commits](references/commits.md) |
| Draft a merge message or summarize a range of commit messages | [Merge messages](references/merge-messages.md) |
| Give a teammate a tested part of an unfinished branch | [Commit and patch handoffs](references/handoff.md#choose-what-to-transfer) |

## Review and integrate

| Task | Guide |
| --- | --- |
| Prepare a request, submit a review, or choose a merge method | [Reviews](references/reviews.md) |
| Synchronize a branch or edit a private commit series | [Branch history](references/branch-history.md) |
| Resolve overlapping edits or a modify/delete conflict | [Conflict resolution](references/branch-history.md#prevent-and-resolve-conflicts) |
| A reviewer requests changes to the base of a stack | [Update the dependent reviews](references/branch-history.md#update-a-stacked-review-after-feedback) |
| Diagnose GitLab permissions or a blocked first push | [GitLab troubleshooting](references/gitlab.md) |

## Inspect or maintain

- Trace a line, recover a commit, or tag a release. [History and releases](references/history.md)
- Add, update, remove, or repair a pinned dependency. [Submodules](references/submodules.md)
- Push selected branches or check old development branches across repositories. [Repository batches](references/repository-batches.md)

For a message request, return the text or the requested file. For repository changes, report the resulting branch or commit, the check result, and any push or merge.

For a source audit, use the [source notes](references/sources.md).
