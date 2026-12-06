---
name: dev-testing-context
description: Plan and run software tests and automate them in GitLab CI/CD. Use for research-code coverage, pytest, GoogleTest and CTest, pinned test data, cross-language parity, pipeline design, runner setup, or GitHub mirrors.
license: MIT
---

# Testing for research software

Identify the behavior that can fail and the result that proves it works. Use the repository's test command, dependencies, and fixtures. Run the smallest check that can expose the problem, then run the affected integration checks.

## Design and run tests

- Select coverage or decide when to run tests. [Test strategy](references/strategy.md)
- Write, collect, or run Python tests. [pytest](references/pytest.md)
- Discover C++ tests or configure a checkpoint path. [GoogleTest and CTest](references/googletest.md)
- Pin fixtures or compare Python and C++ results. [Test data and parity](references/test-data.md)

## Automate checks and releases

- Configure jobs, checkout, triggers, cancellation, or publication. [GitLab pipelines](references/gitlab-pipelines.md)
- Register a runner or diagnose job execution. [GitLab runners](references/gitlab-runners.md)
- Mirror a GitHub repository and report CI status back to GitHub. [GitHub integration](references/github-integration.md)

Report the commands you ran, the observed results, and any check you could not complete. For CI, confirm that the pipeline and job ran against the intended commit.

For a source audit, use the [source notes](references/sources.md).
