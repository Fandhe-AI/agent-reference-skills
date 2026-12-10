---
source: https://docs.flutter.dev/release/breaking-changes/android-build-tool-minimum-versions
---

# Raised minimum Android build tool versions

Flutter 3.50 requires Android Gradle Plugin (AGP) 9.1.1, Gradle 9.3.1, and Kotlin Gradle Plugin (KGP) 2.4.10 (when applied) or later to build for Android. AGP 10 isn't supported.

## Signature / Usage

Set the AGP version in the `plugins {}` block of `android/settings.gradle.kts` (or `android/settings.gradle`):

```kotlin
plugins {
    id("dev.flutter.flutter-plugin-loader") version "1.0.0"
    // Minimum in 3.50 is 9.1.1; 9.3.1 clears warnings (requires Gradle 9.5.0+).
    id("com.android.application") version "9.3.1" apply false
    // ...
}
```

Set `distributionUrl` in `android/gradle/wrapper/gradle-wrapper.properties`:

```properties
# Minimum in 3.50 is 9.3.1; AGP 9.3.1 requires Gradle 9.5.0 or later.
distributionUrl=https\://services.gradle.org/distributions/gradle-9.5.0-all.zip
```

With `android.builtInKotlin=false`, set the KGP version (skip this when built-in Kotlin is active):

```kotlin
plugins {
    // ...
    // Minimum when applied is 2.4.10; 2.4.20 clears warnings.
    id("org.jetbrains.kotlin.android") version "2.4.20" apply false
}
```

For Gradle builds that bypass the Flutter tool (`./gradlew`, opening `android/` in Android Studio, `flutter build aar`, add-to-app host builds), confirm that `android/gradle.properties` sets both properties:

```properties
# Keep legacy KGP and DSL compatibility until your app and plugins migrate.
android.builtInKotlin=false
android.newDsl=false
```

## Options / Props

| Dependency | Flutter 3.47 minimum | Flutter 3.50 minimum | Warns below (3.50) | Template default (3.50) |
| :--- | :--- | :--- | :--- | :--- |
| Android Gradle Plugin (AGP) | 8.11.1 | **9.1.1** | 9.3.1 | 9.3.1 |
| Gradle | 8.14.0 | **9.3.1** | 9.5.0 | 9.5.0 |
| Kotlin Gradle Plugin (KGP, when applied) | 2.2.20 | **2.4.10** | 2.4.20 | 2.4.20 |
| Java (JDK) | 17 | 17 | 17 | — |

## Notes

- Builds configured below the minimums, or with AGP 10 or later, fail dependency validation with an error naming the required version. The error suggests the unsupported flag `--android-skip-build-dependency-validation` to bypass the check.
- Neither `flutter upgrade` nor `flutter build` updates tool versions in an app's `android/` directory. Unmodified apps created with Flutter 3.44 or 3.47 use AGP versions below 9.1.1 and fail validation until updated. Standalone Flutter modules regenerate `.android/` when you run `flutter pub get`.
- KGP validation: Flutter skips the KGP check when built-in Kotlin (`android.builtInKotlin=true`) is active. With `android.builtInKotlin=false`, the Flutter Gradle Plugin depends on KGP 2.4.10, so Gradle dependency resolution upgrades lower versions in `settings.gradle(.kts)` `plugins {}` (such as 2.4.0) to 2.4.10 with a warning; only a strict KGP version constraint below 2.4.10 fails validation.
- Update order: AGP 9.3.1 requires Gradle 9.5.0 or later (AGP 9.1.1 works with Gradle 9.3.1 or later); Gradle 9 requires Java 17 or later (use `flutter config --jdk-dir=JDK_DIR` if Flutter uses an older JDK). Check the JDK with `flutter doctor -v` (the `Java version` line under Android toolchain).
- Reasons for the raise: requiring AGP 9 gives the Flutter Gradle Plugin the public AGP 9 APIs on every build, and AGP 9.1.1 and later support `compileSdk` 37 (Android 17).
- Plugin authors: consuming apps set the toolchain versions. Test the plugin's `example/` app with AGP 9.3.1 and Gradle 9.5.0 (or at least AGP 9.1.1 and Gradle 9.3.1), with both `android.builtInKotlin=false` and `true` in `example/android/gradle.properties`.
- `flutter create` writes `android.builtInKotlin=false` and `android.newDsl=false` to new projects. If either property is missing, the Flutter tool adds it on the next `flutter run` or `flutter build` (including IDE runs through the Flutter plugin); Gradle-only builds don't add it. For add-to-app, set the same properties in `<host-app-project>/gradle.properties`.
- Applying KGP is deprecated on AGP 9, and Flutter logs a warning when an app or plugin applies it (flutter/flutter issue 184837); `android.newDsl=true` by default in templates is tracked in issue 180137.
- Timeline: in stable release 3.50.
- Distance: Flutter-side version requirements only; AGP, Gradle and KGP themselves are covered by android-build-gradle.
- Source: https://docs.flutter.dev/release/breaking-changes/android-build-tool-minimum-versions (flutter/website `0a81940`, fetched 2026-12-10). Snippets are verbatim; the page content is condensed.

## Related

- [Flutter Gradle Plugin uses the Android Gradle Plugin Variant API](./flutter-gradle-plugin-variant-api.md)
- [Migrating Flutter Android projects to built-in Kotlin](./migrate-to-built-in-kotlin.md)
- [Built-in Kotlin migration for app developers](./built-in-kotlin-app-developers.md)
- [Built-in Kotlin migration for plugin authors](./built-in-kotlin-plugin-authors.md)
- [Breaking changes and migration guides](./breaking-changes.md)
