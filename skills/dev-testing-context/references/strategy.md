# Select and run tests

Tests catch crashes, exceptions, missing return values, shape mismatches, and incorrect results before collaborators depend on the code. A test also shows how to call an interface and what result to expect. Before refactoring, record the intended behavior so the same check can run after the change.

## Choose the test boundary

1. Name the failure that would cost the team time or invalidate a result.
2. Check the smallest part that can demonstrate the behavior. Use a unit test for a risky calculation or interface.
3. Add an end-to-end test when a failure can occur between components. Check the final result and important boundary conditions.
4. If a unit test and a pipeline test cover the same risk, decide whether the extra diagnostic detail justifies the maintenance.

Research code changes quickly. Increase coverage where results affect experiments, where interfaces are stable, and where failures are difficult to diagnose. A short-lived experiment can start with a focused test and an end-to-end check. Add separate checks when a specific component becomes a source of failures.

If both unit and end-to-end suites become substantial, give them separate directories so contributors can run and maintain each suite independently.

See the [test plan template](../assets/test-plan.md) for the three-module example. For a cross-language check, compare [what each bicycle-model test actually measures](../assets/test-plan.md#interpret-the-two-bicycle-model-tests).

## Run at Git boundaries

- Before a commit, run the focused checks for the change.
- Before a push, run the affected integration checks and any checks the project requires.
- Before merging a pull request or merge request, confirm the required CI jobs passed for the commit or merged result that the project requires.

Run the local test command first when you set up CI. Make CI call the same script where possible. Review test logs as well as job status when a result is ambiguous. See the [pipeline guide](gitlab-pipelines.md).

If the script saves test output in a log, preserve the test command's exit status. A CI job must report a test failure even when writing the log succeeds. See the [script example](../assets/pipeline-examples.md#run-the-same-test-script-locally-and-in-ci).

The source uses the DRLTT repository's [test.sh](https://github.com/MARMOTatZJU/drl-based-trajectory-tracking/blob/main/test.sh) as its project-level example.
