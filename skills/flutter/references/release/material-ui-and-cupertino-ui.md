---
source: https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui
---

# Migrate to standalone material_ui and cupertino_ui packages

The Material and Cupertino design libraries are available as standalone packages, `package:material_ui` and `package:cupertino_ui`, decoupling design systems from the Flutter SDK. Starting in Flutter 3.47, developers could opt in to these packages ahead of the formal deprecation of the in-framework design libraries in Flutter 3.50.

## Signature / Usage

Automated migration with `dart fix`:

```console
$ dart fix --apply --code=migrate_design_widgets
```

Manual migration: add the packages, then change imports.

```console
$ flutter pub add material_ui
$ flutter pub add cupertino_ui
```

```dart
// Before
import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart';

// After
import 'package:cupertino_ui/cupertino_ui.dart';
import 'package:material_ui/material_ui.dart';
```

Compatibility bridge for dependencies that still import the legacy libraries:

```dart
import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF6750A4),
        ),
      ),
      builder: (BuildContext context, Widget? child) {
        // ignore: deprecated_member_use
        return MaterialUiCompatibilityBridge(child: child!);
      },
      home: const HomeScreen(),
    );
  }
}
```

Resolve `ambiguous_import` errors: `dart fix` adds the standalone imports but doesn't remove `package:flutter_localizations/flutter_localizations.dart`. Remove it where unneeded; if a file still uses `GlobalWidgetsLocalizations`, restrict the import with `show`:

```dart
import 'package:flutter_localizations/flutter_localizations.dart'
    show GlobalWidgetsLocalizations;
import 'package:material_ui/material_ui.dart';
```

Work around a missing `Material` ancestor for an unmigrated widget (wrap each unmigrated widget individually):

```dart
// ignore: deprecated_member_use
import 'package:flutter/material.dart' as legacy;
import 'package:material_ui/material_ui.dart';
import 'package:some_legacy_package/some_legacy_package.dart';

// ...
legacy.Material(
  type: legacy.MaterialType.transparency,
  child: LegacyPackageWidget(),
)
```

`CupertinoApp` that also uses Material widgets:

```dart
import 'package:cupertino_ui/cupertino_ui.dart';
import 'package:material_ui/material_ui.dart';

// ...
CupertinoApp(
  localizationsDelegates: GlobalMaterialLocalizations.delegates,
  // ...
);
```

gen-l10n workaround for Flutter 3.50.0 and 3.50.1 (3.50.2 and later generate `material_ui` / `cupertino_ui` delegates automatically):

```dart
import 'package:material_ui/material_ui.dart';

import 'l10n/app_localizations.dart';

// ...
MaterialApp(
  localizationsDelegates: const [
    AppLocalizations.delegate,
    ...GlobalMaterialLocalizations.delegates,
  ],
  supportedLocales: AppLocalizations.supportedLocales,
  // ...
);
```

```yaml
# l10n.yaml: ignore the deprecation warnings in generated files until you upgrade to 3.50.2+
header: '// ignore_for_file: deprecated_member_use'
```

Decoupled localizations: `localizationsDelegates: GlobalMaterialLocalizations.delegates` (from `package:material_ui/material_ui.dart`) replaces the three-delegate list (`GlobalCupertinoLocalizations.delegate`, `GlobalMaterialLocalizations.delegate`, `GlobalWidgetsLocalizations.delegate`) and automatically includes the Cupertino and Widgets delegates.

## Notes

