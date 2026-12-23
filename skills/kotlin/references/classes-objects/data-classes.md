---
source: https://kotlinlang.org/docs/data-classes.html
---

# Data classes

Data classes (`data` modifier) hold data; an instance is determined by the data it holds, not by its identity. The compiler derives `equals()`/`hashCode()`, `toString()`, `componentN()` and `copy()` from the primary constructor properties.

## Signature / Usage

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val u1 = User("John", 42)
    val u2 = u1.copy(age = 43)

    // Prints the instance with the toString() function
    println(u1)
    // User(name=John, age=42)

    // Compares instances using equals() and destructures the copy with componentN() functions
    println(u1 == User("John", 42))
    // true
    [val name, val age] = u2
    println("$name is $age")
    // John is 43
}
```

### Requirements

- The primary constructor must have at least one parameter.
- All primary constructor parameters must be marked as `val` or `var`.
- A data class is always `final`, so it can't be inherited from.
- Custom implementations of `componentN()` and `copy()` can't be provided. Custom `equals()`, `hashCode()` and `toString()` replace the generated ones.

Constructor parameters can have default values, and secondary constructors can delegate to the primary constructor. Like regular classes, data classes can have other members and validate data in an `init` block.

### Generated members

| Member | Description |
| --- | --- |
| `equals()` | `true` if the other instance is of the same type and all primary constructor properties are equal; `==` is based on it |
| `hashCode()` | Hash code computed from the primary constructor properties |
| `toString()` | Class name and primary constructor properties, such as `User(name=John, age=42)` |
| `copy()` | New instance with the same properties, except those passed as arguments |
| `componentN()` | Value of the property at the given position (position-based destructuring) |

The generated `equals()`, `hashCode()` and `toString()` process the properties recursively. If instances refer to each other, they can recurse indefinitely and fail with a `StackOverflowError`. For cyclic structures (graphs, doubly linked lists, trees with parent links), keep the links outside the data (for example, using identifiers) or use a regular class with custom implementations.

### Properties declared in the class body

Only primary constructor properties are used by the generated functions:

```kotlin
data class Person(val name: String) {
    var age: Int = 0
}
```

Two `Person` objects with the same `name` but different `age` values are equal, and only `component1()` is generated.

### Private properties

A primary constructor property can be `private`. It is still used by `toString()`, `equals()` and `hashCode()`, and `copy()` accepts it as a named argument. Only the corresponding `componentN()` becomes private.

```kotlin
data class Secret(val id: Int, private val token: String)

fun main() {
    val secret = Secret(1, "abc")

    // The private property is part of the generated toString()
    println(secret)
    // Secret(id=1, token=abc)

    // ... and of the generated equals() and hashCode()
    println(secret == Secret(1, "abc"))
    // true

    // copy() is public and takes the private property by name
    println(secret.copy(token = "xyz"))
    // Secret(id=1, token=xyz)
}
```

Because `toString()` includes private property values, override it when a property holds sensitive data (otherwise the value ends up wherever the instance is printed or logged):

```kotlin
data class Credentials(val user: String, private val password: String) {
    override fun toString(): String = "Credentials(user=$user, password=***)"
}
```

### Property accessors

A custom accessor can't be written for a primary constructor property, because `get()` and `set()` are only allowed on a property declared in the class body. Declare an additional property with a custom getter to compute a value:

```kotlin
data class Temperature(val celsius: Double) {
    val fahrenheit: Double
        get() = celsius * 9 / 5 + 32
}
```

To expose a transformed value instead of the stored one, make the constructor property `private` and expose a property with a custom getter; the generated functions still use the stored property.

### Collections and arrays

`List`, `Set` and `Map` properties are compared by content. An `Array` is compared by reference, so prefer `List`. If an array is required, write `equals()`, `hashCode()` and `toString()` that handle the content:

```kotlin
data class ArrayTags(val items: Array<String>) {
    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (other == null || this::class != other::class) return false
        other as ArrayTags
        return items.contentEquals(other.items)
    }

    override fun hashCode(): Int = items.contentHashCode()

    override fun toString(): String = "ArrayTags(items=${items.contentToString()})"
}
```

Prefer read-only collection types: a mutable collection can change after creation, which changes `hashCode()`.

### Copying

For `data class User(val name: String, val age: Int)`, the generated `copy()` is equivalent to:

```kotlin
fun copy(name: String = this.name, age: Int = this.age) = User(name, age)
```

`copy()` creates a shallow copy, so the original and the copy reference the same objects:

```kotlin
data class Employee(val name: String, val roles: MutableList<String>)

