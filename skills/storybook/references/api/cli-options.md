# CLI Options

All Storybook CLI commands and their available flags.

## Overview

The Storybook CLI (`storybook`) is the primary tool for developing, building, and managing Storybook projects.

> **npm users:** Prefix options with `--` separator: `npm run storybook build -- -o ./dist`

## Commands

### `storybook dev`

Compile and serve a live-reloading development build.

```
storybook dev [options]
```

| Option | Type | Description |
|--------|------|-------------|
| `-p, --port` | number | Port to run on (default: 6006) |
| `-h, --host` | string | Host to bind to |
| `-c, --config-dir` | string | Config directory (default: `.storybook`) |
| `--loglevel` | string | `trace \| debug \| info \| warn \| error \| silent` |
| `--https` | — | Serve over HTTPS |
| `--ssl-cert` | string | SSL certificate path |
| `--ssl-key` | string | SSL key path |
| `--ssl-ca` | string | SSL CA path |
| `--smoke-test` | — | Exit after successful startup |
| `--ci` | — | CI mode — skip prompts, don't open browser |
| `--open` | — | Open Storybook automatically in the browser (Storybook 11 does not open a browser by default) |
| `--no-open` | — | Deprecated; accepted for compatibility and ignored with a warning (the browser is not opened). Use `--open` to opt in |
| `--quiet` | — | Suppress verbose output |
| `--debug` | — | Output additional debug logs |
| `--debug-webpack` | — | Display final webpack configurations for debugging |
| `--exact-port` | — | Run on the exact port specified; exit with an error if it is in use |
| `--stats-json [dir-name]` | string | Write stats JSON to disk (requires Webpack or Vite) |
| `--no-version-updates` | — | Skip Storybook's update check |
| `--preview-only` | — | Skip building the manager; open in "preview only" mode (for unsupported browsers) |
| `--initial-path` | string | URL path to open in browser |
| `--docs` | — | Start in documentation mode |
| `--disable-telemetry` | — | Disable telemetry collection |
| `--enable-crash-reports` | — | Enable crash report submission |

---

### `storybook build`

Compile Storybook for static deployment.

```
storybook build [options]
```

| Option | Type | Description |
|--------|------|-------------|
| `-o, --output-dir` | string | Output directory for built files |
| `-c, --config-dir` | string | Config directory |
| `--loglevel` | string | `trace \| debug \| info \| warn \| error \| silent` |
| `--quiet` | — | Suppress verbose output |
| `--debug` | — | Additional debug information |
| `--debug-webpack` | — | Display final webpack configurations for debugging |
| `--stats-json [dir-name]` | string | Write stats JSON to disk (requires Webpack or Vite) |
| `--preview-only` | — | Skip building the manager; produce a "preview only" app |
| `--docs` | — | Build in documentation mode |
| `--test` | — | Optimize build for testing (removes UI features) |
| `--disable-telemetry` | — | Disable telemetry |

---

### `storybook init`

Install and configure Storybook in a project.

```
storybook[@version] init [options]
```

| Option | Description |
|--------|-------------|
| `-b, --builder` | Specify builder (`webpack5`, `vite`, etc.) |
| `-f, --force` | Overwrite existing config files |
| `-s, --skip-install` | Skip dependency installation |
| `-t, --type` | Framework type (`react`, `angular`, `vue`, etc.) |
| `-y, --yes` | Skip prompts and auto-install |
| `--features [...values]` | Install specific features, skipping the prompt (`docs`, `test`, `a11y`, `ai`; `ai` adds agent skills, plus the setup prompt on Vite projects with React, Vue, or Angular) |
| `--install-typescript` | Add `typescript` to devDependencies without asking, when the project has none: `typescript@^7.1` for React, `typescript@^6` for the other renderers. Also upgrades a React project from TypeScript 7.0 to `typescript@^7.1` (used to read component types for Controls and the Docs args table). Without the flag, init asks, or adds it with `--yes`, in CI and without a terminal |
| `--no-install-typescript` | Do not add or upgrade `typescript`, and do not ask |
| `--package-manager` | Package manager (`npm`, `yarn`, `pnpm`) |
| `--no-dev` | Complete init without running dev server |
| `--agent` | Force agent mode when no AI agent is detected: skips prompts (like `--yes`), writes a debug log, and skips the dev server. If the `ai` setup prompt applies, tells the agent to run `storybook skills setup` |
| `--no-agent` | Disable agent mode, even when Storybook detects an AI agent |

