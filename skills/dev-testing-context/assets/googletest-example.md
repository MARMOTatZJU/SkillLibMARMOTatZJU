# Build a GoogleTest executable with CMake

These excerpts assume the project already defines the `dynamics_models` library and supplies GoogleTest.

## Top-level CMakeLists.txt

```cmake
option(BUILD_TESTS "Build tests" OFF)
if(BUILD_TESTS)
  find_package(GTest REQUIRED)
  include(GoogleTest)
  enable_testing()
endif()

add_subdirectory(dynamics_models)
```

## Component CMakeLists.txt

```cmake
if(BUILD_TESTS)
  add_executable(dynamics_models_test bicycle_model_test.cpp)
  target_link_libraries(dynamics_models_test PRIVATE
    GTest::gtest_main
    dynamics_models
  )
  gtest_discover_tests(dynamics_models_test)
endif()
```

## DRLTT smoke test

```cpp
#include "bicycle_model.h"
#include <gtest/gtest.h>

TEST(DynamicsModelTest, BicycleModelTest) {
  drltt_proto::HyperParameter parameters;
  auto* model_parameters = parameters.mutable_bicycle_model();
  model_parameters->set_front_overhang(0.9);
  model_parameters->set_rear_overhang(0.9);
  model_parameters->set_wheelbase(2.7);
  model_parameters->set_width(1.8);
  drltt::BicycleModel model(parameters);
  drltt_proto::Action action;

  EXPECT_NO_THROW(model.Step(action, 0.1f));
}
```

## Checkpoint directory for an integration target

Place this block after the definition of `trajectory_tracking_test`. The target guard lets a build with tests disabled configure without checkpoint files.

```cmake
if(TARGET trajectory_tracking_test)
  set(MACRO_CHECKPOINT_DIR "" CACHE PATH "Directory with integration fixtures")
  if(NOT IS_DIRECTORY "${MACRO_CHECKPOINT_DIR}")
    message(FATAL_ERROR "Set MACRO_CHECKPOINT_DIR to the integration fixture directory")
  endif()
  foreach(fixture IN ITEMS traced_policy.pt env_data.bin)
    if(NOT EXISTS "${MACRO_CHECKPOINT_DIR}/${fixture}")
      message(FATAL_ERROR "Missing integration fixture: ${fixture}")
    endif()
  endforeach()
  target_compile_definitions(trajectory_tracking_test PRIVATE
    MACRO_CHECKPOINT_DIR="${MACRO_CHECKPOINT_DIR}"
  )
endif()
```

```cpp
const std::string checkpoint_dir = MACRO_CHECKPOINT_DIR;
const auto model_path = checkpoint_dir + "/traced_policy.pt";
const auto data_path = checkpoint_dir + "/env_data.bin";
```

```sh
cmake -S . -B build -DBUILD_TESTS=ON -DMACRO_CHECKPOINT_DIR="$checkpoint_dir"
cmake --build build
ctest --test-dir build -N
ctest --test-dir build --output-on-failure --no-tests=error
```

On CTest versions that lack `--no-tests=error`, check that `-N` lists the expected tests before running them.
