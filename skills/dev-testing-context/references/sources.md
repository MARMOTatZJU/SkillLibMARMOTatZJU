# Testing source map

The English titles below identify two Word exports in *Research-Oriented Engineering Practices*. Each fingerprint is the first 12 characters of the original file's SHA-256. Use Word's Find command with the literal text in the first column.

## Software testing

Export fingerprint `2046b573092a`.

| Find in Word | What to inspect in the skill |
| --- | --- |
| `ValueError` · `git push` | [Detect early failures and choose when to run checks](strategy.md) |
| `Shape` | [Check output dimensions before applying numerical tolerances](../assets/test-data-examples.md#check-the-output-shape-before-the-values) |
| `input -> module1 -> module2 -> module3 -> output` | [Choose a focused test and an end-to-end test](../assets/test-plan.md#worked-example) |
| `Python: pytest` · `C++: gtest` | [Compare the search screenshots with actual test discovery](../assets/test-plan.md#compare-search-with-test-discovery) |
| `def test_bicycle_model` · `TEST(DynamicsModelTest, BicycleModelTest)` | [Compare what each bicycle-model test checks](../assets/test-plan.md#interpret-the-two-bicycle-model-tests) · [pytest procedure](pytest.md) |
| `gtest_discover_tests` · `ctest -VV` | [Build, discover, and run the C++ tests](googletest.md) |
| `MACRO_CHECKPOINT_DIR` · `integration (e2e test)` · `Protobuf` | [Pass the working directory for checkpoints](googletest.md#supply-a-fixture-path) · [pin fixtures and share a schema](test-data.md) |

The C++ example sets a machine-specific checkpoint directory. The asset screenshot shows collapsed directories. Use the fixture guide to distinguish the pinned checkout from the path passed to the test. [Fixture layout](../assets/test-data-examples.md#fixture-layout)

## Continuous integration and delivery

Export fingerprint `0833816fb57f`.

| Find in Word | What to inspect in the skill |
| --- | --- |
| `Integration: DRLTT` · `Deployment: AnyGrasp-SDK` | [Recorded rollout thresholds and counts](../assets/test-data-examples.md#recorded-drltt-precision-check) · [shared library release variants](../assets/pipeline-examples.md#publish-a-versioned-shared-library) |
| `Pipelines comprise` · `DAG:` | [Compare the dependency graph with stage order](../assets/pipeline-examples.md#read-a-job-dependency-graph) |
| `Dockerfile.executor` · `Create project runners` | [Choose the executor, register the runner, and diagnose a job](gitlab-runners.md) |
| `test-cpp-ci.sh` · `Mirror repository` | [GitLab test jobs](../assets/gitlab-ci.yml) · [verify the result reported to GitHub](github-integration.md#trace-a-missing-or-unexpected-check) |
| `GIT_SUBMODULE_STRATEGY` · `interruptible: true` | [Check out the pipeline commit](gitlab-pipelines.md#check-the-right-commit) · [set job triggers and cancellation](gitlab-pipelines.md#choose-when-jobs-run) |

The numerical thresholds and library versions describe the recorded projects. Use the current project's acceptance criteria and supported versions. GitLab evaluates the configured rules before a runner can take a job.