---

### `storybook add`

Install and configure a Storybook addon.

```
storybook add [addon] [options]
```

| Option | Description |
|--------|-------------|
| `-c, --config-dir` | Config directory |
| `--package-manager` | Package manager |
| `-s, --skip-postinstall` | Skip post-install configuration |

---

### `storybook remove`

Remove a Storybook addon from the project.

```
storybook remove [addon] [options]
```

---

### `storybook upgrade`

Upgrade Storybook to a newer version.

```
storybook[@version] upgrade [options]
```

| Option | Description |
|--------|-------------|
| `-c, --config-dir` | Config directory (supports multiple) |
| `-n, --dry-run` | Check upgrades without installing |
| `-s, --skip-check` | Skip migration check |
| `--skip-automigrations` | Skip automigrations entirely; only update and install package versions |
| `-y, --yes` | Skip prompts and auto-upgrade. Migrations requiring deliberate opt-in (framework migrations, experimental feature flags) are not run. `--features` can preselect only the experimental-feature-flag automigrations; run framework migrations interactively (without `--yes`) or via `storybook automigrate` |
| `--features <list>` | Preselect the automigrations that enable the listed experimental feature flags ; other detected automigrations are still offered. Cannot be combined with `--skip-automigrations`. No experimental feature flag currently offers one in Storybook 11 |
| `-f, --force` | Force upgrade, skip autoblockers |
| `--package-manager` | Package manager |

---

### `storybook migrate`

Run codemods for version compatibility.

```
storybook[@version] migrate [codemod] [options]
```

| Option | Description |
|--------|-------------|
| `-n, --dry-run` | Run the codemod without writing files, and report how many files it would change |
| `-l, --list` | List available codemods |
| `-g, --glob` | Glob pattern for target files |
| `-r, --rename [from-to]` | Rename files with suffix |

---

### `storybook automigrate`

Run automatic configuration migrations.

```
storybook[@version] automigrate [fixId] [options]
```

| Option | Description |
|--------|-------------|
| `-n, --dry-run` | Check without applying |
| `-y, --yes` | Auto-apply without prompting |
| `-l, --list` | List available automigrations |

---

### `storybook doctor`

Run health checks for common project issues.

```
storybook doctor [options]
```

---

### `storybook skills`

Experimental. Prints instructions for AI agents as Markdown, tailored to your Storybook configuration. Built for agents: the skills installed in your project run it and follow the result. Replaces `storybook ai`.

```
storybook skills [options] [id]
```

| ID | Instructions for |
|----|------------------|
| `component-docs` | Looking up components, with their props and usage, to reuse them or answer questions about them |
| `write-stories` | Writing the stories of a component: imports, play functions, and mocks |
| `test-stories` | Running the story tests, with their accessibility checks, and fixing what fails |
| `ui-review` | Finding the stories a change affects and publishing a review of them |
| `setup` | Configuring Storybook and writing the first stories (see `skills setup`) |

| Option | Description |
|--------|-------------|
| `-h, --help` | Output usage information and the list of skills |
| `--cwd <path>` | Project directory of the target Storybook |
| `-c, --config-dir <dir-name>` | Storybook configuration directory |
| `--all` | Print every skill in full |
| `--mcp` | Name the tools of the Storybook MCP server instead of CLI commands |
| `--disable-telemetry` | Disable telemetry |
| `--debug` | Output more logs |
| `--loglevel <level>` | `trace`, `debug`, `info` (default), `warn`, `error`, `silent` |
| `--logfile [path]` | Write debug logs to a file at the end of the run (default `debug-storybook.log`) |

#### `storybook skills setup`

Generates a detailed, project-aware Markdown prompt that instructs an AI agent to configure Storybook and write initial stories.

