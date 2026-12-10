---
source: https://kotlinlang.org/docs/unused-return-value-checker.html
---

# Unused return value checker

Compiler check that detects ignored results: values of expressions other than `Unit`, `Nothing`, `Nothing?` that are silently dropped.

## Signature / Usage

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi
import org.jetbrains.kotlin.gradle.dsl.ReturnValueCheckerMode

@OptIn(ExperimentalKotlinGradlePluginApi::class)
kotlin {
    // Uses full mode for main source sets
    returnValueCheckerMode = ReturnValueCheckerMode.Full

    // Disables the checker for non-main source sets
    returnValueCheckerModeForTests = ReturnValueCheckerMode.Disabled
}
```

For Maven projects, add the `-Xreturn-value-checker` compiler option to `pom.xml`:

```xml
<!-- pom.xml -->
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    ..
    <configuration>
        <args>
            <arg>-Xreturn-value-checker=full</arg>
        </args>
    </configuration>
</plugin>
```

A result counts as used when it is stored in a variable or property, returned or thrown, passed as an argument, used as a receiver in a call or safe call, checked in `if` / `when` / `while`, or is the last statement of a lambda.

```kotlin
fun formatGreeting(name: String): String {
    if (name.isBlank()) return "Hello, anonymous user!"
    if (!name.contains(' ')) {
        // The checker reports a warning that this result is ignored:
        // "Unused return value of 'plus'."
        "Hello, " + name.replaceFirstChar(Char::titlecase) + "!"
    }
    val [first, last] = name.split(' ')
    return "Hello, $first! Or should I call you Dr. $last?"
}
```

### Mark your own code

```kotlin
// Marks all functions and classes in this file so the checker reports unused return values
@file:MustUseReturnValues

package my.project

fun someFunction(): String
```

```kotlin
// Marks all functions in this class so the checker reports unused return values
@MustUseReturnValues
class Greeter {
    fun greet(name: String): String = "Hello, $name"
}
```

### Suppress reports

```kotlin
@IgnorableReturnValue
fun <T> MutableList<T>.addAndIgnoreResult(element: T): Boolean {
    return add(element)
}

fun main() {
    // Reports a warning: result is ignored
    computeValue()

    // Suppresses the warning only at this call site with a special unused variable
    val _ = computeValue()
}
```

### Higher-order functions

Add the `returnsResultOf()` contract to check lambda results:

```kotlin
import kotlin.contracts.ExperimentalContracts
import kotlin.contracts.contract

@OptIn(ExperimentalContracts::class)
inline fun <T, R> T.customLet(block: (T) -> R): R {
    contract {
        returnsResultOf(block)
    }
    return block(this)
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `-Xreturn-value-checker=check` | compiler option | Enables the checker; reports ignored results from marked functions only (default) |
| `-Xreturn-value-checker=full` | compiler option | Enables the checker and treats all functions in the project as marked |
| `-Xreturn-value-checker=disable` | compiler option | Disables the checker |
| `returnValueCheckerMode` | Gradle DSL property | Mode for main source sets (`ReturnValueCheckerMode`, Experimental `@OptIn(ExperimentalKotlinGradlePluginApi::class)`) |
| `returnValueCheckerModeForTests` | Gradle DSL property | Mode for non-main source sets; defaults to `returnValueCheckerMode` |
| `@MustUseReturnValues` | annotation | Marks a file, class or function whose results must be used |
| `@IgnorableReturnValue` | annotation | Suppresses reports for a function whose result may be ignored |

## Notes

- Source: https://kotlinlang.org/docs/unused-return-value-checker.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). The feature is Stable since Kotlin 2.5.0 and the default mode is `check` (was `disable` and Experimental before); KEEP-0412 is the related proposal. The Gradle DSL properties are Experimental.
- The `val [first, last] = ...` snippet uses position-based destructuring brackets as in the official page; see the destructuring page.
- In `check` mode lambda calls are also reported because they use the standard library's non-ignorable `invoke()` operator. `@MustUseReturnValues` applies to a file or a class (the official page no longer lists functions).
- Not reported: `++` / `--` increments, and boolean shortcuts whose right-hand side exits the function (e.g. `condition || return`).
- Marked functions propagate: projects that depend on your code also report ignored results if the checker is enabled there. Most functions in the Kotlin standard library are marked.
- Overrides inherit the reporting rules of the base declaration (including library bases such as `Any.hashCode()`). A function marked `@IgnorableReturnValue` can't be overridden by one that requires its result to be used; an override inside a `@MustUseReturnValues` class or interface may be annotated `@IgnorableReturnValue`.
- Kotlin contracts are Experimental (`@OptIn(ExperimentalContracts::class)`). Using `returnsResultOf()` produces pre-release binaries that Kotlin compiler versions 2.4.0 and earlier can't read. The `-Xallow-returns-result-of` opt-in described before 2.5.0 is no longer mentioned on the official page.
- Treated as equivalent to `@MustUseReturnValues`: `CheckReturnValue` from `com.google.errorprone.annotations`, `edu.umd.cs.findbugs.annotations`, `org.jetbrains.annotations`, `org.springframework.lang`, `org.jooq`. `com.google.errorprone.annotations.CanIgnoreReturnValue` is treated as `@IgnorableReturnValue`.

## Related

- [Functions](./functions.md)
- [Higher-order functions and lambdas](./lambdas.md)
