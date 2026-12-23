# Widget principles

Five principles guide the design of Windows widgets: Glanceable, Focused & Useful, Predictable & Calm, User-Anchored, and Timely.

## Signature / Usage

Planning your app's widget experience:

1. Identify the content or actions most worth quick access to without opening the app or website, weighing them against the widget principles below.
2. Decide how many separate widgets the app should support — a single widget should focus on one specific purpose.
3. Decide the content for each widget across its small/medium/large sizes: the purpose stays the same, but the amount of information expands with size.
4. Design the click targets/deep links the widget exposes, so interactions navigate users directly into the app or website.
5. Choose the provider implementation and content format: a packaged Win32 desktop app can supply Adaptive Card content or use the web widget APIs to display HTML; a Progressive Web App (PWA) uses widget definitions in its web app manifest and handles events in a service worker.

## Options / Props

| Principle | Guidance |
|---|---|
| Glanceable | A widget should immediately deliver its primary value to the user. |
| Focused & Useful | A widget should serve one clear, primary purpose. |
| Predictable & Calm | A widget's behaviors and patterns help users complete tasks predictably. |
| User-Anchored | A widget should reflect the user's needs, preferences and intents. Content should be based on the user's own data or explicitly stated interests. |
| Timely | A widget should surface relevant information at the right time and in the right context. |

## Notes

- Adhering to these principles helps ensure the Widgets Board provides a consistent and familiar experience across all widgets.
- Web widgets are available only to users in the European Economic Area (EEA); check the web widget requirements before selecting HTML content.
- The Adaptive Cards Designer's renderer and host options aren't a substitute for testing in Windows, and the Designer doesn't edit a web widget's HTML.
- Source: https://learn.microsoft.com/en-us/windows/apps/design/widgets/ (retrieved 2026-12-23, windows-dev-docs main 9faccce8e)

## Related

- [Widget design fundamentals](./widgets-design-fundamentals.md)
- [Widget interaction design guidance](./widgets-interaction-design.md)
- [Widget states and built-in UI components](./widgets-states-and-ui.md)
- [Integrate with the widget picker](./widgets-picker-integration.md)
