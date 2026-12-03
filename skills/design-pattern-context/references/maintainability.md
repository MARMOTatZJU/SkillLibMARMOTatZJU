# Code Maintainability and Longevity

## Design Small, Stable Boundaries

- **Define the contract first.** Before implementing a public boundary or one that can change independently, specify what callers can rely on. Include inputs, outputs, errors, side effects, invariants, ownership, and compatibility. Derive interfaces from the needs of known consumers. Keep local code concrete until substitution or independent change justifies an interface type.
- **Limit the public interface.** Export only what callers need. Hide details that can change. Treat each observable behavior as a possible long-term commitment.
- **Keep related responsibilities together.** Give each module a clear purpose. Direct dependencies toward stable policy. Prevent dependency cycles. Separate input/output and framework code from core logic.
- **Make state and ownership explicit.** Choose types that make invalid states difficult to construct. Use types and contracts to specify lifecycle, mutability, concurrency, cancellation, transactions, and resource ownership.
- **Use familiar language conventions.** Write consistent code that a reader can understand locally. Add an abstraction only when code repeats in a stable way or a specific need for change is clear.

## Test Changes

- **Use test-first design when it clarifies behavior.** For deterministic rules and regressions, start with a failing test. Make the test pass. Then refactor. Before changing legacy code you do not understand, use characterization tests to record its current behavior.
- **Test through supported boundaries.** Use public contracts to test normal cases, edge cases, and failures. Internal refactoring should preserve these tests. Avoid assertions about private call sequences and mocks that copy implementation details.
- **Choose tests by scope.** Keep most checks fast, deterministic, and narrow. Add integration and contract tests where components interact. Keep a small set of end-to-end tests for important behavior.
- **Test the defect.** When feasible, add a focused regression test for each defect you fix. Check that the test fails on the broken implementation.
- **Make changes easy to review.** Give each small change one purpose. Run formatting, linting, type or static analysis, security checks, and relevant tests in continuous integration. Apply the same review criteria to code and tests from people and AI tools.

## Document Intent

- **Make the code easy to read.** Use terms from the application domain, simple control flow, short scopes, and explicit dependencies. The code should explain its behavior without comments.
- **Explain decisions in comments.** Record non-obvious reasons, invariants, trade-offs, external constraints, and assumptions about failures. Explain surprising performance or compatibility decisions. If code is unclear, simplify it. When the code changes, update or remove its comments.
- **Document public APIs.** Describe the purpose, supported uses, errors, side effects, ownership, and concurrency guarantees. Give concise examples. When practical, use tests to verify the documented behavior.
- **Write actionable TODOs.** Use a TODO only for a specific temporary problem. Name the tracked issue or the person responsible. Specify the action and the condition or date for removal. Prefer `TODO(#1234): Remove the fallback after all clients use schema v3.` over `TODO: fix later`. Keep planning details in the issue tracker.
- **Record architectural decisions.** For decisions that are difficult to reverse, keep a short decision record in version control. Include the alternatives, trade-offs, and any later decision that replaces the original. Chat, review history, and memory alone are insufficient.

## Maintain the System Over Time

- **Preserve compatibility.** Prefer additions to APIs and schemas. Before removing a feature, deprecate it. Where required, reserve retired identifiers. For breaking changes, provide a migration path, compatibility tests, and a rollback path.
- **Control dependencies.** Add a dependency only if its benefit exceeds its lifetime cost. Use lock files or an equivalent method to make builds reproducible. Audit risks from transitive dependencies. Automate small, tested updates.
- **Make failures easy to diagnose.** Return or propagate errors that explain what the caller can do. Preserve the cause and relevant context. At system boundaries, use structured logs, metrics, or traces. Keep secrets out of diagnostic data. Make each failure visible.
- **Remove obsolete code and tests.** When removal conditions are met, delete dead code, expired feature flags, stale TODOs, and unused abstractions. Apply the same rule to obsolete compatibility code and redundant tests.
- **Maintain the development workflow.** Keep one documented, automated way to build, test, run, debug, migrate, and release the system. Keep the workflow usable when tools, dependencies, or maintainers change.
