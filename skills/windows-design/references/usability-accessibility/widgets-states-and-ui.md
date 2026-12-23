# Widget states and built-in UI components

The different states a widget can be in on the Widgets Board, and the UI the Widgets host supplies, including what a provider can customize.

## Signature / Usage

| State | Owner | Description |
|------|-------------|------|
| Default | App | Normal running state; the primary, fully-implemented experience (should not be empty before user configuration) |
| Signed-out | App | Shown when the user must sign in; present non-personalized content instead of blocking the widget. If that content is a placeholder rather than personalized or actionable information, set `WidgetUpdateRequestOptions.IsPlaceholderContent` to `true` |
| Error | System | Shown when the Widgets Board can't retrieve layout/data; system renders the header, an error message, and a reload button; cached-content timestamp shown as minutes (if <1h) or rounded hours |
| Customization | App (JSON template) | Since Windows App SDK 1.4, provides controls for the user to customize widget appearance/data, defined via a JSON customization template |

## Options / Props

| Built-in component | Description |
|------|-------------|
| Context menu | Opens from the widget's three-dot button; users choose a supported size, unpin the widget, and open its customization UI if the provider declares `IsCustomizable` in the manifest |
| Attribution area | Header rendered by default from the widget name and icon in the package manifest; the default title bar can navigate to the manifest's `AdditionalInfoUri`. Where the host supports header customization, a provider can override the text and icon, or set `header` to `null` |

## Notes

- **DO**: make the default state feel personal, show engaging content the user can act on immediately, mirror the parent app's UI within widget constraints, and use generous spacing between elements.
- **DON'T**: use the widget for generic commercial offers, or design busy/complex layouts.
- Providers don't control all host UI, but they can declare customization support and override the header where the host supports it.
- Content extended into an empty header (`header: null`) isn't clickable; this restriction doesn't disable the default title bar's `AdditionalInfoUri` navigation.
- The host may prioritize widgets with customized content over widgets with placeholder content. Use the widget host properties to account for interaction restrictions when the user context isn't authenticated.
- Long widget-partner names are truncated at 15 characters max when showing a cached-content message.
- Source: https://learn.microsoft.com/en-us/windows/apps/design/widgets/widgets-states-and-ui (retrieved 2026-12-23, windows-dev-docs main 9faccce8e)

## Related

- [Widget design fundamentals](./widgets-design-fundamentals.md)
- [Widget interaction design guidance](./widgets-interaction-design.md)
- [Widget principles](./widgets-principles.md)
