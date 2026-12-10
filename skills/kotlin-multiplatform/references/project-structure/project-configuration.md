---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-project-configuration.html
---

# Choosing a configuration for your Kotlin Multiplatform project

Overview of structuring a Kotlin Multiplatform setup: how the iOS app consumes the generated framework, module configurations, repository layout, code-sharing workflow, and umbrella module placement. The source page has no code blocks.

## Signature / Usage

```kotlin
kotlin {
    jvm() // Declares a JVM target
    iosArm64() // Declares a target that corresponds to 64-bit iPhones
}
```

## Options / Props

### Decision axes

| Question | Options |
|----------|---------|
| How does the iOS app consume the framework? | Direct integration, CocoaPods, or Swift Package Manager (SwiftPM); local dependency (Kotlin build interacts with the iOS build) or remote dependency (framework produced then connected through a package manager) |
| Module configuration | Single shared module, or several shared modules plus an umbrella module and umbrella framework |
| Repository configuration | Monorepo; two repositories (Android + shared / iOS); three repositories (Android / iOS / shared); many repositories (Android / iOS / multiple libraries) |
| Code-sharing workflow | Local source distribution, or remote artifact distribution (SwiftPM or CocoaPod) |
| Umbrella module placement | Monorepo, a repository outside the iOS app (prebuilt XCFramework), or the iOS app repository (built locally from published libraries) |

## Notes

- Snippet taken from https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html; the source page itself has no code.
- The page is now an overview that points to detail pages: [module-configurations](./module-configurations.md) (single shared module vs several shared modules with an umbrella module and framework, and why an umbrella framework is needed), [repository-configurations](./repository-configurations.md) (monorepo, two, three, many repositories), [code-sharing-workflow](./code-sharing-workflow.md) (local vs remote dependency, switching for local development, version tracking), and [umbrella-module-placement](../ios-integration/umbrella-module-placement.md) (where the umbrella module lives when several teams publish independent libraries).
- Connecting a module to an iOS app: generate an iOS framework from the shared module and add it as a dependency to the iOS project; either a local dependency (the Kotlin build interacts directly with the iOS build) or a remote dependency (the Kotlin build produces a framework that you connect through a package manager). See [integration-overview](../ios-integration/integration-overview.md).
- Recommended for multi-team setups: place the umbrella module in each iOS app repository, so library updates reach each app separately and each app chooses its own libraries and versions.
- Distance line: SwiftPM / Xcode specifics belong to apple-swift and apple-distribution.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/development/multiplatform-project-configuration.md (pinned, fetched 2026-12-10)

## Related

- [module-configurations.md](./module-configurations.md)
- [repository-configurations.md](./repository-configurations.md)
- [code-sharing-workflow.md](./code-sharing-workflow.md)
- [recommended-structure.md](./recommended-structure.md)
- [share-on-platforms.md](./share-on-platforms.md)
