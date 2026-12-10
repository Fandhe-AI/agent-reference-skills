---
source: https://kotlinlang.org/docs/ksp-kapt-migration.html
---

# Migrate from kapt to KSP

Migrate annotation processors from kapt to KSP. kapt translates Kotlin to Java stubs and runs processors on them (expensive, slows builds, loses Kotlin-specific features); KSP analyzes Kotlin source directly.

## Signature / Usage

Project-level `build.gradle.kts`:

```kotlin
// build.gradle.kts

plugins {
    id("com.google.devtools.ksp") version "2.3.15" apply false
}
```

Module that uses the processor:

```kotlin
// build.gradle.kts

plugins {
    id("com.google.devtools.ksp")
}

dependencies {
    implementation("com.google.dagger:dagger:2.48")

    // Replaces kapt("com.google.dagger:dagger-compiler:2.48")
    ksp("com.google.dagger:dagger-compiler:2.48")
}
```

After migrating all processors, remove the kapt plugin:

```kotlin
// build.gradle.kts

plugins {
    // Remove the kapt plugin declaration:
    id("org.jetbrains.kotlin.kapt")
}
```

## Notes

- Source: https://kotlinlang.org/docs/ksp-kapt-migration.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). Changed versus the previous pin 2f28ab9 / 2026-11-14: the KSP plugin version renders as 2.3.15, snippets carry file-name comments and reworded "Replaces kapt(...)" / "Remove the kapt plugin declaration" comments; otherwise wording only.

- Check first whether your processors support KSP (see the supported libraries list in `ksp-overview`, or the library docs).
- KSP and kapt can run alongside each other, so you can migrate in stages, one library or module at a time.
- For most libraries replacing `kapt` with `ksp` is enough; check each library's documentation for additional changes.
- Delete leftover kapt configuration, such as the `kapt {}` block, after removing the plugin.
- Android-specific KSP / Room / Hilt settings are in android-build-gradle, android-data and android-architecture.

## Related

- [kapt](./kapt.md)
- [ksp-overview](./ksp-overview.md)
- [ksp-quickstart](./ksp-quickstart.md)
