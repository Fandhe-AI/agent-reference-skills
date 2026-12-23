---
source: https://kotlinlang.org/docs/whatsnew25.html
---

# What's new in Kotlin 2.5.0

Kotlin 2.5.0 (released December 2, 2026) is a language release: Kotlin/Wasm is Stable, name-based destructuring (`only-syntax` mode), the unused return value checker and improved compile-time constants are Stable, companion extensions / blocks and full value classes arrive as Experimental, and Swift export reaches Beta.

## Signature / Usage

```kotlin
// Companion extensions and blocks (Experimental, -Xcompanion-blocks-and-extensions)
// Declares UnitX as a companion extension
companion val Vector.UnitX get() = Vector(1.0, 0.0)

data class Vector(val x: Double, val y: Double) {
    companion {
        // Declares Zero in a companion block
        val Zero: Vector get() = Vector(0.0, 0.0)
    }
}

fun main() {
    println(Vector.UnitX)
    // Vector(x=1.0, y=0.0)

    println(Vector.Zero)
    // Vector(x=0.0, y=0.0)
}
```

### Highlights

| Area | Change |
| --- | --- |
| Language | Stable: improved compile-time constants, `@IntroducedAt`, unused return value checker (default `check` mode), name-based destructuring in `only-syntax` mode. Experimental: companion extensions / blocks, full value classes, strict equality for structural classes |
| Standard library | `kotlin.math.TAU` (Stable); `Boolean.onTrue()` / `onFalse()` / `ifOrNull()` and `CodePoint` (`kotlin.text.unicode`) (Experimental); `KCallable.container` (Stable) |
| Kotlin/JVM | Java 28 support |
| Kotlin Multiplatform | SwiftPM import in Beta; new compilation scheme and `.kar` publication format (Experimental); incremental compilation of common JVM code (Experimental) |
| Kotlin/Native | Xcode 27, Swift export in Beta with a new `export { swift {} }` DSL |
| Kotlin/Wasm | Stable; webpack-free browser mode and browser testing DSL (Experimental) |
| Kotlin/JS | `es2020` target, new npm dependency DSL, Node.js 24.22.1 default, new TypeScript generation schema |
| Gradle / BTA | Gradle 8.14 through 9.8.1, minimum AGP 8.8.2, Kotlin settings plugin, BTA default for JS / Wasm / metadata |
| Compiler | Cross-module inlining during klib compilation by default, compiler reference index, kapt direct stub generation (Experimental), Lombok improvements |

### Language

- Stable since 2.5.0: [compile-time constants](../classes-objects/properties.md), `@IntroducedAt` (version-based overloads for optional parameters), the [unused return value checker](../functions/unused-return-value-checker.md) (enabled in `check` mode by default), and [name-based destructuring](../basics/destructuring-declarations.md) in `only-syntax` mode (`val (x, y)` stays position-based; `(val x, val y)` is name-based).
- Companion extensions and blocks (Experimental): the `companion` modifier on a top-level extension, and `companion {}` blocks in a class / interface that need no `@JvmStatic`. Opt in with `-Xcompanion-blocks-and-extensions` (or `-Xcompanion-blocks` for blocks only).
- Full value classes (Experimental, `-Xfull-value-classes`): `value class Complex(val real: Double, val imaginary: Double)` generates `equals()` / `hashCode()` / `toString()` but no `componentN()` (use name-based destructuring) and no `copy()`. `sealed value class` can be abstract with `init` logic; `value object` declares a value class with no properties.
- Strict equality for structural classes (data classes, data objects, final value classes, enums): `-Xstrict-equality-for-structural-classes` reports `==` / `!=` comparisons that are always `false` / `true`.

```kotlin
value class Complex(val real: Double, val imaginary: Double)

sealed interface UserResponse
value class UserFound(val user: User) : UserResponse
value object UserUnknown : UserResponse
```

### Standard library and JVM

