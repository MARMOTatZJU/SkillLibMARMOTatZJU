# Test plan

- **Behavior at risk** — [Name the expected outcome and the regression.]
- **Inputs** — [Record fixtures, versions, shapes, and relevant units.]
- **Focused check** — [Name the smallest test and its expected result.]
- **Integration check** — [Name the path through the system and its expected output.]
- **Run points** — [Name the checks for commit, push, and merge.]
- **Evidence** — [Record the tested commit, commands, and results.]

## Worked example

The source considers `input → module 1 → module 2 → module 3 → output`. Module 2 is simple and implementation speed matters. It selects two tests. Here is how the plan could look if module 1 converts the input.

| Scope | Check |
| --- | --- |
| Module 1 | Validate the converted values and output shape. |
| Full pipeline | Run a representative input through all three modules and compare the expected output. |

Add an independent check for module 2 or 3 if failures in that module become costly or hard to diagnose.

## Compare search with test discovery

| Source search | What the screenshot shows | How to verify coverage |
| --- | --- | --- |
| Python search for `def test_` | 11 matches in 7 files. They include the bicycle model, trajectory tracking, random walks, reference lines, and SB3 training and evaluation. | Run `python -m pytest --collect-only -q`. The search finds `test_sb3_jit_module` in `sb3_export.py`, outside pytest's default test filename patterns. |
| C++ search for `TEST(` under `sdk/drltt-sdk` | 5 declarations in 4 files. They cover Protobuf body-state operators, the bicycle model, trajectory tracking, and policy inference. | Build the test executables. Check `ctest --test-dir build -N` for the intended cases, such as `EnvironmentsTest.TrajectoryTrackingTest` and `PolicyInferenceTest.ForwardTest`. |

## Interpret the two bicycle-model tests

The Python example checks two parameter bounds after setting the model state. The C++ example calls `Step` once and checks that it completes. Both can pass while the implementations produce different trajectories. To check parity, give both implementations the same inputs and compare their outputs. [Fixture and parity examples](test-data-examples.md#compare-the-python-and-c-paths)
