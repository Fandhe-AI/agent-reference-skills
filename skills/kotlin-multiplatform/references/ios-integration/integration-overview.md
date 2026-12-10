---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-ios-integration-overview.html
---

# iOS integration methods

A Kotlin Multiplatform shared module is integrated into an iOS app by generating an iOS framework from the shared module and adding it as a dependency to the iOS project. The framework can be consumed as a local or remote dependency.

## Signature / Usage

```kotlin
// shared/build.gradle.kts
kotlin {
    listOf(
        iosArm64(),
        iosSimulatorArm64()
    ).forEach { iosTarget ->
        iosTarget.binaries.framework {
            baseName = "Shared"

            // Set this property to "true"
            isStatic = true
        }
    }
}
```

## Options / Props

| Method | Scope | Fits when | Details |
|--------|-------|-----------|---------|
| Direct integration | Local | No CocoaPods dependencies in the KMP project; a script in the Xcode build phase makes the Kotlin build part of the iOS build. Applied by default by the Kotlin Multiplatform IDE plugin | [direct-integration.md](./direct-integration.md) |
| SwiftPM integration with a local package | Local | Mono repository with an iOS project that uses Swift packages; no irreplaceable CocoaPods dependencies | [spm-local-integration.md](./spm-local-integration.md), [spm-import.md](./spm-import.md) |
| CocoaPods integration with a local podspec | Local | Mono repository with an iOS project that uses CocoaPods; the KMP project imports CocoaPods dependencies | [cocoapods-overview.md](./cocoapods-overview.md) |
| SwiftPM with XCFrameworks | Remote | Export the XCFramework as a Swift package and/or import remote Swift packages into the KMP project | [spm-export.md](./spm-export.md), [spm-import.md](./spm-import.md) |
| CocoaPods integration with XCFrameworks | Remote | Build XCFrameworks with the Kotlin CocoaPods Gradle plugin and distribute shared parts separately via CocoaPods | See "Build final native binaries" (XCFrameworks) in ../build-test-publish/native-binaries.md |

## Notes

- Choose local integration for full control over the entire codebase and instant updates to final applications when common code changes.
- Choose remote integration to explicitly separate the code base of the final application from the common code base; the shared code is then integrated like a regular third-party dependency.
- For iOS developers, local integration means the iOS app build triggers generation of the iOS framework, so changes to Kotlin Multiplatform code are visible right away; iOS developers need IntelliJ IDEA or Android Studio and basic knowledge of Kotlin and Gradle.
- Remote integration does not significantly change the workflow and build processes for iOS developers. Pros: non-participating iOS team members do not have to code in Kotlin or learn IntelliJ IDEA / Android Studio or Gradle. Cons: debugging shared Kotlin code is difficult on iOS; iOS team members are much less likely to contribute to shared code; when several modules are published as one prebuilt umbrella framework, every change to any module requires a new umbrella release, and batched releases force iOS developers to adopt changes from several modules at once. KMMBridge (a third-party tool from TouchLab, https://touchlab.co/trykmmbridge) simplifies the remote distribution workflow.
- Direct dependency for local development, remote for publishing: many teams adopt remote workflows to keep the iOS workflow unchanged, which makes developing the Kotlin Multiplatform code cumbersome. One solution is an additional local workflow with a direct iOS dependency on the framework generated from the Kotlin Multiplatform module; when a feature is ready, switch back to the remote workflow and publish the shared modules first, then the apps with the updated dependency. Use Swift Package Manager for remote integration and direct integration for local.
- Umbrella frameworks for several shared modules (for example contributed by separate teams): publish the libraries remotely as regular Kotlin artifacts and build the umbrella iOS framework in the iOS app repository; iOS developers do not edit Kotlin code, but the iOS build runs the Gradle task that produces the umbrella framework. See [umbrella-module-placement](./umbrella-module-placement.md); the team-level trade-offs are in [project-configuration](../project-structure/project-configuration.md).
- Snippet quoted from the Swift package import page (framework declaration with `baseName` and `isStatic`); the source overview page itself has no code.
- Distinct from apple-swift (Swift Package Manager itself) and apple-distribution (App Store delivery): this page covers only how a Kotlin framework is wired into an Xcode project.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/development/multiplatform-ios-integration-overview.md (pinned, fetched 2026-12-10)

## Related

- [Direct integration](./direct-integration.md)
- [Umbrella module placement for iOS apps](./umbrella-module-placement.md)
- [Swift package export setup](./spm-export.md)
- [Adding Swift packages as dependencies to KMP modules](./spm-import.md)
- [Using Kotlin from local Swift packages](./spm-local-integration.md)
- [CocoaPods overview and setup](./cocoapods-overview.md)
