# Test Layout

- gather all test-related files (scripts/data/etc.) under ths `testing` folder.

# Test Implementation Principles

- prioritize the component-level/system-level coverage
  - start with one single test case per component/system/sub-system
  - expand the number of test cases with at a moderate pace
- maintain an inventory of all tests

# Unit Test

workflow:

- [ ] implement unit tests for each component

# End-to-End (E2E) Test

workflow:

- [ ] determine the systems/subsystems that need e2e tests
- [ ] implement e2e tests for them

# Continuous Integration (CI)

workflow:

- [ ] based on the test inventory, create a CI workflow
  - the CI workflow returns a report after each run
    - structured format (JSON/CSV/etc.) for regular results
    - text format for issue feedback
- [ ] try to locally build a light-weight CI service 
- [ ] configure this CI service to run CI for each commit asynchronously
