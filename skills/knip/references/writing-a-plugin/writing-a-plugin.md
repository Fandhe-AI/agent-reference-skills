# Writing A Plugin

Source: https://knip.dev/writing-a-plugin

## Overview

Plugins accomplish at least one of:
1. Define entry file patterns
2. Find dependencies in configuration files

## Basic Entry Plugin (Tailwind)

```ts
import type { Plugin } from '../../types/config.js';

const title = 'Tailwind';

const enablers = ['tailwindcss'];

const entry = ['tailwind.config.{js,cjs,mjs,ts}'];

const plugin: Plugin = {
  title,
  enablers,
  entry,
};

export default plugin;
```

### Properties

- **title**: Display name
- **enablers**: Dependency names (regex supported). The plugin is enabled if a match is found in the `dependencies` or `devDependencies` in `package.json`
- **isEnabled**: Optional function that replaces the `enablers` check. Implement it only if a dependency in `package.json` isn't enough to tell whether the plugin should be enabled
- **entry**: File patterns added as entry files

## Config File Parsing (NYC)

```ts
import { toModule } from '../../util/input.js';
import type { NycConfig } from './types.js';
import type { Plugin, ResolveConfig } from '../../types/config.js';

const title = 'nyc';

const enablers = ['nyc'];

const config = [
  '.nycrc',
  '.nycrc.{json,yml,yaml}',
  'nyc.config.{js,cjs,mjs}',
  'package.json',
];

const resolveConfig: ResolveConfig<NycConfig> = config => {
  const extend = config?.extends ?? [];
  const requires = config?.require ?? [];
  return [extend, requires].flat().map(id => toModule(id));
};

const plugin: Plugin = {
  title,
  enablers,
  config,
  resolveConfig,
};

export default plugin;
```

- **config**: Configuration file locations
- **resolveConfig**: Processes config values, returns entries/dependencies

## Entry Pattern Customization (Mocha)

```ts
const entry = ['**/test/*.{js,cjs,mjs}'];

const resolveConfig: ResolveConfig<MochaConfig> = localConfig => {
  const entryPatterns = localConfig.spec ? [localConfig.spec].flat() : entry;
  return entryPatterns.map(id => toEntry(id));
};

export default {
  entry,
  resolveConfig,
};
```

## AST Processing (Astro)

```ts
import type { Program } from 'oxc-parser';
import {
  findCallArg,
  getDefaultImportName,
  getImportMap,
  getPropertyValues,
} from '../../typescript/ast-helpers.ts';

const title = 'Astro';

const production = [
  'src/pages/**/*.{astro,mdx,js,ts}',
  'src/content/**/*.mdx',
  'src/middleware.{js,ts}',
  'src/actions/index.{js,ts}',
];

const getComponentPaths = (program: Program) => {
  const importMap = getImportMap(program);
  const importName = getDefaultImportName(importMap, '@astrojs/starlight');
  if (!importName) return new Set<string>();
  const starlightConfig = findCallArg(program, importName);
  return getPropertyValues(starlightConfig, 'components');
};

const resolveFromAST: ResolveFromAST = (program: Program) => {
  const componentPaths = getComponentPaths(program);
  return [...production, ...componentPaths].map(id =>
    toEntry(id, { production: true })
  );
};

const plugin: Plugin = {
  title,
  production,
  resolveFromAST,
};

export default plugin;
```

`resolveFromAST` accesses dynamic configuration values not available in parsed objects.

When `resolveFromAST` returns a plain array, including `[]`, Knip combines it with any inputs from `resolveConfig`. If the AST supplies all inputs for a JavaScript or TypeScript config, return `{ inputs, isLoadConfig: false }` to skip loading that file. For other file types or an AST with parse errors, Knip discards the object result and follows the plugin's usual loading behavior.

## Custom Resolution (Fallback)

```ts
const resolve: Resolve = async options => {
  return toDependency('troublesome', { optional: true });
};
```

## Creating New Plugins

```sh
cd packages/knip
pnpm create-plugin --name tool
```

Generates source, test files, and fixtures. Run tests:

```sh
node --test test/plugins/tool.test.ts
bun test test/plugins/tool.test.ts
```

## Supported Config Formats

JSON, YAML, TOML, JavaScript, TypeScript, plain text.

## Notes

- Use `entry` instead of `config` when the config file has no entry-point options or string dependency references; Knip would only add the `config` files as entry files anyway
- Input helpers such as `toModule`, `toEntryPath` and `toEntry` tell Knip what a plugin found and how to handle it; choose the helper that matches the tool's input (see Inputs). The earlier `toDeferResolve` / `toProductionEntry` helpers no longer exist in the 6.55.0 docs
- Source: https://knip.dev/writing-a-plugin (knip@6.57.0 docs, retrieved 2026-12-23)