- `kotlin.math.TAU` is a `Double` compile-time constant equal to `2 * PI`.
- `Boolean.onTrue { }` / `Boolean.onFalse { }` run the block and return the original `Boolean`; `ifOrNull(condition) { }` returns the block result or `null`. Experimental: `@OptIn(ExperimentalStdlibApi::class)`.
- `CodePoint` inline value class and related APIs in `kotlin.text.unicode`. Experimental: `@OptIn(ExperimentalUnicodeApi::class)`. Text APIs keep UTF-16 code-unit offsets for positions.
- `KCallable.container` returns the declaring `KClass` for class / interface / object members, the file class for top-level declarations, and `null` for local functions and local delegated properties.

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val tags = mutableSetOf("kotlin", "jvm")
    val added = tags.add("wasm").onTrue { println("Tag added") }
    val message = ifOrNull("wasm" in tags) { "Wasm tag is available" }
    println("$added $message")
}
```

### Kotlin Multiplatform and Kotlin/Native

- SwiftPM import (adding Swift package dependencies to a KMP project) is Beta.
- New experimental compilation scheme: the compiler handles common source sets consistently with the IDE, so common code cannot resolve to platform-specific declarations.
- New publication format (Experimental, library authors only): platform artifacts other than JVM / Android are published as one `.kar` archive (ZIP + XZ). Consuming such artifacts is already supported everywhere.
- Experimental incremental compilation of common code for JVM / Android targets: `kotlin.jvm.enableIncrementalCompilationOfCommonSources=true`.
- Xcode 27.0 supported. `watchosArm32` deprecation raised to error; the compiler now errors on `macosX64`, `tvosX64`, `watchosX64`. macOS on Intel chips (x86_64) is no longer a supported host for the Kotlin/Native compiler: build Apple targets on an Apple silicon (ARM64) macOS host, or stay on earlier Kotlin versions.
- Swift export is Beta. New DSL: `swiftExport {}` becomes `export { swift {} }`; `flattenPackage` becomes `rootPackage`; declared dependencies are exported automatically (no `export()`); per-dependency overrides move to `xcodeIntegration { configure(dep) {} }`; the `freeCompilerArgs` configure block is removed. Swift package generation: `export.swift.swiftPackageIntegration` (not yet usable in projects that import Swift packages; planned for 2.5.20, KT-90005).

```kotlin
kotlin {
    publishing {
        publicationFormat.set(KotlinPublicationFormat.KOTLIN_ARCHIVE)
    }

    export {
        swift {
            moduleName = "Shared"
            rootPackage = "com.example.sandbox"
            xcodeIntegration {
                configure(libs.utils) {
                    moduleName = "Utils"
                    rootPackage = "com.example.utils"
                }
            }
        }
    }
}
```

### Kotlin/Wasm and Kotlin/JS

- Kotlin/Wasm is Stable. Not covered by the stabilization: JavaScript interop, the WebAssembly Component Model, `@WasmImport` / `@WasmExport`.
- Suspend lambdas share classes (3%-4% smaller binaries on average).
- `browser(bundler = KotlinBrowserBundler.NONE)` (Experimental, `@OptIn(ExperimentalWasmDsl::class)`) builds on ES modules and import maps without webpack; webpack stays the default.
- Browser testing DSL (`test {}` inside `browser {}`, `chromium()` / `firefox()` / `webkit()`, `@OptIn(ExperimentalJsTestDsl::class)`) now covers `wasmJs`; it cannot be combined with `testTask { useKarma { } }` in one target.
- Kotlin/JS: `target.set("es2020")`; npm DSL `npm()` / `npmDev()` / `npmOptional()` / `npmPeer()` in a source set's `dependencies {}` (deprecated: `devNpm()`, `optionalNpm()`, `peerNpm()`, and npm dependencies in Gradle configurations); default Node.js version 24.22.1 (`kotlin.defaultNodeJsVersion`); Node.js toolchain provisioning (Experimental) via the `org.jetbrains.kotlin.ecosystem` settings plugin and `toolchainManagement { nodeJs { toolchainService { } } }`.
- New TypeScript generation schema (on by default; opt out with `kotlin.js.generateRichTypeScriptDeclarations=false`): `@JsExport` on type aliases, `-Xexport-kdoc` (Experimental), `-Xdts-use-unknown-instead-any` (Experimental), and a warning `IMPLEMENTING_SUSPEND_FUNCTION_INTERFACE` for classes implementing suspend function interfaces.
- Casts to definitely non-nullable types (`T & Any`) now throw `NullPointerException` on `null` (was `ClassCastException`). `-Xinteger-division-check` (Experimental) makes integer division by zero throw `ArithmeticException`.

```kotlin
kotlin {
    sourceSets {
        jsMain.dependencies {
            npm("lodash", "^4.17.21")
            npmDev("webpack-bundle-analyzer", "^4.10.2")
        }
    }
    js {
        compilerOptions {
            target.set("es2020")
        }
    }
}
```

### Gradle, build tools API and compiler

- Gradle 8.14 through 9.8.1; minimum AGP is 8.8.2.
- Kotlin settings plugin `org.jetbrains.kotlin.ecosystem` (initially only the Node.js toolchain service).
- `returnValueCheckerMode` / `returnValueCheckerModeForTests` Gradle DSL properties (Experimental, `@OptIn(ExperimentalKotlinGradlePluginApi::class)`); the tests property defaults to the main value.
- The BTA is the default for Kotlin/JS, Kotlin/Wasm and Kotlin metadata (opt out: `kotlin.js.runViaBuildToolsApi=false`, `kotlin.wasm.runViaBuildToolsApi=false`, `kotlin.metadata.runViaBuildToolsApi=false`). Compiler caches persist for the whole build session (5-10% faster on Ktor, more memory; raise the Kotlin daemon heap if needed).
- Cross-module function inlining during klib compilation is the default; disable with `-Xklib-ir-inliner=disabled`.
- The Gradle / Maven plugins generate the compiler reference index (CRI) for Kotlin/JVM by default, except on CI; control with `kotlin.compiler.generateCompilerRefIndex`. Maven also needs incremental compilation.
- Type inference generates fewer constraints (may change inferred types / overloads in edge cases); restore the old behavior with `-XXLanguage:-EliminateSecondKindIncorporation`.
- Lombok plugin: several annotations per Kotlin class, `AccessLevel.PROTECTED` maps to `protected` (`MODULE` / `PACKAGE` are errors), Java-compatible `@EqualsAndHashCode` (`canEqual()`, distinct null hashing), `lombok.fieldDefaults.defaultPrivate`.
- kapt: `stubGenerationScheme = KaptStubGenerationScheme.DIRECT` (Maven `<stubGenerationScheme>direct</stubGenerationScheme>`, CLI `-Kapt-stub-generation-scheme=direct`) writes Java stubs directly (Experimental; JCTree stays the default).

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi
import org.jetbrains.kotlin.gradle.dsl.ReturnValueCheckerMode

@OptIn(ExperimentalKotlinGradlePluginApi::class)
kotlin {
    returnValueCheckerMode = ReturnValueCheckerMode.Full
    returnValueCheckerModeForTests = ReturnValueCheckerMode.Disabled
}
```