- Formally deprecated in Flutter 3.50. The in-framework design libraries (`package:flutter/material.dart`, `package:flutter/cupertino.dart`) were opt-in only in 3.47 (3.47.7 did not deprecate them); the 3.50 page states "The in-framework design libraries are formally deprecated in Flutter 3.50." The breaking changes index lists this page under "Released in Flutter 3.50". Timeline: landed in 3.49.0-1.0.pre-295, in stable release 3.50.
- Related 3.50 change in `package:material_ui` 1.8.0: `DropdownButtonFormField` gained `enabled` and `onChanged` became optional (`dropdownbuttonformfield-enabled-parameter`).
- First captured against the docs.flutter.dev Markdown twin on 2026-11-14 (flutter/website `acea4202`); updated 2026-12-10 against `0a81940b79fd875949ceaee2c3dce47bf7cae2d0`.
- Starting in Flutter 3.47, version 1.0 of `material_ui` and `cupertino_ui` is published on pub.dev. Contributions to Material and Cupertino inside the core SDK were frozen starting in Flutter 3.44; the initial 1.0.0 versions match the frozen framework code. Future releases use semantic versioning; releases are planned weekly.
- If `dart fix` doesn't add the packages to `pubspec.yaml`, run `flutter pub add material_ui` / `flutter pub add cupertino_ui`, then run `dart fix` once more for remaining migrations and lint warnings such as import sorting.
- `MaterialUiCompatibilityBridge` injects theme and localization data downward so unmigrated children reading `Theme.of(context)` or `MaterialLocalizations.of(context)` keep working. It cannot resolve type mismatches when a dependency exposes, accepts, or returns in-framework SDK types in its public API (for example `FloatingActionButtonLocation`, `ColorScheme`, `TextTheme`); such dependencies must migrate first.
- Bridge details (2026-12 docs): `MaterialUiCompatibilityBridge` and `CupertinoUiCompatibilityBridge` are temporary and deprecated by design, so they trigger `deprecated_member_use` warnings; ignore with `// ignore: deprecated_member_use` while you need the bridge. The bridge doesn't provide the ancestors some unmigrated widgets look up: after migration, `Material`, `Scaffold` and `ScaffoldMessenger` come from `package:material_ui`, so unmigrated `InkWell`, `InkResponse`, `ListTile`, `TextField` (need `Material`), `Scaffold.of` and `ScaffoldMessenger.of` fail. There is no drop-in workaround for `Scaffold.of` / `ScaffoldMessenger.of` (a legacy `Scaffold` or `ScaffoldMessenger` doesn't connect to your app's); upgrade to a dependency version that uses `package:material_ui`. Most missing-ancestor checks are debug assertions skipped in release builds (often surfacing as "Null check operator used on a null value" on tap), so test migrated screens in debug mode.
- Localizations for `CupertinoApp`: with only Cupertino widgets use `GlobalCupertinoLocalizations.delegates` from `package:cupertino_ui`; if it also uses Material widgets from `package:material_ui`, use `GlobalMaterialLocalizations.delegates` (unlike `MaterialApp`, `CupertinoApp` adds no default `MaterialLocalizations` delegate, so Material widgets otherwise fail with "No MaterialLocalizations found").
- gen-l10n: starting in Flutter 3.50.2 (flutter/flutter PR 194500), `flutter gen-l10n` checks your `pubspec.yaml` dependencies and generates `AppLocalizations.localizationsDelegates` using `material_ui` or `cupertino_ui`; re-run `flutter gen-l10n` (or `flutter pub get`). In 3.50.0 and 3.50.1 (issue 191072) it still builds the list with the deprecated `flutter_localizations` delegates, causing `deprecated_member_use` warnings and English-only fallback for non-English locales when using `AppLocalizations.localizationsDelegates`; see the workaround above.
- Using migrated dependencies in an unmigrated app: if your app still uses `package:flutter/material.dart` and a dependency moves to `package:material_ui`, its widgets can't find your `MaterialLocalizations`, `Theme` (they fall back to the default light Material 3 theme, silently) or ancestor widgets, and `MaterialUiCompatibilityBridge` doesn't help in this direction. Migrate your app, or stay on the dependency's previous major version; as a partial workaround add `...material_ui.GlobalMaterialLocalizations.delegates` (import `package:material_ui/material_ui.dart as material_ui`) to the `MaterialApp` `localizationsDelegates` (or `GlobalCupertinoLocalizations.delegates` from `cupertino_ui` for `CupertinoApp`), which only prevents the localization crash. Package authors should point such users to this guidance in the changelog.
- Source: https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui (flutter/website `0a81940`, fetched 2026-12-10).
- Package authors: symbols and class names stay the same but are referenced from a new library, so treat the migration as a major version bump.
- Distance: this is Flutter's own Material (Dart) and Cupertino design library, distinct from Compose Material3 (android-compose-components) and from SwiftUI / UIKit (apple-swiftui, apple-uikit).

## Related

- [Breaking changes and migration guides](./breaking-changes.md)
- [Page transition builders reorganization](./decouple-page-transition-builders.md)
- [What's new in Flutter 3.50](./whats-new-3-50.md)
- [What's new in Flutter 3.47](./whats-new-3-47.md)
- [Added enabled to DropdownButtonFormField and made onChanged optional](./dropdownbuttonformfield-enabled-parameter.md)
