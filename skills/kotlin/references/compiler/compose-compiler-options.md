---
source: https://kotlinlang.org/docs/compose-compiler-options.html
---

# Compose compiler options DSL

The Compose compiler Gradle plugin offers a DSL for compiler options, configured in the `composeCompiler {}` block of the module's `build.gradle.kts`.

## Signature / Usage

Adapted (not in the official docs): the official example uses `ComposeFeatureFlag.PausableComposition` and `ComposeFeatureFlag.OptimizeNonSkippingGroups`, which are errors in Kotlin 2.5.0; `<FlagName>` is a placeholder for a flag listed in the `ComposeFeatureFlag` API reference.

```kotlin
composeCompiler {
    includeSourceInformation = true

    featureFlags = setOf(
        ComposeFeatureFlag.<FlagName>.disabled(),
        ComposeFeatureFlag.<OtherFlagName>
    )
}
```

Enable a flag that is disabled by default by adding it to the set; disable a flag that is enabled by default with `disabled()`:

Adapted (not in the official docs): placeholders replace the flags that are errors in Kotlin 2.5.0.

```kotlin
featureFlags = setOf(ComposeFeatureFlag.<FlagName>)
featureFlags = setOf(ComposeFeatureFlag.<FlagName>.disabled())
```

Configuring the Compose compiler directly:

```
-P plugin:androidx.compose.compiler.plugins.kotlin:featureFlag=<flag name>
```

## Options / Props

| Kind | Description |
| --- | --- |
| General compiler settings | Can be enabled or disabled per project (e.g. `includeSourceInformation`). Listed in the Compose compiler Gradle plugin API reference (`ComposeCompilerGradlePluginExtension`). |
| Feature flags (`featureFlags`) | New and experimental features that should eventually become part of the baseline. Organized in a separate set to minimize top-level property changes. Supported flags are listed in the API reference (`ComposeFeatureFlag`). |

## Notes

- Source: https://kotlinlang.org/docs/compose-compiler-options.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10).
- Source inconsistency: the official example still shows `ComposeFeatureFlag.PausableComposition` and `ComposeFeatureFlag.OptimizeNonSkippingGroups`, but the Kotlin 2.4.x compatibility guide (https://kotlinlang.org/docs/compatibility-guide-24.html, which also records the 2.5.0 follow-up) lists both as deprecated in 2.4.0 and raised to errors in 2.5.0 (features enabled by default); the examples above use placeholders for that reason. `StrongSkipping` and `IntrinsicRemember` flags were removed in 2.5.0.
- The Gradle plugin provides defaults for several options that were only specified manually before Kotlin 2.0. If you set any of them with `freeCompilerArgs`, Gradle reports a duplicate options error.
- This page covers compiler plugin configuration only. Compose UI APIs (Composable, Modifier, remember) are in android-compose-ui.

## Related

- [compose-compiler-migration-guide](./compose-compiler-migration-guide.md)
