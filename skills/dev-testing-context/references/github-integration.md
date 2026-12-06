# Run GitLab CI for a GitHub repository

Use this guide when GitHub remains the source repository and GitLab supplies the runner and pipeline. Check the GitLab instance's support and plan for external repositories. GitLab documents the GitHub integration for Premium and Ultimate.

1. Confirm that an authorized repository owner can create the integration.
2. In GitLab's new-project flow, choose **Run CI/CD for external repository** and select GitHub where available.
3. For GitHub.com, use the documented personal access token flow. The guided connection uses `repo` and `admin:repo_hook` to access the repository, report status, and create the webhook. Keep the token out of the repository, scripts, and logs. For GitHub Enterprise or a manual setup, follow the instance's instructions.
4. Select the repository and confirm that pull mirroring, the webhook, and GitHub status reporting are active.
5. Keep `.gitlab-ci.yml` in the source repository. Configure runners as for a native GitLab project.
6. Verify that an authorized push or pull request event produces a GitLab pipeline. Match the mirrored and tested commit to the GitHub commit. Confirm the resulting check appears on GitHub.

## Trace a missing or unexpected check

| Last result you can verify | What to inspect next |
| --- | --- |
| GitHub has the commit, but the GitLab mirror lacks it | Inspect webhook delivery and the mirror's last update. |
| The mirror has the commit, but GitLab shows no pipeline | Check the workflow rules for the event that delivered this commit. |
| GitLab has a pipeline, but the GitHub check is absent | Match the commit IDs. Inspect the GitHub integration and its permission to update commit statuses. |
| GitHub shows one successful GitLab check | Open **Details**. Confirm that the pipeline contains all required jobs for that commit. |

The Word export shows one GitLab status on GitHub. Its GitLab example shows one test stage with three jobs for C++, documentation, and Python. The GitHub status count alone cannot establish which tests ran. [Mirror verification example](../assets/pipeline-examples.md#verify-a-mirrored-run) · [GitLab GitHub integration](https://docs.gitlab.com/ci/ci_cd_for_external_repos/github_integration/)
