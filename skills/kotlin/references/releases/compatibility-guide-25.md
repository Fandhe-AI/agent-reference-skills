---
source: https://kotlinlang.org/docs/compatibility-guide-25.html
---

# Compatibility guide for Kotlin 2.5.x

Summary of incompatible changes (source, binary, behavioral) for migrating from Kotlin 2.4 to Kotlin 2.5, including tool-related changes.

## Signature / Usage

Migration snippets quoted from the guide's text (the guide has no complete code examples for these items):

```kotlin
// Class literal of an unbounded reified T is now KClass<T & Any>: specify the expected type
val c: Class<T> = T::class.java
```

```text
-Xallow-pre-17-runtime-jdk
```

### Compatibility kinds

- source: code that compiled without errors or warnings no longer compiles.
- binary: interchanging two binary artifacts leads to loading or linkage errors.
- behavioral: the same program behaves differently before and after the change.

These definitions apply to pure Kotlin only (compatibility from Java is out of scope).

### Language and compiler

| Change | Type | Deprecation cycle |
| --- | --- | --- |
| Variance conflicts are reported in definitely non-nullable (`T & Any`) and flexible (`T!`) types (KTLC-392) | source | 2.5.0 error |
| Conflicting inherited implementations of `toString()` / `equals()` / `hashCode()` (with extension receiver or context parameters) through delegated interfaces are an error; override explicitly (KTLC-415) | source | 2.5.0 error |
| Unsound non-null smart casts after `==` / `===` are disabled: type parameters count as non-nullable only with a non-nullable upper bound, flexible types count as nullable | source | 2.5.0 |
| `REPEATED_ANNOTATION` on expressions that become repeated after `expect` / `actual` annotation resolution | source | 2.5.0 error |
| For an unbounded reified `T`, `T::class` is `KClass<T & Any>` and `.java` is `KClass<T & Any>.java: Class<T>` | source | 2.5.0 |
| Upper bound of an intersection type is preserved after `!!` (more precise inferred types, public signatures can change) | source, binary | 2.5.0 |
| `error` before a local class / function declaration is parsed as a modifier (rich errors proposal) | source | 2.5.0 |
| Constant evaluation to `NaN` always yields the standard `Float.NaN` / `Double.NaN` bit pattern; old behavior via `-Xdo-not-normalize-nan-values-in-const-context` | behavioral | 2.5.0 |
| Implicit use of a type from an inaccessible indirect dependency in a constructor call is an error; add the dependency | source | 2.2.0 warning; 2.5.0 error |
| `UPPER_BOUND_VIOLATED` in `as` / `is` and in type parameter bounds (including `where`) | source | 2.3.0 warning; 2.5.0 error |
| `external` on enum entries and primary constructor properties is an error | source | 2.4.0 warning; 2.5.0 error |
| Conflicting projections in the left-hand side of callable references (for example `Out<in CharSequence>::func`) are an error | source | 2.4.0 warning; 2.5.0 error |
| Deprecations of outer classes are reported in imports (`import my.C.Companion.a`) | source | 2.4.20 warning; 2.5.0 `ERROR` / `HIDDEN` levels are errors |
| Annotations, type arguments, and parentheses on package parts of qualifiers are an error | source | 2.4.20 warning; 2.5.0 error |
| Inline value classes recursive through a type parameter upper bound (`value class V<T : V<T>>(val value: T)`) are an error | source | 2.4.20 warning; 2.5.0 error |
| Deprecation and opt-in errors for companion object access in property delegates (`by C`), augmented assignments (`C += ""`) and callable references (`C::foo`) | source | 2.4.20 warning; 2.5.0 error |
| Drop `-language-version=2.0` | source | 2.3.0 warning; 2.5.0 error |
| Drop `-language-version=2.1` | source | 2.4.0 warning; 2.5.0 error |
| `-language-version=2.2`: deprecation cycle starts | source | 2.5.0 warning |
| Java declarations annotated `@Unmodifiable` / `@UnmodifiableView` use read-only collection types | source | 2.3.20 warning; 2.5.0 error |
| Kotlin/Native: `-generate-worker-test-runner` (`-trw`) deprecated; use the default main-thread runner | behavioral | 2.5.0 warning |
| Kotlin/Native: eager `GlobalData` initialization removed (remove the binary option) | behavioral | 2.3.0 warning; 2.5.0 error |
| Android NDK targets (`androidNativeArm32` / `Arm64` / `X86` / `X64`) deprecated | source | 2.5.0 warning |

### Standard library

| Change | Type | Deprecation cycle |
| --- | --- | --- |
| Equality of ranges and progressions is symmetric (`1..2 == 1..2 step 1` and `1..2 step 1 == 1..2` are both `true`); range `hashCode()` values change | behavioral | 2.5.0 |
| `StringBuilder.append(obj: Any?)` extension is an error; use the `append(value: Any?)` member (drop the named argument) | source | 1.3.70 warning; 2.5.0 error |

