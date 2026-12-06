# Submodule examples

## Add the asset repository

From the parent root:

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

Expected `.gitmodules` stanza:

```ini
[submodule "submodules/drltt-assets"]
    path = submodules/drltt-assets
    url = git@github.com:MARMOTatZJU/drltt-assets.git
```

After committing the addition, the parent tree has a gitlink such as this one:

```text
160000 commit 6da1beabdf770f0b64167a788c56225393aacf68    submodules/drltt-assets
```

## Clone or initialize the dependency

```sh
git clone --recurse-submodules --shallow-submodules "$parent_url"
# In an existing parent checkout:
git submodule update --init --recursive --checkout
```

## Bump a pin from v1.0.0 to v1.1.0

This example assumes the dependency working tree is clean and both tags are available.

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

If local edits block the update, follow the [restore procedure](../references/submodules.md#remove-or-restore-a-submodule) before discarding any work.
