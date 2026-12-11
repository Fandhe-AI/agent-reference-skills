# Inputs

Source: https://knip.dev/writing-a-plugin/inputs

## Overview

Input helpers tell Knip what a plugin found and how to handle it. Choose a helper based on the value the tool accepts.

## Functions

### toEntry

Absolute or relative entry paths and glob patterns, including negations, just like `entry` in the configuration. Relative patterns use `dir`, defaulting to the workspace directory. A pattern that matches no files is ignored. Set `production: true` for application entry patterns:

```ts
toEntry('src/routes/**/*.tsx', { production: true });
```

### toEntryPath

Resolve one entry path without interpreting glob syntax. Extensionless paths, directory indexes and aliases can be resolved. Relative paths use `dir`, defaulting to the config file's directory. Missing local files are ignored.

```ts
toEntryPath('src/[variant]/bootstrap', { dir: options.cwd, production: true });
```

Resolution tries a local path before the original specifier: with both a declared `input` dependency and an `input.js` file, `toEntryPath('input')` chooses the file. Use `toModule` when the package should take precedence. This helper can also reference dependencies: a resolved package target, a scoped package name or a path inside `node_modules` can credit a package or produce an unlisted dependency issue. Ignoring missing local files does not suppress unlisted dependency issues; use `optional: true` when those should be suppressed too.

### toProject

Project patterns. An absolute or relative path; (negated) glob patterns are allowed.

### toDependency

Known package references, such as a plugin or transformer a tool loads at build time. Knip marks the package as referenced and reports it as unlisted if it isn't declared, without requiring it to be installed. References are development-only by default: in production mode they neither count as dependency usage nor produce unlisted issues. Set `production: true` for runtime dependencies:

```ts
toDependency('react', { production: true });
```

A file path starting with `./` or `../`, or an absolute local path, is resolved as a file instead: Knip adds it as an entry file or reports an unresolved import. For a value that may be a package or a local module, use `toModule`.

### toModule

A specifier that may refer to a package or a local module. Relative file resolution uses `dir`, defaulting to the config file's directory. Glob patterns are not supported. A recognized package takes precedence over a same-named local file. A declared external package can satisfy the reference even when it isn't installed; an installed but undeclared package is reported as unlisted. Otherwise Knip tries file resolution, including extensions and aliases, and adds a resolved local file as an entry.

```ts
toModule('input', { dir: options.cwd });
```

This can reference the `input` package or resolve a file such as `input.js`, `input.tsx` or `input/index.js`. Missing local files are reported as unresolved imports. Use `toEntryPath` for file-first resolution with missing-file tolerance. `toModule(value, { optional: true })` still uses package-first resolution, so it is not a substitute for `toEntryPath(value)`.

### toConfig

Reference config files handled by other plugins. Example: Angular plugin referencing `tsConfig` and `karmaConfig` in `angular.json`:

```ts
toConfig('typescript', 'tsconfig.app.json');
toConfig('karma', 'karma.conf.js');
```

### toBinary

Binary assignments from `package.json` bin declarations. Used by the shell script parser (through the `getInputsFromScripts` helper), not by plugins directly.

### toAlias

Add path aliases to the module resolver (same syntax as `compilerOptions.paths`).

## Options

The entry, module, dependency and binary helpers accept an `options` object as their second argument. `toConfig` and `toAlias` accept it as their third argument. `toProject` accepts no options.

### dir

Tells Knip which directory a relative specifier is resolved from, and which workspace the input belongs to (e.g., GitHub Actions in root). It must be an absolute directory such as `options.cwd`, `options.configFileDir` or `options.rootCwd`: a relative `dir` falls back to the workspace of the file the input came from. Use it when a tool resolves values from its working directory rather than from its config file:

```ts
toModule(specifier, { dir: options.cwd });
```

Entry patterns resolve from `dir` as well, but `dir` never moves them to another workspace: the workspace whose plugin returned the input globs the pattern. A negated entry pattern excludes files only from the entry patterns the same plugin returns with the same base (`dir`, else the workspace directory); a negation from another base does not reach them, even when it resolves to the same path. Project patterns ignore `dir`:

| Input helper | Relative to | Reads `dir` |
| --- | --- | --- |
| `toEntry` | `dir`, else the workspace directory | base only |
| `toProject` | the workspace directory | no |
| `toModule`, `toEntryPath`, `toConfig` | `dir`, else the config file's directory | yes |
| `toDependency`, `toBinary` | not a path | yes |
| `toAlias` | `dir`, else the workspace directory | yes |

### production

Use `production: true` for inputs that belong to production code. In production mode, their files remain entries, their dependency references count as usage, and applicable unlisted or unresolved issues are still reported. This does not change the helper's reporting policy: `toEntryPath` still ignores missing local files. Inputs without this flag are development-only: in production mode they do not count as dependency usage or produce missing-reference issues, though their resolved local files can still identify development files to exclude.

```ts
toModule(specifier, { dir: options.cwd, production: true });
```

### optional

Use `optional: true` to suppress unlisted dependency, unresolved import and missing binary issues for that input. Existing targets are still resolved and referenced where applicable. Optional development inputs do not add their resolved files to production exclusions.

### isTypeOnly

Use when only the types of a package are used, such as packages listed in `compilerOptions.types`. A `@types/pkg` dependency then satisfies the reference on its own, without `pkg` installed. Don't use it for packages the tool actually loads, even only at build time.

### alsoReferenceOwner

Use `alsoReferenceOwner` together with `dir` when a shared config file, such as an extended `tsconfig.json` preset, is read for another workspace. The dependency is then referenced in the `dir` workspace and also in the workspace that owns the file, so either one can list it.

### allowIncludeExports

Allows the exports of entry files to be reported as unused with `--include-entry-exports`. Use it with `toEntry` for patterns, `toEntryPath` for individual paths, or `toModule` when the specifier resolves to a local file. Exports of entry files coming from plugins are not included in the analysis, even with the option enabled, because certain tools and frameworks consume named exports from entry files.

```ts
toEntry('./entry.ts', { production: true, allowIncludeExports: true });
toEntryPath('./src/[variant]/entry.ts', {
  production: true,
  allowIncludeExports: true,
});
```

## Notes

- Removed in knip@6.55.0 docs: `toProductionEntry`, `toProductionDependency`, `toDeferResolve`, `toDeferResolveEntry` and `toDeferResolveProductionEntry` (replaced by `toEntry` / `toDependency` / `toModule` / `toEntryPath` with `production: true`). The `toEntry`, `toEntryPath`, `toProject`, `toDependency`, `toModule`, `toConfig`, `toBinary` and `toAlias` exports were confirmed in `packages/knip/src/util/input.ts` at tag `knip@6.55.0`; `toProject`'s signature takes no options there.
- Source: https://knip.dev/writing-a-plugin/inputs (knip@6.55.0 docs, retrieved 2026-12-10)
