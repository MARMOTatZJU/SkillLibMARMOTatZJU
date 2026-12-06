# Merge-message examples

## Inspect the selected history

For a pending merge, set `target` to the verified integration base and `source` to the incoming branch. Stop if either ref lookup fails.

```sh
target_tip=$(git rev-parse --verify "${target}^{commit}")
source_tip=$(git rev-parse --verify "${source}^{commit}")
git log --graph --oneline --decorate -30 "$target_tip" "$source_tip"
git log --first-parent --merges -n 3 --format='%H%n%B' "$target_tip"
git log --reverse --topo-order --format='%H%n%B' "$target_tip..$source_tip"
```

For an existing two-parent merge, set `merge` to its commit ID. Verify the parent order with `git show -s --format='%P' "$merge"`. Use `"${merge}^1"` as the pre-merge target and `"${merge}^2"` as the source. For a merge with more parents, identify which incoming parents the request includes. To summarize all of them, pass their IDs to `git log` and exclude the first parent with `--not`. A squash or fast-forward requires the original target and source tips from the review or branch history.

For a retrospective, inspect the roots reachable from the selected tip. If the history is complete, set `initial_id` to the intended root. Check that it belongs to the selected history before reading the range.

```sh
git rev-parse --is-shallow-repository
git rev-list --max-parents=0 "$source_tip"
git merge-base --is-ancestor "$initial_id" "$source_tip" &&
  git log --reverse --topo-order --format='%H%n%B' "$initial_id..$source_tip"
```

## Group changes to one component

Suppose three commits have the following complete messages.

```text
Add dataset reader
Reject missing labels in the dataset reader
Update dataset reader
```

For a branch compilation that preserves the wording, use this grouping in `merge-commit-message.txt`.

```text
- Additions
  - Dataset reader
    - Add dataset reader
- Updates
  - Dataset reader
    - Reject missing labels in the dataset reader
    - Update dataset reader
```

For a post-initial retrospective, group the single update-only item with the addition in `merge-commit-message.txt`. Keep the separate behavior change visible.

```text
- Additions
  - Dataset reader
    - Add dataset reader
    - Update dataset reader
- Updates
  - Dataset reader
    - Reject missing labels in the dataset reader
```

For a style-matched branch summary, suppose the target uses an imperative subject with bullets. The following is the resulting `merge-commit-message.md`.

```text
Add the dataset reader

- Dataset reader
  - Reject input samples with missing labels.
```
