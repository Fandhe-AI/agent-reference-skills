# SplashScreen API

Shows an Android 12+ style animated launch screen on all supported API levels via `installSplashScreen()`, with theme-driven appearance and callbacks to hold the splash screen while data loads or to customize the exit animation.

## Signature / Usage

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    // Install the splash screen before calling super.onCreate().
    val splashScreen = installSplashScreen()
    super.onCreate(savedInstanceState)

    // Keep the splash screen on-screen until the initial data is ready.
    // The condition is checked each time the app is about to draw a frame.
    splashScreen.setKeepOnScreenCondition { !viewModel.isReady.value }

    setContent {
        MyApp()
    }
}
```

```kotlin
dependencies {
    implementation("androidx.core:core-splashscreen:1.2.0")
}
```

```xml
<style name="Theme.App.Starting" parent="Theme.SplashScreen">
   <!-- Set the splash screen background, animated icon, and animation
   duration. -->
   <item name="windowSplashScreenBackground">@color/...</item>

   <!-- Use windowSplashScreenAnimatedIcon to add a drawable or an animated
        drawable. One of these is required. -->
   <item name="windowSplashScreenAnimatedIcon">@drawable/...</item>
   <!-- Required for animated icons. -->
   <item name="windowSplashScreenAnimationDuration">200</item>

   <!-- Set the theme of the Activity that directly follows your splash
   screen. This is required. -->
   <item name="postSplashScreenTheme">@style/Theme.App</item>
</style>
```

```xml
<manifest>
   <application android:theme="@style/Theme.App.Starting">
    <!-- or -->
        <activity android:theme="@style/Theme.App.Starting">
...
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `android:windowSplashScreenBackground` | color (theme attr) | — | Splash screen background color. |
| `android:windowSplashScreenAnimatedIcon` | drawable (theme attr) | — | Vector drawable or `AnimatedVectorDrawable` shown centered. |
| `android:windowSplashScreenAnimationDuration` | int ms (theme attr) | — | Icon animation duration; ≤1000ms recommended. |
| `android:windowSplashScreenIconBackgroundColor` | color (theme attr) | none | Background behind the icon for contrast. |
| `android:windowSplashScreenBrandingImage` | drawable (theme attr) | none | Bottom branding image (not recommended by design guidance). |
| `android:windowSplashScreenBehavior` | enum (theme attr) | — | `icon_preferred` always shows the animated icon (Android 13+). |
| `SplashScreen.setKeepOnScreenCondition(condition)` | `Unit` | — | Suspends splash screen removal until `condition` returns `false`. |
| `SplashScreen.setOnExitAnimationListener(listener)` | `Unit` | — | Customizes the dismissal animation via a `SplashScreenViewProvider`. |

## Notes

- Platform API: Android 12 (API 31)+. The compat library `androidx.core:core-splashscreen` covers API 23+ (current stable: 1.2.0).
- Animated icon dimensions: 432 dp container (4x adaptive icon size), 288 dp visible inner area.
- Max delayed start for the icon animation is 166 ms.

- The theme and manifest snippets are kept as published and are not complete files: replace `@color/...` and `@drawable/...` with your own resources and `Theme.App` with your app theme, set the starting theme on either `<application>` or `<activity>`, and close the elements.
- Set the starting theme (parent `Theme.SplashScreen`, with `postSplashScreenTheme`) in the manifest, and call `installSplashScreen()` before `super.onCreate()`.
- Source: https://developer.android.com/develop/ui/views/launch/splash-screen (fetched 2026-12-23).
- Source: https://developer.android.com/develop/ui/views/launch/splash-screen/migrate (theme and manifest snippets; fetched 2026-12-23).

## Related

- [Adaptive icons](./adaptive-icons.md)