## Notes

- Source: https://kotlinlang.org/docs/whatsnew25.html (`JetBrains/kotlin-web-site` commit `a0c743f34a7408bb00adfbd40f390d728e17ba93`, `docs/topics/whatsnew/whatsnew25.md`, retrieved 2026-12-23). Kotlin 2.5.0 is the latest non-prerelease tag (`v2.5.0`, 2026-12-02).
- Breaking changes and deprecations (full list: `compatibility-guide-25.md`):
  - The compiler reports an error when run on a JDK older than 17 (step toward making JDK 17 the minimum). `-Xallow-pre-17-runtime-jdk` bypasses it and is removed in Kotlin 2.5.20.
  - `-language-version=2.0` and `-language-version=2.1` are no longer supported.
  - Direct integration with the Android Gradle plugin is deprecated for every AGP version: with `kotlin-android` move to AGP 9.0+ built-in Kotlin support; in KMP rename `androidTarget` to `android` and migrate library modules to Google's plugin for Android targets.
  - Kotlin/Native prebuilt archives use the naming `kotlin-native-prebuilt-<version>-<platform>` on GitHub Releases and Maven Central (the only naming from Kotlin 2.6.0).
  - The Kotlin/Native compiler no longer supports macOS on Intel chips (x86_64) as a host; use a macOS host on Apple silicon (ARM64), or stay on earlier Kotlin versions.
  - Android NDK targets (`androidNativeArm32` / `androidNativeArm64` / `androidNativeX86` / `androidNativeX64`) are deprecated.
  - Kotlin/Wasm: a separate `COMPANION_OBJECT_IN_EXTERNAL_INTERFACE` error replaces `NESTED_CLASS_IN_EXTERNAL_INTERFACE` for companion objects in external interfaces.
  - The compiler no longer consumes klibs produced by compilers older than 1.6.0 (ABI 1.5.0 and earlier).
- The page lists Experimental items (companion blocks, full value classes, `CodePoint`, `.kar` publication, Node.js toolchain, `-Xexport-kdoc`, kapt `DIRECT`) as pre-stable; check `components-stability.md` before relying on them.

## Related

- [Compatibility guide for Kotlin 2.5.x](./compatibility-guide-25.md)
- [What's new in Kotlin 2.4.20](./whatsnew2420.md)
- [What's new in Kotlin 2.4.0](./whatsnew24.md)
- [Stability of Kotlin components](./components-stability.md)
- [Kotlin release process](./releases.md)
- [Destructuring declarations](../basics/destructuring-declarations.md)
- [Unused return value checker](../functions/unused-return-value-checker.md)
