# Branch and review examples

## Open a short feature branch

This example assumes a clean checkout, an available branch name, and `origin/main` as the target.

```sh
git fetch --prune origin
git switch -c feature/dataset-reader origin/main
```

Make and test the intended commits. When the requested work includes publication, push the feature branch.

```sh
git push -u origin feature/dataset-reader
```

Open a request against `main`. If the work needs early feedback, mark the request as a draft. Discuss the diff, submit reviews, address comments, wait for required checks and approval, then integrate using the project's merge method.

The source gives a [PyTorch review discussion](https://github.com/pytorch/pytorch/pull/133381) and a [LeRobot pull request](https://github.com/huggingface/lerobot/pull/461) as examples.

## Use Gitflow when releases warrant it

| Branch | Example change |
| --- | --- |
| `main` | Tag the released commit as `v1.0.0`. |
| `develop` | Integrate reviewed experiment features. |
| `feature/reader` | Branch from `develop` and merge the tested reader back into it. |
| `release/1.0.0` | Stabilize from `develop`, then integrate release fixes into `main` and `develop`. |
| `hotfix/1.0.1` | Correct a released defect from `main` and integrate the fix into both lines. |

## Check whether a fast-forward is possible

After fetching the target, check whether its current tip is an ancestor of the feature. In this example the target is `origin/main`.

```sh
git merge-base --is-ancestor origin/main feature/dataset-reader
```

Exit status `0` means the target is already contained in the feature history. If a semi-linear merge is configured, the forge can still create a merge commit. Exit status `1` means it is outside that history. If Git reports an error, verify that both refs exist and the history is available locally.
