---
source: https://docs.flutter.dev/cookbook/navigation/returning-data
---

# Navigation: Push, Pop and Return Data

Push a route with `Navigator.push`, close it with `Navigator.pop`, and receive a result through the returned `Future`.

```dart
import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const MaterialApp(title: 'Returning Data', home: HomeScreen()));
}

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Returning Data Demo')),
      body: const Center(child: SelectionButton()),
    );
  }
}

class SelectionButton extends StatefulWidget {
  const SelectionButton({super.key});

  @override
  State<SelectionButton> createState() => _SelectionButtonState();
}

class _SelectionButtonState extends State<SelectionButton> {
  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      onPressed: () {
        _navigateAndDisplaySelection(context);
      },
      child: const Text('Pick an option, any option!'),
    );
  }

  // A method that launches the SelectionScreen and awaits the result from
  // Navigator.pop.
  Future<void> _navigateAndDisplaySelection(BuildContext context) async {
    // Navigator.push returns a Future that completes after calling
    // Navigator.pop on the Selection Screen.
    final result = await Navigator.push(
      context,
      MaterialPageRoute<String>(builder: (context) => const SelectionScreen()),
    );

    // When a BuildContext is used from a StatefulWidget, the mounted property
    // must be checked after an asynchronous gap.
    if (!context.mounted) return;

    // After the Selection Screen returns a result, hide any previous snackbars
    // and show the new result.
    ScaffoldMessenger.of(context)
      ..removeCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text('$result')));
  }
}

class SelectionScreen extends StatelessWidget {
  const SelectionScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Pick an option')),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: <Widget>[
            Padding(
              padding: const EdgeInsets.all(8),
              child: ElevatedButton(
                onPressed: () {
                  // Close the screen and return "Yep!" as the result.
                  Navigator.pop(context, 'Yep!');
                },
                child: const Text('Yep!'),
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(8),
              child: ElevatedButton(
                onPressed: () {
                  // Close the screen and return "Nope." as the result.
                  Navigator.pop(context, 'Nope.');
                },
                child: const Text('Nope.'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

Plain push and pop (from https://docs.flutter.dev/cookbook/navigation/navigation-basics):

```dart
// Within the `FirstRoute` widget:
onPressed: () {
  Navigator.push(
    context,
    MaterialPageRoute<void>(
      builder: (context) => const SecondRoute(),
    ),
  );
}

// Within the SecondRoute widget
onPressed: () {
  Navigator.pop(context);
}
```

## Notes

- In Flutter, screens and pages are called routes; a route is just a widget.
- Check `context.mounted` after an `await` before using a `BuildContext` from a `StatefulWidget`.
- For a Material app, use `MaterialPageRoute` on both Android and iOS; the app's `PageTransitionsTheme` picks the animation for the current platform. A Cupertino app uses `CupertinoPageRoute`.
- Other `Navigator` methods include `pushReplacement`, `pushAndRemoveUntil`, `popUntil`.
- Flutter `Navigator` (Dart, imperative route stack) is distinct from React Router / TanStack Router and Jetpack Navigation.
- `flutter pub add material_ui` is required to run this example; the recipe does not list the dependency step.
- Source: https://docs.flutter.dev/cookbook/navigation/returning-data (flutter/website `b3fb139`, fetched 2026-12-23).
- Source: https://docs.flutter.dev/cookbook/navigation/navigation-basics (flutter/website `b3fb139`, fetched 2026-12-23).
