---
source: https://docs.flutter.dev/cookbook/navigation/set-up-app-links
---

# Set Up App Links for Android

Open a screen of a Flutter app from a verified `https` URL with `go_router`, an `autoVerify` intent filter and a hosted `assetlinks.json`.

Add the dependencies:

```console
$ flutter pub add go_router material_ui
```

`lib/main.dart`:

```dart
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

void main() => runApp(MaterialApp.router(routerConfig: router));

/// Handles `/` and `/details`.
final GoRouter router = GoRouter(
  routes: [
    GoRoute(
      path: '/',
      builder: (_, _) =>
          Scaffold(appBar: AppBar(title: const Text('Home Screen'))),
      routes: [
        GoRoute(
          path: 'details',
          builder: (_, _) =>
              Scaffold(appBar: AppBar(title: const Text('Details Screen'))),
        ),
      ],
    ),
  ],
);
```

Add inside the `.MainActivity` `<activity>` tag of `android/app/src/main/AndroidManifest.xml`, replacing `example.com` with your domain (without `http://` or `https://`):

```xml
<intent-filter android:autoVerify="true">
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data android:scheme="http" android:host="example.com" />
    <data android:scheme="https" />
</intent-filter>
```

Flutter versions earlier than 3.27 only, opt in inside `<activity>`:

```xml
<meta-data android:name="flutter_deeplinking_enabled" android:value="true" />
```

With a third-party deep link plugin such as `app_links`, opt out of Flutter's default handler inside `<activity>`:

```xml
<meta-data android:name="flutter_deeplinking_enabled" android:value="false" />
```

Host this as `https://<web-domain>/.well-known/assetlinks.json`:

```json
[{
  "relation": ["delegate_permission/common.handle_all_urls"],
  "target": {
    "namespace": "android_app",
    "package_name": "com.example.deeplink_cookbook",
    "sha256_cert_fingerprints": [
      "FF:2A:CF:7B:DD:CC:F1:03:3E:E8:B2:27:7C:A2:E3:3C:DE:13:DB:AC:8E:EB:3A:B9:72:A1:0E:26:8A:F5:EC:AF"
    ]
  }
}]
```

SHA-256 fingerprint of a local keystore:

```console
$ keytool -list -v -keystore <path-to-keystore>
```

Test only the manifest and routing configuration:

```console
$ adb shell 'am start -a android.intent.action.VIEW \
    -c android.intent.category.BROWSABLE \
    -d "https://<web-domain>/details" \
    -p <application-id>'
```

Check the domain verification status:

```console
$ adb shell pm get-app-links <application-id>
```

## Notes

- `package_name` must be the `applicationId` from `android/app/build.gradle.kts` (or `build.gradle`). The fingerprint and package name shown are the official example values; replace them.
- With Play App Signing, use the app signing key certificate fingerprint from Google Play Console, not the upload key certificate.
- Serve `assetlinks.json` over HTTPS with `Content-Type: application/json`, HTTP `200` and no redirects.
- `adb shell am start` does not verify that `assetlinks.json` is hosted correctly; it launches the app even if the file is missing.
- On Android 12 (API level 31) or higher, wait about 20 seconds after installing before checking the status, and confirm the domain reports `verified`.
- A locally signed build may need **Supported web addresses** enabled manually unless its fingerprint is listed in `assetlinks.json`.
- Run `flutter run` at least once before testing. The DevTools Deep Links view validates the manifest, hosting and fingerprints.
- Source: https://docs.flutter.dev/cookbook/navigation/set-up-app-links (flutter/website `b3fb139`, fetched 2026-12-23).
