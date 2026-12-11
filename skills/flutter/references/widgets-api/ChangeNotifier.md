---
source: https://api.flutter.dev/flutter/package-listen_listen/ChangeNotifier-class.html
---

# ChangeNotifier class

A class that can be extended or mixed in that provides a change notification API using `VoidCallback` for notifications. (`mixin` / class defined in `package:listen/listen.dart` and re-exported by `package:flutter/foundation.dart`; implements `Listenable`)

## Signature / Usage

```dart
ChangeNotifier()                            // constructor

bool get hasListeners                       // whether any listeners are currently registered
void addListener(VoidCallback listener)     // register a closure to be called when the object changes
void removeListener(VoidCallback listener)  // remove a previously registered closure
void notifyListeners()                      // call all the registered listeners
void dispose()                              // discards any resources used by the object
```

## Options / Props

| Name | Signature | Description |
| --- | --- | --- |
| hasListeners | `bool` (no setter) | Whether any listeners are currently registered. |
| addListener | `void addListener(VoidCallback listener)` | Register a closure to be called when the object changes. |
| removeListener | `void removeListener(VoidCallback listener)` | Remove a previously registered closure from the list of closures that are notified when the object changes. |
| notifyListeners | `void notifyListeners()` | Call all the registered listeners. |
| dispose | `void dispose()` | Discards any resources used by the object. |

## Notes

- Flutter widget API (Dart, `package:flutter/widgets.dart`) — distinct from Jetpack Compose / SwiftUI / WinUI / Ark UI / Chakra UI / fandhe-frontend components of the same name.
- Adding listeners is O(1); removing listeners and dispatching notifications is O(N), where N is the number of listeners.
- A data structure can extend or mix in `ChangeNotifier` to implement the `Listenable` interface and thus become usable with widgets that listen for changes to `Listenable`s, such as `ListenableBuilder`.
- Library move (verified 2026-12-10): in Flutter 3.50 `ChangeNotifier`, `Listenable`, `ValueListenable` and `ValueNotifier` are defined in the `listen` package (`package:listen/listen.dart`, a dependency of `package:flutter`) and `package:flutter/foundation.dart` re-exports them (`export 'package:listen/listen.dart' show ChangeNotifier, Listenable, ValueListenable, ValueNotifier;`, checked in the flutter/flutter tag 3.50.2). The old API page `api.flutter.dev/flutter/foundation/ChangeNotifier-class.html` now returns 404; the page lives under `package-listen_listen`, and the API surface above is unchanged (constructor, `hasListeners`, `addListener`, `removeListener`, `notifyListeners`, `dispose`; plus static `debugAssertNotDisposed` and `maybeDispatchObjectCreation`). Existing `import 'package:flutter/foundation.dart';` / `material.dart` code keeps working.
- Official examples (the API page now imports `package:listen/listen.dart`; the earlier DartPad sample ids were `foundation.ChangeNotifier.1` / `.2`; create locally with `flutter create --sample=foundation.ChangeNotifier.1 mysample` only if that id still exists in your SDK): a simple counter whose count is stored in a `ChangeNotifier` subclass and displayed via a `ListenableBuilder` limiting rebuilds to the `Text` widget; and a `ChangeNotifier` subclass encapsulating a list that notifies clients whenever an item is added. The code is not included in the API page HTML.
- Source: https://api.flutter.dev/flutter/package-listen_listen/ChangeNotifier-class.html (fetched 2026-12-10).
- See also `ValueNotifier`, a `ChangeNotifier` that wraps a single value.

## Related

- [ListenableBuilder](./ListenableBuilder.md)
- [StatefulWidget](./StatefulWidget.md)
