---
source: https://reactnative.dev/blog/2026/12/09/react-native-0.89
---

# React Native 0.89

Release blog (dated 2026-12-09): Swift Package Manager is the default for new projects, iPhone Duo improvements, `structuredClone` / `DOMException` globals, Shared Animation Backend on by default, `useAppState` hook, new React Native DevTools features (Frames and Screenshots, WebSocket in Network, React DevTools 8 Suspense panel). Has breaking changes (removed deprecated APIs and Legacy Architecture leftovers), unlike 0.88. Moves to Metro 0.88 and React 19.3.0.

## Signature / Usage

Create a new project:

```sh
npx @react-native-community/cli@latest init MyProject --version latest
```

Upgrading existing projects: use the React Native Upgrade Helper and the Upgrading docs (see ../workflow/upgrading.md).

Vertical bar detection for the iPhone Duo rail (`'leading' | 'trailing'`, or `null`):

```tsx
import {useVerticalBarEdgeIOS} from 'react-native';

const edge = useVerticalBarEdgeIOS(); // 'leading' | 'trailing', or null
```

`structuredClone` and `DOMException` globals:

```tsx
const snapshot = structuredClone(state);

try {
  // ...
} catch (e) {
  if (e instanceof DOMException && e.name === 'AbortError') {
    // ...
  }
}
```

Layout props on the native driver (Shared Animation Backend by default):

```tsx
const height = useAnimatedValue(100);

Animated.timing(height, {
  toValue: 300,
  duration: 300,
  useNativeDriver: true, // now supported for layout props
}).start();

return <Animated.View style={{height}} />;
```

`useAppState` hook:

```tsx
import {useAppState} from 'react-native';

function AccountBalance({balance}) {
  const appState = useAppState();

  // Hide the balance when the app is not in the foreground
  return <Text>{appState === 'active' ? balance : '••••'}</Text>;
}
```

Side effect only (no re-render): subscribe with `AppState.addEventListener`:

```tsx
useEffect(() => {
  const subscription = AppState.addEventListener(
    'change',
    nextAppState => {
      if (nextAppState === 'active') {
        // App came to the foreground: refresh data
      }
    },
  );
  return () => subscription.remove();
}, []);
```

Opt-in strict C++ API switches (off by default):

```sh
# Android: add to gradle.properties
strictCxxApiEnabled=true

# iOS with CocoaPods
RN_STRICT_API=1 bundle exec pod install

# iOS with Swift Package Manager
RN_STRICT_API=1 npx react-native spm update
```

## Options / Props

Highlights:

| Feature | Summary |
| --- | --- |
| Swift Package Manager by default | New apps created with the Community CLI use SwiftPM on macOS: `init` runs `react-native spm add --deintegrate` and does not run `pod install`. `run-ios` / `build-ios` sync Swift packages before building. CocoaPods remains fully supported (`--skip-spm` on init; existing apps stay on CocoaPods until `react-native spm add --deintegrate`; back with `react-native spm deinit` then `pod install`) |
| iPhone Duo | `ScrollView` / `FlatList` handle cross-axis device insets via `contentInsetAdjustmentBehavior="automatic"` (horizontal safe areas including the rail, no nested `SafeAreaView`); `StatusBar.getVerticalBarEdgeIOS()` and `useVerticalBarEdgeIOS()` |
| `structuredClone` / `DOMException` | Globals as on the web; no transfer support. `Array.prototype.toSorted` / `toReversed` are polyfilled when the runtime lacks them |
| Shared Animation Backend | On by default (with the C++ Native Animated it runs on): layout props (dimensions, position, flex, margin, padding, border width, gap) animate on the native driver, `Text` node text can be animated |
| `useAppState` | Returns `active`, `background`, `inactive` (iOS only) or `unknown`; re-renders on change |
| DevTools | Performance panel gains a Frames track and an optional Screenshots toggle (filmstrip); Network panel records WebSocket events; React DevTools 8 adds the Suspense panel; features are available to agents debugging over CDP |

Other changes (selected):

