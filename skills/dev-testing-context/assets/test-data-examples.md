# Test data and parity examples

## Fixture layout

The Testing export shows these entries in the pinned DRLTT asset repository.

```text
submodules/drltt-assets/
  README.md
  checkpoints/
    README.md
    track/
    track-test/
    track-tiny/
    track-var-reflen/
  images/
  proto_gen_py/
```

| Context | Path in the source | What to check |
| --- | --- | --- |
| Asset checkout | `submodules/drltt-assets/checkpoints/` | The four set directories are collapsed in the figure. Read the pinned checkout's `checkpoints/README.md` to select a set. |
| C++ test configuration | `/drltt-work_dir/track-test/checkpoint` | The example sets `MACRO_CHECKPOINT_DIR` to this directory. The test reads `traced_policy.pt` and `env_data.bin` there. |
| Submodule review | `checkpoints/track-tiny/checkpoint/` | The figure in the submodule export shows `config.yaml`, `env_data.bin`, `traced_policy.pt`, and `traced_policy_test_cases.bin` together for this set. |

For a new suite, one possible split is `tests/unit/fixtures/` for small unit inputs and a pinned directory for shared integration data. Record the asset commit and the set used by each parity run.

## Compare the Python and C++ paths

| Check | Shared input | Expected result |
| --- | --- | --- |
| Policy inference | One checkpoint and one serialized observation | Same output shape and values within tolerance |
| Trajectory rollout | Same initial state, inputs, and step size | Same trajectory length and corresponding states within tolerance |

An example result to record is `rollout: 39/40 cases passed, first difference at step 18, position tolerance 0.001 m`. Set tolerances from the project contract before collecting the result.

### Check the output shape before the values

Suppose Python returns the vector `[5, 5]` and C++ returns the column `[[5], [5]]`. Calling `np.allclose` on these arrays broadcasts them and returns `True`. A policy consumer expecting a vector would receive the wrong shape.

```python
import numpy as np


def assert_output_parity(actual, expected, *, rtol, atol):
    actual = np.asarray(actual)
    expected = np.asarray(expected)
    assert actual.shape == expected.shape, (actual.shape, expected.shape)
    np.testing.assert_allclose(actual, expected, rtol=rtol, atol=atol, equal_nan=False)
```

Use this check when every output must meet the tolerance. For an acceptance rule based on a pass ratio, check the shape first, then count passing comparisons as in the rollout log below.

## Recorded DRLTT precision check

The CI/CD export records 1,000 environment cases and 149,970 numeric comparisons at each precision level. The table reproduces that run. Choose new thresholds from the project contract.

| Error threshold | Required pass ratio | Passing comparisons | Observed pass ratio |
| --- | --- | --- | --- |
| 0.1 | 0.98 | 149,970 / 149,970 | 1.000000 |
| 0.01 | 0.95 | 149,970 / 149,970 | 1.000000 |
| 0.001 | 0.90 | 149,970 / 149,970 | 1.000000 |
| 0.0001 | 0.80 | 149,970 / 149,970 | 1.000000 |
| 0.00001 | 0.60 | 132,739 / 149,970 | 0.885104 |

At the tightest `thres_level`, divide `pass_count` (132,739) by `total_count` (149,970). The resulting `pass_ratio` rounds to 0.885104 and exceeds `pass_ratio_thres` (0.60). The log reports that `EnvironmentsTest.TrajectoryTrackingTest` passed. The 17,231 comparisons outside that threshold are individual numeric values. The log does not give a count of failed trajectories.
