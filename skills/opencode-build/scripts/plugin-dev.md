---
source: https://opencode.ai/docs/build/plugins/
---

# Plugin development commands

Commands for setting up, running, bundling, packing, publishing, and updating OpenCode plugins (server / TUI / GUI / Effect).

## Signature / Usage

### Install Effect plugin dev dependencies

Source: https://opencode.ai/docs/build/plugins/effect/

```sh
bun add --peer @opencode/plugin effect@4.0.1
```

### Run and inspect a GUI plugin

Source: https://opencode.ai/docs/build/plugins/gui/#run-and-reload

Run a plugin folder, or a folder of them, for one launch without asking (`<folder>` is a placeholder):

```sh
opencode-desktop --plugin-dir <folder>
```

Print every plugin, where it runs from, its state, and what it contributed:

```sh
opencode-desktop --plugin-index
```

### Bundle an npm package into a GUI plugin

Source: https://opencode.ai/docs/build/plugins/gui/#editor-types-and-bundling (only needed to pre-bundle an npm package into a single CommonJS file)

```sh
esbuild src/gui.ts --bundle --format=cjs --target=es2021 \
  --external:@opencode/* --external:@rune/* --outfile=gui/init.js
```

### Pack and install a local tarball (Effect plugin)

Test the installed package rather than only a workspace-linked copy.

```sh
bun pm pack
bun add ./opencode-acme-effect-plugin-1.0.0.tgz
```

### Publish to npm

Source: https://opencode.ai/docs/build/plugins/

```bash
npm publish
```

### Update or remove an installed plugin

Source: https://opencode.ai/docs/plugins/

```bash
# Update every outdated package
opencode plugin update
# Update one configured package
opencode plugin update opencode-acme-plugin
# Remove a plugin
opencode plugin remove opencode-acme-plugin@1.2.0
```

## Notes

- `npm publish` publishes to the public registry and is not reversible in practice; check `package.json` `name`, `version`, and `files` first, and include the GUI folder through `files`.
- Do not bundle `effect` into the published artifact; mark `effect` and `effect/*` external if a bundler is used.
- `opencode-desktop --plugin-dir` runs the plugin without the approval prompt. Use it only for folders whose code you trust.
- `opencode plugin add` and `list` are documented in the Configure plugins page, not here.
- OpenCode plugins, commands, and plugin hooks are distinct from Claude Code (anthropic-claude-code-extend / anthropic-claude-code-admin) equivalents.
- Sources: the pages above (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [Install client, SDK, and AI packages](./install.md)
- https://opencode.ai/docs/build/plugins/gui/
- https://opencode.ai/docs/build/plugins/effect/
- https://opencode.ai/docs/plugins/
