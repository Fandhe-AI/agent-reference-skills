# Migrate to Built-in Kotlin

AGP 9.0+ integrates the Kotlin compiler directly into the Android Gradle plugin, enabled by default, so the separate `org.jetbrains.kotlin.android` plugin is no longer required to compile Kotlin sources.

## Signature / Usage

```kotlin
// Module-level build.gradle.kts — REMOVE this plugin, AGP compiles Kotlin natively
plugins {
    // id("org.jetbrains.kotlin.android") // no longer needed
}

// Migrate android.kotlinOptions{} to kotlin.compilerOptions{}
kotlin {
    compilerOptions {
        languageVersion = org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_0
        // jvmTarget defaults to android.compileOptions.targetCompatibility; optional
    }
}

// Selectively disable built-in Kotlin for modules with no Kotlin sources
android {
    enableKotlin = false
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `android.enableKotlin` | boolean (DSL) | `true` | Disables built-in Kotlin compilation for a module with no Kotlin sources, saving a small amount of build time and skipping the automatic Kotlin stdlib dependency. |
| `android.builtInKotlin` | boolean (`gradle.properties`) | `true` | Project-wide opt-out switch during migration; set to `false` to keep using `org.jetbrains.kotlin.android`. Cannot be set to `false` in AGP 10.0+. |
| `android.newDsl` | boolean (`gradle.properties`) | `true` | Companion opt-out for the new DSL surface (`kotlin.compilerOptions{}`) alongside `android.builtInKotlin`. |
| `kotlin.compilerOptions{}` | DSL block | — | Replaces `android.kotlinOptions{}`; configures `languageVersion`, `jvmTarget`, etc. |
| `com.android.legacy-kapt` | Gradle plugin id | — | Compatibility plugin for modules still using `kotlin-kapt`, which is incompatible with built-in Kotlin (migrate to KSP instead where possible). |

## Notes

- KMP (Kotlin Multiplatform) modules are unaffected by this migration: they still require `org.jetbrains.kotlin.multiplatform` plus `com.android.kotlin.multiplatform.library`, and combining `org.jetbrains.kotlin.multiplatform` with `com.android.library` / `com.android.application` is no longer allowed once built-in Kotlin is enabled.
- `kotlin.sourceSets{}` is not supported with built-in Kotlin; use `android.sourceSets{}` (`kotlin.directories += "path"`) for static source dirs, or the Variant API (`androidComponents.onVariants { variant.sources.kotlin!!.addStaticSourceDirectory(...) }`) for variant-specific/generated sources.
- For large multi-module projects, migrate incrementally: set `android.builtInKotlin=false` in `gradle.properties`, apply the `com.android.built-in-kotlin` plugin to individual modules, migrate each, then remove the opt-out once all modules are done.
- Applying `org.jetbrains.kotlin.android` after built-in Kotlin is active fails with `Cannot add extension with name 'kotlin', as there is an extension already registered with that name.` — remove the plugin rather than trying to coexist.
- Built-in Kotlin requires Kotlin Gradle plugin (KGP) 2.2.10 or higher. AGP 9.0 through 9.5 have a runtime dependency on KGP 2.2.10, which is both the default and the minimum. If the top-level `plugins` block declares another Kotlin Gradle plugin (for example `org.jetbrains.kotlin.plugin.compose`) at 2.2.10 or higher, Gradle aligns KGP to it. If the project doesn't use the Android settings plugin or apply other Kotlin Gradle plugins, and you want a supported KGP version other than AGP's default, declare `org.jetbrains.kotlin:kotlin-gradle-plugin` in the `buildscript` block of the top-level build file (projects using the settings plugin can set `kotlinGradlePluginVersion` from AGP 9.6.0-alpha06, preview).
- AGP 9.6 (preview) raises the default KGP version to 2.5.0 while keeping 2.2.10 as the minimum.
- AGP 9.4 lets you temporarily opt specific modules out of the mandatory new Variant API with `android.newDsl.optOut=:example-lib1` in `gradle.properties`; the new Variant API is mandatory for all projects from AGP 10.
- Source: https://developer.android.com/build/migrate-to-built-in-kotlin (fetched 2026-12-23; page last updated 2026-12-14 UTC).

## Related

- [Migrate from kapt to KSP](./migrate-to-ksp.md)
- [AGP / Gradle Version Compatibility](./agp-gradle-version-compatibility.md)
