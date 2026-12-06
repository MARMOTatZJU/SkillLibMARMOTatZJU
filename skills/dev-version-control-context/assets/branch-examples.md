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

The source also points to a [LeRobot pull request](https://github.com/huggingface/lerobot/pull/461) as an example of a feature review.

## Review a profiling flag

In the source's PyTorch example, the reviewer flagged a spelling mistake in one comment. In a separate comment, they showed how the proposed setting changed runtime behavior. The code enabled profiling for every nonempty value, including `"0"`. The reviewer pointed to the project's existing flags, which enable a feature only when the value is `"1"`. A focused check can exercise both inputs. [PyTorch pull request 133381](https://github.com/pytorch/pytorch/pull/133381)

## Review a broad cleanup

One figure shows 1,229 changed files, with 7,578 additions and 78,765 deletions. The next figure highlights two replacements of `self.` with `self.self.`. Each replacement changes which object's attribute the code reads.

For a proposed cleanup, ask the author to state the intended transformation. Inspect changes that affect runtime behavior separately. In the illustrated case, exercise the affected attribute access before accepting the replacement.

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

## Read a feature that already merged main

In the source graph, `moveit` merged `main` at `72fab99`, then added work at `d40750c`. The previous `main` tip, `3014873`, was already an ancestor of the feature. The source compares two ways to integrate it.

| Integration | What the graph shows |
| --- | --- |
| Fast-forward | `main` reaches `d40750c`. The earlier merge into `moveit` remains in the graph. |
| Merge with `--no-ff` | `main` gets another merge commit. Its first parent is `3014873`, and its second parent is `d40750c`. |

Use `git log --graph --oneline --decorate <target> <feature>` to see both lines. To inspect a merge's parent IDs in order, use `git show -s --format='%P' <merge>`.
