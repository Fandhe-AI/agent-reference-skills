---
source: https://kotlinlang.org/docs/classes.html
---

# Classes

Kotlin classes encapsulate data (properties) and behavior (member functions). A class declaration consists of a header (`class` keyword, name, type parameters, optional primary constructor) and an optional body in `{}`.

## Signature / Usage

```kotlin
// Person class with a primary constructor
// that initializes the name property
class Person(val name: String) {
    // Class body with age property
    var age: Int = 0
}

fun main() {
    // Creates an instance of the Person class by calling the constructor
    val person = Person("Alice")

    // Accesses the instance's properties
    println(person.name)
    // Alice
    println(person.age)
    // 0
}
```

### Member functions and state

The state of an instance is the set of values stored in the properties with backing fields, declared by the class or inherited from its superclasses. Each instance keeps its own state. Member functions can update `var` properties but can't reassign `val` properties.

```kotlin
// Class with a mutable balance property
class BankAccount(val owner: String, var balance: Int = 0) {
    // Member function that updates the state
    fun deposit(amount: Int) {
        balance += amount
    }

    // Member function that updates the state only if it's valid,
    // and reports whether the update succeeded
    fun withdraw(amount: Int): Boolean {
        if (amount > balance) return false
        balance -= amount
        return true
    }

    // Member function that reads the state
    fun describe(): String = "$owner has $balance coins"
}
```

`val` makes the variable read-only, not the object it points to: calling a member function on an instance assigned to a `val` variable can still change that instance's state.

### Primary constructor

The primary constructor declaration only lists parameters and can't contain code; put code that must run during construction into initializer blocks.

```kotlin
class Person constructor(name: String) { /* Class body */ }
```

The `constructor` keyword can be omitted when there are no annotations or visibility modifiers:

```kotlin
class Person(name: String) { /* Class body */ }
```

`val` / `var` declare the parameters as properties; default values and trailing commas are allowed:

```kotlin
class Person(val name: String = "John", var age: Int = 30) { /* Class body */ }
```

Parameters without `val` / `var` are not stored in the instance and are available only within the class body (for example, to initialize other properties).

### Initializer blocks

```kotlin
class Person(val age: Int) {
    init {
        require(age > 0) { "age must be positive" }
    }
}
```

`init {}` blocks run when the primary constructor executes, in the order they appear in the class body, together with property initializers.

### Secondary constructors

```kotlin
class Person(val name: String, var age: Int) {
    // Secondary constructor that takes age as a
    // String and converts it to an Int
    constructor(name: String, age: String) : this(name, age.toIntOrNull() ?: 0) {
        println("$name created with converted age: ${this.age}")
    }
}
```

If the class has a primary constructor, every secondary constructor must delegate to it (directly via `this(...)`, or indirectly through another secondary constructor). Initializer blocks and property initializers run before the body of the secondary constructor. Even without a primary constructor the delegation happens implicitly.

### Classes without constructors

A class with no declared constructor has an implicit public primary constructor with no parameters. To avoid a public constructor, declare an empty primary constructor with non-default visibility:

```kotlin
class Person private constructor() { /*...*/ }
```

### Inheritance

If the derived class has a primary constructor, the base class must be initialized there. Without a primary constructor, each secondary constructor must initialize the base class with `super(...)` or delegate to another secondary constructor that does:

```kotlin
// Base class open for inheritance
open class Person(val name: String) {
    init {
        println("Person $name created")
    }
}

// Derived class with no primary constructor
class Student : Person {
    var school: String

    // Secondary constructor that initializes 
    // the base class with the super keyword
    constructor(name: String) : super(name) {
        school = "Unknown"
    }

    // Secondary constructor that delegates to the other
    // secondary constructor, which calls the super class
    constructor(name: String, school: String) : this(name) {
        this.school = school
    }
}
```

### Abstract classes

```kotlin
abstract class Person(
    val name: String,
    val age: Int
) {
    // Abstract member 
    // Doesn't provide implementation,
    // and it must be implemented by subclasses
    abstract fun introduce()

    // Non-abstract member (has an implementation)
    fun greet() {
        println("Hello, my name is $name.")
    }
}
```

### Companion objects

```kotlin
class Person(val name: String) {
    companion object {
        fun createAnonymous() = Person("Anonymous")
    }
}

val anonymous = Person.createAnonymous()
```

## Notes

- Kotlin has no `new` keyword; create instances with `Person()` / `Person("Joe")`.
- Primary and secondary constructors are both optional; a class that declares no constructor has an implicit primary constructor with no parameters.
- On the JVM, if all primary constructor parameters have default values, the compiler implicitly provides a parameterless constructor that uses those defaults (helps libraries such as Jackson or Spring Data JPA).
- Abstract classes and abstract members do not need `open`; they are implicitly inheritable. Abstract members must be marked `abstract` explicitly.
- Before creating a class to store data, consider a data class (its `copy()` creates a modified copy without changing the original); to add behavior to an existing class, consider an extension.
- Source: https://kotlinlang.org/docs/classes.html (`JetBrains/kotlin-web-site` commit `a0c743f34a7408bb00adfbd40f390d728e17ba93`, retrieved 2026-12-23).

## Related

- [Data classes](./data-classes.md)
- [Extensions](./extensions.md)
- [Inheritance](./inheritance.md)
- [Object declarations and expressions](./object-declarations.md)
- [Nested and inner classes](./nested-classes.md)
- [Properties](./properties.md)
