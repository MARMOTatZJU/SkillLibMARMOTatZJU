# Handoff examples

## Hand off a tested slice

The experiment branch contains a dataset reader, its test, and unfinished model changes. The reader and test are separate commits. Identify their IDs by inspecting the changes.

```sh
git log --reverse --topo-order main..experiment
target_tip=$(git rev-parse main)
git worktree add -b handoff/dataset-reader ../reader-handoff "$target_tip"
cd ../reader-handoff
git cherry-pick "$reader_commit" "$reader_test_commit"
git diff "$target_tip"..HEAD
python3 -m unittest discover -v
```

## Transfer a contiguous series

For a linear series, `first..last` excludes the first commit. If the first commit has a parent, `first^..last` includes both endpoints. Preview the commits before applying them.

```sh
git log --reverse --topo-order --oneline "${first_commit}^..${last_commit}"
git cherry-pick "${first_commit}^..${last_commit}"
```

## Transfer an unstaged patch

For an unstaged tracked patch to one file, set `patch_file` to an absolute path outside the source checkout. Write the patch from the source checkout. Check it in the receiving checkout before applying.

```sh
git diff -- src/dataset.py > "$patch_file"
git -C "$receiving_checkout" apply --check "$patch_file"
git -C "$receiving_checkout" apply "$patch_file"
```

## Transfer one tip commit

The experiment branch `xyd/nn` ends with a change that parses dynamics-model parameters from Protobuf. An earlier commit contains unfinished trajectory-tracking work. The source selects the parameter change for the `xyd/proto` review.

From a handoff branch based on the intended target, inspect and pick the recorded tip.

```sh
parameter_commit=$(git rev-parse xyd/nn)
git show --stat "$parameter_commit"
git cherry-pick "$parameter_commit"
```

Run the parameter test on the handoff branch. After the review merges, fetch the updated target and run `git cherry -v origin/main xyd/nn`. If the patch survived integration unchanged, expect a minus sign for the parameter commit and a plus sign for unfinished work that remains unique. Test the experiment again after updating its base.
