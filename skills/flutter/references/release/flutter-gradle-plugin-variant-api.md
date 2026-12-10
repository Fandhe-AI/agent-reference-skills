---
source: https://docs.flutter.dev/release/breaking-changes/flutter-gradle-plugin-variant-api
---

# Flutter Gradle Plugin uses the Android Gradle Plugin Variant API

Starting in Flutter 3.50, the Flutter Gradle Plugin configures Android builds through the AGP Variant API (`androidComponents.onVariants`) instead of the legacy `android.applicationVariants` callbacks. Most projects need no changes.

## Signature / Usage

Compute custom `--split-per-abi` version codes from a base you control, not from `output.versionCode` or `variant.versionCode` (Flutter's plugin runs first, so those already include the ABI offset `abiOffset * 1000 + versionCode`):

```kotlin
import com.android.build.api.variant.FilterConfiguration

val abiCodes = mapOf("armeabi-v7a" to 1, "arm64-v8a" to 2, "x86_64" to 4)

android {
    defaultConfig {
        // Set a DSL versionCode so manifest resolution isn't needed.
        versionCode = flutter.versionCode
    }
}

androidComponents {
    onVariants(selector().all()) { variant ->
        variant.outputs.forEach { output ->
            // Read the ABI filter from AGP's public Variant API.
            val abi = output.filters
                .find { it.filterType == FilterConfiguration.FilterType.ABI }
                ?.identifier
            // Skip non-split builds and universal APK outputs (abi == null).
            val abiOffset = abiCodes[abi] ?: return@forEach
            // Compute from flutter.versionCode instead of output.versionCode.
            output.versionCode.set(abiOffset * 1000 + flutter.versionCode * 10000)
        }
    }
}
```

Set a base `versionCode` so `--split-per-abi` builds can offset each ABI (required from Flutter 3.50.1):

```kotlin
  android {
      defaultConfig {
-         // Omitted versionCode, or relied on a ${vc} manifest placeholder.
+         // Set a base versionCode so Flutter offsets each ABI APK.
+         versionCode = flutter.versionCode
          versionName = flutter.versionName
      }
  }
```

Verify per-ABI version codes (expected 1042, 2042, 4042 for build number 42):

```bash
flutter build apk --split-per-abi --build-number 42
apkanalyzer manifest version-code build/app/outputs/flutter-apk/app-arm64-v8a-release.apk
```

Keep a single version code across split APKs (only outside Google Play), on the command line or persistently in `android/gradle.properties`:

```bash
flutter build apk --split-per-abi -P force-version-code-ignoring-abi=true
```

```properties
# Keep a single versionCode across --split-per-abi outputs.
force-version-code-ignoring-abi=true
```

Rename built APKs with a `Copy` task wired to `SingleArtifact.APK` (Variant API has no `outputFileName`):

```kotlin
import com.android.build.api.artifact.SingleArtifact

androidComponents {
    onVariants(selector().all()) { variant ->
        val variantName = variant.name.replaceFirstChar { it.uppercase() }
        val copyApks = tasks.register<Copy>("copy${variantName}RenamedApks") {
            // Read the built APK directory from AGP's Variant API.
            from(variant.artifacts.get(SingleArtifact.APK))
            include("*.apk")
            into(layout.buildDirectory.dir("renamed-apk/${variant.name}"))
            rename { it.replace("app-", "myapp-${flutter.versionName}-") }
        }
        // Run the copy task whenever this variant is assembled.
        tasks.matching { it.name == "assemble$variantName" }.configureEach {
            dependsOn(copyApks)
        }
    }
}
```

Match Flutter's lazily registered tasks without casting to `Copy`:

```kotlin
- tasks.named("copyFlutterAssetsDebug", Copy::class) {
+ // Match lazily without casting CopyFlutterAssetsTask to Copy.
+ tasks.matching { it.name == "copyFlutterAssetsDebug" }.configureEach {
      // Custom task configuration.
  }
```

Plugins: replace `android.libraryVariants` with `androidComponents.onVariants`:

```kotlin
androidComponents {
    // Configure library variants through AGP's public Variant API.
    onVariants(selector().all()) { variant ->
        // Custom per-variant plugin configuration.
    }
}
```

## Options / Props

3.50.0 regressions fixed in Flutter 3.50.1 (upgrade straight to 3.50.1 or later):

| 3.50.0 regression | Symptom | Issue |
| :--- | :--- | :--- |
| Plugin build-type failure | Setting `applicationIdSuffix`, `isShrinkResources`, `buildConfigField`, or `resValue` on `profile` or custom build types broke plugins with `Library projects cannot set applicationIdSuffix` or `Resource shrinker cannot be used for libraries`. | 196412, 196696 |
| Skipped manifest ABI offsets | `flutter build apk --split-per-abi` skipped per-ABI `versionCode` offsets when `android:versionCode` was set only in `src/main/AndroidManifest.xml`. | 196559 |
| Omitted hidden assets | Android builds dropped dot-prefixed asset files (such as `.env`) and underscore-prefixed asset directories. | 196444 |

Which section applies:

| Symptom or script | Action |
| :--- | :--- |
| Custom version codes in variant callbacks, `resolveManifestVersionCode` or `CircularEvaluationException` errors | Compute from `flutter.versionCode`, as above |
| `--split-per-abi` fails with a missing `versionCode` error | Set `versionCode = flutter.versionCode` in `defaultConfig` (or on each product flavor) |
| `outputFileName`, copying APKs, `SingleArtifact.APK` errors | Register a `Copy` task on `SingleArtifact.APK` |
| `UnknownTaskException` / `ClassCastException` on `copyFlutterAssets<Variant>` | Use `tasks.matching { ... }.configureEach` without a `Copy` cast |
| Reading `merge<Variant>Assets/` for `flutter_assets/` (3.50.1+) | Read `SingleArtifact.ASSETS` from the Variant API, or inspect the built APK / AAB |
| Warning about `flutter.hostAppProjectName` (add-to-app) | Remove the property from the host app's `gradle.properties` (and the module's `.android/gradle.properties`) |
| Custom host build types (such as `staging`) | Set `matchingFallbacks += listOf("debug", "release")` with the target mode (`debug`, `profile`, `release`) first |
| `flutter build aar --flavor <name>` | Define the flavor in the Flutter module and every Android plugin it depends on |

