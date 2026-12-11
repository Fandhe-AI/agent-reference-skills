---
source: https://kotlinlang.org/docs/destructuring-declarations.html
---

# Destructuring declarations

A destructuring declaration creates multiple variables at once from an object, either by property name (name-based) or by `componentN()` position (position-based).

## Signature / Usage

```kotlin
// Short form: position-based by default (`only-syntax` mode)
val (name, age) = person

// Explicit form
(val name, val age) = person      // name-based: matches variables to properties by name
[val name, val age] = person      // position-based: matches variables to components by position
```

### Name-based destructuring

```kotlin
(val name, var age) = person
// equivalent to:
val name = person.name
var age = person.age

// Variable names can differ from property names
(val personName = name, var personAge = age) = person
```

```kotlin
data class User(val username: String, val email: String)

fun main() {
    val user = User("alice", "alice@example.com")

    // Uses name-based destructuring with the explicit form
    (val mail = email, val name = username) = user

    println(name)
    // alice

    println(mail)
    // alice@example.com
}
```

Order does not matter because variables match properties by name.

### Position-based destructuring

```kotlin
[val name, val age] = person
// equivalent to:
val name = person.component1()
val age = person.component2()
```

`componentN()` functions must be marked `operator`. Data classes declare them automatically. Anything can be on the right-hand side as long as the required `componentN()` functions can be called on it.

### Maps

```kotlin
for ((key, value) in map) {
    // Uses the key and value
}
```

The standard library provides:

Adapted (not in the official docs): the official page writes `entrySet()` / `getKey()` / `getValue()`, which kotlinc 2.4.21 rejects; this page uses the Kotlin `entries` / `key` / `value` properties.

```kotlin
operator fun <K, V> Map<K, V>.iterator(): Iterator<Map.Entry<K, V>> = entries.iterator()
operator fun <K, V> Map.Entry<K, V>.component1() = key
operator fun <K, V> Map.Entry<K, V>.component2() = value
```

### Unused variables

```kotlin
val (_, status) = getResult()
```

`componentN()` is not called for skipped components.

### In `for` loops

```kotlin
data class Person(val name: String, val age: Int)

fun main() {
    val people = listOf(
        Person("Alice", 29),
        Person("Bob", 31)
    )

    // Destructures each element by property name
    for ((val name, val age) in people) {
        println("$name is $age years old")
    }

    val scores = mapOf("Alice" to 10, "Bob" to 8)

    // Destructures each map entry by position
    for ([name, score] in scores) {
        println("$name: $score")
    }
}
```

### Returning two values from a function

```kotlin
enum class Status {
    SUCCESS
}

data class Result(val result: Int, val status: Status)

fun calculateResult(): Result = Result(42, Status.SUCCESS)

fun main() {
    val calculation = calculateResult()
    (val result, val status) = calculation
    println("$result: $status")
    // 42: SUCCESS
}
```

A `Pair` can be destructured by position (`val [result, status] = calculation`), but its properties are the generic `first` and `second`.

### In lambdas

```kotlin
fun main() {
    val map = mapOf(1 to "one", 2 to "two")

    // Destructures the lambda parameter
    val secondResult = map.map { [key, value] ->
        "$key: $value"
    }

    println(secondResult)
    // [1: one, 2: two]
}
```

A destructured lambda parameter still counts as a single parameter:

```kotlin
{ a -> ... }           // One parameter
{ a, b -> ... }        // Two parameters
{ [a, b] -> ... }      // One parameter destructured by position
{ [a, b], c -> ... }   // One destructured parameter and one regular parameter

map.mapValues { [_, value]: Map.Entry<Int, String> -> "$value!" }

map.mapValues { [_, value: String] -> "$value!" }
```

## Options / Props

Compiler option `-Xname-based-destructuring` controls whether the parenthesized short form is position-based or name-based:

| Mode | Description |
|------|-------------|
| `only-syntax` | position-based for the parenthesized short form (default) |
| `name-mismatch` | position-based for the parenthesized short form; reports warnings when variable names used for data classes don't match their property names (Experimental) |
| `complete` | name-based for the parenthesized short form (Experimental) |

Gradle:

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xname-based-destructuring=name-mismatch")
    }
}
```

Maven:

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xname-based-destructuring=name-mismatch</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

## Notes

- Source: https://kotlinlang.org/docs/destructuring-declarations.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10).
- Since Kotlin 2.5.0 name-based destructuring is Stable in `only-syntax` mode (the default): `(val x, val y)` is name-based, `val (x, y)` keeps position-based behavior, and the square-bracket form `[val x, val y]` / `val [x, y]` is position-based. The `name-mismatch` and `complete` modes remain Experimental. Before 2.5.0 the whole feature was Experimental.
- Review and resolve warnings reported in `name-mismatch` mode before enabling `complete`; they show which declarations the compiler interprets differently and suggest rewrites. In `complete` mode `val (email, username) = user` matches by property name.
- Kotlin examples that use destructuring syntax need Kotlin 2.5.0 or later (`kotlin-min-compiler-version="2.5.0"` in the official runnable snippets).
- The official page (kotlin-web-site `d37bdfc`) still writes the `Map` operators with `entrySet()` / `getKey()` / `getValue()`; kotlinc 2.4.21 rejected them (unresolved reference) when this page was first written, so the `entries` / `key` / `value` form is kept. This was not re-measured against 2.5.0.
- You could also return a `Pair<Int, Status>`, but a named data class is often better.

## Related

- [Idioms](./idioms.md)
- [Keywords and operators](./keyword-reference.md)
