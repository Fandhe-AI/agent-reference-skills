---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-ios-umbrella-module-placement.html
---

# Umbrella module placement for iOS apps

Where to place the umbrella module that produces the single Kotlin framework linked by an iOS app, and why keeping an umbrella module in each iOS app repository suits multi-team setups.

## Signature / Usage

Recommended setup: each iOS app repository contains a small Gradle project with a single `umbrella` module that declares the published shared libraries and their versions. Xcode runs a Gradle task that builds the framework for the current build configuration and embeds it into the app (direct integration used with only the umbrella module). The official page points to the sample project `kotlin-hands-on/ios-side-umbrella`.

1. In the library repositories, publish each library with its iOS targets (`iosArm64`, `iosSimulatorArm64`).
2. In the iOS app repository, create a Gradle project with an `umbrella` module, commit the Gradle wrapper, and add the repository of the published libraries in `settings.gradle.kts`:

```kotlin
dependencyResolutionManagement {
    repositories {
        mavenCentral()

        // Your internal repository with the published libraries
        maven("https://maven.example.com/releases")
    }
}

rootProject.name = "ios-app"
include(":umbrella")
```

3. Declare the library versions in a version catalog, for example `gradle/libs.versions.toml`:

```toml
[versions]
kotlin = "2.5.0"
feature-a = "1.4.0"
feature-b = "2.0.1"

[libraries]
feature-a = { module = "com.example:feature-a", version.ref = "feature-a" }
feature-b = { module = "com.example:feature-b", version.ref = "feature-b" }

[plugins]
kotlin-multiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
```

4. In `umbrella/build.gradle.kts`, declare the libraries as dependencies and export the ones whose API Swift code uses (`feature-a` is exported, `feature-b` is not). Objective-C export:

```kotlin
plugins {
    alias(libs.plugins.kotlin.multiplatform)
}

kotlin {
    listOf(
        iosArm64(),
        iosSimulatorArm64(),
    ).forEach { iosTarget ->
        iosTarget.binaries.framework {
            // Name of the module imported in Swift code
            baseName = "Shared"
            isStatic = true
            // Only exported libraries are fully available in Swift
            export(libs.feature.a)
        }
    }

    sourceSets {
        commonMain.dependencies {
            // Exported libraries must be api() dependencies
            api(libs.feature.a)
            // Not exported
            implementation(libs.feature.b)
        }
    }
}
```

Adapted (not in the official docs): `reconfigureDependencies()` does not exist in Kotlin Gradle plugin 2.5.0, so the call is replaced with the no-argument `xcodeIntegration()`.

Swift export (Beta):

```kotlin
plugins {
    alias(libs.plugins.kotlin.multiplatform)
}

kotlin {
    iosArm64()
    iosSimulatorArm64()

    export {
        @OptIn(ExperimentalSwiftExportDsl::class)
        swift {
            // Name of the module imported in Swift code
            moduleName = "Shared"

            xcodeIntegration()
        }
    }

    sourceSets {
        commonMain.dependencies {
            // api() dependencies are fully exported to Swift
            api(libs.feature.a)
            // implementation() dependencies are not fully exported
            implementation(libs.feature.b)
        }
    }
}
```

5. Add an empty Kotlin file to the umbrella module, for example `umbrella/src/commonMain/kotlin/Umbrella.kt`; Gradle cannot assemble a framework from a module without source code.
6. Connect the framework to the Xcode project as in [direct-integration](./direct-integration.md); in the run script, specify the root of the Gradle project in `cd` and the umbrella module in `./gradlew`. Objective-C export:

```bash
if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
    echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
    exit 0
fi
cd "$SRCROOT/.."
./gradlew :umbrella:embedAndSignAppleFrameworkForXcode
```

Swift export (Beta):

```bash
if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
    echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
    exit 0
fi
cd "$SRCROOT/.."
./gradlew :umbrella:embedSwiftExportForXcode
```

After that, Swift code can use the API of all exported libraries through `import Shared`.

## Options / Props

Where the umbrella module can be located:

