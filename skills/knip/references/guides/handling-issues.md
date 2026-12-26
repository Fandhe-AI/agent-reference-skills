# Handling Issues

Source: https://knip.dev/guides/handling-issues

## Overview

Formula: `unused files = project files - (entry files + resolved files)`

## Unused Files

### Missing Generated Files

Compile/generate files before running Knip so imports resolve properly. Likewise, a dependency that only generated code imports, such as `@prisma/client` with Prisma's `prisma-client` generator, is reported as unused until that code exists.

### Dynamic Import Specifiers

```javascript
const entry = await import(path.join(baseDir, 'entry.ts'));
```

Fix: Add the file to `entry` patterns.

### Unsupported Script Arguments

Fix: Add files to `entry` patterns.

### Unsupported File Formats

HTML with script references need explicit config or an `.html` compiler.

### Missing Plugin

Tools without Knip plugins have config files reported as unused. Fix: Create a plugin or use `entry` workarounds.

### Incomplete Plugin

Override plugin config or submit PRs.

### Relative Paths Across Workspaces

Relative paths to import from other workspaces are not special-cased. List the other workspaces as dependencies in `package.json` and import via the package name:

```ts
import { something } from '../../common/file.ts'; // before
import { something } from '@org/common'; // after
```

Knip then also reports unused and unlisted dependencies.

### Integrated Monorepos

Multiple instances of config files like `.eslintrc` and `jest.config.json` may be reported as unused in a (mono)repo with a single `package.json`. Configure plugins to target those files (see Integrated Monorepos).

### TypeScript Path Aliases in Monorepos

Use workspace packages as dependencies instead:

```json
{ "dependencies": { "@org/common": "workspace:*" } }
```

### Auto-Mocking or Auto-Imports

Frameworks with auto-features (Jest, Nuxt) need extended `entry` patterns.

## Unused Dependencies

### Missing/Incomplete Plugins

Improve/create plugins or use `ignoreDependencies`.

### Dependencies Named After Builtins

Packages named `buffer`/`process` → add to `ignoreDependencies`.

### Conditional Dependencies

```typescript
if (process.env.REPORT_PORTAL_ENABLED) {
  reporters.push(['@reportportal/agent-js-playwright', config]);
}
```

Fix: `ignoreDependencies`.

### Unrecognized Reference

A reference to a dependency may be unrecognizable to Knip (false positive). Solution: add or improve a plugin; last resort `ignoreDependencies`. For binaries use `ignoreBinaries` instead (see Unlisted Binaries).

### Type Definition Packages

#### Bundled Types

Modern packages include type definitions. Remove separate `@types/...` packages.

#### Production Types

Both `--production` and [`--strict`](../features/production-mode.md) report unlisted dependencies and unresolved paths in type-only imports.

Suppose `packages/app` uses `import type { Document } from 'yaml'` and nothing else in the project uses `yaml`.

| Where you list `yaml`  | `--production`      | `--strict`          |
| ---------------------- | ------------------- | ------------------- |
| Nowhere                | Unlisted dependency | Unlisted dependency |
| Root `devDependencies` | No issue            | Unlisted dependency |
| App `devDependencies`  | No issue            | No issue            |
| App `dependencies`     | No issue            | Unused dependency   |

Knip treats all imports in declaration files as type-only. If your published declarations reference a package, list it in `dependencies` or required `peerDependencies`.

Knip finds this public type graph by following existing declaration files exposed through `main`, `types`, `typings`, `exports`, and `typesVersions`. If pnpm `publishConfig` overrides those manifest fields, Knip uses their published values.

Build your declarations before running Knip. Knip skips the declaration check for private workspaces and packages using `publishConfig.directory`.

### Unlisted Dependencies

