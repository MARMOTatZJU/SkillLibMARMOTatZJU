# Source notes

Use this reference when checking whether the skill reflects the Word exports. The filenames identify the source artifacts. Follow the linked guides when you perform the work.

| Source | Topic | Skill guide |
| --- | --- | --- |
| `关于 Testing.docx` | Early failure detection, executable examples, and selective coverage for research code | [Test strategy](strategy.md) |
| Same document | Test discovery, assertions, and standalone execution | [pytest](pytest.md) |
| Same document | Opt-in CMake tests, target linking, discovery, and checkpoint paths | [GoogleTest and CTest](googletest.md) |
| Same document | Unit and integration fixtures, asset repository pins, and Protobuf | [Test data and parity](test-data.md) |
| `关于 CI_CD.docx` | Jobs, stages, dependencies, test scripts, checkout, and cancellation | [GitLab pipelines](gitlab-pipelines.md) |
| Same document | Runner registration, Docker executor, cached job image, and job execution | [GitLab runners](gitlab-runners.md) |
| Same document | GitHub mirroring and commit statuses | [GitHub integration](github-integration.md) |
| Same document | DRLTT numerical results and AnyGrasp-SDK release variants | [Recorded precision check](../assets/test-data-examples.md#recorded-drltt-precision-check) and [shared library example](../assets/pipeline-examples.md#publish-a-versioned-shared-library) |

## Interpret historical examples

The DRLTT thresholds describe a recorded run. The displayed AnyGrasp-SDK libraries describe the versions in that export. Choose requirements for the current project.

## Verify the environment

Install pytest as a project dependency. Supply a checkpoint path through the build or test configuration. For GitLab, check the installed version and project settings for token registration, pipeline triggers, and redundant-pipeline cancellation. A running runner serves eligible jobs after GitLab creates a pipeline that contains them.
