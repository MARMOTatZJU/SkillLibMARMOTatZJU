# Manage a Git submodule

Use a submodule when another repository maintains the code or assets and the parent project needs a reproducible version.
Dependency maintainers can review upstream changes on their own schedule. The parent reviewer checks the selected commit and tests its integration.
The dependency retains its own files, ignore rules, and issues. Report defects to its maintainers and update the parent pin when a fix is ready.

Large assets stay in the dependency history. A recursive clone still downloads the selected assets.
Keep large images or models in a dedicated store or repository if appropriate. Before cleaning its history, preserve the availability of commits that any supported parent version pins.

## Identify the recorded commit

The parent records a dependency commit as a **gitlink**, a tree entry with mode `160000`. From the parent root, choose the record that answers your question.

| Question | Where to look |
| --- | --- |
| What path and clone URL does the project declare? | Read the dependency's stanza in the parent file `.gitmodules`. |
| Which commit does the current parent commit pin? | Run `git ls-tree HEAD -- "$path"`. A first addition has no entry here. |
| Which commit will the next parent commit pin? | Inspect the staged gitlink with `git ls-files --stage -- "$path"`. |
| Which commit is checked out locally? | For an initialized submodule, run `git -C "$path" rev-parse HEAD`. |

Read `git submodule status -- "$path"` from the parent. A leading `+` means the checkout differs from the index. A leading `-` marks an uninitialized submodule. In its empty directory, `git -C "$path"` can operate on the parent repository. If the task needs the dependency checkout, initialize it before running commands there.

## Add or initialize a submodule

1. Choose a repository URL that teammates and the build system can access.
2. From the parent root, run `git submodule add <url> <path>`.
3. Inspect the staged changes to `.gitmodules` and the gitlink. [Example of a staged addition](../assets/submodule-examples.md#add-the-asset-repository)
4. For a first addition, inspect the dependency tree at the staged pin. Check the files the parent will use. [First-addition review](../assets/submodule-examples.md#review-a-new-dependency)
5. Run the parent check that uses the dependency. If the task includes a commit, commit the stanza and gitlink together.

For a new clone that needs only shallow submodule history, use `git clone --recurse-submodules --shallow-submodules <parent-url>`.
This requests depth one for the submodules. Add `--depth 1` only if the parent history should also be shallow.
For an existing clone, run `git submodule update --init --recursive --checkout` to check out the recorded versions.

## Use the dependency in the parent project

Follow the repository's directory convention. The Git collaboration export shows code under `third_party/`. The submodule export puts research assets under `submodules/`.

If a Python import or C++ include fails, check that the dependency is initialized at the expected pin. Then check the package or include path. Keep each source file in its owning repository so later fixes retain their history. [Python and CMake path examples](../assets/submodule-examples.md#use-code-from-the-pinned-checkout)

## Update and review a pin

1. From the parent, run `git submodule status -- "$path"`. If it starts with `-`, run `git submodule update --init --checkout -- "$path"`.
2. Inspect local changes with `git -C "$path" status --short --branch`. Preserve local work before switching commits.
3. Select a dependency commit that collaborators can fetch. If necessary, fetch it inside the submodule.
4. Check out that commit with `git -C "$path" switch --detach <commit>`. A detached HEAD is normal for a pinned dependency.
5. Inspect the dependency changes with `git diff --submodule=log -- "$path"`. If the history is shallow, fetch the missing history first.
6. Run the parent project's check that uses the dependency.
7. Stage the new pin with `git add -- "$path"`. Review it with `git diff --cached --submodule=log -- "$path"`.

The parent records a commit ID. Local edits inside the submodule require a separate dependency commit before the parent can use them.
If you create that dependency commit, publish it to an authorized remote that collaborators can fetch before publishing the parent pin.

The parent diff can show one gitlink change for a large dependency update. Expand the submodule change in the forge when its interface supports that view. Inspect the commit range or compare the old and new commits in the dependency repository when you need a full change summary.
Use `git -C "$path" diff --stat "$old_pin" "$new_pin"` to see the dependency's file-level summary. Inspect the actual patch for changes to fixtures, APIs, or build inputs that the parent uses. See the [pin review example](../assets/submodule-examples.md#review-the-files-behind-a-pin-change).

## Remove or restore a submodule

- **Remove the dependency from the project.** Inspect the submodule for local work. From the parent, run `git rm -- "$path"`.
  Verify the staged removal of the gitlink and the corresponding entry in `.gitmodules`. If the task includes a commit, commit both changes together.
- **Release only the local checkout.** For a clean submodule, use `git submodule deinit -- "$path"`. The parent keeps the dependency.
- **Restore the recorded checkout.** Inspect the pin in the parent index. Run `git submodule update --init --checkout -- "$path"`.
  Compare the dependency HEAD with that pin. Check the dependency's own status for remaining edits. If HEAD already matches, an ordinary update can succeed and leave tracked edits in place.

A forced checkout can discard tracked edits and overwrite untracked files that obstruct checkout. Preserve any work the user needs first.
Only if the user authorized discarding the affected work, run `git submodule update --checkout --force -- "$path"`.
This restores the indexed pin. Unrelated untracked files can remain. Verify the submodule HEAD and status afterward. [Restore example](../assets/submodule-examples.md#restore-the-recorded-dependency-version) · [Git submodule update](https://git-scm.com/docs/git-submodule)

## Diagnose an interrupted add

If Git reports an existing local Git directory, identify the submodule name from the error or configuration.
Check the parent status, `.gitmodules`, and the index entry for the intended path.
Locate the stored repository with `git rev-parse --git-path "modules/<name>"`. Substitute the actual submodule name.
Inspect its remote URL, refs, and reflog before deciding whether to reuse it.

If the index already contains the correct gitlink, use the initialization procedure above.
If an earlier add left a matching local repository, verify its commits before using `git submodule add --force <url> <path>`.
If the URL or history differs, preserve the stored repository and resolve the name or path conflict before retrying.
If cleanup is necessary, identify the exact stale `.gitmodules` stanza and local module directory first. Retain any unpublished objects and keep other submodule entries intact.
