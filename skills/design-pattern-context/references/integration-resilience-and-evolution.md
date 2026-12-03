# Integration, Resilience, and Evolution

| Pattern | How it works | When to use it |
| --- | --- | --- |
| Publish–Subscribe | The messaging system routes each event from its publisher to the consumers that subscribed to it. | Modules, processes, or services need to react independently to asynchronous events. |
| Saga | A saga coordinates local transactions and uses compensating actions to reverse their effects when necessary. | A workflow must preserve business consistency across services without a transaction that spans those services. |
| Transactional Outbox | The producer commits a message and the business change in one database transaction. A relay then sends the message. | A failure between a database commit and a send to the message broker could cause a lost event. |
| Idempotent Consumer | An idempotent consumer produces the same effect whether it processes a message once or several times. | The delivery system guarantees at least one delivery and can deliver duplicates. |
| Retry with Backoff | After a temporary failure, the caller delays each retry and limits the number of attempts. | A retry can resolve a temporary failure. The operation must be idempotent or the system must suppress duplicate attempts. |
| Circuit Breaker | A circuit breaker stops calls to a failing dependency until the dependency has had time to recover. | Repeated calls during a sustained outage can waste work or cause other components to fail. |
| Bulkhead | A bulkhead separates resource pools so one failure cannot consume all available capacity. | One tenant, workload, or dependency could exhaust the resources that others need. |
| Cache-Aside | On a cache miss, the application loads the data into the cache. The application explicitly updates or invalidates entries. | Reads are frequent and the application can tolerate stale data for a limited time. |
| Anti-Corruption Layer | An anti-corruption layer translates between an external or legacy model and the application model. | Rules or concepts from another system could affect the core domain model. |
| Strangler Fig | The application routes selected work to a new implementation and replaces the legacy system in stages. | Replacing the entire system at once would create too much risk. |
