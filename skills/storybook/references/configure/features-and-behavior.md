# Features and Behavior

> **Note:** This page has moved to `/docs/configure/user-interface/features-and-behavior` in the current documentation.

Configure Storybook's UI layout and behavioral features via the `addons.setConfig()` API.

## Overview

UI layout and feature flags are configured in `.storybook/manager.js|ts` using `addons.setConfig()`. This controls panel sizes, toolbar visibility, keyboard shortcuts, and more.

## Configuration

```javascript
// .storybook/manager.js
import { addons } from 'storybook/manager-api';

addons.setConfig({
  layout: {
    navSize: 300,
    bottomPanelHeight: 300,
    rightPanelWidth: 300,
    panelPosition: 'bottom',
    showToolbar: true,
    initialActive: 'sidebar',
  },
  ui: {
    enableShortcuts: true,
  },
  theme: undefined,
  selectedPanel: undefined,
  layoutCustomisations: {
    showSidebar(state, defaultValue) {
      return state.storyId === 'landing' ? false : defaultValue;
    },
    showToolbar(state, defaultValue) {
      return state.viewMode === 'docs' ? false : defaultValue;
    },
  },
  sidebar: {
    showRoots: false,
    collapsedRoots: ['other'],
  },
  toolbar: {
    title: { hidden: false },
    zoom: { hidden: false },
    eject: { hidden: false },
    copy: { hidden: false },
    fullscreen: { hidden: false },
  },
});
```

## Top-level Options

| Name | Type | Description |
|------|------|-------------|
| `layout` | object | Layout options (see Layout Properties), e.g. `{ navSize: 300 }` |
| `ui` | object | UI options (see below), e.g. `{ enableShortcuts: true }` |
| `theme` | object | Storybook theme |
| `selectedPanel` | string | Id to select an addon panel, e.g. `'storybook/actions/panel'` |
| `layoutCustomisations` | object | Layout customisation functions (`showSidebar`, `showPanel`, `showToolbar`) |
| `sidebar` | object | Sidebar options (see below) |
| `toolbar` | object | Modify the tools in the toolbar using the addon id, e.g. `{ fullscreen: { hidden: false } }` |

## Layout Properties

Configurable under the `layout` namespace:

| Property | Type | Description |
|----------|------|-------------|
| `navSize` | number (px) | Width of the sidebar showing story list |
| `bottomPanelHeight` | number (px) | Height of the addon panel in bottom position |
| `rightPanelWidth` | number (px) | Width of the addon panel in right position |
| `panelPosition` | `'bottom'` \| `'right'` | Default addon panel position |
| `showNav` | boolean | Show/hide the sidebar |
| `showPanel` | boolean | Show/hide the addon panel |
| `showToolbar` | boolean | Show/hide the toolbar |
| `initialActive` | `'sidebar'` \| `'canvas'` \| `'addons'` | Default active tab on mobile |

Configurable under the `ui` namespace: `enableShortcuts` (boolean, enable/disable keyboard shortcuts).

## Sidebar Properties

Configurable under the `sidebar` namespace:

| Property | Type | Description |
|----------|------|-------------|
| `showRoots` | boolean | Display the top-level nodes as a "root" in the sidebar |
| `collapsedRoots` | array | Set of root node IDs to visually collapse by default |
| `renderAriaLabel` | function | Custom ARIA label for tree nodes; must return a human-readable string, e.g. `(item, api, context) => item.name + (item.tags.includes('deprecated') ? ' (deprecated)' : '')` |
| `renderLabel` | function | Custom label for tree nodes; must return a ReactNode, e.g. `(item, api, context) => <abbr title="...">{item.name}</abbr>` |

Storybook calls `sidebar.renderLabel` and `sidebar.renderAriaLabel` for every tree node in the sidebar, and in the bottom bar of the mobile layout for the current entry and its parents. If `renderLabel` adds extra UI elements, remove them when `location` is `bottom-bar`. Both receive `item` (`API_HashEntry`, the index entry rendered), `api` (the Storybook API instance), and `context` (`{ isMobile: boolean; location: 'sidebar' | 'bottom-bar' }`).

## Dynamic Layout via Functions

Adapted (not in the official docs): the path comment reads `.storybook/manager.js` (the official snippet writes `./storybook/manager.js`).

```js
// .storybook/manager.js
import { addons } from 'storybook/manager-api';

addons.setConfig({
  layoutCustomisations: {
    // Hide the sidebar on the landing page, which has its own nav links to other pages.
    showSidebar(state, defaultValue) {
      if (state.storyId === 'landing' && state.viewMode === 'docs') {
        return false;
      }

      return defaultValue;
    },
  },
});
```

Adapted (not in the official docs): the path comment reads `.storybook/manager.js` (the official snippet writes `./storybook/manager.js`).

```js
// .storybook/manager.js
import { addons } from 'storybook/manager-api';

addons.setConfig({
  layoutCustomisations: {
    showPanel(state, defaultValue) {
      const tags = state.index?.[state.storyId]?.tags ?? [];

      // Hide the panel on stories designed to showcase multiple variants or usage examples.
      if (tags.includes('showcase') || tags.includes('kitchensink')) {
        return false;
      }

      return defaultValue;
    },
  },
});
```

## URL Parameters

| Parameter | Values | Description |
|-----------|--------|-------------|
| `shortcuts` (`ui.enableShortcuts`) | `false` | Disable keyboard shortcuts |
| `full` | `true\|false` | Toggle fullscreen mode |
| `nav` | `true\|false` | Show/hide sidebar |
| `panel` | `false\|'right'\|'bottom'` | Control panel visibility |
| `addonPanel` (`selectedPanel`) | any panel ID | Select an addon panel |
| `instrument` | `true\|false` | — (no description in the docs) |
| `statuses` | semicolon-separated `new`, `modified`, `related` | Prefix a value with `!` to exclude it |

## Notes

- Storybook 11: the top-level `layout` and `ui` options (e.g. `navSize`, `enableShortcuts` directly in `setConfig`) are removed; they must be nested under `layout` and `ui`. Run `npx storybook automigrate set-config-layout` to move them
- The `showTabs` / `tabs` URL parameter is no longer listed in the Storybook 11 docs
- Visibility functions (`showSidebar`, `showPanel`, `showToolbar`) go under `layoutCustomisations`, not at the top level of `setConfig`
- Adapted from the official docs: the path comments of the two `Dynamic Layout via Functions` examples are `.storybook/manager.js` (the official snippets write `./storybook/manager.js`)
- Change detection status icons in the sidebar are described in [change-detection.md](./change-detection.md)
- Source: https://storybook.js.org/docs/configure/user-interface/features-and-behavior (Storybook v11.0.3, retrieved 2026-12-10)
- If hiding the sidebar via `showSidebar`, ensure the displayed page provides an alternative means of navigation
- Misusing layout customization functions can make Storybook navigation impossible

## Related

- [Theming](./theming.md)
- [Sidebar and URLs](./sidebar-and-urls.md)
- [Story Layout](./story-layout.md)
