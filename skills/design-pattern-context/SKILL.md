---
name: design-pattern-context
description: Set up a context for applying design patterns to coding
license: MIT
metadata:
  author: MARMOTatZJU
  version: "0.1"
---

# Design Patterns

A design pattern gives developers and AI tools a common name for a proven solution to a recurring problem. Use the name to explain a design decision. A pattern does not require a fixed code template.

AI tools can generate abstractions quickly. Each extra layer gives maintainers more code to navigate, test, and maintain. It also increases the context an AI tool needs.

## Essential Principles

- **Identify the problem.** Use a pattern only if its purpose and trade-offs fit a specific, recurring problem and its constraints.
- **Start with the simplest implementation.** Check whether a language feature, framework convention, function, or data structure already solves the problem.
- **Design for change.** Keep details that change behind stable boundaries. Group related responsibilities. Prefer composition over inheritance.
- **Make the design easy to trace.** Show dependencies, ownership, control flow, data flow, and failures. Avoid hidden global state and unnecessary indirection.
- **Check that the pattern earns its place.** Implement the smallest useful form. Test the behavior it promises. Record why the pattern is necessary. When the original need ends, simplify the implementation.

## Pattern Catalog

The catalog covers the 23 Gang of Four (GoF) patterns and common patterns for applications and distributed systems. These patterns apply across programming languages. Individual domains have additional patterns. If the language or framework already provides the pattern, use that implementation.

- For object construction, wiring, or interface composition, see [Creation and Structure](references/creation-and-structure.md).
- For algorithms, state transitions, or interactions between objects, see [Behavior and Coordination](references/behavior-and-coordination.md).
- For module boundaries, domain models, or persistence, see [Application and Data Architecture](references/application-and-data-architecture.md).
- For messaging, dependency failures, caching, or legacy migration, see [Integration, Resilience, and Evolution](references/integration-resilience-and-evolution.md).

## Best Practices

| Recommended practice | Common mistake |
| --- | --- |
| Before you name a pattern, explain the problem, its constraints, and the expected benefit. | Choosing a popular pattern or accepting an AI suggestion without evidence. |
| Compare the pattern with the simplest solution and one plausible alternative. | Adding flexibility for requirements that do not yet exist. |
| Use language conventions. Implement only the roles the problem requires. | Copying every class from a textbook diagram. |
| Choose boundaries that reflect ownership and likely changes. Use conventional names. | Adding wrappers and abstractions throughout stable, local code. |
| Ask the AI tool to explain dependencies, failure paths, trade-offs, and when to remove the pattern. | Reviewing generated syntax alone and overlooking the architecture. |
| Introduce the pattern in a small change that preserves behavior and is easy to review. | Combining an architectural rewrite with unrelated generated features. |
| Test observable contracts, variants, state transitions, and failure behavior. | Testing class structure or mocking internal calls only to preserve the pattern. |
| Record the reason for the decision near the affected code or design. As the system changes, review the decision. | Keeping unnecessary complexity to preserve the original architecture. |

## Code Maintainability and Longevity

Design for the next safe change. Future maintainers need to understand the design and its purpose. They must be able to test, extend, migrate, operate, and remove the code. They must also be able to reverse a change.

For guidance on boundaries, tests, documentation, or long-term changes, read the [maintainability guidance](references/maintainability.md).
