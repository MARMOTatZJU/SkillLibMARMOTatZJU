# Code Scan

workflow

- [ ] documentation analyzing
- [ ] code scan
  - in a (Breadth-First Search) BFS manner
    - from entry point
    - control the scan range,  no need to make a full scan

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
