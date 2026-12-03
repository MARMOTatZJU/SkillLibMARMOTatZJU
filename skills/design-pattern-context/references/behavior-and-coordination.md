# Behavior and Coordination

| Pattern | How it works | When to use it |
| --- | --- | --- |
| Chain of Responsibility | A chain passes a request through handlers in order. One or more handlers can act on the request. | Validation, authorization, routing, or request processing requires a sequence of handlers. |
| Command | A command represents an action and its parameters as a value. | An application must queue, log, retry, combine, or undo operations. |
| Interpreter | An interpreter represents a small grammar and evaluates expressions in that grammar. | Rules, queries, or configuration require a language with a limited grammar. |
| Iterator | An iterator traverses a collection without exposing its representation. | Callers need a uniform way to traverse custom or lazy data structures. |
| Mediator | A mediator coordinates interactions between peers. | Direct connections between many peers make a dialog, workflow, or orchestration difficult to change. |
| Memento | A memento captures state for later restoration without exposing the internal representation. | An application needs undo, checkpoints, drafts, or rollback. |
| Observer | A source notifies registered observers in the same process when its state changes. | Views, indexes, or other local components must respond to changes in the source. |
| State | An object delegates behavior to another object that represents its current state. | A lifecycle or protocol requires many conditional branches to select behavior. |
| Strategy | Strategies implement interchangeable algorithms under one contract. | An application must select among algorithms for pricing, ranking, routing, validation, or serialization. |
| Template Method | A template method fixes the sequence of an algorithm and allows selected steps to vary. | Closely related implementations share a stable workflow. |
| Visitor | A visitor uses double dispatch to define operations outside a stable object structure. | A closed syntax tree or type hierarchy needs many new operations. |
