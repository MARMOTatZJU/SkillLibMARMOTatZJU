# Application and Data Architecture

| Pattern | How it works | When to use it |
| --- | --- | --- |
| Layered Architecture | Layers group responsibilities and control the direction of dependencies. | Presentation, application, domain, and infrastructure responsibilities need separate layers. |
| Ports and Adapters | The core defines ports for its policy. External adapters implement those ports. | Domain logic needs to stay independent of databases, frameworks, APIs, and user interfaces. |
| MVC / MVVM | These patterns separate presentation state and behavior from rendering and domain logic. | An interactive application needs multiple views or testable presentation logic. |
| Modular Monolith | A modular monolith has internal module boundaries and deploys as one application. | The application needs simple transactions now and modules that can change independently later. |
| Microkernel / Plugin | A small core defines extension contracts for additional capabilities. | An application needs optional, replaceable, or third-party features. |
| Domain Model | A domain model represents business rules through the behavior and relationships of domain objects. | Business rules are complex, depend on each other, and change often. |
| Value Object | A value object has immutable attributes. Two value objects are equal if their attribute values are equal. | The domain includes values such as money, ranges, coordinates, identifiers, or validated measurements. |
| Repository | A repository gives callers collection operations that use domain terms to access stored data. | Domain or application logic needs to stay independent of storage queries and data mapping. |
| Unit of Work | A unit of work tracks related changes and commits them in one transaction. | Multiple writes must succeed or fail together. |
| Specification | A specification represents a business condition that code can combine with other conditions. | Multiple workflows share selection, validation, or eligibility rules. |
| CQRS | Command Query Responsibility Segregation (CQRS) uses separate models for commands and queries. | Read and write requirements differ enough to justify the cost of separate models. |
| Event Sourcing | Event sourcing stores domain events as the authoritative history of state changes. | The application needs an audit history, reconstruction of past state, or projections from events. |
| Pipes and Filters | Independent stages each transform data and pass the result to the next stage. | A workflow needs stages that can work in different combinations. Examples include compilers, ETL pipelines, media processing, and stream processing. |
