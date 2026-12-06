---
name: dev-testing-context
description: Plan and run software tests and automate them in GitLab CI/CD. Use for research-code coverage, pytest, GoogleTest and CTest, pinned test data, cross-language parity, pipeline design, runner setup, or GitHub mirrors.
license: MIT
---

# Testing for research software

Identify the behavior that can fail and the result that proves it works. Use the repository's test command, dependencies, and fixtures. Run the smallest check that can expose the problem, then run the affected integration checks.

## Design and run tests

| Task or symptom | Guide |
| --- | --- |
| Choose coverage for a changing research pipeline or a refactor | [Test strategy](references/strategy.md) |
| Write or collect a Python test | [pytest](references/pytest.md) |
| Build a C++ test or find out why CTest omitted it | [GoogleTest setup](references/googletest.md) · [Missing cases](references/googletest.md#trace-a-missing-case) |
| Supply a model checkpoint or other shared fixture | [Pin test data](references/test-data.md#pin-the-test-data) · [Configure the C++ fixture path](references/googletest.md#supply-a-fixture-path) |
| Compare Python and C++ inference or trajectory outputs | [Shape, tolerance, and pass-ratio checks](references/test-data.md#check-python-and-c-parity) |

## Automate checks and releases

| Task or symptom | Guide |
| --- | --- |
| Order build and test jobs, pass artifacts, or publish a release | [GitLab pipelines](references/gitlab-pipelines.md) |
| A push creates zero or duplicate pipelines | [Pipeline triggers](references/gitlab-pipelines.md#choose-when-jobs-run) |
| A job stays pending or fails during checkout | [Runner diagnosis](references/gitlab-runners.md#diagnose-a-pending-or-failed-job) |
| Set up a Docker runner | [Executor and registration](references/gitlab-runners.md) |
| Connect a GitHub repository or investigate a missing GitHub status | [GitHub integration](references/github-integration.md) |

Report the commands you ran, the observed results, and any check you could not complete. For CI, confirm that the pipeline and job ran against the intended commit.

For a source audit, use the [source notes](references/sources.md).
