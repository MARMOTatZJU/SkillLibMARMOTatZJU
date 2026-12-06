# Test data and parity examples

## Fixture layout

```text
tests/
  unit/
    fixtures/
    test_parser.py
  integration/
    test_trajectory_tracking.py
submodules/
  drltt-assets/                  # Parent pins a commit of this repository
    checkpoints/
      track/
      track-test/
        traced_policy.pt
        env_data.bin
      track-tiny/
      track-var-reflen/
    images/
    proto_gen_py/
```

The checkpoint set names come from the source screenshot. The tree is schematic. Read the fixture README for paths and file versions in the pinned checkout.

The submodule review screenshot shows `checkpoints/track-tiny/checkpoint/` with `config.yaml`, `env_data.bin`, `traced_policy.pt`, and `traced_policy_test_cases.bin`. When a check reads a particular fixture set, record the directory and asset commit together. Use the same set across both implementations.

## Compare the Python and C++ paths

| Check | Shared input | Expected result |
| --- | --- | --- |
| Policy inference | One checkpoint and one serialized observation | Same output shape and values within tolerance |
| Trajectory rollout | Same initial state, inputs, and step size | Same trajectory length and corresponding states within tolerance |

An example result to record is `rollout: 39/40 cases passed, first difference at step 18, position tolerance 0.001 m`. Set tolerances from the project contract before collecting the result.

## Recorded DRLTT precision check

The rollout log in `关于 CI_CD.docx` reports 1,000 environment cases and 149,970 numeric comparisons for each precision level. The table records that historical run. Choose new thresholds from the project contract.

| Error threshold | Required pass ratio | Passing comparisons | Observed pass ratio |
| --- | --- | --- | --- |
| 0.1 | 0.98 | 149,970 / 149,970 | 1.000000 |
| 0.01 | 0.95 | 149,970 / 149,970 | 1.000000 |
| 0.001 | 0.90 | 149,970 / 149,970 | 1.000000 |
| 0.0001 | 0.80 | 149,970 / 149,970 | 1.000000 |
| 0.00001 | 0.60 | 132,739 / 149,970 | 0.885104 |

`EnvironmentsTest.TrajectoryTrackingTest` passed. At the tightest threshold, the observed ratio exceeded the configured ratio even though some numeric comparisons fell outside that threshold.
