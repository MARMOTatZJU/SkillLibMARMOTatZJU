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

## Run separate build and test paths

```text
build-a → test-a → deploy-a
build-b → test-b → deploy-b
```

In a stage-only pipeline, both builds finish before the test stage starts and both tests finish before deployment. If path A can proceed independently, declare `test-a`'s dependency on `build-a` and `deploy-a`'s dependency on `test-a`. Link only the artifacts that each downstream job needs.

If `deploy-a` needs to publish the binary from `build-a`, list both jobs. This excerpt assumes the pipeline already defines the build and test jobs, the build retains `dist/a/`, and both jobs run on release tags.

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

For the DRLTT test-only pipeline, use the [GitLab YAML template](gitlab-ci.yml). It runs Python, C++, and documentation scripts in parallel when runner slots permit. It retains test logs and documentation output for one week. Set the C++ timeout from observed run times and the runner's limits.

## Publish a versioned shared library

For an AnyGrasp-SDK-style release, build the supported Python ABI variants and retain each shared library as a build artifact. Test import or loading for each intended variant. After those jobs pass, publish the tested files from the authorized release job.
The source screenshot shows separate Linux x86-64 files for CPython 3.6, 3.7, 3.8, and 3.9. These are historical variants. For a new release, use the versions and platforms the project supports.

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
