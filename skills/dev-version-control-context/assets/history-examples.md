# Branch history examples

## Hand off a tested slice

The experiment branch contains a dataset reader, its test, and unfinished model changes. The reader and test are separate commits. Identify their IDs by inspecting the changes.

```sh
git log --reverse --topo-order main..experiment
git worktree add -b handoff/dataset-reader ../reader-handoff main
cd ../reader-handoff
git cherry-pick "$reader_commit" "$reader_test_commit"
git diff main...HEAD
python3 -m unittest discover -v
```

For a contiguous linear series, the source form `git cherry-pick commit_a^..commit_b` includes both endpoints. Inspect the intended series before applying it:

```sh
git log --reverse --topo-order --oneline "${first_commit}^..${last_commit}"
git cherry-pick "${first_commit}^..${last_commit}"
```

For an unstaged tracked patch to one file, set `patch_file` to an absolute path outside the source checkout. Write the patch from the source checkout. Check it in the receiving checkout before applying.

```sh
git diff -- src/dataset.py > "$patch_file"
git -C "$receiving_checkout" apply --check "$patch_file"
git -C "$receiving_checkout" apply "$patch_file"
```

## Edit or sync a branch

Before a private rebase, create a local backup ref at the old tip. This example assumes `origin/main` is the intended target.

```sh
git fetch --prune origin
git branch -va
git status --short --branch
git log --graph --oneline --decorate origin/main HEAD
git branch backup/dataset-before-rebase HEAD
git rebase -i origin/main
```

A fixup goes immediately after the commit it corrects. If you use `edit`, amend the selected commit and continue.

```text
pick a1b2c3d Add dataset reader
fixup d4e5f6a Correct reader error message
pick b1c2d3e Test input order
```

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
git blame -- src/dataset.py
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
