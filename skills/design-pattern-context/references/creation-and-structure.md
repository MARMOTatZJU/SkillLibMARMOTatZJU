# Creation and Structure

| Pattern | How it works | When to use it |
| --- | --- | --- |
| Abstract Factory | One interface creates families of compatible objects. | Each platform or provider needs a matching set of components. |
| Builder | A builder constructs a complex value in steps and enforces its invariants. | An object has many optional parts or several representations. |
| Factory Method | A factory method delegates the choice and creation of a concrete implementation. | Input, configuration, or an extension point determines the concrete type. |
| Prototype | A prototype serves as a configured object that code can copy. | Setup is costly or the code can determine the concrete type only at runtime. |
| Singleton | A singleton controls the lifecycle of exactly one instance per process. Prefer container-managed scope to mutable global state. | A resource must be unique within the process. |
| Adapter | An adapter translates one interface or protocol into another. | A component has an incompatible interface, as can happen with legacy or third-party code. |
| Bridge | A bridge separates an abstraction from its implementation so each can vary independently. | Combining two independent choices would require a subclass for each combination. |
| Composite | A composite gives individual objects and nested groups the same interface. | The model forms a tree, such as a UI hierarchy, file tree, syntax tree, or organization. |
| Decorator | A decorator wraps an object and adds behavior while preserving its contract. | The application must combine logging, caching, authorization, or formatting at runtime. |
| Facade | A facade provides a small, stable interface to a complex subsystem. | Callers need a simpler workflow or protection from changes in the subsystem. |
| Flyweight | Flyweights share the immutable state common to many lightweight objects. | A large number of objects would otherwise store copies of the same memory-intensive data. |
| Proxy | A proxy represents another object and provides the same contract. | Access to the object requires lazy loading, remote access, caching, or access control. |
| Dependency Injection | A consumer receives its dependencies from an external source. | The design needs explicit wiring, replaceable implementations, or isolation during tests. |
