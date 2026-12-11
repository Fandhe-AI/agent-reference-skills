---
source: https://kotlinlang.org/docs/lombok.html
---

# Lombok compiler plugin

Allows the generation and use of Java's Lombok declarations by Kotlin code in the same mixed Java/Kotlin module. Besides Java code, the plugin also processes supported annotations applied to Kotlin classes. It cannot replace Lombok: configure Lombok as usual as well. Modules that merely call such declarations from another module don't need the plugin.

## Signature / Usage

Apply the plugin in every module that has sources with Lombok annotations.

### Gradle

```kotlin
plugins {
    kotlin("plugin.lombok") version "2.5.0"
    id("io.freefair.lombok") version "9.8.3"
}
```

Lombok configuration file (path relative to the module directory):

```kotlin
kotlinLombok {
    lombokConfigurationFile(file("lombok.config"))
}
```

### Maven

Add the plugin `lombok` to `compilerPlugins` and the dependency `kotlin-maven-lombok` to `dependencies`. Pass `lombok.config` via `pluginOptions`.

Adapted (not in the official docs): `<scope>provided</scope>` moved from the plugin dependency to the project-level `<dependencies>`.

```xml
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <configuration>
        <compilerPlugins>
            <plugin>lombok</plugin>
        </compilerPlugins>
        <pluginOptions>
            <option>lombok:config=${project.basedir}/lombok.config</option>
        </pluginOptions>
    </configuration>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-lombok</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <version>1.18.42</version>
        </dependency>
    </dependencies>
</plugin>

<!-- project-level dependencies (not inside kotlin-maven-plugin) -->
<dependencies>
    <dependency>
        <groupId>org.projectlombok</groupId>
        <artifactId>lombok</artifactId>
        <version>1.18.42</version>
        <scope>provided</scope>
    </dependency>
</dependencies>
```

### Command-line compiler

The plugin JAR is in the binary distribution of the Kotlin compiler:

```bash
-Xplugin="${KOTLIN_HOME}/lib/lombok-compiler-plugin.jar"
```

To use a `lombok.config`, replace `<PATH_TO_CONFIG_FILE>`:

```bash
# The plugin option format is: "-P plugin:<plugin id>:<key>=<value>". 
# Options can be repeated.

-P plugin:org.jetbrains.kotlin.lombok:config=<PATH_TO_CONFIG_FILE>
```

### Configure Lombok

The plugin reads the `lombok.config` file and uses it to make the declarations that Lombok generates for Java code available to Kotlin code. It supports the configuration keys that affect these declarations, as well as the keys that report the usage of Lombok annotations. For example, `lombok.fieldDefaults.defaultPrivate` makes every field without an explicit visibility modifier `private`:

```none
lombok.fieldDefaults.defaultPrivate = true
```

With this key, Kotlin code uses the generated accessors (for example the setter of `id`) instead of accessing the field directly.

### Use Lombok annotations on Kotlin classes

The plugin also processes Lombok annotations applied to Kotlin classes. Lombok generates some declarations as static members in Java; since Kotlin has no static members, the plugin generates them in the companion object of the annotated class. If the class already contains a nested class named `Companion`, the plugin can't generate the companion object and the compiler reports a warning.

#### Loggers

The logger annotations from the `lombok.extern` package (`@Slf4j`, `@Log`, `@CommonsLog`, `@Flogger`, `@JBossLog`, `@Log4j`, `@Log4j2`, `@XSlf4j`) generate a logger property in the companion object. The plugin names the logger after the annotated class, not after its companion object:

```kotlin
import lombok.extern.slf4j.Slf4j

@Slf4j
class Message {
    fun send() {
        // Uses the logger named after the Message class
        log.info("Sending a message")
    }
}
```

To use another name, set the `topic` argument:

```kotlin
import lombok.extern.java.Log

@Log(topic = "messages")
class Message
```

- The logger annotations accept the `access` argument (see Access levels).
- A property with the same name as the generated logger produces a compiler warning. The annotations can't be applied to a companion object.
- `lombok.log.fieldName` sets the name of the generated property. `lombok.log.fieldIsStatic` defines where it is generated: with the default `true` it belongs to the companion object, with `false` it becomes a property of the class itself.

