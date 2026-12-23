---
source: https://www.typescriptlang.org/docs/handbook/compiler-options.html
---

# tsc CLI Options

A high-level overview of the CLI compiler options for `tsc`. Running `tsc` locally compiles the closest project defined by a `tsconfig.json`, or you can compile a set of TypeScript files by passing in a glob of files. When input files are specified on the command line, `tsconfig.json` files are ignored.

## Signature / Usage

Adapted (not in the official docs): `--allowJs` added to the `.js` declaration example so that it runs.

```sh
# Run a compile based on a backwards look through the fs for a tsconfig.json
tsc

# Emit JS for just the index.ts with the compiler defaults
tsc index.ts

# Emit JS for any .ts files in the folder src, with the default settings
tsc src/*.ts

# Emit files referenced in with the compiler settings from tsconfig.production.json
tsc --project tsconfig.production.json

# Emit d.ts files for a js file with showing compiler options which are booleans
tsc index.js --declaration --allowJs --emitDeclarationOnly

# Emit files to a specific output directory via compiler options which take string arguments
tsc app.ts util.ts --target esnext --outDir dist
```

## Options / Props

| CLI command flag | Type | Description |
|------|------|-------------|
| `--all` | boolean | Show all compiler options. |
| `--checkers` | number | Set the number of checkers per project. |
| `--help` | boolean | Gives local information for help on the CLI. |
| `--ignoreConfig` | boolean | Ignore the tsconfig found and build with commandline options and files. |
| `--init` | boolean | Initializes a TypeScript project and creates a tsconfig.json file. |
| `--listFilesOnly` | boolean | Print names of files that are part of the compilation and then stop processing. |
| `--locale` | string | Set the language of the messaging from TypeScript. This does not affect emit. |
| `--pprofDir` | string | Generate pprof CPU/memory profiles to the given directory. |
| `--project` | string | Compile the project given the path to its configuration file, or to a folder with a 'tsconfig.json'. |
| `--quiet` | boolean | Do not print diagnostics. |
| `--runExternalCode` | boolean | Allow loading external content mapper plugins that execute code during compilation. |
| `--showConfig` | boolean | Print the final configuration instead of building. |
| `--singleThreaded` | boolean | Run in single threaded mode. |
| `--version` | boolean | Print the compiler's version. |
| `--watch` | boolean | Watch input files. |

| Build option flag | Type | Description |
|------|------|-------------|
| `--build` | boolean | Build one or more projects and their dependencies, if out of date. |
| `--builders` | number | Set the number of projects to build concurrently. |
| `--clean` | boolean | Delete the outputs of all projects. |
| `--dry` | boolean | Show what would be built (or deleted, if specified with '--clean'). |
| `--force` | boolean | Build all projects, including those that appear to be up to date. |
| `--verbose` | boolean | Enable verbose logging. |
| `--stopBuildOnErrors` | boolean | Skip building downstream projects on error in upstream project. |

The page also contains a "Compiler Flags" table that repeats every tsconfig compiler option as a CLI flag (name, type, default, one-line description). Those options are documented in the tsconfig reference category pages; their Default / Allowed values come from the compiler.

## Notes

- `--locale` cannot be set via `tsconfig.json`, only via the host environment or the CLI flag, e.g. `tsc --locale ru`. Locales supported as of TypeScript 3.7 (as listed in the source): `pr-BR` (Brazilian Portuguese), `zh-TW` (listed as Chinese (Simplified)), `zh-CN` (listed as Chinese (Traditional)), `cs-CZ`, `en-US`, `fr-FR`, `de-DE`, `it-IT`, `ja-JP`, `ko-KR`, `pl-PL`, `ru-RU`, `es-ES`, `tr-TR`. The Chinese rows and `pr-BR` are reproduced as written in the source and look inconsistent; verify before relying on them.
- The source example omits `--allowJs`; without it, tsc rejects a `.js` input file (TS6504) because tsconfig.json is not used when files are passed on the command line (checked with 7.1.2).
- `--verbose`, `--force`, `--clean`, `--stopBuildOnErrors` and `--locale` are CLI-only: their option docs exist but they are not rendered on the tsconfig reference page.
- Changed (7.0): command line builds cannot take file paths when the current directory contains a `tsconfig.json` file unless passed an explicit `--ignoreConfig` flag (7.0 announcement blog).
- Changed (7.0): `stableTypeOrdering` is `true` by default and cannot be turned off; it was introduced in 6.0 (the Compiler Flags table lists `--stableTypeOrdering`: "Ensure types are ordered stably and deterministically across compilations").
- `--checkers` and `--builders` are experimental (7.0 announcement blog). `--checkers` defaults to 4 and `--checkers 1` makes type-checking effectively single-threaded; `--builders` multiplies with `--checkers` (e.g. 4 x 4 = up to 16 type-checkers); `--singleThreaded` also makes parsing and emitting single-threaded. Varying `--checkers` may rarely surface order-dependent results, so fixing a value across environments helps reproducibility.
- **Security**: `--runExternalCode` lets content mappers, which are arbitrary executables, run during compilation. Use it only for projects and packages you trust. See [Content mappers](../content-mappers/introduction.md).
- Removed (7.0): the watch option flags (`--watchFile`, `--watchDirectory`, `--fallbackPolling`, `--synchronousWatchDirectory`, `--excludeDirectories`, `--excludeFiles`) are no longer on the page; watch configuration options were removed in TypeScript 7.0 (Configuring Watch page). With 7.1.2, `tsc --watchFile` fails with TS5023.
- Compiler Flags table (compared with the previous 6.0-era page): added `--deduplicatePackages`, `--disableDynamicImportExtensionRewriting`; removed `--charset`, `--importsNotUsedAsValues`, `--keyofStringsOnly`, `--noImplicitUseStrict`, `--noStrictGenericChecks`, `--out`, `--preserveValueImports`, `--suppressExcessPropertyErrors`, `--suppressImplicitAnyIndexErrors`; `--stopBuildOnErrors` is now listed under Build Options. Several defaults are now stated differently (for example `allowSyntheticDefaultImports`, `alwaysStrict` and `esModuleInterop` are `true`, `target` is `es2026`); see the tsconfig reference pages.
- Deprecated (6.0) / Removed (7.0): `--target es5`, `--downlevelIteration`, `--moduleResolution node10` / `classic`, `--module amd|umd|systemjs|none`, `--baseUrl`, `--esModuleInterop false`, `--allowSyntheticDefaultImports false` and `--alwaysStrict false` are errors in 7.0 (7.0 blog list). `--outFile` fails with TS5102 in 7.1.2.
- Source: https://www.typescriptlang.org/docs/handbook/compiler-options.html (retrieved 2026-12-23, TypeScript-Website `0f42ac7`).
- 7.0 type-checking and command-line behavior is intended to match TypeScript 6.0 (blog); `typescript-go` README lists "Commandline and tsconfig.json parsing" as done, "though tsconfig errors may not be as helpful".

## Related

- [TypeScript 7.1](../versions/typescript-7-1.md)
- [tsconfig-json.md](./tsconfig-json.md)
- [project-references.md](./project-references.md)
- [configuring-watch.md](./configuring-watch.md)
- [compiler-options-in-msbuild.md](./compiler-options-in-msbuild.md)
