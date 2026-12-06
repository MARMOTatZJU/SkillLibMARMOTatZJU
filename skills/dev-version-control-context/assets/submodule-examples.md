# Submodule examples

## Add the asset repository

Run these commands from the parent root.

```sh
git submodule add git@github.com:MARMOTatZJU/drltt-assets.git submodules/drltt-assets
git status --short
git diff --cached --submodule=log
```

On a fresh addition, the staged names should include `.gitmodules` and the new gitlink. If `.gitmodules` already exists, it appears as modified.

```text
M  .gitmodules
A  submodules/drltt-assets
```

The source shows this `.gitmodules` stanza.

```ini
[submodule "submodules/drltt-assets"]
    path = submodules/drltt-assets
    url = git@github.com:MARMOTatZJU/drltt-assets.git
```

After the addition is committed, the parent tree contains a gitlink like this one.

```text
160000 commit 6da1beabdf770f0b64167a788c56225393aacf68    submodules/drltt-assets
```

## Review a new dependency

The source shows `waymax-visualization` added at `acd3e2` in the parent. Its initial dependency commit, tagged `v1.0.0`, adds 3,750 lines across 23 files.

For a staged first addition, inspect the full tree at the new pin. This example assumes the submodule is initialized.

```sh
path=submodules/waymax-visualization
new_pin=$(git rev-parse ":$path")
git -C "$path" ls-tree -r --name-only "$new_pin"
git -C "$path" show "${new_pin}:requirements.txt"
```

Here the selected commit is a root commit. To see what it introduced, run `git -C "$path" show --root --stat "$new_pin"`. For a later dependency commit, the tree listing still shows all files at the pin.

## Clone or initialize the dependency

For a new clone, request shallow history for its submodules.

```sh
git clone --recurse-submodules --shallow-submodules "$parent_url"
```

From the root of an existing parent checkout, initialize the recorded dependencies.

```sh
git submodule update --init --recursive --checkout
```

## Use code from the pinned checkout

The first-addition figure shows `waymax_viz/__init__.py` inside `submodules/waymax-visualization`. From the parent root, the following command shows where Python finds the package for this run.

```sh
PYTHONPATH="$PWD/submodules/waymax-visualization${PYTHONPATH:+:$PYTHONPATH}" \
  python3 -c 'from importlib.util import find_spec; print(find_spec("waymax_viz"))'
```

Check that the reported `origin` ends in `submodules/waymax-visualization/waymax_viz/__init__.py`. If the command prints `None`, check the package directory in the pinned checkout.

For a C++ header dependency, the Git collaboration export shows Eigen under `third_party/eigen`. If that checkout contains `Eigen/Core`, the following root-level CMake example lets an existing target named `reader` include `<Eigen/Core>`.

```cmake
target_include_directories(reader PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/third_party/eigen")
```

## Bump a pin from v1.0.0 to v1.1.0

This example assumes an initialized, clean dependency checkout with both tags available.

```sh
path=submodules/drltt-assets
git -C "$path" status --short --branch
git -C "$path" switch --detach refs/tags/v1.1.0
git diff --submodule=log -- "$path"
git add -- "$path"
git diff --cached --submodule=log -- "$path"
```

Compare the old and new commit IDs and run the parent tests that exercise the dependency.

## Review the files behind a pin change

After staging the update, read the two IDs from the parent tree and index. This example uses a clean parent change with a single index entry for the submodule.

```sh
path=submodules/drltt-assets
old_pin=$(git rev-parse "HEAD:$path")
new_pin=$(git rev-parse ":$path")
git -C "$path" diff --stat "$old_pin" "$new_pin"
git -C "$path" diff --name-status "$old_pin" "$new_pin"
```

The source's GitHub example expands one `drltt-assets` pin update into a summary for 24 files. It includes model checkpoints, environment data, configuration, and metrics. Review the files used by the parent and run its fixture-based checks against the new commit.

## Remove a clean dependency checkout from the project

```sh
path=submodules/drltt-assets-lfs
git -C "$path" status --short --branch
git rm -- "$path"
git diff --cached -- .gitmodules "$path"
```

In the source removal, the staged patch modifies `.gitmodules` and deletes `submodules/drltt-assets-lfs`. If the removed submodule supplied files required by a test or build, update that reference as part of the removal.

## Restore the recorded dependency version

A parent status entry such as `modified: submodules/drltt-assets (modified content)` can indicate edits inside the dependency. From the parent checkout, inspect both the pin and the dependency.

```sh
path=submodules/drltt-assets
git ls-files --stage -- "$path"
git -C "$path" status --short --branch
git -C "$path" diff
git -C "$path" diff --cached
git submodule update --checkout -- "$path"
git submodule status -- "$path"
git -C "$path" status --short
```

This example starts with an initialized submodule. A matching pin and a dirty working tree can coexist. The Word example uses a forced checkout to discard tracked edits at the pin. If edits remain after the ordinary update, use the [restore procedure](../references/submodules.md#remove-or-restore-a-submodule).
