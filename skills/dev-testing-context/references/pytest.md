# Write and run tests with pytest

Use the repository's Python environment and dependency declaration. Install `pytest` in that environment if the repository requires it. pytest is a third-party package. For a standalone example, the installation command is `python -m pip install pytest`.

## Write a test

Use a file named `test_*.py` or `*_test.py` and a function named `test_*`, unless the project configures different collection rules. Use one function per behavior. Set up the input, call the interface, and use `assert` to check the expected result. Make bounds, units, and shapes explicit. Use a tolerance for a floating-point calculation when the contract allows one.

The source constructs a DRLTT bicycle model, sets its state to `(0, 0, 0, 5)`, and checks that the center-of-gravity fraction is inside `(0, 1)` and maximum steering angle is inside `(0, pi)`. The [Python example](../assets/test_bicycle_model.py) uses the source project's model and NumPy.

## Collect and run

1. From the repository root, run its test command. For a standard setup, run `python -m pytest`.
2. To check discovery, run `python -m pytest --collect-only -q`. Review `testpaths`, configured names, and collection errors if the expected test is missing.
3. During iteration, run one file or use a node ID such as `tests/test_bicycle_model.py::test_bicycle_model`.
4. Run the affected suite after the focused test passes.

When you audit existing coverage, search for `def test_` to find candidate functions. Compare that search with pytest's collected node IDs. A function can match the name in a file that the default rules do not collect. See the [DRLTT test inventory](../assets/test-plan.md#compare-search-with-test-discovery).

If pytest exits with status `5`, no tests were collected. Check the working directory, configured discovery paths, and selected file or node ID before treating the job as evidence of a test run. [pytest exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html)

An optional `if __name__ == "__main__":` block can call a standalone test function directly. Use pytest for functions that depend on fixtures, parametrization, or pytest reporting. [pytest collection conventions](https://docs.pytest.org/en/stable/explanation/goodpractices.html)
