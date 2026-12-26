# Known Issues

Source: https://knip.dev/reference/known-issues

## Signature / Usage

### 1. Config Files

Many plugins import config files such as `webpack.config.js` and `vite.config.ts` to find entry files and dependencies. That avoids many false positives, but sometimes causes the issues below: exceptions, unhandled rejections, working directory, path aliases and JSON5 syntax.

#### Exceptions from Config Files

Plugins may throw exceptions when loading config files in Knip's environment.

Knip exits with code `2` when a plugin config file fails to load; `--no-exit-code` does not suppress this error.

**Workarounds:**
- Set path aliases for module resolution errors
- Supply missing environment variables: `KEY=VAL knip`
- Use `node --env-file .env $(which knip)`
- Disable file loading: `vite: { config: [] }`
- Add as entry file for static analysis
- Disable the plugin entirely
- Ignore the workspace as last resort

#### Unhandled Rejections from Config Files

A configuration file may start asynchronous work that fails without a `catch` or `await`. Knip reports the rejection, still prints its results and exits with code `2`. `--no-exit-code` does not suppress this error.

```sh
$ knip
ERROR: Unhandled rejection, likely from apps/docs/next.config.mjs (Build failed with 1 error:)
ERROR: Please fix or visit https://knip.dev/reference/known-issues
```

The named file is the one Knip was loading or whose work was still running. When a dependency shared between config files causes the rejection, another file may be named. Sometimes updating the dependency that causes the rejection helps (upgrading `fumadocs-mdx` to v15.2.1 or later resolved the reported case). See the workarounds above for more.

#### Working Directory in Config Files

Knip loads configuration files in workspaces without changing the working directory. In a monorepo, such a file runs from the directory Knip was started in, typically the root, while the tool itself usually runs from the workspace directory. In the file and the libraries it calls, `process.cwd()` returns that directory and relative file paths resolve from it. This may result in an error, or in a file that loads fine but behaves differently, for example when it generates files based on the working directory.

**Workarounds:**
- Use absolute paths based on the location of the configuration file, e.g. with `import.meta.dirname` (or `__dirname`)
- Disable loading the file (see Exceptions from Config Files)

#### Path Aliases in Config Files

TypeScript path aliases may fail with "Cannot find module".

**Workarounds:**
- Convert to relative paths
- Inject module support: `NODE_OPTIONS="--import tsx" knip`
- Use Bun with knip-bun
- See Exceptions from Config Files for more potential workarounds

#### JSON5 Syntax in Config Files

Knip parses `.json5` configuration files (e.g. `electron-builder.json5`) as JSON with comments and trailing commas. Other JSON5 syntax gives an error:

```sh
$ knip
ERROR: Error loading electron-builder.json5 (Expected property name or '}' in JSON at position 5 (line 3 column 3))
```

Not supported: unquoted and single-quoted keys, single-quoted and multi-line strings, character escapes that JSON lacks (such as `\x41`), hexadecimal numbers, a leading or trailing decimal point, a leading `+`, `Infinity` and `NaN`, white space other than spaces, tabs and newlines.

**Workarounds:**
- Limit the file to supported syntax, e.g. use double-quoted keys and strings
- Disable loading the file (see Exceptions from Config Files)

### 2. Nx Daemon

"Daemon process terminated and closed the connection"

**Solution:** `NX_DAEMON=false knip`

### 3. Raw transfer memory errors

On machines with low RAM or Windows with Node.js >=22, oxc-parser raw transfer may fail under memory pressure with `RangeError: Array buffer allocation failed`.

**Workaround:** disable raw transfer to use the normal parser path:

```sh
KNIP_DISABLE_RAW_TRANSFER=1 knip
```

### 4. Ambient modules

TypeScript can resolve `import type { Settings } from 'app-config'` through `declare module 'app-config'` in a local `.d.ts` file. Knip may report `app-config` as an unlisted dependency.

If the module exists only in your project, point Knip's [`paths`](./configuration.md) at the file that declares it.

```json
{
  "paths": {
    "app-config": ["./env.d.ts"]
  }
}
```

For a declaration that augments an installed package, keep the package in the importing workspace's `package.json`.

### 5. Type-only workspace dependencies

With `--strict --workspace packages/app`, Knip can report a sibling package in the app's `dependencies` as unused when the sibling exports only declaration files.

Include both workspaces so Knip can resolve the declaration target.

```sh
knip --strict --workspace packages/app --workspace packages/types
```

### 6. Stale dependency reports in watch mode

After you remove the last import of a package, `--watch` can still count it as used. This can also happen with `--strict` when you change the last runtime import to `import type`.

Restart watch mode or run Knip once without `--watch` to refresh the report.

### 7. Stale cache results

With `--cache`, changes to configuration, path aliases, symlinks, gitignored files or files outside the `project` patterns may leave results stale.

**Workaround:** run without `--cache`, or delete the cache directory (`node_modules/.cache/knip` by default, configurable with `--cache-location`) before running with `--cache` again.

## Notes

- Source: https://knip.dev/reference/known-issues (knip@6.58.0 docs, retrieved 2026-12-26)
