---
source: https://kotlinlang.org/docs/multiplatform/multiplatform-project-code-sharing-workflow.html
---

# Code sharing workflow

How apps consume Kotlin Multiplatform shared code during development: as a local dependency built from source, or as a remote dependency published as an artifact, and how to switch between them.

## Signature / Usage

For iOS apps, a local dependency is the direct-integration Xcode run script that builds the framework from the Gradle project:

```bash
if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
    echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
    exit 0
fi
cd "$SRCROOT/.."
./gradlew :umbrella:embedAndSignAppleFrameworkForXcode
```

For Android and desktop JVM apps built with Gradle, include the project with the shared code as a composite build with `includeBuild()`. If the included project has the same group and name as the published artifact, Gradle builds it from source instead of downloading the published version.

## Options / Props

| Workflow | Description | Pros | Cons |
|----------|-------------|------|------|
| Local: source distribution | The app builds the shared code from source as part of its build; no publishing. Default in monorepos, or an addition to the remote workflow for local development | Android and iOS members can both edit the shared code (shared responsibility, less team isolation); no separate versioning and publishing; quicker, since iOS members do not wait for artifacts | Everyone needs a full development environment; managing changes gets harder as shared code and team grow |
| Remote: artifact distribution | The shared code is published (for example to a Maven repository) and consumed like any dependency; apps can mix workflows, for example Android local and iOS remote | App teams need not build or edit shared code, and each app can stay on a version until ready to update | Slower workflow because editing and building shared code involves publishing and versioning; maintenance rests on participating members; library teams must keep shared dependency versions and Kotlin compatible across libraries |

## Notes

- Snippet taken from https://kotlinlang.org/docs/multiplatform/multiplatform-ios-umbrella-module-placement.html (step 6, run script for the umbrella module); the source page itself has no code.
- Cost depends on the platform: Android and desktop JVM apps consume shared code through Kotlin build, and published artifacts usually include sources, so browsing and debugging a remote dependency is simple. iOS apps consume a binary framework, which makes workflows more involved (see ../ios-integration/integration-overview.md).
- Local distribution works best when all team members are ready to edit code in the whole project, ideally with IntelliJ IDEA / Android Studio and Xcode installed. Remote distribution is often used to introduce the technology gradually into existing projects and by teams with two or more repositories.
- Keeping track of versions of consumed libraries: the app's build resolves a single version of each shared dependency (a common platform module, `kotlinx.coroutines`, Ktor); by default Gradle picks the highest requested version, so updating one library can also update a dependency other libraries use. Agree on versions across library teams, for example by publishing a shared version catalog. The Kotlin compiler can consume klibs produced by the same or an earlier Kotlin version but is not guaranteed to read klibs from a later version, and cinterop klibs have no compatibility guarantees between Kotlin versions; build the consuming project (for example the module producing the iOS framework) with the same or a newer Kotlin version than any library, and update Kotlin there first (see Kotlin klib binaries in the Kotlin evolution principles).
- Speed up local development: when apps consume shared code remotely, switch to a local dependency while developing a change and back to the published version on release. For iOS see the "Direct dependency for local development, remote for publishing" section of ../ios-integration/integration-overview.md.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/development/multiplatform-project-code-sharing-workflow.md (pinned, fetched 2026-12-10)

## Related

- [Choosing a configuration for your Kotlin Multiplatform project](./project-configuration.md)
- [Module configurations](./module-configurations.md)
- [Repository configurations](./repository-configurations.md)
- [Choose an iOS integration method](../ios-integration/integration-overview.md)