## Notes

- Flutter 3.50 still defaults to `android.newDsl=false`, so most existing `applicationVariants` scripts keep running; the main exceptions are scripts that compute custom `--split-per-abi` version codes or look up Flutter's Gradle tasks directly. Standard `flutter run`, APK, app bundle, AAR, and add-to-app builds produce the same outputs at the same paths.
- Prerequisites are the 3.50 minimum versions (Gradle 9.3.1, AGP 9.1.1, KGP 2.4.10 if applied; see the raised-minimums page).
- Version codes: in Flutter 3.47 and earlier, per-ABI offsets were applied with `output.versionCodeOverride`; in 3.50 they are written to `output.versionCode` in `onVariants` (offsets: `armeabi-v7a` 1, `arm64-v8a` 2, `x86_64` 4). Scripts that add to or multiply that value inflate the code, can overflow a 32-bit signed integer (2,147,483,647), and Google Play rejects lower `versionCode` values later. Compare `apkanalyzer manifest version-code` outputs of 3.47 and 3.50 builds with the same `--build-number`.
- From 3.50.1, `--split-per-abi` fails when `android {}` omits `versionCode` and the main manifest (`src/main/AndroidManifest.xml` only; not build-type, flavor, variant, or generated manifests) lacks a positive decimal `android:versionCode`, or when adding the ABI offset overflows. `${vc}` placeholders, `@integer/...` resources and `0x` hex literals are rejected. `force-version-code-ignoring-abi=true` doesn't bypass the manifest check; use it only outside Google Play, which rejects split APKs in one release that share a `versionCode`. Tasks registered via `variant.sources.manifests.addGeneratedManifestFile` that read `output.versionCode` cause a `Circular dependency` error on manifest-only split builds.
- In Groovy build scripts, append `.INSTANCE` to Kotlin object references (for example `SingleArtifact.APK.INSTANCE`).
- Opting in to the new AGP DSL early (`android.newDsl=true` with `android.builtInKotlin=true`) requires that the app and plugins use `androidComponents.onVariants` and that the app and every Android plugin have migrated off `kotlin-android`; keep both properties `false` while any plugin still applies `kotlin-android`.
- Plugin authors: test the example app on AGP 9.1.1 or later with `android.newDsl=true` and `android.builtInKotlin=true`.
- Background: AGP 9 turns on the new DSL by default and deprecates the legacy variant APIs; they and the `android.newDsl=false` opt-out are scheduled for removal in AGP 10. Related tracking issues: flutter/flutter 180137 and 190845.
- Timeline: in stable release 3.50.
- Distance: Flutter-side Gradle behavior only; AGP and Gradle themselves are covered by android-build-gradle.
- Source: https://docs.flutter.dev/release/breaking-changes/flutter-gradle-plugin-variant-api (flutter/website `0a81940`, fetched 2026-12-10). Snippets are verbatim; the page content is condensed (the page's "Technical details" sections are summarized in Notes, and the legacy Groovy examples are omitted).

## Related

- [Raised minimum Android build tool versions](./android-build-tool-minimum-versions.md)
- [Migrating Flutter Android projects to built-in Kotlin](./migrate-to-built-in-kotlin.md)
- [Built-in Kotlin migration for plugin authors](./built-in-kotlin-plugin-authors.md)
- [Breaking changes and migration guides](./breaking-changes.md)
