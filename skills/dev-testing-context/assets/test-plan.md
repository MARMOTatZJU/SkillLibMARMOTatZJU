# Test plan

- **Behavior at risk** — [Name the expected outcome and the regression.]
- **Inputs** — [Record fixtures, versions, shapes, and relevant units.]
- **Focused check** — [Name the smallest test and its expected result.]
- **Integration check** — [Name the path through the system and its expected output.]
- **Run points** — [Name the checks for commit, push, and merge.]
- **Evidence** — [Record the tested commit, commands, and results.]

## Worked example

For `input → module 1 → module 2 → module 3 → output`, module 1 handles the riskiest input conversion. Module 2 is a simple adapter and the algorithm is still changing.

| Scope | Check |
| --- | --- |
| Module 1 | Validate the converted values and output shape. |
| Full pipeline | Run a representative input through all three modules and compare the expected output. |

Add an independent check for module 2 or 3 if failures in that module become costly or hard to diagnose.

## Compare search with test discovery

The source screenshots show Python checks for the bicycle model, trajectory tracking, random walks, reference lines, and SB3 training and evaluation. The search also finds `test_sb3_jit_module` in `sb3_export.py`. A name match in that file alone does not establish that pytest collects it. Check `python -m pytest --collect-only -q`.

The C++ search under `sdk/drltt-sdk` shows Protobuf body-state operators, the bicycle model, trajectory tracking, and policy inference. Examples are `EnvironmentsTest.TrajectoryTrackingTest` and `PolicyInferenceTest.ForwardTest`. Build the registered targets, then check `ctest --test-dir build -N`.
