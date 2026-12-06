# Run GitLab CI for a GitHub repository

Use this guide when GitHub remains the source repository and GitLab supplies the runner and pipeline. Check the GitLab instance's support and plan for external repositories. GitLab documents the GitHub integration for Premium and Ultimate.

1. Confirm that an authorized repository owner can create the integration.
2. In GitLab's new-project flow, choose **Run CI/CD for external repository** and select GitHub where available.
3. Use the documented personal access token flow for GitHub.com. The guided connection uses `repo` and `admin:repo_hook` to access the repository, report status, and create the webhook. For GitHub Enterprise or a manual setup, follow the instance's instructions.
4. Select the repository and confirm that pull mirroring, the webhook, and GitHub status reporting are active.
5. Keep `.gitlab-ci.yml` in the source repository. Configure runners as for a native GitLab project.
6. Verify that an authorized push or pull request event produces a GitLab pipeline. Match the mirrored and tested commit to the GitHub commit. Confirm the resulting check appears on GitHub.

If the check is absent, first inspect whether the mirror fetched the commit and whether a pipeline ran. Then inspect the webhook delivery and GitHub integration status. Keep the token out of the repository, scripts, and logs. See the [mirror verification example](../assets/pipeline-examples.md#verify-a-mirrored-run). [GitLab GitHub integration](https://docs.gitlab.com/ci/ci_cd_for_external_repos/github_integration/)