fun main() {
    val original = Employee("Jamie", mutableListOf("developer"))
    val duplicate = original.copy()

    duplicate.roles.add("team lead")

    println(original) 
    // Employee(name=Jamie, roles=[developer, team lead])
    println(duplicate) 
    // Employee(name=Jamie, roles=[developer, team lead])
}
```

Copy nested data explicitly, for example with `original.copy(roles = original.roles.toMutableList())`. `copy()` is generated per data class and doesn't come from a common supertype, so it can't be called on a value whose type is an unconstrained type parameter. In generic code, declare an interface and implement it with `copy()`.

### Destructuring

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val jane = User("Jane", 35)
    [val name, val age] = jane
    println("$name, $age years of age")
    // Jane, 35 years of age

    // Destructuring also works in a loop
    val users = listOf(User("Jane", 35), User("John", 42))
    for ([userName, userAge] in users) {
        println("$userName: $userAge")
    }
    // Jane: 35
    // John: 42
}
```

### Inheritance

A data class can't be `open`, `abstract` or `sealed`, and can't be the supertype of another class. It can implement any number of interfaces (including sealed interfaces) and extend an `open`, `abstract` or sealed class. Properties inherited from a supertype are excluded from the generated functions unless declared (for example, overridden) in the primary constructor:

```kotlin
interface Named {
    val name: String
}

// Both data classes share the name property through the interface
data class User(override val name: String, val age: Int) : Named
data class Company(override val name: String, val employees: Int) : Named
```

Each function is handled separately when a supertype declares it:

- An explicit `equals()`, `hashCode()` or `toString()` in the data class body replaces the generated one; the others are still generated.
- A `final` implementation of one of these in a superclass prevents generating that function.
- An `open` implementation in a superclass doesn't prevent generation; the generated function overrides it.
- `open` `componentN()` functions with compatible return types in a supertype are overridden; incompatible signatures or `final` functions are an error.

### Sealed hierarchies

```kotlin
sealed class Result

data class Success(val data: String) : Result()
data class Failure(val code: Int, val message: String) : Result()
object Loading : Result()

// The when expression covers all the subclasses, so no else branch is needed
fun describe(result: Result): String = when (result) {
    // Smart casts give access to the properties of each subclass
    is Success -> "Data: ${result.data}"
    is Failure -> "Error ${result.code}: ${result.message}"
    Loading -> "Loading..."
}
```

A case without data is declared as an `object` (a data class can't be empty); use a `data object` for a readable `toString()`. The generated `equals()` returns `false` for instances of different data classes, even with the same values and a shared supertype.

### Nested data classes

A data class can be nested in a class or another data class and marked `private`, for example as a key of an internal cache:

```kotlin
class SearchCache {
    // The data class is only visible inside SearchCache
    private data class Key(val query: String, val page: Int)

    private val results = mutableMapOf<Key, List<String>>()

    fun put(query: String, page: Int, value: List<String>) {
        results[Key(query, page)] = value
    }

    // Looks up cached results using the generated equals() and hashCode()
    fun get(query: String, page: Int): List<String>? = results[Key(query, page)]
}
```

A nested class has no implicit access to the outer class members, and a data class can't be `inner`.

### `Pair` and `Triple`

`Pair` and `Triple` are standard library data classes for two or three values. Their properties (`first`, `second`, `third`) don't say what the values mean. Use them for short-lived values whose meaning is clear from the surrounding code (such as map entries created with `to`); otherwise prefer named data classes.

## Notes

- Source: https://kotlinlang.org/docs/data-classes.html (`JetBrains/kotlin-web-site` commit `a0c743f34a7408bb00adfbd40f390d728e17ba93`, retrieved 2026-12-23).
- The square-bracket destructuring syntax (`[val name, val age] = jane`) needs Kotlin 2.5.0 or later; see [Destructuring declarations](../basics/destructuring-declarations.md).
- On the JVM, if the generated class needs a constructor without parameters, all properties need default values: `data class User(val name: String = "", val age: Int = 0)`.
- Prefer `val` over `var` for primary constructor properties: unchanging instances keep a stable `hashCode()` while used in a set or as map keys. Use `copy()` to change a value.

## Related

- [Sealed classes and interfaces](./sealed-classes.md)
- [Object declarations and expressions](./object-declarations.md) (`data object`)
- [Classes](./classes.md)
- [Inheritance](./inheritance.md)
- [Destructuring declarations](../basics/destructuring-declarations.md)
