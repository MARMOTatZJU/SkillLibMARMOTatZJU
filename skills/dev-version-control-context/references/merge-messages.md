# Write a message from commit history

Choose the scope and wording from the request. An explicit range, filename, or output format takes precedence over these local defaults.

| Request | Source messages | Default output at the repository root |
| --- | --- | --- |
| "Write a merge commit message for the current branch" | Summarize all source-branch messages in the style of the target branch's latest three merges. | `merge-commit-message.md` |
| Group the current branch's commit messages and preserve the wording | Retain the text of every message in the branch range. Group its lines by change type and object. | `merge-commit-message.txt` |
| Summarize the history after the initial commit for consolidation | Collect the messages after the specified initial commit through the selected tip. Apply the exclusions below. | `merge-commit-message.txt` |

## Select the commits

Record the intended source tip as a commit ID. Choose the history range that matches the request.

| Request | How to select the range |
| --- | --- |
| Pending merge | Use the target branch the user names. Otherwise, inspect the proposed review base, recent branch topology, and the remote's default branch. Treat names such as `main` and `master` as clues. If the target remains ambiguous, confirm it. Read `<target-tip>..<source-tip>` to include source-only commits, including work merged into the source. |
| Existing merge | For a two-parent merge, compare its recorded first parent to its second parent. See the example for merges with additional parents. |
| Post-initial retrospective | Identify the initial commit reachable from the selected tip. Read `<initial-id>..<tip>`. If the history has several roots, establish which root or roots the request excludes. A shallow checkout can omit earlier messages. |

Read the full subject and body for every selected commit. If the range is empty, report that result. [History inspection examples](../assets/merge-message-examples.md#inspect-the-selected-history)

## Match the target branch's style

Read the latest three merge messages on the target's first-parent history. Use their subject pattern, terminology, bullet style, and detail level. If fewer exist, use the available samples and report the count. If there are none, follow the repository's documented message convention.

Summarize the selected source messages in a hierarchy. Combine repeated changes to the same object. If one commit introduces a component and later commits update it, describe its resulting behavior under the original addition. Preserve distinct fixes and conditions. A multilevel list can keep those details visible. [Worked summary](../assets/merge-message-examples.md#group-changes-to-one-component)

## Preserve the source wording

Group retained lines first by modification type, such as additions or reorganizations. Within each type, group by the component, dependency, or other object that changed. Keep the original wording within each group. Add indentation and group labels. Use a third level only when it clarifies the change.

For the **post-initial consolidation** request, use nested Markdown bullets. Filter the messages as follows.

- Omit a message that only announces a pull request or merge request. Retain any substantive change description.
- Combine update-only entries for the same object into one update item under its original addition. If the object is unclear, inspect the patch before assigning it.
- Omit messages with too little information to describe a change. Keep a short message if it identifies a meaningful change.

Check the grouped result against the selected messages. Account for each message through retained text, a combined update, or an applicable exclusion. Save the requested message. Drafting it requires only reading history and writing the output file.
