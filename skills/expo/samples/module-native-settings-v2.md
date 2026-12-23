---
source: https://docs.expo.dev/modules/v2/tutorials/native-module/
---

# Native Module with Events and Enums (Expo Modules API 2.0)

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

The 2.0 version of the `expo-settings` module: stores a theme in SharedPreferences / UserDefaults, emits change events, and restricts values with an enum. For SDK 58, use [module-native-settings.md](./module-native-settings.md).

## Signature / Usage

Create the module, then delete the web module (this sample doesn't cover web):

```sh
npx create-expo-module expo-settings
```

```sh
cd expo-settings
rm src/ExpoSettingsModule.web.ts
```

Turn on 2.0 for Android and remove the `modules` lists from the module config:

```groovy android/build.gradle
expoModule {
  v2 true
}
```

```json expo-module.config.json
{
  "platforms": ["apple", "android"]
}
```

### Native modules

```kotlin
package expo.modules.settings

import android.content.Context
import android.content.SharedPreferences
import io.github.expo.modules.v2.Enumerable
import io.github.expo.modules.v2.Event
import io.github.expo.modules.v2.ExpoModule
import io.github.expo.modules.v2.JS
import io.github.expo.modules.v2.Module
import io.github.expo.modules.v2.Record
import io.github.expo.modules.v2.react.androidContext

enum class Theme(val value: String) : Enumerable {
  LIGHT("light"),
  DARK("dark"),
  SYSTEM("system")
}

@Record
data class ThemeChangeEvent(val theme: Theme)

@ExpoModule("ExpoSettings")
class ExpoSettingsModule : Module() {
  @Event(name = "onChangeTheme")
  private val onChangeTheme = event<ThemeChangeEvent>()

  private val preferences: SharedPreferences
    get() = androidContext.getSharedPreferences(
      androidContext.packageName + ".settings",
      Context.MODE_PRIVATE
    )

  @JS
  fun setTheme(theme: Theme) {
    preferences.edit().putString("theme", theme.value).commit()
    onChangeTheme(ThemeChangeEvent(theme))
  }

  @JS
  fun getTheme(): Theme {
    val value = preferences.getString("theme", null)
    return Theme.entries.find { it.value == value } ?: Theme.SYSTEM
  }
}
```

```swift
import ExpoModulesCore

enum Theme: String, Enumerable {
  case light
  case dark
  case system
}

@Record
struct ThemeChangeEvent {
  var theme: Theme
}

@ExpoModule("ExpoSettings")
public class ExpoSettingsModule: Module {
  @Event("onChangeTheme")
  var onChangeTheme: (ThemeChangeEvent) -> Void

  @JS
  func setTheme(theme: Theme) {
    UserDefaults.standard.set(theme.rawValue, forKey: "theme")
    onChangeTheme(ThemeChangeEvent(theme: theme))
  }

  @JS
  func getTheme() -> Theme {
    UserDefaults.standard.string(forKey: "theme").flatMap(Theme.init(rawValue:)) ?? .system
  }
}
```

### TypeScript

```ts src/ExpoSettings.types.ts
export type Theme = 'light' | 'dark' | 'system';

export type ThemeChangeEvent = {
  theme: Theme;
};

export type ExpoSettingsModuleEvents = {
  onChangeTheme: (params: ThemeChangeEvent) => void;
};
```

```ts src/ExpoSettingsModule.ts
import { NativeModule, requireNativeModule } from 'expo';

import { ExpoSettingsModuleEvents, Theme } from './ExpoSettings.types';

declare class ExpoSettingsModule extends NativeModule<ExpoSettingsModuleEvents> {
  setTheme: (theme: Theme) => void;
  getTheme: () => Theme;
}

export default requireNativeModule<ExpoSettingsModule>('ExpoSettings');
```

```ts src/index.ts
import { EventSubscription } from 'expo-modules-core';

import ExpoSettingsModule from './ExpoSettingsModule';
import { Theme, ThemeChangeEvent } from './ExpoSettings.types';

export function addThemeListener(listener: (event: ThemeChangeEvent) => void): EventSubscription {
  return ExpoSettingsModule.addListener('onChangeTheme', listener);
}

export function getTheme(): Theme {
  return ExpoSettingsModule.getTheme();
}

export function setTheme(theme: Theme): void {
  return ExpoSettingsModule.setTheme(theme);
}
```

### Example app

```tsx example/App.tsx
import * as Settings from 'expo-settings';
import { useEffect, useState } from 'react';
import { Button, Text, View } from 'react-native';

export default function App() {
  const [theme, setTheme] = useState<string>(Settings.getTheme());

  useEffect(() => {
    const subscription = Settings.addThemeListener(({ theme: newTheme }) => {
      setTheme(newTheme);
    });

    return () => subscription.remove();
  }, [setTheme]);

  const nextTheme = theme === 'dark' ? 'light' : 'dark';

  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <Text>Theme: {theme}</Text>
      <Button title={`Set theme to ${nextTheme}`} onPress={() => Settings.setTheme(nextTheme)} />
    </View>
  );
}
```

Build the TypeScript and run the example:

```sh
npm run build
```

```sh
cd example
# Run the example app on Android
npx expo run:android
# Run the example app on iOS
npx expo run:ios
```

## Notes

- Kotlin uses `commit()` and a `get()` property for preferences because `androidContext` is not available during construction.
- Passing a string that isn't a `Theme` value from JavaScript throws.
- Source: https://docs.expo.dev/modules/v2/tutorials/native-module/ (docs/pages/modules/v2/tutorials/native-module.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](../references/modules-api-v2/get-started.md)
- [Events](../references/modules-api-v2/events.md)
