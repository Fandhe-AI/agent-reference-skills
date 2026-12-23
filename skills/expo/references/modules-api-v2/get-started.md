---
source: https://docs.expo.dev/modules/v2/get-started/
---

# Expo Modules API 2.0: Get started

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

A 2.0 module starts from the same template as any Expo module. You then turn on the API for Android, remove the module list from the module config, and replace the module class.

## Signature / Usage

### 1. Create a module

```sh
npx create-expo-module@latest --local
```

The rest uses a module with the native module name `MyModule`.

### 2. Turn on Expo Modules API 2.0 for Android

This applies the Kotlin compiler plugin that reads `@ExpoModule` and `@JS`. Swift needs no build configuration change.

```groovy android/build.gradle
plugins {
  id 'com.android.library'
  id 'expo-module-gradle-plugin'
}

expoModule {
  v2 true
}
```

### 3. Remove the module list from the module config

Autolinking finds 2.0 modules without a list, so remove the `apple` and `android` objects that hold the `modules` lists and keep `platforms`:

```json expo-module.config.json
{
  "platforms": ["apple", "android", "web"]
}
```

### 4. Replace the module class

```kotlin
package expo.modules.mymodule

import io.github.expo.modules.v2.ExpoModule
import io.github.expo.modules.v2.JS
import io.github.expo.modules.v2.Module

@ExpoModule("MyModule")
class MyModule : Module() {
  @JS
  fun hello(): String = "Hello world!"
}
```

```swift
import ExpoModulesCore

@ExpoModule("MyModule")
public class MyModule: Module {
  @JS
  func hello() -> String {
    "Hello world!"
  }
}
```

```ts
import { requireNativeModule } from 'expo';

const MyModule = requireNativeModule('MyModule');

MyModule.hello(); // "Hello world!"
```

Rebuild the app to see the changes, for example with `npx expo run:android` and `npx expo run:ios`.

## Options / Props

Requirements on iOS:

| Requirement | Value |
| --- | --- |
| Platforms | iOS 16.4+, tvOS 16.4+, or macOS 13.4+ (the minimum versions of `ExpoModulesCore`) |
| Swift compiler | Xcode with Swift 6.3 or later (the generated module list uses module selectors) |
| Swift language mode | Swift 5 or Swift 6 |
| Build system | CocoaPods or Swift Package Manager (both get the macros from `expo-modules-macros`) |

## Notes

- On iOS, a `modules` list turns off the source scan, even an empty list. If the package also has a DSL module, keep that module in the `modules` list of its platform, and on iOS also add the `@ExpoModule` class to `apple.modules`.
- Source: https://docs.expo.dev/modules/v2/get-started/ (docs/pages/modules/v2/get-started.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Overview](./overview.md)
- [Modules](./modules.md)
- [DSL get started](../modules-api/get-started.md)
