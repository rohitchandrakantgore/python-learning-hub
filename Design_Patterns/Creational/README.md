# Creational Design Patterns

Creational patterns organize how objects are made. They help keep callers
independent from concrete classes, centralize construction decisions, or
control how instances are created and reused.

This folder contains five teaching examples. Some are intentionally small
illustrations rather than production-ready frameworks.

## Abstract Factory

**Meaning:** Provides an interface for creating a family of related products
without requiring the client to name their concrete classes.

**In this example:** `PetFactory` defines the product-creation contract.
`DogFactory` creates a `Dog` and the matching dog food, while `PetStore`
works with the factory contract rather than constructing either product.
Only one concrete family (dog) is shown; adding another family, such as a
cat and its food, would demonstrate swapping families more fully.

**Useful when:** An application must support interchangeable product families
that need to remain compatible, such as widgets for different operating
systems or storage components for different backends.

**Advantages**
- Keeps client code independent of concrete product classes.
- Helps ensure products from one family are used together.
- Makes it easier to add a new family when the abstract contract is stable.

**Disadvantages**
- Adding a new *kind* of product requires changes to the factory interface
  and every concrete factory.
- Multiple interfaces and factory classes can be excessive for a small,
  stable set of products.

## Builder

**Meaning:** Constructs a complex object step by step, separating the
construction sequence from the product representation.

**In this example:** `Builder` defines the steps, `SkyLarkBuilder` assigns
the concrete car parts, and `Director` sequences those steps. The resulting
`Car` is the product.

**Useful when:** An object has several optional or ordered construction steps,
or the same sequence should create different representations.

**Advantages**
- Keeps multi-step construction out of client code.
- Makes construction order explicit and can reuse a director for different
  builders.
- Concrete builders can produce different representations using the same
  construction process.

**Disadvantages**
- Adds classes and indirection for simple objects.
- The product may be incomplete if the builder is used without all required
  steps; validation may be needed before returning it.
- The current director is tied to the car sequence and this example has one
  concrete builder.

## Factory (Simple Factory)

**Meaning:** Centralizes a choice of concrete product and its construction
behind a function or object.

**In this example:** `get_pet` selects and constructs a `Dog`, `Cat`, or
`Pig`. This is a **simple factory**, not the GoF Factory Method pattern:
creation is centralized in a function rather than deferred to overridable
creator subclasses.

**Useful when:** Several related concrete types are selected from a small
input, and callers should not contain repeated construction conditionals.

**Advantages**
- Gives callers a small, consistent creation interface.
- Keeps the selection logic in one place.
- The example creates only the requested pet.

**Disadvantages**
- The factory must be edited when another product type is added.
- A large selection map can become a maintenance burden.
- It does not provide Factory Method's subclass-based extension point.

**Review note:** `Pet.__eq__` compares only the sound, so two pets with the
same sound are considered equal even if their names differ.

## Prototype

**Meaning:** Creates objects by copying a configured existing instance,
called a prototype, instead of constructing from scratch.

**In this example:** `Prototype` stores named objects and `clone` deep-copies
a registered object, then applies requested attribute overrides. A missing
registry key raises `KeyError`.

**Useful when:** Initializing an object is expensive or complicated, or many
objects share a baseline configuration that can be customized.

**Advantages**
- Avoids repeating complex initialization.
- Allows templates to be configured and copied at runtime.
- Deep-copying gives the clone independent nested mutable state.

**Disadvantages**
- Deep-copy behavior can be costly or unsuitable for objects holding
  resources such as open files, sockets, or locks.
- The class must have a meaningful copy/clone behavior.
- Attribute overrides in this example are unrestricted and are not validated.

## Singleton

**Meaning:** Ensures a class has one instance and provides a shared access
point to it.

**In this example:** `Singleton.__new__` creates the instance once and returns
that same object on subsequent construction. Keyword arguments update its
shared state.

**Useful when:** A process genuinely needs one coordinated instance, such as
a configuration service or a resource manager. Prefer ordinary dependency
injection when it can provide the same benefit without global state.

**Advantages**
- Prevents multiple instances of a resource that must be unique.
- Provides a straightforward shared access point.

**Disadvantages**
- Global mutable state can hide dependencies and complicate tests.
- Shared state can introduce concurrency concerns.
- Subclassing and lifecycle/reset behavior need deliberate handling.
- It can make it harder to replace the implementation or use multiple
  independent instances.

### Choosing among these patterns

- Choose **Abstract Factory** to create a compatible *family* of products.
- Choose **Builder** to assemble one complex product through ordered steps.
- Choose the **simple Factory** example to centralize a small creation choice.
- Choose **Prototype** to copy a configured object.
- Choose **Singleton** only when a single shared instance is a real
  requirement, not merely a convenience.
