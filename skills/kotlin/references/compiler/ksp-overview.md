---
source: https://kotlinlang.org/docs/ksp-overview.html
---

# Kotlin Symbol Processing API

Kotlin Symbol Processing (KSP) is a source code generation framework for Kotlin. Processors (symbol processors) inspect static information about source code and generate new code, most commonly based on annotations.

## Signature / Usage

Entry point and processing interfaces:

```kotlin
interface SymbolProcessorProvider {
    fun create(environment: SymbolProcessorEnvironment): SymbolProcessor
}

interface SymbolProcessor {
    fun process(resolver: Resolver): List<KSAnnotated>
    fun finish() {}
    fun onError() {}
}
```

## Options / Props

Requirements of KSP 2.3.15:

| Dependency | Supported versions |
| --- | --- |
| Kotlin Gradle plugin (KGP) | 2.3.20-2.4.x |
| Android Gradle plugin (AGP) | 8.13.0 or later |
| Gradle | 8.13 or later. For Android projects, also check the AGP and Gradle compatibility table (developer.android.com/build/releases/about-agp#updating-gradle). |
| JDK | 17 or later |

Supported libraries (status):

| Library | Status |
| --- | --- |
| Room 2.x, Moshi, RxHttp, Kotshi, Lyricist, Lich SavedState, gRPC Dekorator, EasyAdapter, Glide, Micronaut, Epoxy, Paris, Auto Dagger, SealedX, Ktorfit, Mockative, Kotest, Dagger, Hilt, DeepLinkDispatch | Officially supported |
| Room 3.x | Officially supported, KSP required |
| Motif | Alpha |
| Auto Factory | Not yet supported |
| Koin Annotations | KSP processor is deprecated in favor of the Koin Compiler Plugin (insert-koin.io/docs/setup/annotations-ksp/) |

## Notes

- Source: https://kotlinlang.org/docs/ksp-overview.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). Changed versus the previous pin 2f28ab9 / 2026-11-14: the official page now renders kspVersion 2.3.15 / kotlinVersion 2.5.0; the table lists Room 2.x and 3.x separately, Dagger, Hilt and DeepLinkDispatch are officially supported, and Koin Annotations is deprecated in favor of the Koin Compiler Plugin.
- Source inconsistency: the table above says KSP 2.3.15 supports KGP `2.3.20-2.4.x`, while the same official docs render `kotlinVersion` 2.5.0 with KSP 2.3.15 in the quickstart (`compiler/ksp-quickstart.md`). The table is kept verbatim; treat the KGP range as not yet updated for 2.5 on the official page.
- KSP hides compiler changes behind a well-defined API, so processors need less maintenance; trade-off: KSP-based processors can't examine expressions or statements, and can't modify source code. KSP models declarations and type information, not function bodies.
- Compilation flow: KSP loads and runs the processors; processors analyze the source code and its dependencies through symbols and types and generate new files (source files, resources) but cannot modify existing files; the Kotlin compiler then compiles the original source together with the generated code.
- Typical use cases: dependency injection (Dagger), serialization (Moshi), database management (Room).
- Distinction from kapt: use KSP for Gradle projects whose processors support KSP and for writing your own processors (see `kapt`).
- This page covers the KSP API in general. Android-specific KSP / Room / Hilt configuration is in android-build-gradle, android-data and android-architecture.

## Related

- [ksp-quickstart](./ksp-quickstart.md)
- [ksp-kotlin-model](./ksp-kotlin-model.md)
- [ksp-reference](./ksp-reference.md)
- [ksp-incremental](./ksp-incremental.md)
- [ksp-multi-round](./ksp-multi-round.md)
- [ksp-multiplatform](./ksp-multiplatform.md)
- [ksp-command-line](./ksp-command-line.md)
- [ksp-kapt-migration](./ksp-kapt-migration.md)
- [kapt](./kapt.md)
