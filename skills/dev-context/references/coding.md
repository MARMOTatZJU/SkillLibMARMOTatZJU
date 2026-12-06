# Code Scan

## workflow

- [ ] documentation analyzing
  - scope:
    - dependencies/runtime/troubleshots
    - repository-level layout/component structure
    - sample demos/runnable usage cases
    - interface/TOC of APIs
    - etc.
- [ ] code scan
  - scope:
    - scripts:
      - launching command
      - argument description (typically for a CLI call with the argument `--help`)
    - object-level inventory
      - classes/functions/global variables/arguments/meta-programming/etc.
      - inline docstring/inline documentations
    - testing type/testing coverage/test cases
    - coding style/quality
    - etc.
  - strategy
    - scan in a (Breadth-First Search) BFS manner
      - from entry point such as
        - sample demo/runnable usage cases
      - control the scan range, no need to make a full scan if the code repository is too large

# Coding

## Principles

- refer to [Programming Language Style Guides](../assets/pl-style-guides.md)
- [test-driven design (TDD)](https://en.wikipedia.org/wiki/Test-driven_development)

## Workflow

for one round of development:

- [ ] System Design
  - [ ] make abstractions of components from the dev specification
    - define components and their relationships
    - choose design patterns by exploring the skill `$design-pattern-context`
    - strike a balance between the system-level complexity and the component-level modularity
  - [ ] Design-Doc
    - API Interfaces (description/usage/examples/etc)
    - component layout
    - system workflow
- [ ] Component Implementation
  - [ ] interface implementation
  - [ ] functionality implementation
  - [ ] unit test with one test case per component
- [ ] System Integration
  - [ ] workflow implementation
  - [ ] end-to-end test