#### Constructors

`@NoArgsConstructor` generates a constructor without parameters. With the `staticName` argument, the plugin also generates a factory function with this name in the companion object:

```kotlin
import lombok.NoArgsConstructor

@NoArgsConstructor(force = true)
class Message(val id: Int, val text: String)

@NoArgsConstructor(staticName = "make", force = true)
class Note(val id: Int, val text: String)

fun main() {
    // Calls the generated constructor
    val message = Message()

    // Calls the generated factory function
    val note = Note.make()
}
```

`force = true` lets the generated constructor leave the properties without a value: the plugin assigns default JVM values (`0` for numbers, `false` for `Boolean`, `null` for references). Property initializers and `init` blocks don't run, so a non-nullable property can hold `null` after the constructor returns. `@NoArgsConstructor` also accepts the `access` argument.

It can't be applied in these cases:

- On an interface: no effect, the plugin generates nothing and the compiler reports a warning.
- On a value class or an inner class: compiler error.
- On a class that already declares a constructor without parameters, or when `staticName` clashes with a function in the class or its companion object.
- On a class whose superclass has no constructor without parameters: compiler error.

The keys `lombok.noArgsConstructor.flagUsage` and `lombok.anyConstructor.flagUsage` make the compiler report a warning or an error for every usage of the constructor annotations, depending on the key value.

#### String representations

`@ToString` generates a `toString()` that returns the class name with the names and values of its properties:

```kotlin
import lombok.ToString

@ToString
class Message(val id: Int, val text: String)

fun main() {
    println(Message(1, "Hello"))
    // Message(id=1, text=Hello)
}
```

- Only properties that have a backing field are used; a property with only a custom getter is skipped.
- As in Lombok for Java, array-typed properties are printed by content, including nested arrays.
- Choose properties with `@ToString.Include` or `@ToString.Exclude`. Properties whose names start with `$` are skipped unless marked `@ToString.Include`, or unless `onlyExplicitlyIncluded` is `true`. In these cases `@ToString.Exclude` is redundant and the compiler reports a warning.
- `@ToString` can't be applied to a class whose superclass declares `toString()` as `final` (compiler error).

#### Equals and hash codes

The `hashCode()` generated for `@EqualsAndHashCode` follows the same algorithm as Lombok in Java. A `null` property contributes a dedicated constant to the hash code, so instances with a `null` property don't share a hash code with instances whose property has a hash code of `0` (for example `Int` equal to `0`).

Array-typed properties are compared by content, which makes the annotation useful on a data class (whose `equals()` compares arrays by reference).

Like Lombok in Java, the plugin generates `canEqual()` next to `equals()` and `hashCode()` for every annotated class that a subclass can extend or that already has a supertype (`open`, `abstract`, `sealed`, or a supertype other than `Any`). The generated `equals()` calls `canEqual()` on the other instance, so the comparison gives the same result in both directions:

```kotlin
import lombok.EqualsAndHashCode

@EqualsAndHashCode
open class Message(val id: Int)

@EqualsAndHashCode(callSuper = true)
class TextMessage(id: Int, val text: String) : Message(id)

fun main() {
    val message = Message(1)
    val textMessage = TextMessage(1, "Hello")

    println(message == textMessage) // false
    println(textMessage == message) // false
}
```

- `callSuper = true` makes the generated functions take the superclass into account. Without an explicit `callSuper` on a class with a supertype other than `Any`, the compiler reports a warning; on a class without such a supertype, `callSuper = true` is an error.
- Choose properties with `@EqualsAndHashCode.Include` or `@EqualsAndHashCode.Exclude`. Properties whose names start with `$` are skipped unless marked `Include`, or unless `onlyExplicitlyIncluded` is `true`; `Exclude` is then redundant and produces a warning.
- Can't be applied (no effect, warning) on an enum class, or on a named or companion object. Compiler error on a class whose superclass declares `equals()` or `hashCode()` as `final`.
- If the class already declares `equals()` or `hashCode()`, the compiler reports an error and generates neither function (Lombok in Java reports a warning). To write them yourself, remove the annotation.

