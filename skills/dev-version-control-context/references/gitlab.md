# Diagnose GitLab access and setup

## Assign a merge request

Choose an assignee who will move the merge request forward. Choose a reviewer who can check the change. Set both roles when you open the merge request so each person can find their work.

## A push cannot create the first branch

1. Read the push error. Verify the remote URL. Check whether the project is empty and whether the remote advertises a default branch. Use the repository UI or `git ls-remote --symref <remote> HEAD` and `git ls-remote --heads <remote>`.
2. If the project is empty, check the group's default branch protection and the project branch rules. A Developer can create a project yet lack permission for the first push.
3. Ask an authorized Maintainer or Owner to initialize the project. An initial README is sufficient if the project permits that action.
4. Fetch the new default branch. If initialization created a separate history from a local prototype, keep the prototype branch and inspect which changes must transfer. Use the normal feature-branch workflow once the new base is established.

For a populated repository, compare the denied branch name with its branch rule. Check the user's effective role, including inherited group membership. [GitLab protection rules](https://docs.gitlab.com/user/project/repository/branches/protection_rules/)

## Project deletion is unavailable

Check the user's effective project role, including inherited membership, and the group's deletion settings. The source uses the group member list's **Max role** column as a clue. Project deletion normally needs an Owner or an applicable custom permission. If the requester lacks that permission, direct the request to an authorized owner. If access must change, follow the group's approval process. [GitLab project deletion](https://docs.gitlab.com/user/project/working_with_projects/#delete-a-project)