Transitive dependencies imported directly → install explicitly. For modules declared locally with `declare module`, see [ambient modules](../reference/known-issues.md#4-ambient-modules).

### Unlisted Binaries

Use full package names with `npx` (e.g., `npx @commitlint/cli` not `npx commitlint`).

#### Missing Binaries

An unused dependency and an unlisted binary with the same name indicate `node_modules` not containing the relevant package (package manager install layout, or Knip not run from the repo root). Solution: run Knip from the project root; if needed, lint workspaces individually. Binaries installed on the OS (likely not meant to come from npm) are not reported as unlisted; see also `ignoreGlobalBinaries` in the configuration reference.

## Unused Subpaths

A key in the `imports` field of `package.json` (a subpath import) is reported when no file imports it. The targets of such a key are not entry files either, so they are reported as unused files when nothing else imports them.

Remove the key from `package.json`. If the subpath is imported from a file that Knip does not analyze, add that file to the `entry` or `project` patterns.

With `includeSubpathExports` enabled for a workspace, the subpaths of its `exports` field are reported the same way. This fits workspaces that are only consumed within the repository. An unreferenced `.` subpath means no other workspace imports the package at all.

## Unresolved Imports

### Template Strings

`import(\`./${value}.ts\`)` cannot be resolved → add to `entry` or `ignoreDependencies`.

### Extensionless Imports

Some non-standard extensions like `.svg` aren't recognized.

### Unrecognized Path Aliases

Knip only recognizes TS config and knip.json paths, not Webpack/Vite aliases → configure in knip.json or `ignoreUnresolved`.

### External Aliased Imports

External libraries may use virtual modules not declared in `tsconfig.json`, `knip.json` or readable from a plugin's config (e.g. unplugin-icons `~icons/*`). Solution: configure `paths`:

```json
{
  "paths": {
    "~icons/*": ["node_modules/unplugin-icons/types/[framework].d.ts"]
  }
}
```

`[framework]` is the name of the framework you're using.

## Unused Exports

### Namespace Enumerations

Namespace used in enumeration patterns → all exports considered used. Enable `nsExports` to disable heuristic.

### External Libraries

Exports consumed through external APIs may not be recognized.

### Custom Elements

A custom element is registered under a tag name rather than imported by its class name. Knip recognizes the registration and considers the class used (see Custom Elements).

### CommonJS Member Access

Named exports consumed via member access on a `require`d variable (`const mod = require('./mod'); mod.fn()`) are not traced and may be reported as unused. Destructuring (`const { fn } = require('./mod')`) is traced (see Working with CommonJS).

### Excluding from Reports

Options: `ignoreExportsUsedInFile`, JSDoc tags, add to `entry`, re-export from entry files.

### Missing Unused Exports

Entry file exports not reported by default. Non-standard extensions need compilers.

Types in the signature of a used export are not reported either, see Types Used by Other Exports.

### Types Used by Other Exports

An exported type can be referenced by other exports in the same file, without being imported anywhere:

```ts title="shapes.ts"
export interface Problem {
  message: string;
}

export interface Report {
  problems: Problem[];
}

export function check(text: string): Report {
  return { problems: [{ message: text }] };
}
```

If another file imports `check` and nothing imports the two types:

- `Report` is not reported. It is part of the signature of a used function, and the same goes for types in used classes and variables.
- `Problem` is reported. It is referenced only by another type, and `Report` does not need `Problem` to be exported.

Knip stays on the safe side with `Report`. Wherever `check` is used, TypeScript may need to name `Report` in a declaration file, and fails to do so (e.g. with `TS4023`) once it is no longer exported. Knip can't reliably detect whether a workspace is only used privately: with `private: true` in `package.json` or without `declaration` in `tsconfig.json`, its types can still end up in declaration files generated by another workspace, config file or tool. Consumers of a published package generate declarations with their own compiler options. Without any declaration output, removing the `export` keyword from `Report` is safe.

If other code has to name `Problem`, import it there (e.g. to annotate a return type), or re-export it from an entry file. See Excluding from Reports for more options, such as `ignoreExportsUsedInFile`.

### Enum/Namespace Members

Reported by default. Disable: `--exclude enumMembers` or JSDoc tags.

## Notes

- Source: https://knip.dev/guides/handling-issues (knip@6.58.0 docs, retrieved 2026-12-26)
