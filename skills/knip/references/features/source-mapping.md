# Source Mapping

Source: https://knip.dev/features/source-mapping

## Overview

Knip is mostly interested in source code. Analyzing build artifacts hurts performance and leads to false positives. Source mapping resolves this by mapping based on `tsconfig.json` settings.

## Signature / Usage

### Example: package.json

Given `tsconfig.json` with `outDir: "dist"`:

- Files NOT in `outDir` → included as entry files directly
- Files IN `dist` → mapped to source equivalents in `src`

Extension list: js, mjs, cjs, jsx, ts, tsx, mts, cts.

Using `./dist/*.js` means all files matching `./src/**/*.{js,ts}` are added as entry files.

### Example: Monorepo

When importing from `@org/shared` with `"main": "dist/index.js"`:

1. Module resolver locates `dist/index.js`
2. Knip maps to source file using `tsconfig.json` `outDir`
3. If `src/index.ts` exists, uses that instead

### Example: source conditions

Source-first monorepos may expose source files directly through a custom condition in `package.json#exports` or `#imports` maps:

```json title="package.json"
{
  "name": "@org/shared",
  "exports": {
    ".": {
      "@org/source": "./src/index.ts",
      "types": "./dist/index.d.ts",
      "default": "./dist/index.js"
    }
  }
}
```

When module resolution fails because the targets aren't built, Knip falls back to the first conditional target of the workspace package that exists on disk, regardless of the condition's name. No build step or configuration required.

### Example: scripts and plugins

Scripts and plugins may point into `outDir` as well:

```json title="package.json"
{
  "scripts": {
    "start": "node dist/server.js"
  }
}
```

- With `outDir` set to `dist` in `tsconfig.json`, Knip uses `src/server.ts` as the entry file if it exists, instead of `dist/server.js`
- The same goes for file paths that plugins find in configuration files, such as the `script` of a PM2 app
- If `dist/server.js` exists and is not git-ignored, Knip reports it as an unused file
- A root script that points into another workspace, such as `node packages/app/dist/server.js`, is not mapped. Add the source file to the `entry` files of that workspace instead

### Limitations

- Mapping is based on `tsconfig.json`. Some build tools write to an output directory that `tsconfig.json` does not describe: the `@sveltejs/package` and Ember plugins implement `resolveOutDirs` to add the directories of `svelte-package` and `@embroider/addon-dev`, respectively
- Projects may require compiling artifacts to `outDir` before Knip can apply source mapping

## Notes

- Source: https://knip.dev/features/source-mapping (knip@6.57.0 docs, retrieved 2026-12-23)
