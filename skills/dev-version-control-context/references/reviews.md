# Prepare the review

Use a short-lived branch for one reviewable outcome. On GitHub, open a pull request. GitLab calls it a merge request. Push the authorized feature branch before opening the request.

1. Inspect the branch diff with `git diff --stat <base>...HEAD` and `git diff <base>...HEAD`. Read deletions and interface changes before deciding what can fit in one review.
2. If the diff mixes independent changes, split them by purpose. Put mechanical cleanup in a separate review when possible.
3. Describe the behavior change, the reason, and the test result. Name any prerequisite change.
4. If a teammate needs early feedback, mark the request as a draft. Identify the part that is ready for review.
5. Identify who will address feedback and who will review the change. Address each review comment before integration.
6. After approval, use the repository's merge method. A merge commit records the integration point. Squashing combines the branch changes into one commit.

The source team used about 500 changed lines as a signal to reconsider review size. Judge the effort by the diff. A small interface change can require more review than a large generated file. Look at the file count, interface impact, and size of deletions. If a request grows to roughly 2,000 lines of mixed work, split it into tested, independently reviewable slices. Plan broad cleanup or deletions as separate changes early. A request can contain several closely related changes when their combined scope stays reviewable.

Use the [review request template](../assets/review-request.md) to describe the change, validation, and dependencies. See the [branch examples](../assets/branch-examples.md) for the full sequence and the source's public review examples.

An existing request labeled `WIP` or `Draft` indicates work in progress. Confirm readiness before treating an early review as approval to merge.

## Review and respond

For an important repository, use peer review and maintainer or lead approval when the team adopts that policy. Check behavior, tests, and whether collaborators can use the integrated change. Treat review as a quality check.

- On GitHub, mark a checked file as **Viewed** when the diff is long. Recheck a viewed file if later changes affect it.
- Submit the review when it is ready so the author receives the pending comments.
- Respond to each comment or make the requested correction. Resolve a thread when the issue is settled.
- On GitLab, set the [assignee and reviewer](gitlab.md#assign-a-merge-request) when you open the request.

If a cleanup touches many files, state the cleanup rule in the description and inspect the changes that remove behavior or documentation. Keep a related functional change in its own review when reviewers can verify the two independently.

See [GitHub review controls](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request).

## Choose the integration method

| Method | Select it when the repository needs | Result |
| --- | --- | --- |
| Merge commit | An explicit integration point. The source team preferred to preserve the branch boundary. | A merge commit records integration of the two tips. |
| Semi-linear merge | A merge commit and a source branch that already contains the current target tip. | The forge checks that a fast-forward is possible, then records a merge commit. |
| Fast-forward | A linear history and a target that is an ancestor of the source. | The target moves directly to the source tip. |
| Squash | One combined change for the feature on the target. | The target receives a new commit for the combined changes. |

Before a fast-forward or semi-linear merge, compare the current target and source tips with `git merge-base --is-ancestor <target> <source>`. If the tips diverged, follow the project's branch update procedure. For a squash, keep independent, testable commits during development. Before combining commits, verify the full change and account for people who use the original commit IDs. [Ancestry check example](../assets/branch-examples.md#check-whether-a-fast-forward-is-possible) · [Branch update procedure](branch-history.md)

Check the current project settings for available merge methods, required checks, approvals, and branch protection. A squash merge and a merge that preserves the original commits produce different ancestry. If the forge cannot combine squash with the required merge method, prepare the intended history on an authorized branch before integration.

Use the team's protected-branch process for the default branch. Keep routine integration free of force pushes to the default branch, even if protection rules are absent or inactive. [GitLab merge methods](https://docs.gitlab.com/user/project/merge_requests/methods/)
