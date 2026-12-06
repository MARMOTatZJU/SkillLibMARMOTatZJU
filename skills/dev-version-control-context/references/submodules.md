# Manage a Git submodule

Use a submodule when another repository maintains the code or assets and the parent project needs a reproducible version.
The dependency maintainers review their changes. The parent project reviews the selected version and tests it with the project.
Large assets stay in the dependency history. A recursive clone still downloads the selected assets.
The dependency retains its own files, ignore rules, issues, and review process. Report defects to its maintainers and update the parent pin when a fix is ready.
Keep large images or models in a dedicated store or repository if appropriate. Before cleaning its history, preserve the availability of commits that any supported parent version pins.

Use the project's dependency or build configuration to make a dependency importable. For Python, configure a package or the import path. For CMake, use a target's include directories. Copying source files into the parent makes their origin and updates harder to trace.

## Identify the recorded commit

- The parent commit records a **gitlink**, a tree entry with mode `160000`. Read its pin with `git ls-tree HEAD -- "$path"`.
- Read the new pin in the parent index with `git ls-files --stage -- "$path"`. This is the version the next parent commit will record.
- Use `git submodule status -- "$path"`. A leading `-` marks an uninitialized submodule. A leading `+` indicates a checkout that differs from the index.
- For an initialized submodule, use `git -C "$path" rev-parse HEAD` to read its current commit ID.
- The parent file `.gitmodules` records the submodule path and clone URL. Read it to locate the dependency repository.

See the [submodule examples](../assets/submodule-examples.md) for the source project's `.gitmodules` stanza and pin output.

## Add or initialize a submodule

1. Choose a repository URL that teammates and the build system can access.
2. From the parent root, run `git submodule add <url> <path>`.
3. Inspect the staged changes to `.gitmodules` and the gitlink. Commit them together when the task includes a commit.

For a new clone that needs only shallow submodule history, use `git clone --recurse-submodules --shallow-submodules <parent-url>`.
This requests depth one for the submodules. Add `--depth 1` only if the parent history should also be shallow.
For an existing clone, run `git submodule update --init --recursive --checkout` to check out the recorded versions.

## Update and review a pin

1. Inspect local changes inside the submodule with `git -C "$path" status --short --branch`. Preserve any local work before switching commits.
2. Select a dependency commit that collaborators can fetch. If necessary, fetch it inside the submodule.
3. Check out that commit with `git -C "$path" switch --detach <commit>`. A detached HEAD is normal for a pinned dependency.
4. Inspect the dependency changes with `git diff --submodule=log -- "$path"`. If the history is shallow, fetch the missing history first.
5. Run the parent project's check that uses the dependency.
6. Stage the new pin with `git add -- "$path"`. Review it with `git diff --cached --submodule=log -- "$path"`.

The parent records a commit ID. Local edits inside the submodule require a separate dependency commit before the parent can use them.
If you create that dependency commit, publish it to an authorized remote that collaborators can fetch before publishing the parent pin.

The parent diff can show one gitlink change for a large dependency update. Expand the submodule change in the forge when its interface supports that view. Inspect the commit range or compare the old and new commits in the dependency repository when you need a full change summary.
Use `git -C "$path" diff --stat "$old_pin" "$new_pin"` to see the dependency's file-level summary. Inspect the actual patch for changes to fixtures, APIs, or build inputs that the parent uses. See the [pin review example](../assets/submodule-examples.md#review-the-files-behind-a-pin-change).

## Remove or restore a submodule

- **Remove the dependency from the project.** Inspect the submodule for local work. From the parent, run `git rm -- "$path"`.
  Verify the staged removal of the gitlink and the corresponding entry in `.gitmodules`.
- **Release only the local checkout.** For a clean submodule, use `git submodule deinit -- "$path"`. The parent keeps the dependency.
- **Restore the recorded checkout.** Inspect the pin in the parent index. Run `git submodule update --checkout -- "$path"`.
  If local edits block the checkout, inspect the submodule diff and status before proceeding.

A forced checkout can discard tracked edits and overwrite untracked files that obstruct checkout. Preserve any work the user needs first.
Only if the user authorized discarding the affected work, run `git submodule update --checkout --force -- "$path"`.
This restores the indexed pin. Unrelated untracked files can remain. Verify the submodule HEAD and status afterward.

## Diagnose an interrupted add

If Git reports an existing local Git directory, identify the submodule name from the error or configuration.
Check the parent status, `.gitmodules`, and the index entry for the intended path.
Locate the stored repository with `git rev-parse --git-path "modules/<name>"`. Substitute the actual submodule name.
Inspect its remote URL, refs, and reflog before deciding whether to reuse it.

If the index already contains the correct gitlink, use the initialization procedure above.
If an earlier add left a matching local repository, verify its commits before using `git submodule add --force <url> <path>`.
If the URL or history differs, preserve the stored repository and resolve the name or path conflict before retrying.
If cleanup is necessary, identify the exact stale `.gitmodules` stanza and local module directory first. Retain any unpublished objects and keep other submodule entries intact.
