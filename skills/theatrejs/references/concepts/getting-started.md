# Getting Started

Minimal setup to author and play back a Theatre.js animation in a browser without a bundler (CDN approach). The same Project / Sheet / Object / `onValuesChange` pattern applies to all integrations.

## Signature / Usage

Adapted (not in the official docs): the browser-bundles version is updated from the pre-release pin in the official guide to 0.7.2.

```html
<script type="module">
  // 1. Import core + studio bundle from CDN (development)
  import 'https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/core-and-studio.js'

  // We can now access Theatre.core and Theatre.studio from here
  const { core, studio } = Theatre

  studio.initialize() // Start the Theatre.js UI

  // 2. Create the Project → Sheet → Object hierarchy
  const project = core.getProject('My Animation')
  const sheet = project.sheet('Scene')
  const box = document.getElementById('box')

  const obj = sheet.object('Box', {
    y: core.types.number(0, { range: [-200, 200] }),
    opacity: core.types.number(1, { range: [0, 1] }),
  })

  // 3. React to value changes and apply to DOM
  obj.onValuesChange(({ y, opacity }) => {
    box.style.transform = `translateY(${y}px)`
    box.style.opacity = String(opacity)
  })
</script>
```

**Production** — after exporting the state JSON via Studio:

```javascript
// With a bundler: core-only, no Studio
import { getProject } from '@theatre/core'
import projectState from './state.json'

const project = getProject('My Animation', { state: projectState })
project.ready.then(() =>
  project.sheet('Scene').sequence.play({ iterationCount: Infinity })
)
```

## Notes

- Version basis: the official HTML/SVG getting-started guide pins the pre-release `@theatre/browser-bundles@0.5.0-insiders.88df1ef`; this page pins the stable 0.7.2 release instead
- Three.js and React Three Fiber have dedicated getting-started guides with framework-specific idioms
- The core-only bundle (`@theatre/core`) is used in production; the combined bundle (`core-and-studio`) is for development only
- CDN production step (official HTML/SVG guide): replace `core-and-studio.js` in the import URL with `core-only.min.js`; only `Theatre.core` is then available, so remove all `Theatre.studio.initialize()` calls. With a bundler, do not import `@theatre/studio` in production builds
- The CDN snippet needs no bundler because the bundle exposes a global `Theatre`; the bare specifier `@theatre/studio` only resolves with a bundler (as in the THREE.js guide)
- `obj.onValuesChange()` fires once with the current values when subscribing, then each time the values change
- Adapted: the CDN URL pins 0.7.2; both `core-and-studio.js` and `core-only.min.js` of that version define the `Theatre` global.
- Source: https://www.theatrejs.com/docs/latest/getting-started/with-html-svg (fetched 2026-12-24), https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/ and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/core/src/coreExports.ts

## Related

- [Overview](./overview.md)
- [Project](./project.md)
- [Sheet](./sheet.md)
- [Sheet Object](./sheet-object.md)
- [State](./state.md)
