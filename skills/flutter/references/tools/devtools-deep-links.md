---
source: https://docs.flutter.dev/tools/devtools/deep-links
---

# Validate deep links

The DevTools **Deep Links** view validates your Flutter project's Android App Links and iOS universal links. It flags domain and manifest configuration issues and generates `assetlinks.json` and `apple-app-site-association` files when they're missing or incomplete.

## Signature / Usage

Prerequisites: configure the app and web domain first (app links for Android, universal links for iOS). You don't need to connect DevTools to a running app. Validating Android App Links requires the Android SDK; validating iOS universal links requires macOS with Xcode.

1. Launch DevTools from VS Code, Android Studio/IntelliJ, or the command line (`dart devtools`).
2. Select the **Deep Links** tab.
3. Choose the project: a connected running app is detected and loaded automatically; from an IDE workspace, pick it in the project-root dropdown and select **Validate deep links**; otherwise enter **Path to Flutter project** and select **Validate deep links**. Loading typically takes about a minute.

If DevTools displays **No iOS or Android build options found**, verify the platform build setup from a terminal:

```console
$ flutter analyze --android --list-build-variants <path-to-app>
$ flutter analyze --ios --list-build-options <path-to-app>
```

## Options / Props

Build configuration dropdowns (changing one reloads platform settings and re-runs validation):

| Dropdown | Selects |
|----------|---------|
| **Android Variant** | Gradle build variant (defaults to a `release` variant when available) |
| **iOS Configuration** | Xcode build configuration (defaults to `Release` when available) |
| **iOS Target** | Xcode target (defaults to `Runner` when available) |

Tabs of the **All deep links** table:

| Tab | Content |
|-----|---------|
| **Domain view** | Deep links grouped by domain, with number of paths, schemes, platforms and validation status |
| **Path view** | Grouped by path; iOS paths excluded in the AASA file appear with a `NOT ` prefix |
| **Single URL view** | Every individual domain-and-path pair across Android and iOS |

Summary notification cards with **Fix domain** / **Fix path** jump to the first failing item. Selecting a row opens split-screen details with **Web check** and **App check**.

### Android App Links

- **Web check** > **Digital assets link file**: detects a SHA-256 signing fingerprint in Google Play Console (or paste a local one into **Local fingerprint**, press Enter, then **Recheck all**); checks that `https://<domain>/.well-known/assetlinks.json` exists, declares `package_name` under `android_app` and includes a matching `sha256_cert_fingerprints`; checks `Content-Type: application/json`, HTTPS without redirects and an `android:host` without a scheme. The JSON and hosting panels appear once a Play Console or local fingerprint is available.
- **App check** (Path view / Single URL view): the `<intent-filter>` needs `android:autoVerify="true"`, `android.intent.action.VIEW` and the `DEFAULT` and `BROWSABLE` categories; DevTools also checks the `flutter_deeplinking_enabled` metadata. Each path must start with `/` or equal `.*`.

### iOS universal links

DevTools reads associated domains, bundle ID and team ID from the selected configuration and target. **Web check** > **Apple-App-Site-Association file** checks that the AASA file is served over HTTPS with no redirects, includes `<team-id>.<bundle-id>`, and matches Apple's schema. If the file is missing, DevTools generates a template.

In **Domain view**, **App check** flags **Domain missing** when a domain hosts a verification file for a platform whose project settings don't declare it.

### Common errors

After editing project files or publishing an updated verification file, select **Recheck all**.

| Platform | DevTools message | How to fix |
|----------|------------------|------------|
| Android | `no fingerprint detected locally or on PDC` | Upload a build to Google Play Console, or paste a local SHA-256 fingerprint (`keytool -list -v -keystore <path>`) into **Local fingerprint**. |
| Android | `Digital Asset Links JSON file does not exist` | Publish the generated file at `https://<domain>/.well-known/assetlinks.json`. |
| Android | `Package name not found` / `Fingerprint validation failed` | Match `package_name` to `applicationId` and add the Play App Signing and local fingerprints. |
| Android | `JSON content type incorrect` | Return `Content-Type: application/json`. |
| Android & iOS | `HTTPS accessibility check failed` / `Domain non-redirect check failed` | Serve over HTTPS with `200` and no redirects. |
| Android | `Host attribute is not formed properly` | Remove `http://` or `https://` from `android:host`. |
| Android | `Activity is missing the deep linking enabled flag` | Add `flutter_deeplinking_enabled` = `true` metadata inside `<activity>`. Required before Flutter 3.27; optional on 3.27+. Leave it `false` and ignore the check if you opted out for a third-party plugin. |
| Android | `Intent filter is missing autoVerify` / `action` / `default` / `browsable` tag | Add the missing attributes and tags to the existing `<intent-filter>`, keeping your `<data>` tags. |
| Android | `Path format` | Each path pattern starts with `/` or equals `.*`. |
| iOS | `Apple-App-Site-Association file does not exist` | Publish the generated file, without a `.json` extension, at `https://<domain>/.well-known/apple-app-site-association`. |
| iOS | `App identifier not found` | Add `<team-id>.<bundle-id>` to `applinks.details[].appIDs`. |
| iOS | `Apple-App-Site-Association file format is incorrect` | Expand the sub-checks and align keys and types with Apple's Associated Domains documentation. |
| Android & iOS | `Domain missing` | Add the domain to `AndroidManifest.xml` or Xcode **Associated Domains** to support both platforms. |

## Notes

- The "DevTools 2.60.0 release notes" page says deep links are only validated when connected to a Flutter app (https://docs.flutter.dev/tools/devtools/release-notes/release-notes-2.60.0), while the current deep links page says no connection is needed (https://docs.flutter.dev/tools/devtools/deep-links).
- The `dart devtools` command is described on https://docs.flutter.dev/tools/devtools/cli.
- The validator supports Android (introduced in Flutter 3.19) and iOS (expanded in Flutter 3.27).
- This validates deep link configuration for Flutter apps; routing libraries (react-router, tanstack-router) and Jetpack Navigation (android-navigation) are separate skills.
- Source: https://docs.flutter.dev/tools/devtools/deep-links (flutter/website `b3fb139`, fetched 2026-12-23).

## Related

- [Flutter and Dart DevTools](./devtools.md)
- [DevTools 2.60.0 release notes](./devtools-release-notes.md)
- [Deep linking](../interaction-navigation/deep-linking.md)
