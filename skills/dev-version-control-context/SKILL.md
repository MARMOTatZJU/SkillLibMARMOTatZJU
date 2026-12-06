---
name: dev-version-control-context
description: Plan or perform collaborative Git work. Use for branch workflows, commit boundaries and messages, selective handoffs, pull requests, merge conflicts, history edits and recovery, release tags, and submodule changes.
license: MIT
---

# Version control for collaboration

Choose the smallest change that a teammate can test, review, and use independently. The repository determines the target branch, message format, and merge method.

## Before changing a repository

Identify the requested outcome and a check that demonstrates it. Inspect the branch and local edits with `git status --short --branch`.
If unrelated work occupies the checkout, use a separate worktree for the independent change.
If the task needs current remote history, fetch the relevant remote before comparing branches.

## Prepare a change

- Choose the branch model or inspect Git state. [Repository workflow](references/workflow.md)
- Split, stage, test, or describe a commit. [Commits](references/commits.md)
- Transfer selected commits or a patch from unfinished work. [Handoffs](references/handoff.md)

## Review and integrate

- Open, review, or merge a pull request or merge request. [Reviews](references/reviews.md)
- Update a branch, resolve a conflict, or edit a commit stack. [Branch history](references/branch-history.md)
- Diagnose GitLab permissions or a blocked first push. [GitLab troubleshooting](references/gitlab.md)

## Inspect or maintain

- Trace a line, recover a commit, or tag a release. [History and releases](references/history.md)
- Add, update, remove, or repair a pinned dependency. [Submodules](references/submodules.md)

After a change, identify the resulting branch or commit. Report the check result and whether you pushed or merged the change.

For a source audit, use the [source notes](references/sources.md).
