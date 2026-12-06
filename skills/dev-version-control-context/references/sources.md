# Git source map

The Git guidance draws on two Word exports from *Research-Oriented Engineering Practices* and the local version-control draft. In each Word table, use the first column with Word's Find command. Each fingerprint gives the first 12 characters of the file's SHA-256.

## Git collaboration

Export fingerprint `2208167f3de4`.

| Find in Word | What to inspect in the skill |
| --- | --- |
| `Snapshots, Not Differences` · `Git flow overview` | [Repository state and branch models](workflow.md) |
| `50/72 format` · `git commit -F m.txt` · `Check before commit` | [Commit boundaries and messages](commits.md) · [staging a mixed working tree](../assets/commit-examples.md#inspect-a-patch-before-committing) |
| `git cherry-pick xyd/nn` · `git apply ../diff.patch` | [Choose a handoff method](handoff.md#choose-what-to-transfer) · [trace the tip commit in the before-and-after graphs](../assets/handoff-examples.md#transfer-one-tip-commit) |
| `Discuss and review your code` · `Peer review + leader approval` | [Review size, feedback, and approval](reviews.md) · [profiling flag review](../assets/branch-examples.md#review-a-profiling-flag) |
| `rebase/merge` · `Semi-linear history` | [Read the graph when the feature already merged main](../assets/branch-examples.md#read-a-feature-that-already-merged-main) · [choose how to integrate the feature](reviews.md#choose-the-integration-method) |
| `Manual merge of both changes` · `git rebase --update-refs` | [Resolve conflicting edits](branch-history.md#prevent-and-resolve-conflicts) · [update a dependent review](../assets/history-examples.md#amend-the-base-of-a-stack) |
| `Assignees and reviewers` · `Trouble shootings` | [GitLab roles, first push, and project deletion](gitlab.md) |
| `git reflog` · `Git blame` · `git tag ${TAG_NAME}` | [Recover a commit, trace a line, or identify a release](history.md) |
| `PYTHONPATH/importlib` · `Submodule bump version` | [Use the dependency in the parent project](submodules.md#use-the-dependency-in-the-parent-project) · [review a pin update](submodules.md#update-and-review-a-pin) |

The 500-line review target, 50/72 message format, author/topic prefix, and merge-commit preference are team conventions. Follow the target repository's policy.

The export suggests renaming a branch to save it before a rebase. The backup example keeps the old tip even when Git updates branch refs. A rebase can skip a patch already integrated through a handoff or stop at a conflict. An existing tag keeps its original target. [Rebase backup example](../assets/history-examples.md#edit-or-sync-a-branch)

## Git submodules

Export fingerprint `d7a7db701973`.

| Find in Word | What to inspect in the skill |
| --- | --- |
| `./.gitmodules` · `.git/modules/submodules/drltt-assets/HEAD` | [Distinguish the configured URL, the parent pin, and the local checkout](submodules.md#identify-the-recorded-commit) |
| `repository-limits` | The next two figures show a parent adding one gitlink and the files in the dependency. [First-addition review](../assets/submodule-examples.md#review-a-new-dependency) |
| `git submodule add` · `--shallow-submodules` | [Add, clone, or initialize a dependency](submodules.md#add-or-initialize-a-submodule) |
| `git rm ./submodules/drltt-assets-lfs` · `git submodule update --force` | [Remove a dependency or restore its recorded version](submodules.md#remove-or-restore-a-submodule) |
| `a git directory is found locally` · `git diff --stat` | [Diagnose an interrupted add](submodules.md#diagnose-an-interrupted-add) · [inspect the files behind a pin change](../assets/submodule-examples.md#review-the-files-behind-a-pin-change) |

The export reads the local module's `HEAD`, which can name a branch or contain a commit ID. The parent tree records the committed pin. The forced checkout in the export discards local changes. Check the affected work before using that procedure.

## Local version-control draft

The file `skills/dev-context/references/version-control-tmp.md` in the skill library has fingerprint `95eab1baa2fa`. The draft supplies project conventions for specific requested outputs.

| Lines | Practice | Guide |
| --- | --- | --- |
| 8–15 | Name the core change and affected component early. Use up to three levels in the description. Write the individual message to `commit-message.txt`. | [Prepare a message file](commits.md#prepare-a-message-file) |
| 19–27 | Group original message lines from the source branch by change type, then by object. Write `merge-commit-message.txt`. | [Preserve the source wording](merge-messages.md#preserve-the-source-wording) |
| 34–52 | For the retrospective example, start after the initial commit. Apply the listed exclusions and fold update-only entries into their original additions. | [Select the commits](merge-messages.md#select-the-commits) |
| 60–67 | Push the requested branches across the repositories in scope. For a cleanup request, compare each old branch with the fetched target and report its disposition. | [Repository batches](repository-batches.md) |
| 72–87 | Identify the merge target, follow its latest three merge messages, and summarize related changes in `merge-commit-message.md`. | [Match the target branch's style](merge-messages.md#match-the-target-branchs-style) |
