# Branch history examples

## Edit or sync a branch

This example assumes a clean private branch and `origin/main` as its target. Save the old tip outside the local branch namespace so it survives a rebase that updates branch refs.

```sh
git fetch --prune origin
git branch -va
git status --short --branch
git log --graph --oneline --decorate origin/main HEAD
git update-ref refs/backup/dataset-before-rebase HEAD ''
```

The empty final argument requires an unused ref name. If the name exists, choose a new one and verify that the backup succeeded before continuing. [Git update-ref](https://git-scm.com/docs/git-update-ref)

```sh
git rebase -i origin/main
```

### Edit the last three commits

For a local edit to the last three commits of a linear branch, first save the old tip as above. This example assumes the oldest of the three has a parent.

```sh
git log --reverse --oneline HEAD~3..HEAD
git rebase -i HEAD~3
```

The todo list starts with the oldest of the three. Here the error-message fix belongs to the reader commit. Keep the input-order test separate.

```text
pick a1b2c3d Add dataset reader
fixup d4e5f6a Correct reader error message
pick b1c2d3e Test input order
```

### Compare rebase and merge

The graph for a private rebase and a merge starts from the same split:

```text
before              rebase onto main      merge feature into main
B---M  main         B---M---F' feature    B---M---I  main
 \---F feature          ^ main             \---F-/
```

`F'` has a new parent. `I` records the two-parent integration. If a branch already contains its target, a fast-forward of the target to that branch creates no `I`.

### Update refs within a stack

Before the rebase, `reader` points to `R` and `experiment` points to `E`.

```text
B---M main
 \---R---E experiment
     ^ reader
```

From `experiment`, run `git rebase --update-refs main` when `reader` is not checked out in a worktree. The expected tips are `R'` and `E'`.

```text
B---M---R'---E' experiment
        ^ reader
```

Compare the expected refs with `git branch -v`.

## Resolve overlapping README edits

In the Word example, both sides contain a tutorial link and the same workspace link. The tutorial URL differs, and one side adds an attribution line. Accepting both blocks would leave readers with two tutorial URLs and two copies of the workspace link.

Check which tutorial URL the project uses. Keep the workspace link once. Preserve the attribution if it belongs in the final README. After staging the resolution, read the rendered paragraph and check its links.

## Inspect a schema conflict

The source uses a shared Protobuf interface as an example of overlapping changes. During a merge or rebase, check which versions Git has for the schema:

```sh
schema=proto/trajectory.proto
git status --short
git ls-files -u -- "$schema"
```

If all three stages exist, use the following commands to compare the base and each side.

```sh
git show ":1:$schema"
git show ":2:$schema"
git show ":3:$schema"
```

If both sides add a field with the same number, confirm the intended schema with the contributors before editing it. Generate the bindings as the project requires. Run the tests for both consumers, then stage the resolved paths and continue the active Git operation.

## Amend the base of a stack

The source illustrates two reviews. The base branch ends at `A`. The dependent branch adds `X` on top of `A`. Feedback changes `A` to `A'`. The dependent review should contain only the work from `X`, now based on `A'`.

```text
before          after
B---A---X       B---A'---X'
    ^ base          ^ base
```

Record the old base tip before amending. Once the amendment is ready, switch to the clean dependent branch and move its own commits:

```sh
git rebase --onto "$new_base" "$old_base" "$dependent_branch"
git range-diff "$old_base..$old_dependent_tip" "$new_base..$dependent_branch"
```

Inspect the updated dependent diff and run its tests. In a stacked review, tell the reviewer which patch changed and which was replayed.

## Recover and inspect history

After an amend, the HEAD reflog can show the previous commit even if the ordinary branch log omits it.

```text
8a2ca77 HEAD@{0}: commit (amend): Add dataset reader
0b97530 HEAD@{1}: commit: Add dataset reader
```

```sh
git show 0b97530
git branch recovery/reader-before-amend 0b97530
git diff recovery/reader-before-amend 8a2ca77
```

In the source's README example, neighboring instructions have different authors and dates. To identify who last changed an instruction, limit the blame output to the relevant lines. Inspect the returned commit for context.

```sh
git blame -L 59,63 HEAD -- README.md
```

## Tag a release

```sh
git show --stat "$release_commit"
git tag -a v1.2.1 "$release_commit" -m "Release v1.2.1"
git rev-parse 'v1.2.1^{commit}'
```

If the task requires a test of the tagged release while another feature occupies the checkout, use a detached worktree at the tag. In the source's hotfix workflow, the patch tag identifies the integrated release commit.

```sh
git worktree add --detach ../release-v1.2.1 v1.2.1
```
