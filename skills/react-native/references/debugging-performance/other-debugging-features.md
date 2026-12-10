---
source: https://reactnative.dev/docs/0.89/other-debugging-features
---

# Other Debugging Features

Additional debugging features, plus legacy JavaScript debugging methods: the in-app Performance Monitor overlay and Safari Developer Tools (direct JSC debugging).

## Signature / Usage

```text
Dev Menu > "Perf Monitor" (Android and iOS, in-app performance overlay)
Safari > Settings... > Advanced > "Show features for web developers"
Develop menu > <your device> > "JSContext"
Physical devices only: Settings app > Safari > Advanced > "Web Inspector" on
```

## Notes

- For a new React Native or Expo app, React Native DevTools is recommended instead.
- Safari Developer Tools debug the iOS app when JavaScriptCore (JSC) is the runtime. Selecting the "JSContext" item opens Safari's Web Inspector (Console and Sources panels similar to Chrome DevTools).
- Source maps may not be enabled by default for Safari debugging; the original page links a guide and video to enable them.
- Every app reload creates a new JSContext; choosing "Automatically Show Web Inspectors for JSContexts" avoids selecting the latest one manually.
- Performance Monitor: on Android and iOS, an in-app performance overlay can be toggled during development by selecting "Perf Monitor" in the Dev Menu. It runs in-app and is a guide; use the native tooling under Android Studio and Xcode for accurate performance measurements.
- 0.89: this page was renamed from "Other Debugging Methods" (`other-debugging-methods`, 0.88 URL) to "Other Debugging Features" (`other-debugging-features`) and now also hosts the Performance Monitor section, which moved from the Debugging Basics page. The 0.88 "Remote JavaScript Debugging (removed)" section is no longer in the 0.89 docs; Remote JavaScript Debugging was removed as of React Native 0.79 (use the docs for your version if you are on an older release).

## Related

- [React Native DevTools](./react-native-devtools.md)
- [Debugging Basics](./debugging.md)
