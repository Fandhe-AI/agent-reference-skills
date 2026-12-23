---
source: https://opencode.ai/docs/build/plugins/gui/#editor-types-and-bundling
---

# Editor types and bundling

OpenCode Desktop loads the source directly. Add editor types, and bundle only to include an npm package.

## Signature / Usage

`@opencode/plugin` ships type declarations for both `.js` and `.ts` plugins. Add a `tsconfig.json` inside the GUI
folder.

```json title="gui/tsconfig.json"
{
  "extends": "@opencode/plugin/gui-experimental/tsconfig.json"
}
```

That base config turns on `ES2021`, `checkJs`, and `strict`. If you pre-bundle an npm package into a single CommonJS
file, bundle it with `esbuild`.

```sh
esbuild src/gui.ts --bundle --format=cjs --target=es2021 \
  --external:@opencode/* --external:@rune/* --outfile=gui/init.js
```

- Keep every file under 2 MiB and target `ES2021` (avoid `#private` fields and `static {}` blocks).
- Do not pass circular objects across host boundaries, and avoid `Symbol()` keys and `Proxy`.
- Emit native `class` syntax instead of ES5-downleveled `new fn()` helper classes.

## Notes

- Changed after v2.5.1: the Vite preset `gui()` (`@opencode/plugin/gui/vite`) is gone. No build step is needed.
- The guide says the base config turns on `ES2021`. In the package it sets `target` `ES2021` and `lib` `ES2023`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#editor-types-and-bundling (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Package](./package.md)
- [Manifest and folder](./define-plugin.md)
