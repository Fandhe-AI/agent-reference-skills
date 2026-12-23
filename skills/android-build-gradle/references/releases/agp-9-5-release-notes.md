# AGP 9.5 Release Notes

Android Gradle plugin 9.5 is a minor release that includes a variety of new features and improvements.

## Signature / Usage

```properties
# gradle.properties: enable the experimental automated backup and restore testing
android.experimental.testSuiteSupport=true
android.experimental.enableBackupTest=true
```

## Options / Props

| Item | Minimum version | Default version |
|------|-----------------|-----------------|
| Gradle | 9.6.0 | 9.6.0 |
| SDK Build Tools | 36.0.0 | 36.0.0 |
| NDK | N/A | 28.2.13676358 |
| JDK | 17 | 17 |

## Notes

- Compatibility table above: maximum supported API level is 37. Minimums are unchanged from AGP 9.4.
- Automated backup and restore testing (experimental, added in 9.5.0-alpha09): declare a test suite in the `testOptions.backupTests` block; AGP builds and runs JUnit 5 tests that add test data to the app on connected devices, back up and restore it, and check the data is intact. Local, cloud, and device-to-device transfers can be tested and results appear in an HTML test report. Details are in the build-config page for backup tests.
- App memory budgets: AGP 9.5.0 adds support for declaring per-process budgets (inside `<processes>` in the manifest). To compile `<memory-budget>` manifest attributes, set `compileSdk` to API level 37 with `minorApiLevel = 2`.
- Fixed in 9.5.0: #533547933 (test that relocation does not affect task execution), #550220873 (`LibraryExtension.getSourceSets()` `ClassCastException`, a 9.2.0 regression), #548314106 (incomplete `CommonExtension.resourcePrefix` docs), #549199023 (BouncyCastle dependency should use BOM), #549072996 (KMP AndroidX sources not downloaded), #560282299 (`Configuration.setVisible(boolean)` deprecated), #556343682 (`optimization { enable = true }` did not set `isMinifyEnabled` on `ApplicationVariant`), #553121473 (`generateReleaseRFile` warning on JDK 25), #555796808 (`ANDROID_PREFS_ROOT` blocked the build even after removal), #565740572 (Gradle 9.8.0 reported `Configuration.setVisible()` deprecations with AGP 9.4.1), #532206373 (`l8DexDesugarLib` destroyed the obfuscation mapping), and in Lint #546124524 (`SarifReporter` generated invalid JSON).
- Fixed in 9.5.2: #581925548 (fat AARs with multiple nested jars failed to merge Java resources starting in 9.5), #582417470 (`implementation(project(...))` under Isolated Projects), #572377862 (`generate<Variant>ComposePreviewRunfiles` threw at configuration time).
- No public issues are listed as fixed in 9.5.1 or 9.5.3.
- Release status (Google Maven `maven-metadata.xml`, fetched 2026-12-23): 9.5.0 to 9.5.3 are published; the page title reads "Android Gradle plugin 9.5.0 (October 2026)", and the page was last updated 2026-12-22 UTC.
- Source: https://developer.android.com/build/releases/agp-9-5-0-release-notes (fetched 2026-12-23).
- Source: https://developer.android.com/topic/performance/memory/app-memory-budgets (fetched 2026-12-23; page last updated 2026-12-21 UTC).

## Related

- [AGP 9.4 Release Notes](./agp-9-4-release-notes.md)
- [AGP API Deprecations and Removals](./gradle-plugin-api-updates.md)
- [Automated backup and restore tests](../build-config/backup-tests.md)
