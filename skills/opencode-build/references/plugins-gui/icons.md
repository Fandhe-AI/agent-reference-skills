---
source: https://opencode.ai/docs/build/plugins/gui/#icons
---

# Icons

Every `icon` field of the GUI SDK takes an `IconName`: one of the app's own icons, or an SVG icon the plugin declares in `Plugin.define({ icons })` and reads from `ctx.icons`.

## Signature / Usage

Every `icon` field of the SDK, and `ctx.ui.Icon`, takes an `IconName`: the name of one of the app's own icons, or of
an icon your plugin declares. Any other string fails to compile.

```ts
ctx.add(TitlebarItem, () => ({ id: "sync", label: ctx.t("sync"), icon: "server", run: () => sync() }))
```

### Declare your own icons

For artwork the app does not have, such as your product's mark, keep the SVG file in your package and declare it in
`icons`. Import the file with `?raw`, which the `gui()` preset bundles as text.

```ts title="src/gui/definition.ts"
import { Plugin } from "@opencode/plugin/gui"
import logo from "./icons/logo.svg?raw"

export const definition = Plugin.define({
  icons: { logo },
})
```

Then pass the icon's name from `ctx.icons` wherever an `IconName` goes.

```tsx title="src/gui/window.tsx"
import { ComposerPill, Slot, type Plugin } from "@opencode/plugin/gui"
import type { definition } from "./definition"

export const setup: Plugin.Setup<typeof definition> = (ctx) => {
  ctx.add(ComposerPill, {
    id: "sync",
    show: () => ({ label: ctx.t("synced"), icon: ctx.icons.logo, tone: "success" }),
  })

  ctx.add(Slot, { at: "window.bottom", render: () => <ctx.ui.Icon name={ctx.icons.logo} size="small" /> })
}
```

- `ctx.icons` has one name for each icon you declare. A name you did not declare fails to compile.
- The host registers your icons before `setup` runs and withdraws them when the plugin goes away.
- A value that is not an SVG document fails the plugin when it starts.
- For the `?raw` import to type-check, add `"vite/client"` to `types` in your `tsconfig.json`.

### Draw an icon

The host draws your icon as it draws its own: at the size and in the color of the place that shows it.

```xml title="src/gui/icons/logo.svg"
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none">
  <circle cx="8" cy="8" r="6.5" stroke="currentColor" />
  <path d="M5 8.5 7 10.5 11 6" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" />
</svg>
```

- The `viewBox` frames the drawing, or the `width` and `height` when there is none. The host scales it to 14, 16 or
  20 pixels, so draw on a 16-pixel grid.
- Draw with `currentColor`. The icon then takes the color of its place, such as a pill's `tone` or a menu row's muted
  icon color.
- An `id` in the drawing belongs to the whole window. Keep ids unique, or leave them out.

### Animate an icon

An icon can move, for example to show that work is in progress. Use SVG animation elements, such as `animate` and
`animateTransform`, inside the file.

```xml title="src/gui/icons/working.svg"
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none">
  <circle cx="8" cy="8" r="6.5" stroke="currentColor" />
  <circle cx="8" cy="8" r="2" fill="currentColor">
    <animate attributeName="r" values="2;4.5;2" dur="2.4s" repeatCount="indefinite" />
  </circle>
</svg>
```

- Every place that shows the icon moves in step.
- The animation goes on while the host renders the place again, such as when a pill's `show` runs again.
- Under the user's reduced motion setting, the host holds every icon on its first frame. Make the first frame the
  resting drawing.
- An icon that no place shows costs nothing.

### Stored icon names

An icon's name is a string, `<plugin id>:<name>`, so the host stores it like the name of one of its own icons. A
[composer note or quote](./composer.md#attach-to-the-composer) keeps it with the draft and the sent message, and a
[closed tab](./panel.md#reopen-closed-tabs) keeps it with the session's layout.

```ts
ctx.screen.current()?.composer.attach({
  type: "note",
  origin: ctx.id,
  commentID: crypto.randomUUID(),
  label: "button#submit",
  icon: ctx.icons.logo,
  subject: 'element <button id="submit">Save</button>',
  comment: "",
})
```

- While your plugin is not active, the icon draws nothing and keeps its size.
- Read the name from `ctx.icons` where you use it. A name written by hand fails to compile.

#### Reference

```ts
type IconName = AppIconName | PluginIconName

// One of the app's own icons, such as "folder", "github" or "terminal".
type AppIconName = string

// The name of an icon the plugin declared, from ctx.icons.
type PluginIconName = string

interface Declarations {
  icons?: Record<string, string>
}

interface SetupContext<D> extends Context {
  icons: Record<string, PluginIconName>
}
```

## Notes

- Source inconsistency: the reference above types `AppIconName` as `string`, while the published `@opencode/plugin` 2.5.1 declaration (`dist/gui/icon-name.d.ts`) types it as a union of the app's icon names (for example `"folder"`, `"github"`, `"terminal"`). With the simplified definitions shown above, any string is accepted; it is the published package's union type that rejects names outside the app's icon set at compile time.
- Experimental: the GUI plugin API (`@opencode/plugin/gui`) is experimental. Added after v2.3.0.
- Source: https://opencode.ai/docs/build/plugins/gui/#icons (OpenCode v2.5.1, tag `v2.5.1`, retrieved 2026-12-10).

## Related

- [Define the GUI plugin](./define-plugin.md)
- [Composer pill](./composer-pill.md)
- [UI components](./ui-components.md)
