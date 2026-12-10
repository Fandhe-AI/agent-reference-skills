---
source: https://kotlinlang.org/docs/ksp-multiplatform.html
---

# KSP with Kotlin Multiplatform

How to use KSP in a Kotlin Multiplatform project: declare processors per target with `add("ksp<Target>", <processor>)`. An example multiplatform project is in the KSP repository (`examples/multiplatform`).

## Signature / Usage

```kotlin
dependencies {
  add("ksp<Target>", <processor>)
}
```

```kotlin
add("kspJvm", project(":local-processor"))
add("kspJvm", "androidx.room3:room3-compiler:3.0.3")
```

Same processor in multiple targets (loop):

```kotlin
dependencies {
    kotlin.targets.filter { it.name.startsWith("ios") }.forEach { target ->
        add(
            "ksp${target.name.replaceFirstChar { it.uppercaseChar() }}",
            project(":test-processor")
        )
    }
}
```

Test compilations:

```kotlin
add("kspJvmTest", project(":test-processor"))
add("kspJsTest", project(":test-processor"))
add("kspIosX64Test", project(":test-processor"))
add("kspAndroidHostTest", project(":test-processor"))
add("kspAndroidDeviceTest", project(":test-processor"))
```

List the KSP configurations of a module:

```bash
./gradlew :<your-module-name>:dependencies | grep ksp
```

## Options / Props

| Name | Description |
| --- | --- |
| `<Target>` | Name of one of the targets used in the multiplatform project, with the first letter capitalized (for `iosArm64`, use `kspIosArm64`) |
| `<processor>` | The processor dependency: a module in the project with processor logic (`project(":local-processor")`) or an external processor such as Room (`"androidx.room3:room3-compiler:3.0.3"`) |

## Notes

- Source: https://kotlinlang.org/docs/ksp-multiplatform.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). Changed versus the previous pin 2f28ab9 / 2026-11-14: the page now starts with adding the KSP plugin (`kotlin("multiplatform")` 2.5.0, KSP 2.3.15), the catch-all `ksp(...)` is a build error since KSP 2.3.12, Room examples use `androidx.room3:room3-compiler:3.0.3`, snippets are wrapped in `dependencies {}`, and a See also pointer to the command-line main class was added.

- Since KSP 2.3.12, the catch-all `ksp(...)` configuration causes a build error in multiplatform projects (earlier versions report it as deprecated); configure each target explicitly to avoid running processors where they aren't needed.
- Multiple processors can be added to one target (`add("kspAndroid", project(":test-processor"))` and `add("kspAndroid", "androidx.room3:room3-compiler:3.0.3")`).
- Kotlin creates a separate compilation per target and source set (`main`, `test`). KSP creates a symbol processing task for each Kotlin compilation task that has one or more configured KSP processors; compilations without KSP configuration get no KSP task. In the example project (6 targets: JVM, JS, LinuxX64, AndroidNativeX64, AndroidNativeArm64, MingwX64) there are at least 12 compilation tasks and 10 symbol processing tasks.
- KSP configuration names are derived from the multiplatform source sets (Android host and device tests from the source set names).

## Related

- [ksp-overview](./ksp-overview.md)
- [ksp-quickstart](./ksp-quickstart.md)
