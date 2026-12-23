---
source: https://docs.flutter.dev/cookbook/navigation/set-up-universal-links
---

# Set Up Universal Links for iOS

Open a screen of a Flutter app from a verified `https` URL with `go_router`, the Associated Domains capability and a hosted `apple-app-site-association` file.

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

In Xcode: **Runner** target > **Signing & Capabilities** > **+ Capability** > **Associated Domains** > add `applinks:<web-domain>`. The resulting `ios/Runner/Runner.entitlements`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>com.apple.developer.associated-domains</key>
  <array>
    <string>applinks:example.com</string>
  </array>
</dict>
</plist>
```

Host this as `https://<web-domain>/.well-known/apple-app-site-association`:

```json
{
  "applinks": {
    "details": [
      {
        "appIDs": [
          "S8QB4VV633.com.example.deeplinkCookbook"
        ],
        "components": [
          {
            "/": "/*"
          }
        ]
      }
    ]
  }
}
```

Trigger the link on the iOS Simulator after `flutter run`:

```console
$ xcrun simctl openurl booted https://<web-domain>/details
```

## Notes

- Personal development teams don't support the Associated Domains capability; a paid Apple Developer account is needed.
- An `appID` is `<team-id>.<bundle-id>`; the value shown is the official example, so replace it.
- Name the file without a `.json` extension and serve it over HTTPS with `Content-Type: application/json`, HTTP `200` and no redirects.
- `/*` matches every path on the domain; restrict `components` to the paths the app should handle.
- Apple's CDN may take up to 24 hours to request the file; universal links don't open the app until it is cached. Apple's alternate mode bypasses the CDN during development.
- Flutter versions earlier than 3.27 only: set `FlutterDeepLinkingEnabled` to `YES` in `ios/Runner/Info.plist`. With a third-party deep link plugin such as `app_links`, set it to `NO` (`<false/>`).
- Source: https://docs.flutter.dev/cookbook/navigation/set-up-universal-links (flutter/website `b3fb139`, fetched 2026-12-23).
