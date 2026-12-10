# Writing A Plugin

Source: https://knip.dev/writing-a-plugin

## Overview

Plugins accomplish at least one of:
1. Define entry file patterns
2. Find dependencies in configuration files

## Basic Entry Plugin (Tailwind)

```javascript
const title = 'Tailwind';
const enablers = ['tailwindcss'];
const isEnabled = ({ dependencies }) => hasDependency(dependencies, enablers);
const entry = ['tailwind.config.{js,cjs,mjs,ts}'];
const plugin = { title, enablers, isEnabled, entry };
export default plugin;
```

### Properties

- **title**: Display name
- **enablers**: Dependency names (regex supported) matched against `package.json`
- **isEnabled**: Function checking required dependencies
- **entry**: File patterns added as entry files

## Config File Parsing (NYC)

```javascript
const title = 'nyc';
const enablers = ['nyc'];
const isEnabled = ({ dependencies }) => hasDependency(dependencies, enablers);
const config = ['.nycrc', '.nycrc.{json,yml,yaml}', 'nyc.config.{js,cjs,mjs}', 'package.json'];

const resolveConfig = config => {
  const extend = config?.extends ?? [];
  const requires = config?.require ?? [];
  return [extend, requires].flat().map(id => toModule(id));
};

const plugin = { title, enablers, isEnabled, config, resolveConfig };
```

- **config**: Configuration file locations
- **resolveConfig**: Processes config values, returns entries/dependencies

## Entry Pattern Customization (Mocha)

```javascript
const entry = ['**/test/*.{js,cjs,mjs}'];

const resolveConfig = localConfig => {
  const entryPatterns = localConfig.spec ? [localConfig.spec].flat() : entry;
  return entryPatterns.map(id => toEntry(id));
};
```

## AST Processing (Astro)

```javascript
const resolveFromAST = (program) => {
  const componentPaths = getComponentPaths(program);
  return [...production, ...componentPaths].map(id =>
    toEntry(id, { production: true })
  );
};
```

`resolveFromAST` accesses dynamic configuration values not available in parsed objects.

When `resolveFromAST` returns a plain array, including `[]`, Knip combines it with any inputs from `resolveConfig`. If the AST supplies all inputs for a JavaScript or TypeScript config, return `{ inputs, isLoadConfig: false }` to skip loading that file. For other file types or an AST with parse errors, Knip discards the object result and follows the plugin's usual loading behavior.

## Custom Resolution (Fallback)

```javascript
const resolve = async options => {
  return toDependency('troublesome', { optional: true });
};
```

## Creating New Plugins

```sh
cd packages/knip
npm create-plugin --name tool
```

Generates source, test files, and fixtures. Run tests:

```sh
node --test test/plugins/tool.test.ts
```

## Supported Config Formats

JSON, YAML, TOML, JavaScript, TypeScript, plain text.

## Notes

- Use `entry` instead of `config` when the config file has no entry-point options or string dependency references; Knip would only add the `config` files as entry files anyway
- Input helpers such as `toModule`, `toEntryPath` and `toEntry` tell Knip what a plugin found and how to handle it; choose the helper that matches the tool's input (see Inputs). The earlier `toDeferResolve` / `toProductionEntry` helpers no longer exist in the 6.55.0 docs
- Source: https://knip.dev/writing-a-plugin (knip@6.55.0 docs, retrieved 2026-12-10)