#### Access levels

Annotations such as `@Log` and `@NoArgsConstructor` accept an access level. On Kotlin classes, `AccessLevel.PROTECTED` maps to Kotlin's `protected`, so the generated declaration is visible only inside the annotated class and its subclasses:

In Java, `AccessLevel.PROTECTED` also allows same-package access; the plugin keeps this behavior for declarations generated for Java classes. Kotlin has no package-private visibility, so `AccessLevel.MODULE` and `AccessLevel.PACKAGE` aren't supported on Kotlin classes: the compiler reports the `UNSUPPORTED_ACCESS_LEVEL` error.

#### Multiple annotations

Several Lombok annotations can be applied to one Kotlin class (for example `@Log` and `@NoArgsConstructor(staticName = ...)`); the plugin generates a single companion object containing all generated declarations.

## Options / Props

Supported annotations (Java classes vs Kotlin classes):

| Java | Kotlin |
| --- | --- |
| `@EqualsAndHashCode` | `@EqualsAndHashCode` |
| `@ToString` | `@ToString` |
| `@NoArgsConstructor`, `@RequiredArgsConstructor`, `@AllArgsConstructor` | `@NoArgsConstructor` |
| `@Slf4j`, `@Log`, and other annotations from the `lombok.extern` package | `@Slf4j`, `@Log`, and other annotations from the `lombok.extern` package |
| `@Data` | `@Data` |
| `@Getter`, `@Setter` | not supported |
| `@Builder`, `@SuperBuilder` | not supported |
| `@Accessors` (`lombok.experimental`) | not supported |
| `@With` | not supported |
| `@Value` | not supported |

Plugin options and `lombok.config` keys:

| Name | Applies to | Description |
| --- | --- | --- |
| `kotlinLombok { lombokConfigurationFile(...) }` | Gradle | Path to `lombok.config`, relative to the module directory |
| `lombok:config=<path>` | Maven `pluginOptions` | Path to `lombok.config` |
| `-P plugin:org.jetbrains.kotlin.lombok:config=<path>` | kotlinc | Path to `lombok.config` |
| `lombok.fieldDefaults.defaultPrivate` | Java classes | Fields without a visibility modifier become `private` |
| `lombok.log.fieldName` | Kotlin classes | Name of the generated logger property |
| `lombok.log.fieldIsStatic` | Kotlin classes | `true` (default): in the companion object; `false`: property of the class |
| `lombok.noArgsConstructor.flagUsage`, `lombok.anyConstructor.flagUsage` | Kotlin classes | Warning or error for every usage of the constructor annotations |

## Notes

- Source: https://kotlinlang.org/docs/lombok.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10)
- The Gradle `io.freefair.lombok` plugin version is the official page's `%lombokVersion%` macro, rendered as 9.8.3 from `docs/v.list` of the same commit (the 2026-11-14 pin showed 9.5.0).
- Kotlin 2.5.0 improved Lombok support for Kotlin classes: several Lombok annotations per class, `AccessLevel.PROTECTED` mapped to `protected` (`MODULE` and `PACKAGE` are compiler errors), a Java-compatible `@EqualsAndHashCode` with `canEqual()` and distinct `null` hashing, and `lombok.fieldDefaults.defaultPrivate` support.
- The official page is marked Alpha.
- If you apply an annotation that the plugin supports only on Java classes to a Kotlin class, the compiler reports a warning and the plugin generates no declarations for it.
- The official Maven example sets `<scope>provided</scope>` on the Lombok dependency inside `kotlin-maven-plugin` `<dependencies>`; Maven only accepts compile/runtime/system for plugin dependencies, so `provided` is declared in the project-level `<dependencies>` here instead.

### Using with kapt

kapt disables javac annotation processing by default. To run Lombok along with kapt, set `kapt { keepJavacAnnotationProcessors = true }` in `build.gradle(.kts)`, or in Maven launch Lombok through `maven-compiler-plugin` `annotationProcessorPaths`. It works correctly if annotation processors don't depend on code generated by Lombok.

## Related

- [kapt](./kapt.md)
- [compiler-plugins-overview](./compiler-plugins-overview.md)
