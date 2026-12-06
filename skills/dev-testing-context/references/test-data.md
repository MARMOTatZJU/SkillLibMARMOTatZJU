# Manage fixtures and compare implementations

## Pin the test data

Keep small, stable unit fixtures with the tests when that is easy to maintain. If checkpoints, models, or integration data have their own maintenance cycle, store them in a separate repository. A Git submodule lets the parent record the exact data commit. Run tests against that pin and update it through review.

Separate unit fixtures from larger integration or end-to-end fixtures when their owners, sizes, or update schedules differ. Record what produces the fixtures and how to refresh them. If a fixture is missing, distinguish a checkout or configuration error from a failed behavior check.

The DRLTT layout uses a pinned `submodules/drltt-assets` checkout with separate checkpoint sets. See the [fixture and parity examples](../assets/test-data-examples.md) for a layout and a comparison plan.

## Use a shared schema

Use the project's Protobuf schema for shared inputs and outputs when both implementations already support it. Keep generated inputs, model checkpoints, and schema versions compatible. A shared format gives Python and C++ the same data contract.

## Check Python and C++ parity

1. Run both implementations with the same model, inputs, seed, and relevant options.
2. Check their output shapes and values. Set absolute and relative tolerances that match the numerical contract.
3. If the task covers a rollout, compare the trajectory as well as a single inference step.
4. Report the input case, tolerances, failing count, total count, and the first useful difference.

The source checks DRLTT policy-network inference and trajectory-tracking rollouts continuously. A mismatch in the model or fixture version can look like a numerical regression. Check those versions before changing the tolerance.

If the project has several precision levels, evaluate each level separately. Record both the allowed error and the required proportion of comparisons within that error. Report the number of input cases separately from the number of numeric comparisons. Use the project's thresholds as the acceptance criteria. See the [recorded DRLTT precision check](../assets/test-data-examples.md#recorded-drltt-precision-check).
