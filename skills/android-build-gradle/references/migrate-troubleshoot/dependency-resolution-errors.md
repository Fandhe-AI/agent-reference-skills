# Debug Dependency Resolution Errors

Duplicate class errors and classpath version conflicts that occur when direct and transitive dependencies collide, plus how to inspect the dependency tree and exclude transitive dependencies.

## Signature / Usage

```kotlin
dependencies {
    implementation(libs.some.library) {
        exclude(group = "com.example.imgtools", module = "native")
    }
}
```

Exclude a transitive dependency from the unit test classpaths:

```kotlin
import com.android.build.api.variant.HasUnitTest

androidComponents {
  onVariants(selector().all()) { variant ->
    val testComponent = (variant as HasUnitTest).unitTest
    testComponent?.compileConfiguration?.exclude(group = "com.example.library", module = "library")
    testComponent?.runtimeConfiguration?.exclude(group = "com.example.library", module = "library")
  }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `exclude(group, module)` | dependency configuration block | — | Excludes a transitive dependency from a specific `implementation`/`api` declaration. |
| `api` (vs `implementation`) | dependency configuration | — | In a library module, declaring a dependency as `api` propagates its version transitively to consuming apps, helping resolve classpath version mismatches. |

## Notes

- **Duplicate class error**: `Program type already present com.example.MyClass` — caused by a binary dependency that bundles a library your app also declares directly, or by having both a local and a remote binary dependency on the same library. Fix by removing the duplicate direct dependency or one of the conflicting binary dependencies.
- **Classpath version conflict**: each classpath is resolved separately, so the compile and runtime classpaths can resolve different versions of a library. AGP 3.3.0 through 8.13.2 attempt to fix certain downstream conflicts by constraining the compile classpath to be consistent with the runtime classpath; set `android.dependency.useConstraints=true` in `gradle.properties` to reenable that behavior.
- `exclude` is useful to verify that removing a transitive dependency solves a problem, but is not recommended as a long-term fix: it must be repeated on every declaration, and a typo silently does nothing. For a durable fix, fix the upstream library or apply a `ComponentMetadataRule`.
- A test configuration extends `implementation`, so excluding on a single declaration might not remove a dependency from tests; exclude it from the variant's test component configurations (`HasUnitTest`) through `androidComponents.onVariants`.
- To keep classpaths consistent within a module, use `Configuration.shouldResolveConsistentlyWith`; across modules, a platform built with the Gradle `java-platform` plugin is the better choice.
- Inspect the dependency tree via **View > Tool Windows > Gradle > AppName > Tasks > android > androidDependencies** (double-click to run), which prints per-configuration trees (e.g. `debugRuntimeClasspath`).
- To find which dependency brings in a duplicate class, use **Navigate > Class**, check "Include non-project items", and search for the class name from the error message.
- Source: https://developer.android.com/build/dependency-resolution-errors (fetched 2026-12-23; page last updated 2026-12-02 UTC).

## Related

- [Manifest Merger Conflicts](./manifest-merger-conflicts.md)
