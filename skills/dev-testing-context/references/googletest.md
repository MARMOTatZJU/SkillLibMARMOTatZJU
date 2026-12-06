# Build and run C++ tests

Use the project's GoogleTest dependency and CMake version. The source uses an opt-in `BUILD_TESTS` option that defaults to `OFF`. When tests are enabled, find GoogleTest in the top-level CMake file, include the `GoogleTest` module, and call `enable_testing()`.

## Define a test target

1. In the component's CMake file, create an executable from the test sources.
2. Link the executable to the component under test and `GTest::gtest_main`. If the tests supply their own entry point, link `GTest::gtest`.
3. Register the executable with `gtest_discover_tests()`.
4. Use `TEST(SuiteName, TestName)` for an independent case and assert the expected behavior.

The source constructs a bicycle model with Protobuf parameters, then calls `Step(action, 0.1)`. Use this as a smoke check when the contract is that the step completes. Add checks on the resulting state when the interface exposes it.

## Build, discover, and run

1. Configure with `cmake -S . -B build -DBUILD_TESTS=ON`. Use the project's preset if it defines the equivalent option.
2. Build with `cmake --build build`. This works with the configured generator, including Make.
3. Run `ctest --test-dir build -N` and confirm the expected cases appear. Build first when discovery depends on the executable.
4. Run `ctest --test-dir build --output-on-failure`. For detailed logs, run `ctest --test-dir build -VV`.

### Trace a missing case

| Observation | Next check |
| --- | --- |
| A new test file exists, but the executable omits its case | Check the executable's source list. If the project uses a plain glob, check the filename pattern, rerun CMake configuration, then rebuild. |
| The case appears in the executable's `--gtest_list_tests` output, but CTest omits it | Confirm that `gtest_discover_tests()` registers that executable in the build directory you gave to CTest. |

The source uses `GLOB_RECURSE` with `"*test.[hc]pp"`. It includes `reader_test.cpp` and skips `test_reader.cpp`. For a small suite, explicit source paths make membership visible in the build file. [DRLTT test inventory](../assets/test-plan.md#compare-search-with-test-discovery) · [CMake file glob documentation](https://cmake.org/cmake/help/latest/command/file.html#filesystem)

For a CI job that must run tests, add `--no-tests=error` if the project's CTest supports it. This catches an empty build configured with `BUILD_TESTS=OFF` or a filter that selects zero tests. Verify the expected test names separately when the job must run a particular case. [CTest command reference](https://cmake.org/cmake/help/latest/manual/ctest.1.html)

## Supply a fixture path

Pass the checkpoint directory to CMake as a cache variable. Check that the required files exist before running the fixture-based tests. Send the value only to the target that uses it, through a test argument or a quoted target compile definition. The source passes `MACRO_CHECKPOINT_DIR` and appends `traced_policy.pt` and `env_data.bin` inside the test. Keep machine-specific absolute paths in local or CI configuration.

See the [CMake and GoogleTest example](../assets/googletest-example.md) for the top-level setup, component target, and checkpoint option. [GoogleTest CMake quickstart](https://google.github.io/googletest/quickstart-cmake.html)
