# Inspect, recover, or tag a commit

## Recover a previous commit

A reflog records local ref updates. Ordinary edits in the working tree create no reflog entry. If an amend reused the old subject, compare the two commit IDs and trees to find the content you need. [Git reflog](https://git-scm.com/docs/git-reflog)

1. Use `git reflog` to locate the branch tip before an amend, rebase, pull, or branch deletion. If the branch still exists, inspect its reflog directly. If it was deleted, inspect the HEAD reflog for a checkout of the missing tip.
2. Inspect the candidate with `git show <commit>`. Reflog entries are local and can expire.
3. Give the verified commit an unused branch name with `git branch <recovery-branch> <commit>`.
4. Compare the recovery branch with the current branch before restoring any changes.

See the [recovery example](../assets/history-examples.md#recover-and-inspect-history) for an amend that changed the visible tip.

## Trace the source of a line

Use `git blame -- <path>` to find the commit, author, and date associated with a current line. Inspect each candidate with `git show <commit>` for its full patch and reason.

## Tag a release

Use a tag to give a release commit a readable name. Check the exact commit and the repository's versioning convention. If the project uses Semantic Versioning, choose a version that matches the public interface change. Use a lightweight or annotated tag according to the project convention.

A tag still refers to its original object after a rebase. Verify the tag against the intended release commit before publication. See the [release tag example](../assets/history-examples.md#tag-a-release).
