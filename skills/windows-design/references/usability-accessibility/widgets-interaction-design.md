# Widget interaction design guidance

Interaction design patterns for Windows widgets: navigation, containers, image links, pagination, hyperlinks, and dropdown menus.

## Signature / Usage

A widget has a single primary page; clicking a call to action should launch the associated app or website rather than implementing the action inline. Never navigate to a different in-widget view on click.

| Widget size | Maximum touchpoints |
|------|-------------|
| Small | 1 |
| Medium | 3 |
| Large | 4 |

## Options / Props

| Element | Guidance |
|------|-------------|
| Containers | Group visual elements into rows/columns forming a hierarchical grid structure |
| Image links | Grid-arranged tappable images |
| Pagination | Dots aligned horizontally or vertically; navigation arrows appear on cursor hover; the larger dot indicates the active page |
| Hyperlinks | Underline appears on hover; must not share the same screen region as pagination dots |
| Dropdown menus | A host-rendered dropdown can extend beyond the card boundary; menus should dismiss when the user clicks outside them |

## Notes

- Don't design the widget around **Pivots** that switch between unrelated experiences, **second-level pages** for detailed tasks, or vertical/horizontal **scrolling** to reach the primary information.
- These are design constraints for a glanceable experience, not a statement that HTML web content can't implement scrolling or navigation. For a web widget, keep content usable within each supported size and move detailed tasks to the app or website.
- Don't assume that custom HTML or a web widget's menus can render outside their content area; test menu placement and clipping in the target host.
- Pagination navigation arrows are hover-triggered, not always visible.
- Source: https://learn.microsoft.com/en-us/windows/apps/design/widgets/widgets-interaction-design (retrieved 2026-12-23, windows-dev-docs main 9faccce8e)

## Related

- [Widget design fundamentals](./widgets-design-fundamentals.md)
- [Widget states and built-in UI components](./widgets-states-and-ui.md)
- [Widget principles](./widgets-principles.md)
