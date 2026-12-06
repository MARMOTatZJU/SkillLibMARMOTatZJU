# Pipeline examples

## Project files

```text
.gitlab-ci.yml
cicd/
  Dockerfile.executor
  Dockerfile.runner
  README.md
  start-gitlab-runner.sh
  stop-all-gitlab-runners.sh
  test-cpp-ci.sh
test/
  test-python.sh
  test-doc.sh
```

The source layout names a stop-all script. For routine maintenance, stop the specific runner service so other projects can keep their runners.

## Run the same test script locally and in CI

This example captures the Python test output in the same artifact directory as the source pipeline. Run it with Bash from the repository root. Use the project's Python interpreter if it differs from `python3`.

```sh
set -o pipefail
mkdir -p test-log || exit 1
python3 -m pytest -q 2>&1 | tee test-log/python.log
```

Keep the test pipeline as the last command, or save and return its status if the script needs another step. In CI, retain `test-log/` when tests fail.

The DRLTT template runs the Python, C++, and documentation scripts in one test stage. Each job requests a one-week expiry for `test-log/`. The documentation job also saves `docs/build/`. GitLab can retain artifacts from the latest successful pipeline on a ref for longer. Set the C++ timeout from observed run times and the runner's limits. [GitLab CI template](gitlab-ci.yml) · [GitLab artifact retention](https://docs.gitlab.com/ci/jobs/job_artifacts/#keep-artifacts-from-most-recent-successful-jobs)

## Read a job dependency graph

The CI/CD export shows two graphs. In the stage example, both builds finish before the test stage, and both tests finish before the deploy stage. In the **Job dependencies** view, turn on **Show dependencies** and follow the lines to each job. The pictured jobs have these incoming edges.

| Job | Direct predecessors shown |
| --- | --- |
| `build-job1`, `build-job2`, `build-job3`, `test-job3` | None |
| `test-job1` | `build-job1`, `build-job2` |
| `test-job2` | `build-job2`, `build-job3` |
| `deploy-job1` | `test-job1` |
| `deploy-job2` | `build-job3` |

Both `test-job1` and `test-job2` depend on `build-job2`. The pictured path to `deploy-job2` contains no test. When adapting the graph for a release, identify which tests must pass for the artifact that job will publish.

To implement the independent `test-job3` shown in the diagram, give it `needs: []`. This makes it eligible as soon as GitLab creates the pipeline, even if the build stage is still running. Use this only when the test has no prerequisite jobs or build artifacts. [GitLab job dependencies](https://docs.gitlab.com/ci/yaml/needs/)

## Gate a release on its artifact and test

In this example, `build-a` retains a binary in `dist/a/`, and `test-a` checks that binary. Both jobs run on release tags. The release job downloads the build artifact and waits for the test result.

```yaml
deploy-a:
  stage: deploy
  interruptible: false
  needs:
    - job: build-a
      artifacts: true
    - job: test-a
      artifacts: false
  rules:
    - if: '$CI_COMMIT_TAG'
  script:
    - ./cicd/publish-a.sh dist/a/
```

## Publish a versioned shared library

The AnyGrasp-SDK figure shows four CPython variants under `license_registration/lib_cxx_versions/`. For example, `lib_cxx.cpython-39-x86_64-linux-gnu.so` identifies the library for CPython 3.9 on GNU/Linux x86-64. The neighboring files target CPython 3.6, 3.7, and 3.8.

For the project's supported versions, preserve each filename in the build artifacts. Run the import check with the matching interpreter and record the loaded module's `__file__`. Verify that the import used the built artifact. An installed copy can otherwise make the test pass. Publish the tested files after the required checks pass.

## Follow a change from review to production

The source CI/CD diagram shows a feature branch, automated build and test, fixes and another CI run, a review app, approval, integration, and an automated production deployment.

| Step | Evidence to check |
| --- | --- |
| Push the feature or a fix | Build and test jobs ran for the new commit. |
| Preview and review | Reviewers can open the review environment and see the check results. |
| Approve and integrate | Required checks passed for the revision selected for integration. |
| Deploy | The deployment used the intended merged or tagged revision and its tested artifact. |

## Verify a mirrored run

| Location | Example evidence |
| --- | --- |
| GitHub commit | Record the exact SHA from the push or pull request. |
| GitLab mirror | Confirm that the same SHA reached the mirror. |
| GitLab pipeline | Confirm that the Python, C++, and documentation jobs ran on the intended SHA. |
| GitHub checks | Open the GitLab status for that SHA and confirm that it links to the successful pipeline. |

If the project runs GitHub pull request pipelines directly, include the `external_pull_request_event` event in its workflow rules where supported.