| Area | Change |
| --- | --- |
| Metro 0.88 | Faster startup without Watchman; lighter lazy bundles; shareable transform cache; 10x+ faster Metro + Hermes source map composition (Android release builds by default); `"exports"` resolution aligned with Node |
| Strict C++ API | Opt-in enforcement of the 0.88 stable C++ API in your own native code; `RN_ALLOW_FRAMEWORKS=1` silences the warning for framework-intended APIs on iOS; `react/renderer` umbrella headers and `ReactNativeVersion.h` in `react/utils` are public |
| Text | `lineBreak` (`auto` / `loose` / `normal` / `strict`) and `wordBreak` (`normal` / `auto-phrase`) props on Android 13+ |
| Accessibility | `AccessibilityInfo.isShowBordersEnabled()` and the `showBordersChanged` event (iOS); direct progress accessibility actions (Android); VoiceOver no longer interrupted by hidden text updates |
| View | `experimental_onSafeAreaInsetsChange` prop for system safe area insets |
| Gradients | Color stops outside 0-100% are interpolated instead of clamped |
| Native modules | Android Activity Result API support in native modules; iOS `-[RCTHost jsCallInvoker]` |
| Dependencies | React 19.3.0; Metro 0.88; Hermes 260318099.0.9; Android Kotlin 2.3.21, NDK r28c, fbjni 0.8.1, Fresco 3.9.0, AndroidX Activity 1.10.1; Babel preset reads `enableBabelRuntime` / `babelRuntimeModuleName` from caller data |
| Performance | Android touch / scroll event payloads built natively, text layout caching on by default; TurboModule method signature lookup once; Yoga and VirtualizedList allocation fixes |

Breaking changes:

| Area | Change |
| --- | --- |
| Toolchain | Android: Gradle plugin minimum Kotlin API version 2.1; `targetSdk` 37 |
| General | `@react-native/assets-registry` removed (use `AssetRegistry` from `react-native` and `@react-native/asset-utils`); `@babel/plugin-transform-destructuring` turned off and default transform profile `hermes-stable`; `SectionList` / `VirtualizedSectionList` `scrollToLocation` account for section and sticky headers; explicit `fadeDuration` no longer ignored on new `Image`s |
| Removed props | `TextInput` `blurOnSubmit` (use `submitBehavior`); `View` `hasTVPreferredFocus`; `ScrollView` `unstable_getScrollParent`; sample TurboModule removed from the public API |
| iOS | Legacy `RCTNativeAnimatedModule` removed; `bridgelessEnabled` removed from `RCTRootViewFactoryConfiguration` (bridgeless always on); `RCTBridgeModule.h` nullability annotations (a Swift `constantsToExport` override must return `[AnyHashable : Any]`, not `!`); `+moduleName` optional; `ScrollView` / `FlatList` `contentContainerStyle` padding is a minimum at safe area edges; with `USE_FRAMEWORKS`, `React-cxxreact` headers install under `cxxreact/` |
| Android | Libraries with pre-generated JNI codegen must regenerate it with 0.89 codegen (codegen CMake builds with `-Werror`); `rncore.h` removed (use `FBReactNativeSpec.h` / `FBReactNativeSpec_ModuleProvider`); experimental split-bundle loading APIs and legacy `TimingModule.kt` removed |
| Packages and tooling | `@react-native/community-cli-plugin` is no longer auto-detected: list it in `devDependencies`; the Community CLI platform registration config is removed from `react-native`; Metro 0.88 `"exports"` changes, and custom resolvers must pass unhandled `metro:` specifiers to `context.resolveRequest` |
| Removed Legacy Architecture APIs | Android `DefaultNewArchitectureEntryPoint` flags (`bridgelessEnabled`, `fabricEnabled`, `turboModulesEnabled`, `concurrentReactEnabled`, `isConfigurationValid`) and the three-argument `load(...)`; iOS `RCTBridge` initializers and per-module accessors, `RCTBridgeDelegate` `sourceURLForBridge:`, `RCTModuleData`, `RCTTimingModule`, `RCTProfile` systrace API and others |

Deprecations (due for removal in a future release): `unstable_batchedUpdates` (a no-op since 0.86; call the callback directly); Android `UIManager` legacy View-based surface lifecycle methods; Android `JavaTurboModule::invokeJavaMethod` overload with `cachedMethodID`; iOS `RCTBridge` `bundleURL` / `setRCTTurboModuleRegistry:` / `bridgeModuleDecorator` and other old-architecture APIs; iOS `-[RCTSurfacePresenter addObserver:]` (use `RCTMountingTransactionObserverCoordinator`).