### Tools

| Change | Type | Deprecation cycle |
| --- | --- | --- |
| Minimum runtime JDK for the compiler (`kotlinc`, Gradle and Maven compilations) is JDK 17; `-Xallow-pre-17-runtime-jdk` temporarily suppresses the error | source | 2.5.0-Beta1 warning; 2.5.0-Beta2 error; 2.5.20-Beta1 JDK 17 required |
| `kotlin.mpp.freeCompilerArgsForSourceSet.<name>` Gradle property deprecated; use `compilerOptions.freeCompilerArgs` | source | 2.5.0 warning |
| `@ExperimentalWasmDsl` removed from `wasmJs` target declarations | source | 2.5.0 |
| The Kotlin Gradle plugin loaded multiple times fails the build; declare it once with a version and `apply false` in the root project | behavioral | 1.3.30 warning; 2.5.0 error |
| `implementationMetadataConfigurationName` removed | source | 1.8.20 warning; 2.2.0 error; 2.3.0 hidden; 2.5.0 removed |
| `wasm()` target functions removed; use `wasmJs()` | source | 2.0.0 warning; 2.2.0 error; 2.5.0 removed |
| `NodeJsRootExtension` properties removed; use `NodeJsEnvSpec` / `WasmNodeJsEnvSpec` | source | 2.0.0 warning; 2.2.0 error; 2.5.0 removed |
| Binaryen declarations (`inputFileProperty`, `outputFileName`, `outputFileProperty`, `binaryenArgs`) removed; use `BinaryenEnvSpec` | source | 2.0.0 warning; 2.2.0 error; 2.5.0 removed |
| Public `KotlinJsIrTarget` constructor | source | 2.4.20 warning; 2.5.0 error |
| `resolveRootProject()` with the `services: ServiceRegistry` parameter | source | 2.4.0 warning; 2.5.0 error |
| All Kotlin/JVM compilations run through the Build tools API; `kotlin.compiler.runViaBuildToolsApi` has no effect | behavioral | 2.4.0 warning; 2.5.0 removed |
| BTA compiler arguments `contains()` (always `true` since 2.3.20) | source, behavioral | 2.4.0 warning; 2.5.0 error |
| BTA `applyArgumentStrings()` / `applyCommandLineArguments()` reject `-Xenable-incremental-compilation`, `-Xrepl`, `-d`, `-expression` / `-e`, `-include-runtime`, `-Xbuild-file` / `-module` | behavioral | 2.4.0 warning; 2.5.0 error |
| `JvmSnapshotBasedIncrementalCompilationConfiguration.MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION` removed; use `BaseIncrementalCompilationConfiguration.MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION` | source, behavioral | 2.4.0 warning; 2.5.0 removed |
| BTA `applyArgumentStrings()` deprecated (silently resets unspecified values); use `applyCommandLineArguments()` | source | 2.5.0 warning |

## Notes

- Source: https://kotlinlang.org/docs/compatibility-guide-25.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, `docs/topics/compatibility-guides/compatibility-guide-25.md`, retrieved 2026-12-10).
- JDK 17 runtime: Gradle needs `org.gradle.java.home` / `JAVA_HOME` / JDK 17 on `PATH` (`jvmToolchain()` configures only `-jdk-home` and the default `-jvm-target`, not the daemon JDK); Maven needs `JAVA_HOME` or `PATH` (`jdkToolchain` and `maven-toolchains-plugin` do not change the Maven process JDK). The runtime JDK does not change `jvmTarget` or the compilation classpath.
- Migration for the BTA argument restrictions: replace `-Xenable-incremental-compilation` with `JvmCompilationOperation.INCREMENTAL_COMPILATION`, and `-d` with the `destinationDirectory` parameter of `JvmPlatformToolchain.jvmCompilationOperationBuilder()`; the command-line compiler still accepts them, except `-Xrepl`. Corrected from the official docs, which say the corresponding options are all still available: `-Xrepl` was removed in Kotlin 2.5.0 (https://github.com/JetBrains/kotlin/blob/v2.5.0/compiler/arguments/src/org/jetbrains/kotlin/arguments/description/removed/removedCommonCompilerArguments.kt).
- Complete list: see the official page. Language items are condensed to one row each; the official page gives the full rationale per item.

## Related

- [What's new in Kotlin 2.5.0](./whatsnew25.md)
- [Compatibility guide for Kotlin 2.4.x](./compatibility-guide-24.md)
- [Kotlin evolution principles](./kotlin-evolution-principles.md)
- [Gradle compiler options](../build-tools/gradle-compiler-options.md)
