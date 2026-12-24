# activity element

Declares an `Activity` component within `<application>` and its window/behavior attributes.

## Signature / Usage

```xml
<application>
    <activity
        android:name=".MainActivity"
        android:exported="true"
        android:launchMode="singleTask"
        android:configChanges="orientation|screenSize"
        android:windowSoftInputMode="adjustResize|stateHidden"
        android:screenOrientation="portrait">
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
    </activity>
</application>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `android:exported` | Boolean | `"false"` if no intent filters | Whether the activity can be launched by components of other apps. **Required to be declared explicitly at API level 31+ if the activity has an `<intent-filter>`.** If `"false"` and another app tries to start it, `ActivityNotFoundException` is thrown. |
| `android:launchMode` | Enum | `"standard"` | `"standard"` (new instance per intent), `"singleTop"` (reuses top-of-stack instance via `onNewIntent()`), `"singleTask"` (root of a new task, reused by affinity), `"singleInstance"` (sole member of its task), `"singleInstancePerTask"` (root of any task it appears in). |
| `android:configChanges` | Flags | — | Configuration changes the activity handles itself instead of being restarted, e.g. `"orientation"`, `"screenSize"`, `"keyboardHidden"`, `"locale"`, `"uiMode"`, `"density"`, `"fontScale"`. When handled, `onConfigurationChanged(Configuration)` is called instead of a restart. For multi-window (API 24+) also declare `"screenLayout"` and `"smallestScreenSize"`. |
| `android:recreateOnConfigChanges` | Flags | — | Configuration changes that make the system recreate the activity: `colorMode`, `keyboard`, `keyboardHidden`, `mcc`, `mnc`, `navigation`, `touchscreen`. Applies to a change listed here and not in `android:configChanges`. |
| `android:windowSoftInputMode` | Flags | `"stateUnspecified\|adjustUnspecified"` | Soft keyboard visibility (`stateHidden`, `stateVisible`, `stateAlwaysHidden`, `stateAlwaysVisible`, ...) and layout adjustment (`adjustResize`, `adjustPan`) when the activity gains focus. |
| `android:screenOrientation` | Enum | `"unspecified"` | Requested orientation, e.g. `"portrait"`, `"landscape"`, `"sensorLandscape"`, `"userPortrait"`, `"locked"`, `"fullSensor"`. Declaring landscape/portrait enables Google Play device filtering. |
| `android:parentActivityName` | String | — | Logical parent for Up navigation. |
| `android:permission` | String | inherited from `<application>` | Permission required to launch this activity. |

## Notes

- Contained in: `<application>`. Can contain: `<intent-filter>`, `<meta-data>`, `<layout>`, `<property>`.
- API level 36 (Android 16): the system ignores fixed-orientation `screenOrientation` values (`portrait`, `landscape`, `reversePortrait`, `reverseLandscape`, `sensorPortrait`, `sensorLandscape`, `userPortrait`, `userLandscape`) for apps targeting Android 16+ on devices with smallest width ≥ 600dp.
- Android 17 (API 37): for apps targeting API 37 or higher, the opt-out from ignoring orientation, resizability, and aspect-ratio restrictions on large screens (sw >= 600dp) that was available when targeting SDK 36 is no longer available. Separately, an unhandled configuration change no longer restores the previous IME visibility on any app; use `windowSoftInputMode="stateAlwaysVisible"` if the keyboard must stay visible. Source: https://developer.android.com/about/versions/17/behavior-changes-17 and https://developer.android.com/about/versions/17/behavior-changes-all (fetched 2026-11-14).
- To be consistent with `screenOrientation` filtering, also declare a matching `<uses-feature android:name="android.hardware.screen.portrait"/>`.
- Multi-window mode treats `screenOrientation` as a suggestion only; may result in letterboxing. Device manufacturers can ignore it on API 12+ to improve layout.

- Android 17 (API 37) no longer restarts activities by default for some configuration changes; use `recreateOnConfigChanges` to restore recreation (see [configuration changes](../app-components/configuration-changes.md)).
- Source: https://developer.android.com/guide/topics/manifest/activity-element (fetched 2026-12-23).

## Related

- [application element](./application-element.md)
- [queries element](./queries-element.md)
- [activity-alias element](./activity-alias-element.md)
- [action / category / data elements](./action-category-data-elements.md)
- [meta-data element](./meta-data-element.md)
