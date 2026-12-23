---
source: https://docs.flutter.dev/ui/navigation/deep-linking
---

# Deep linking

Deep links open your app and take users directly to a specific screen instead of the home screen. Verified HTTP and HTTPS deep links (Android App Links and iOS universal links) open the app directly instead of showing a mobile browser or app-chooser dialog; verification is also required for accurate ad attribution and conversion measurement in app campaigns.

## Signature / Usage

Flutter supports deep linking on Android, iOS, and the web. Use a declarative routing package built on the `Router` widget, such as `go_router`: when the platform delivers a URL, `Router` parses the path and updates the navigation stack to display the matching screen.

Starting in Flutter 3.27, Flutter's default deep link handler is enabled automatically. If your app uses a third-party plugin to handle deep links (such as `app_links`), disable the default handler so the two don't conflict.

Android: add inside the `.MainActivity` `<activity>` tag in `android/app/src/main/AndroidManifest.xml`:

```xml
<meta-data android:name="flutter_deeplinking_enabled" android:value="false" />
```

iOS: add to `ios/Runner/Info.plist`:

```xml
<key>FlutterDeepLinkingEnabled</key><false/>
```

On the web, no extra platform configuration is required. By default, Flutter web apps read the path from the URL fragment (for example `/#/path/to/app/screen`); this can be changed by configuring the URL strategy.

### Platform behavior

| Platform / Scenario | Using `Navigator` | Using `Router` |
|---------------------|-------------------|----------------|
| iOS (not launched) | App receives `initialRoute` (`"/"`), followed shortly by `pushRouteInformation` (which calls `Navigator.pushNamed`). | App receives `initialRoute` (`"/"`), then handles `pushRouteInformation` via `RouteInformationParser` and `RouterDelegate.setNewRoutePath` to configure the `Navigator` with the matching `Page` list. |
| Android (not launched) | App receives `initialRoute` containing the full URI (for example, `"https://example.com/deeplink"`). | App receives `initialRoute` containing the full URI and passes it to `RouteInformationParser` and `RouterDelegate.setInitialRoutePath` (which calls `setNewRoutePath` by default) to configure the `Navigator` with the matching `Page` list. |
| iOS (launched) | `pushRouteInformation` is called (triggering `Navigator.pushNamed`). | Path is parsed from `pushRouteInformation` and the `Navigator` is configured with a new set of `Page` objects. |
| Android (launched) | `pushRouteInformation` is called (triggering `Navigator.pushNamed`). | Path is parsed from `pushRouteInformation` and the `Navigator` is configured with a new set of `Page` objects. |

With `Router` (or `go_router`), the app can replace the current set of pages when a new deep link arrives while it is already open.

## Notes

- You can also handle deep links with named routes (`routes` or `onGenerateRoute` on `MaterialApp`), but named routes aren't recommended for most applications; see Limitations on the navigation overview page.
- Setup and verification: see the Android App Links and iOS universal links samples, and validate with the DevTools Deep Links view. For migration details see the deep links flag change guide (`/release/breaking-changes/deep-links-flag-change`).
- Flutter deep linking (Dart `Navigator` / `Router`, platform App Links and Universal Links setup); distinct from React Router and TanStack Router URL handling and from Jetpack Navigation deep links (`navDeepLink`) in the other skills.
- Source: https://docs.flutter.dev/ui/navigation/deep-linking (flutter/website `b3fb139`, fetched 2026-12-23).

## Related

- [Navigation and routing](./navigation.md)
- [Configuring the URL strategy on the web](./url-strategies.md)
- [Validate deep links](../tools/devtools-deep-links.md)
- [Set up app links for Android](../../samples/set-up-app-links.md)
- [Set up universal links for iOS](../../samples/set-up-universal-links.md)
