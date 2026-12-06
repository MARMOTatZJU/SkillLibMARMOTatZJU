# Build a GitLab pipeline

Continuous integration checks changes as they enter a shared repository. Continuous delivery keeps a tested artifact ready for release. Continuous deployment sends a qualified change to its target automatically. Get the local test, build, or deployment steps working before automating them.

## Map jobs to stages and dependencies

1. Add `.gitlab-ci.yml` at the repository root.
2. Define jobs that call local build, test, or release scripts. Keep the behavior in those scripts so contributors can run it outside CI.
3. Use stages for broad order, such as build, test, and deploy. Jobs in one stage can run in parallel when runners are available.
4. Use `needs` if a job can start after specific predecessors finish. Keep dependencies acyclic. For each predecessor, identify whether the job needs its result, an artifact, or both.
5. Preserve useful logs and reports as artifacts. Set retention to match how long the team needs them.

For the source's Python, C++, and documentation checks, see the [single-stage GitLab CI template](../assets/gitlab-ci.yml). For jobs that share build prerequisites, see the [stage and dependency graphs](../assets/pipeline-examples.md#read-a-job-dependency-graph). [GitLab pipeline architectures](https://docs.gitlab.com/ci/pipelines/pipeline_architectures/)

When replacing stage barriers with `needs`, trace the release job back to each required test. Fetch the binary from the job that built it. See the [release job example](../assets/pipeline-examples.md#gate-a-release-on-its-artifact-and-test). [GitLab `needs` and artifacts](https://docs.gitlab.com/ci/yaml/#needsartifacts)

## Check the right commit

Use GitLab Runner's source checkout to test the pipeline commit. If a result appears to belong to another revision, compare `git rev-parse HEAD` in the job with `CI_COMMIT_SHA`. An extra clone or branch checkout inside a job can select newer code and add network or authentication failures.

For nested fixture or dependency submodules, set `GIT_SUBMODULE_STRATEGY: recursive` where the jobs need it. If several submodules can clone in parallel, consider the source's `GIT_SUBMODULE_UPDATE_FLAGS: "--jobs 4"` after checking host capacity. Give the job access to the pinned commits and configure URLs for the runner's network. For a same-instance private submodule that uses the job token, check the triggering user's access to the dependency and the dependency project's job-token settings. [GitLab submodule checkout](https://docs.gitlab.com/ci/runners/git_submodules/)

## Choose when jobs run

Set pipeline and job rules for the events that matter, such as pushes, merge requests, and release tags. A configured and online runner can execute eligible jobs. The YAML rules and project settings determine which commits start a pipeline. If every push must have a check, verify the push rules and check whether merge request rules create a second pipeline for the same change.

Use `interruptible: true` for test jobs that can stop cleanly. Configure redundant-pipeline cancellation, such as `workflow:auto_cancel:on_new_commit: interruptible` on versions that support it. Keep jobs that publish or deploy non-interruptible when cancellation could leave partial effects. [GitLab YAML reference](https://docs.gitlab.com/ci/yaml/)

## Publish the tested artifact

The source uses AnyGrasp-SDK as an example of publishing versioned shared libraries. Build the required variants, test each intended library, then publish the tested artifacts under the release version. Restrict publication to the project's chosen release trigger, such as an authorized tag.
If the project deploys a review app, use it for pre-merge review. Keep its deployment target separate from production. Follow the project's production trigger after approval and integration. See the [review and production example](../assets/pipeline-examples.md#follow-a-change-from-review-to-production).

Use the target GitLab instance's CI Lint when available. Run a representative pipeline and inspect its commit ID, job logs, and artifacts. A passing test job supports review. It covers only the behavior that its tests assert.
