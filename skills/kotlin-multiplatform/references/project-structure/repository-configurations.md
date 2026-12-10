---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-project-repository-configurations.html
---

# Repository configurations

Ways to distribute the code of apps and shared modules between repositories: monorepo, two, three, or many repositories, with use cases for each.

## Signature / Usage

In the many-repository configuration, the iOS app repository holds a Gradle project with an umbrella module that resolves the libraries published from the library repositories:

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

## Options / Props

| Configuration | Layout | Versioning and notes |
|---------------|--------|----------------------|
| Monorepo | One repository with the Android app, the iOS app, and the shared module(s) including the umbrella module | Apps and shared module share a version if the repository is under version control. Pros: easy to set up with wizards; iOS developers easily reach the Kotlin Multiplatform code. Cons: iOS developers must set up unfamiliar tools; often does not work for existing apps already in different repositories |
| Two repositories: Android + shared / iOS | The Kotlin Multiplatform repository contains the Android app and the shared module (including the umbrella module); the Xcode project holds the iOS app | The apps can be versioned separately; the shared module is versioned along with the Android app |
| Three repositories: Android / iOS / shared | Separate repositories for the Android app, the iOS app, and the shared code (feature modules and the umbrella module for iOS) | Each project is versioned separately; the Kotlin Multiplatform modules must also be versioned and published for the Android or JVM platforms (publish feature modules independently, or only the umbrella module) |
| Many repositories: Android / iOS / multiple libraries | Several Kotlin Multiplatform library repositories, each versioned and published separately (including the iOS `.klib` artifacts) | Each library must also be versioned and published for the Android or JVM platforms; the apps and each library can be versioned separately |

## Notes

- Snippet taken from https://kotlinlang.org/docs/multiplatform/multiplatform-ios-umbrella-module-placement.html (step 2 of the umbrella module setup); the source page itself has no code.
- When existing Android and iOS apps are already in different repositories, add the Kotlin Multiplatform part to an Android repository or a separate repository instead of merging them.
- Three repositories: publishing Android artifacts separately adds complexity for Android developers compared with modules that are part of the Android project. When Android and iOS teams consume the same versioned artifacts they operate in version parity, which avoids the impression that the shared code is owned by Android developers; for large projects that already publish versioned internal Kotlin and Swift packages, publishing the shared Kotlin artifacts becomes part of the existing workflow.
- Many repositories: if several iOS apps use different subsets of the libraries, each app needs its own umbrella module. The recommended approach is to place it in the iOS app repository: it contains no feature code, lists the libraries and their versions, and builds the iOS framework locally as part of the iOS build, so each library can be updated separately and each app can receive its own set of libraries. Alternatively each app can have an additional repository with an umbrella module that publishes a prebuilt umbrella framework; every library update then requires changes in two repositories, which tends to batch updates and increases coordination between teams.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/development/multiplatform-project-repository-configurations.md (pinned, fetched 2026-12-10)

## Related

- [Choosing a configuration for your Kotlin Multiplatform project](./project-configuration.md)
- [Module configurations](./module-configurations.md)
- [Code sharing workflow](./code-sharing-workflow.md)
- [Umbrella module placement for iOS apps](../ios-integration/umbrella-module-placement.md)