| Umbrella module location | How the iOS app gets the framework | Works best for | Drawbacks |
|--------------------------|------------------------------------|----------------|-----------|
| Monorepo with the apps and the shared code | Built from source as part of the iOS build | Teams that work on the whole codebase together | Often impractical for existing apps already stored in different repositories |
| A repository outside the iOS app (with the shared code or a dedicated umbrella repository) | Published as a prebuilt XCFramework | Teams that want to keep Gradle out of the iOS build and can release all shared libraries together | Every library update still requires a new umbrella framework release and an app-side update; different subsets for different iOS apps require a separate umbrella module and framework release for each app |
| The iOS app repository | Built locally from published Kotlin libraries as part of the iOS build | Several teams that publish independent libraries for one or more iOS apps | The iOS build runs Gradle and links the framework, which adds to iOS build times |

## Notes

- An iOS app should link only one framework produced by Kotlin/Native, to avoid duplicating the Kotlin runtime and its dependencies. A separately published umbrella framework acts as a lock file for the library versions and causes: several steps for every change, batched updates, larger iOS changes, XCFramework distribution costs, and several Kotlin frameworks in one app when a KMP-based SDK is published as an XCFramework.
- Benefits of the umbrella module in the iOS app repository: independent library updates (one version change per update, revertable), smaller iOS changes, no XCFramework distribution (library repositories publish KLIB artifacts that can in most cases be built on any host), faster library CI, faster local debug builds (the debug configuration compiles the active architecture and reuses Kotlin/Native debug caches), different library subsets per app, and consuming KMP-based SDKs as klibs (the consumer's umbrella module must use a Kotlin version compatible with the SDK's klibs).
- Limitations: each iOS build includes building the framework (the first build downloads the Kotlin/Native toolchain and libraries; release builds link an optimized framework, so consider the experimental caches for release binaries); with several iOS apps, apps can end up on different library versions; the iOS app build runs Gradle, so machines and CI agents need to run the committed Gradle wrapper (a JDK manager such as SDKMAN! or mise can provide the Java runtime). Kotlin Toolchain is mentioned as a way to mitigate Gradle issues but is in early development.
- Exporting a dependency disables dead code elimination for it (general Kotlin/Native behavior); export only libraries whose API Swift uses. Exported libraries must be `api()` dependencies.
- Versioning: use semantic versioning and treat Swift-visible API changes as part of the contract; binary compatibility validation checks the Kotlin ABI but not the generated Objective-C / Swift API. Objective-C has no packages, so same-named classes from different libraries are renamed by an algorithm that can change between Kotlin releases; agree on naming rules (for example a prefix per library) or use `@ObjCName`. Swift export (Beta) avoids the flattening by exposing each Kotlin module as a separate Swift module. Update one library per change; the umbrella module resolves a single version of shared dependencies and must be built with a Kotlin version that can read all libraries.
- Multiple iOS apps: each app repository has its own umbrella module. Do not add several umbrella frameworks to one app; for several Swift modules or packages that use Kotlin code, connect a single umbrella framework and share it (see [spm-local-integration](./spm-local-integration.md)).
- Develop against unpublished changes: `publishToMavenLocal` plus `mavenLocal()` and a local version in the catalog, or a composite build with `includeBuild()` in `settings.gradle.kts` (if the included project has the same group and name as the published library, Gradle builds it from source; the machine needs everything that build requires, for example the Android SDK for Android targets). Put these adjustments in a Gradle init script and pass it with `--init-script` only for the Debug configuration. CI: library repositories build, test, and publish; the iOS app repository builds the app as usual with no separate framework step.
- Source inconsistency: the official Swift export (Beta) block uses `xcodeIntegration { reconfigureDependencies() }`; in the Kotlin Gradle plugin at tag v2.5.0 (`ExportExtension.kt`), `SwiftExportXcodeIntegration` declares only `settings` and `configure(dependency, ...)` and no `reconfigureDependencies()`, while `xcodeIntegration()` without arguments exists (checked 2026-12-10). Adapted: the example above uses `xcodeIntegration()`.
- Distinct from apple-swift / apple-distribution (Swift packages, App Store delivery): this page covers where the Kotlin framework is built, not Swift or Xcode distribution.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/development/multiplatform-ios-umbrella-module-placement.md (pinned, fetched 2026-12-10)

## Related

- [Choose an iOS integration method](./integration-overview.md)
- [Direct integration](./direct-integration.md)
- [Remote SwiftPM export](./spm-export.md)
- [Project configuration options](../project-structure/project-configuration.md)
