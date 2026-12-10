---
source: https://kotlinlang.org/docs/build-tools-api.html
---

# Build tools API

The Build tools API (BTA) is a single entry point that build systems implement to integrate with the Kotlin compiler (incremental compilation, compiler plugins, daemons, Multiplatform) without deep integration with compiler internals. It supports Kotlin/JVM, Kotlin/JS, and Kotlin/Wasm; Kotlin/Native is not supported.

## Signature / Usage

Use a different compiler version than the one KGP uses (requires opt-in). For a Kotlin/JVM project, set `compilerVersion` in `build.gradle.kts`:

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("jvm") version "2.5.0"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

kotlin {
    jvmToolchain(17)
    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set("2.4.21") // different version than 2.5.0
}
```

For Kotlin/JS or Kotlin/Wasm targets, set `compilerVersion` and `coreLibrariesVersion` to the same version (`coreLibrariesVersion` does not override dependencies with explicitly declared versions, such as in a version catalog):

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("multiplatform") version "2.5.0"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

// Keep the compiler and core libraries on the same version
val kotlinCompilerVersion = "2.4.21"

kotlin {
    js {
        browser()
    }

    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set(kotlinCompilerVersion) // different version
                                               // than 2.5.0

    // Aligns kotlin-stdlib and dependencies declared with kotlin()
    coreLibrariesVersion = kotlinCompilerVersion

    sourceSets {
        commonTest.dependencies {
            // coreLibrariesVersion sets the version for kotlin("test")
            implementation(kotlin("test"))
        }
    }
}
```

Align compiler plugin dependencies with a different compiler version (the official example still pins `2.4.20` / `2.3.21`):

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("jvm") version "2.4.20"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

kotlin {
    jvmToolchain(17)
    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set("2.3.21") // different version 
                                  // than 2.4.20
}

@OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
configurations
    .matching { it.name.startsWith("kotlinCompilerPluginClasspath") }
    .configureEach {
        resolutionStrategy.eachDependency {
            // Aligns each dependency with the Kotlin compiler version
            if (requested.group == "org.jetbrains.kotlin") {
                useVersion(kotlin.compilerVersion.get())
            }
        }
    }
```

## Options / Props

`gradle.properties` entries:

| Name | Description |
| --- | --- |
| `kotlin.js.runViaBuildToolsApi` | Kotlin/JS compilation through the BTA (opt-in in Kotlin 2.4.20; default since 2.5.0, set `false` to disable) |
| `kotlin.wasm.runViaBuildToolsApi` | Kotlin/Wasm compilation through the BTA (opt-in in 2.4.20; default since 2.5.0) |
| `kotlin.metadata.runViaBuildToolsApi` | Kotlin metadata compilation through the BTA (opt-in in 2.4.20; default since 2.5.0) |
| `kotlin.compiler.execution.strategy=in-process` | With the BTA, the "in-process" strategy supports incremental compilation |

## Notes

- Stability: Beta for Kotlin/JVM, Alpha for Kotlin/JS and Kotlin/Wasm. Using the BTA requires `@OptIn(ExperimentalBuildToolsApi::class)`. Proposal: KEEP `build-tools-api`; implementation status in YouTrack KT-76255; KGP feedback in KT-56574.
- The Kotlin Gradle plugin uses the BTA by default when compiling Kotlin/JVM, Kotlin/JS, Kotlin metadata and Kotlin/Wasm (JS, metadata and Wasm became default in 2.5.0). In 2.5.0 compiler caches also persist for the whole build session (5-10% faster on the Ktor benchmark, slightly more memory).
- Supported compiler versions: the three previous Kotlin release lines plus one release line forward. Example from the source: with KGP 2.4.0 the supported lines are 2.1.x, 2.2.x, 2.3.x, 2.4.x and 2.5.x.
- Limitation: using different compiler versions together with compiler plugins may lead to Kotlin compiler exceptions; align the plugin classpath versions separately (last example above). The Kotlin team plans to address this.
- Source: https://kotlinlang.org/docs/build-tools-api.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). The first two examples use the 2.5.0 values from the official page; the plugin-alignment example is verbatim with its older pinned versions.
- Maven: the BTA enables `kotlin-maven-plugin` to support the Kotlin daemon (the default execution strategy); `kotlin-maven-plugin` uses the BTA by default, nothing to configure. Incremental compilation stabilization (KT-77086) is planned.

## Related

- [Kotlin daemon](./kotlin-daemon.md)
- [Compilation and caches](./gradle-compilation-and-caches.md)
- [Maven](./maven.md)
