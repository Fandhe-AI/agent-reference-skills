# Changelog

The official changelog documenting notable changes across Ark UI versions, organized chronologically from most recent to oldest.

## Signature / Usage

Each release is an entry in `CHANGELOG.md` format (`## [version] - date`, then `### Added` / `### Fixed` / `### Changed` / `### Removed`). Example entry (latest at time of writing).

```markdown
## [5.40.3] - 2026-12-10

### Fixed

- **Carousel**: Fix autoplay restarting the page's delay when it resumes on the same page.

- **Combobox, Select**: Fix the list jumping to the top while its exit animation plays. It now resets when the list
  opens again.

- **Navigation Menu**: Fix a menu opened through `defaultValue` or an initial `value` not measuring its viewport or
  closing on Escape and outside click.
```

## Notes

- Format follows Keep a Changelog conventions: version headers with semver and date (e.g. `[5.40.3] - 2026-12-10`), sectioned into Added, Fixed, Changed, and Removed.
- Breaking changes are explicitly marked per version.
- Markdown source available via the page's "View as markdown" toolbar option, or directly at `https://ark-ui.com/docs/overview/changelog.mdx`.
- Version 5.0.0 marked a major performance overhaul (1.5x-4x improvement) by moving to React's native reactive primitives.
- Version 5.37.0 introduced `data-side` attributes to placement-aware parts and the new `DateInput` component.
- Version 5.38.0 added `hideMode` (`'display-none' | 'activity'`), Number Input `largeStep` / `smallStep`, Slider `largeStep`, `data-autofocus` / `data-no-autofocus` (Dialog and Drawer), and Focus Trap `persistentElements`.
- Version 5.38.2 fixed an XSS vector in the Tags Input hidden element that measures input width (it now uses `textContent` instead of `innerHTML`).
- Version 5.39.0 added Toc [New] (preview; the API may still change), the `hotkeys` entrypoint [New], and Presence `onEnterComplete`.
- Version 5.39.2 fixed the missing `./hotkeys` and `./interaction` entrypoints in the published `exports` map.
- Version 5.39.3 (2026-10-05) is an earlier release covered in detail on the component pages (Tour / Toast / Field / ImageCropper notes).
- Version 5.40.0 added Pagination `type="link"` anchor rendering; Combobox `loading`; `modifiers` on Combobox / Menu `navigate` and `onSelect`; Toc `multiple` and `getNavProps()`; `api.modal` on Dialog / Drawer; Tour `scrollToTargetFn` and `data-instant`. Breaking-leaning changes: `Toc.Nav` renders `data-part="nav"` (was `root`), LiveRegion regions lost their `id` (select with `[data-live-announcer]`; the old `#__live-region__` selector no longer matches), Steps `aria-current="step"` moved to the trigger, PasswordInput trigger lost `aria-expanded`, Tour content uses the `dialog` role.
- Version 5.40.1 (2026-11-23) needs migration in two places: Floating Panel no longer sets an inline `z-index` (add `z-index: var(--z-index)` to the positioner), and the Date Picker `viewTrigger` translation is now the trigger's `aria-description` instead of its `aria-label`.
- Version 5.40.1 also added Menu `initialFocusEl` / `finalFocusEl`, Tour `targetTimeout`, the Date Input `segmentLabel` and Combobox `highlightedItem` (Apple platforms) translations, and space-separated color syntax in Color Picker. It fixed, among others, popups closing each other, Hotkeys `store.subscribe` not firing for some selectors, and (React) components not picking up prop changes made while mounted inside a hidden `<Activity>` before its first reveal.
- Version 5.40.2 (2026-12-10) added `invalid` to Rating Group and Signature Pad, `data-readonly` on Signature Pad and `data-in-range` on Slider markers. It fixed, among others, (React) inputs focused on mount (`autoFocus`) not entering their focused state, File Upload rejecting more than the excess over `maxFiles`, Listbox `selectAll()` selecting disabled options, and several Toast stacking issues.
- Version 5.40.3 (2026-12-10) fixed Carousel autoplay restarting the page delay on resume, the Combobox / Select list jumping to the top during the exit animation, and Navigation Menu opened through `defaultValue` or an initial `value` not measuring its viewport or closing.
- Source: https://github.com/chakra-ui/ark/blob/8ba3f39d38cc5dfcd9b0b7c0f0135911d0e8e215/packages/react/CHANGELOG.md (@ark-ui/react 5.40.3, tag commit `8ba3f39`, fetched 2026-12-23; npm `latest` 5.40.3 published 2026-12-10, `next` 6.0.0-next.0)

## Related

- [About](./about.md)
