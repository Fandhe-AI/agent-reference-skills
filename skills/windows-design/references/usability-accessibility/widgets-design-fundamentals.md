# Widget design fundamentals

Layout, sizing, color/theming, margins, and typography guidance for designing a Windows widget UI.

## Signature / Usage

Widgets support three sizes — small, medium, large — as declared in the provider's manifest. Design for all three when practical and adapt the content to each size. Small/medium sizes surface more often in the dynamic feed (better discoverability); large widgets can display more information, while smaller ones should focus on the most important content or action.

| Size | Focus | Max touch targets |
|------|-------------|------|
| Small | One user interaction or key piece of information | 1 |
| Medium | Same focused experience as small, or slightly more functionality | 2-3 |
| Large | More information, still focused; or one immersive image/topic | 3-4 |

## Options / Props

| Property | Value |
|------|-------------|
| Widget margin | 16px in the illustrated default layout |
| Attribution area | 48px reserved for the header in the illustrated default layout; keep regular content outside it when using the default header |
| Container gutter | 4px between elements within a container |
| Spacing/sizing unit | Multiples of 4 epx (see [Screen sizes and breakpoints](./screen-sizes-breakpoints.md)) |
| Profile picture sizes | 96x96, 48x48, 32x32, or 24x24 px circular |
| Typography | Segoe UI; ramp: Caption 12/16, Body 14/20, Body Strong 14/20 (bolder), Body Large 18/24, Body Largest 18/24 (bolder), Subtitle 20/28 (bolder), Title 28/36 (bolder), all in epx |

### Type ramp (Adaptive Cards)

| Example | Size / Line height | Adaptive cards formula |
|---------|--------------------|------------------------|
| Caption | 12/16 epx | Small, Lighter |
| Body | 14/20 epx | Default, Lighter |
| Body (for hyperlinks) | 14/20 epx | Default, Lighter, Accent |
| Body Strong | 14/20 epx | Default, Bolder |
| Body Large | 18/24 epx | Medium, Lighter |
| Body Largest | 18/24 epx | Medium, Bolder |
| Subtitle | 20/28 epx | Large, Bolder |
| Title | 28/36 epx | Extra Large, Bolder |

## Notes

- Widgets support light and dark color modes with neutral color values auto-adjusted for optimal contrast; design separate light/dark visuals for each size.
- Contrast targets referenced: WCAG 2.0 AA 4.5:1 (normal text) / 3:1 (large text, 14pt bold+ or 18pt+); WCAG 2.1 3:1 for graphics/UI components; WCAG AAA 7:1 / 4.5:1.
- Titles and body copy use the default theme color; body copy may use the subtle version if it keeps sufficient contrast. Reserve the accent color for hyperlinks, and check the result in both light and dark themes in the Widgets Board.
- Where header customization is supported, a provider can set `header` to `null` to extend content into the header region, but that region isn't clickable.
- In the illustrated layout, only pagination dots occupy the right and bottom margins.
- The "Adaptive cards formula" column of the type ramp table gives the corresponding template properties; the target host controls their rendered appearance.
- Tooltips may be used only for truncated title text, not for body text.
- Adaptive Card examples use host-rendered controls. Apply the same design principles to HTML web widgets, but verify their layout in the target host rather than relying on an Adaptive Cards Designer preview.
- Source: https://learn.microsoft.com/en-us/windows/apps/design/widgets/widgets-design-fundamentals (retrieved 2026-12-23, windows-dev-docs main 9faccce8e)

## Related

- [Widget states and built-in UI components](./widgets-states-and-ui.md)
- [Widget interaction design guidance](./widgets-interaction-design.md)
- [Integrate with the widget picker](./widgets-picker-integration.md)
- [Widget principles](./widgets-principles.md)