## Notes

- Breaking Changes: unlike 0.88 (no user-facing breaking changes), 0.89 removes APIs that were deprecated for several releases; see the Breaking changes table above and the [CHANGELOG for 0.89](https://github.com/react/react-native/blob/main/CHANGELOG.md#v0890).
- Upgrading a Swift Package Manager app from 0.88: add `@react-native/community-cli-plugin` to `devDependencies` at the same version as `react-native` if missing (the `spm` command comes from it), run `react-native spm update`, then clean the build folder once in Xcode (otherwise the first build can fail with "failed to emit precompiled module"). Report SwiftPM blockers in RFC #0994 (react-native-community/discussions-and-proposals).
- Swift Package Manager rollout: experimental in 0.87, hardened in 0.88, default for new projects in 0.89; build settings move out of the project file (a configuration with its own xcconfig must `#include` the generated file; a target setting that hides React Native's value must add `$(inherited)`), and `pod install` stops with an error on an app that uses SwiftPM after `--deintegrate`.
- `useVerticalBarEdgeIOS()` is not a device detection API: an iPhone Duo can report `null` when it is not rendering a vertical bar (for example unfolded in portrait). Per react-native 0.89.0 type definitions it returns `null | undefined | 'leading' | 'trailing'` and `StatusBar.getVerticalBarEdgeIOS()` is typed the same (`null` before iOS 27.1).
- `structuredClone<T>(value: T): T` and `useAppState(): AppStateStatus` signatures were checked against react-native 0.89.0 (`src/types/globals.d.ts`, `types_generated/Libraries/AppState/useAppState.d.ts`).
- Source inconsistency: the 0.89 docs (`global-intersectionobserver`) describe the `scrollMargin` option as supported, but react-native 0.89.0 and 0.89.1 `IntersectionObserver.js` throw when it is passed (see ../globals/intersection-observer.md).
- Source inconsistency: the 0.89 docs React DevTools page labels the React Suspense panel "Since 0.90", while this release blog presents the Suspense panel (React DevTools 8) as part of 0.89 (see ../debugging-performance/react-native-devtools.md).
- 0.89 is the latest stable and 0.86.x moves to unsupported (per the post). Expo projects get 0.89 as part of the Expo SDK 59 releases (per the post). npm `latest` is 0.89.1 (2026-12-15); 0.89.0 was published 2026-12-09 and 0.88.2 on 2026-12-07.
- The reference pages follow the 0.89 docs (react-native-website commit e1b10c3, retrieved 2026-12-23; pages unchanged since commit e679844 keep their earlier pin); `0.89:` lines in individual pages add release-blog or type-definition content that the docs pages do not state.
- Distinct from Apple platform skills (apple-uikit, apple-swift) and Android skills (android-build-gradle) for native iOS / Android details.
- Source: https://reactnative.dev/blog/2026/12/09/react-native-0.89 (retrieved 2026-12-10)

### 0.89.1

Patch release published 2026-12-15. The public type definitions (`types_generated/`, `src/types/`) are identical to 0.89.0.

| Area | Change |
| --- | --- |
| React Native DevTools | `react-devtools-core` upgraded to 8.0.0; new Android / iOS network reporter methods for networking stacks that replace the built-in ones |
| Fast Refresh | Fixes losing hook signatures and non-exported components with Metro 0.83.2 and later |
| Lists | `VirtualizedList` (and `FlatList` / `SectionList`) no longer calls `onLayout` with the layout of `ListEmptyComponent` |
| iOS | `ScrollView` applies safe area content padding in the first frame; local symbols stripped from the Release prebuilt frameworks; fixes for Mac Catalyst framework symlinks, `React-FabricImage` linking and prebuilt headers |
| Android | Fixes a cookie loading crash in apps that depend on OkHttp 5, stale packager connections and the debugger staying connected to the previous Metro server |

- Source: https://github.com/react/react-native/releases/tag/v0.89.1 (retrieved 2026-12-23)

## Related

- [react-native-0.88.md](./react-native-0.88.md)
- [../workflow/upgrading.md](../workflow/upgrading.md)
- [../workflow/metro.md](../workflow/metro.md)
- [../components/scrollview.md](../components/scrollview.md)
- [../components/statusbar.md](../components/statusbar.md)
- [../apis/appstate.md](../apis/appstate.md)
