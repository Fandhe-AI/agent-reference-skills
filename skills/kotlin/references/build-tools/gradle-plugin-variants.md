---
source: https://kotlinlang.org/docs/gradle-plugin-variants.html
---

# Support for Gradle plugin variants

Gradle 7.0 introduced plugins with variants. The Kotlin team ships different Kotlin Gradle plugin (KGP) variants per Gradle version: the `main` variant supports base Kotlin compilation on the oldest supported Gradle, and each later variant implements features of its Gradle release.

## Signature / Usage

Check the variant in use by running with `--info` and finding a line starting with `Using Kotlin Gradle plugin`, for example `Using Kotlin Gradle plugin main variant`.

```kotlin
configurations.register("customConfiguration") {
    attributes {
        attribute(
            Usage.USAGE_ATTRIBUTE,
            project.objects.named(Usage::class.java, Usage.JAVA_RUNTIME)
        )
        attribute(
            Category.CATEGORY_ATTRIBUTE,
            project.objects.named(Category::class.java, Category.LIBRARY)
        )
        // If you want to depend on a specific KGP variant:
        attribute(
            GradlePluginApiVersion.GRADLE_PLUGIN_API_VERSION_ATTRIBUTE,
            project.objects.named("7.0")
        )
    }
}
```

### Variants

| Variant | Gradle versions |
| --- | --- |
| `main` | 8.14–9.5 |
| `gradle96` | 9.6–9.8 |

## Notes

- Source: https://kotlinlang.org/docs/gradle-plugin-variants.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). With Kotlin 2.5.0 the minimum supported Gradle is 8.14, so the older variants (`gradle80` through `gradle813`) are no longer listed.
- Gradle cannot select a KGP variant in a custom configuration (expected). When a custom configuration depends on `org.jetbrains.kotlin:kotlin-gradle-plugin:2.5.0`, add the attributes shown above, otherwise resolution fails with `Cannot choose between the following variants of org.jetbrains.kotlin:kotlin-gradle-plugin:...`.
- Known Gradle issues with variant selection: `ResolutionStrategy` in `pluginManagement` does not work for multivariant plugins (gradle/gradle#20545); plugin variants are ignored when a plugin is added as the `buildSrc` common dependency (gradle/gradle#20847).
- The official page's Kotlin tab uses the Groovy-style `Usage.class` / `Category.class`; corrected to `Usage::class.java` / `Category::class.java` for Kotlin DSL.
- More variants will be added in future Kotlin releases.
- The `7.0` value of `GradlePluginApiVersion` is the official example kept verbatim. It is the Gradle plugin API level (the minimum for plugin variants, see Gradle 7.0 above), not the minimum Gradle for KGP 2.5.0 (8.14). In the published `kotlin-gradle-plugin-2.5.0.module` (Maven Central, checked 2026-12-10) the `main` variants carry no `org.gradle.plugin.api-version` attribute and only the `gradle96*` variants carry `9.6`, so requesting `7.0` resolves to `main`; to select the `gradle96` variant instead, request `9.6`.

## Related

- [Configure a Gradle project](./gradle-configure-project.md)
- [Gradle](./gradle.md)