```
storybook skills setup [options]
```

> Currently only available for projects using the React, Angular, or Vue renderer with the Vite builder.

Run it from the directory where you start Storybook, so the running Storybook can tell that setup ran and complete the "Set up with AI" checklist item. The prompt is printed to stdout; for an agent without shell access, redirect it to a file (`storybook skills setup > storybook-setup.md`).

---

### `storybook tools`

Experimental. Runs the tools that AI agents use to work with your Storybook: look up component docs, find stories, run tests, and publish reviews. Offers the same tools as the MCP server.

```
storybook tools [options] [toolset] [tool] [args...]
```

Most tools load your Storybook configuration and run without a dev server. Tools marked "Requires running Storybook" need a running dev server.

| Command | Description | Runs |
|---------|-------------|------|
| `docs list` | Lists all components and docs entries, with their IDs | Local |
| `docs show` | Shows the props and usage examples of one component or docs entry | Local |
| `docs show-story` | Shows the code and documentation of one story | Local |
| `stories changed` | Lists the stories that are new, modified, or affected by uncommitted changes | Local |
| `stories find-by-component` | Lists the stories that render the given component files | Local |
| `stories preview` | Returns preview URLs for the given stories | Requires running Storybook |
| `review create` | Publishes an agentic review of the given stories | Requires running Storybook |
| `test run` | Runs story tests, with accessibility checks if set up | Local |

| Option | Description |
|--------|-------------|
| `-h, --help` | List the tools of the target Storybook, or show one tool with its arguments |
| `--cwd <path>` | Project directory of the target Storybook |
| `-c, --config-dir <dir-name>` | Storybook configuration directory of the target Storybook |
| `-p, --port <number>` | Port of a running Storybook; targets that instance directly |
| `--attach` / `--no-attach` | Require a running Storybook (fail instead of loading the configuration locally) / load the project configuration without attaching |
| `--input <object>` | Raw JSON object with the tool arguments; individual `--key value` flags override its entries |
| `--json` | Print the structured result as JSON instead of Markdown |
| `-o, --output <path>` | Write the result to a file instead of stdout |

```shell
storybook tools docs show --input '{"id":"button"}'
```

---

### `storybook info`

Report environment debugging information (OS, Node, npm, installed Storybook packages).

```
storybook info
```

---

### `storybook index`

Build an `index.json` listing all stories and docs entries.

```
storybook index [options]
```

| Option | Description |
|--------|-------------|
| `-o, --output-file` | JSON output file path |
| `-c, --config-dir` | Config directory |

---

### `storybook sandbox`

Generate a local sandbox project for testing Storybook features.

```
storybook[@version] sandbox [framework-filter] [options]
```

| Option | Description |
|--------|-------------|
| `-o, --output` | Output directory |
| `--no-init` | Generate without initializing Storybook |

## Notes

- Per the Storybook 11 migration guide: `--preview-url` and `--force-build-preview` (`dev` and `build`) are removed with no replacement; `storybook ai setup` is replaced by `storybook skills setup`; Yarn Plug'n'Play is no longer supported
- No longer listed in the Storybook 11 docs (removal not stated in the migration guide): `--use-pnp` for `init` / `create storybook`, `-p, --parser` for `migrate`, and `--renderer` for `automigrate`
- Telemetry collects anonymous usage data; opt out with `--disable-telemetry` on any command
- `storybook init` is also available as `create storybook[@version]`
- The official `upgrade --yes` row says 'use `--features` to include them', but `--features` only covers experimental feature flag automigrations (see the `--features` row and releases/upgrading).
- Source inconsistency: the `--install-typescript` row names `typescript@^7.1` for React only, while the `typescript-dependency` automigration in the migration guide and `MIGRATION.md` (https://github.com/storybookjs/storybook/blob/v11.1.0/MIGRATION.md) also covers Svelte.
- Source: https://storybook.js.org/docs/api/cli-options (Storybook v11.1.0, retrieved 2026-12-23)

## Related

- [CSF](../writing-stories/csf.md)
- [Frameworks](./new-frameworks.md)
