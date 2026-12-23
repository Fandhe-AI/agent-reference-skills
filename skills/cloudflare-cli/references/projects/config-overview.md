---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# cloudflare.config.ts overview

## Signature / Usage

`cloudflare.config.ts` is the typed configuration file for a Workers project.
Its default export can define a Worker, Container applications, and account
settings. Because the file is a TypeScript module, it can use imports,
functions, environment variables, and asynchronous values.

`cf` supports the latest versions of the Node.js LTS releases and the latest
active release of Node.js. Bun is not supported: when `cf` runs on Bun, loading the file fails with
`cloudflare.config.ts loading is not supported on Bun`. Most `cf` commands load
the nearest `cloudflare.config.ts`, including commands that only call the
Cloudflare API, so this applies to any `cf` command you run inside the
project.

Set `"type": "module"` in the project's `package.json`. Without it, Node.js
prints a warning each time it loads the file. With `"type": "commonjs"`,
loading fails with `Cannot use import statement outside a module`.

### Create the minimum configuration

Import the configuration helpers from `cf/config`. Add `cf` as a development
dependency so the project can resolve that import. Projects created with
[`cf init`](../getting-started/first-worker.md) already include it.

```sh
npm i -D cf
```

A Worker requires `name` and `compatibilityDate`. A Worker that runs code also
requires `entrypoint`.

```ts
import { defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
	},
});
```

The `cf-worker` import attribute lets TypeScript infer the Worker module,
binding types, and exported classes.

An assets-only Worker can omit `entrypoint`. Its build implementation must
provide the asset source. A deployable build must contain a Worker bundle,
static assets, or both.

`cloudflare.config.ts` does not have an `assets.directory` field. In Vite
projects, the static assets are the output of Vite's client build, which
includes Vite's `publicDir` directory (`public` by default). Projects that build
with Wrangler set the directory in a generated `wrangler.config.ts` file. For
details, refer to [How cf runs your project](./projects.md#how-cf-runs-your-project).

### Understand the default export

Use `defineConfig()` for the default export. The helper returns the value you
pass to it and preserves literal values for TypeScript inference.

| Field              | Required               | Purpose                                    |
| ------------------ | ---------------------- | ------------------------------------------ |
| `accountId`        | No                     | Sets the default account for `cf` commands |
| `complianceRegion` | No                     | Selects `public` or `fedramp-high`         |
| `worker`           | Development and builds | Defines the Worker                         |
| `containers`       | No                     | Defines Container applications             |

`cf` API commands can read an account-only default export. The Cloudflare Vite
plugin and Wrangler require `worker` for development and builds.

Use the [configuration explorer](./config-explorer.md) to inspect the
generated fields, builder methods, and nested options.

```ts
import { bindings, defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig(({ mode }) => {
	const isStaging = mode === "staging";
	return {
		accountId: "<ACCOUNT_ID>",
		complianceRegion: "public",
		worker: {
			name: isStaging ? "example-staging" : "example-worker",
			entrypoint,
			compatibilityDate: "<COMPATIBILITY_DATE>",
			env: {
				MESSAGE: bindings.text(isStaging ? "staging" : "production"),
			},
			triggers: [triggers.scheduled({ schedule: "0 * * * *" })],
		},
	};
});
```

### Evaluate configuration

`defineConfig()`, `defineWorker()`, and `defineContainer()` each accept an
object, a promise, or a function. A function can return an object or a promise.

Functions receive this context:

| Property    | Purpose                                                                                              |
| ----------- | ---------------------------------------------------------------------------------------------------- |
| `mode`      | Identifies the selected mode, which [depends on the command](#select-a-mode) when you omit `--mode`  |
| `isPreview` | Is `true` when the configuration is evaluated for a [Worker Preview](./projects.md#deploy-a-preview) |

Return one complete configuration for each mode. Programmatic configuration
does not merge environment blocks.

### Reuse definitions

Use `defineWorker()` when another configuration file needs to import a Worker
definition. Use `defineContainer()` when a Durable Object export and the
`containers` array need to reference the same Container.

These helpers do not replace the default export. The default export must still
use `defineConfig()`.

### Use typed builder values

The `bindings`, `triggers`, and `exports` builders return ordinary
configuration objects. Each object has a literal `type` field that identifies
its kind.

The `type` field lets TypeScript select the valid options for each kind. For
example, a queue trigger accepts batching options, while a scheduled trigger
requires a cron expression. The configuration loader uses the same fields for
runtime validation.

Use builders instead of writing `type` fields directly. Builders preserve
literal values and generic type arguments for Worker type inference.

### Set account defaults

Set `accountId` and `complianceRegion` at the top level of the default export.
Supported compliance regions are `public` and `fedramp-high`.

For API commands, `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_COMPLIANCE_REGION`
override these values. When neither the environment nor the configuration sets
an account, `cf` resolves one from your credentials. For the full order, refer
to [Select an account](../getting-started/get-started.md#account-selection-order).

For commands that deploy Build Output (`cf deploy`, `cf previews deploy`,
`cf workers versions create`, and `cf workers triggers deploy`), `cf` reads
`accountId` and `complianceRegion` from the Build Output instead of
re-evaluating `cloudflare.config.ts`. If `CLOUDFLARE_ACCOUNT_ID` or
`CLOUDFLARE_COMPLIANCE_REGION` is set to a different value from what Build
Output recorded, the command fails before making any API requests, including
with `--dry-run`.

`cf` searches from the current directory toward the filesystem root and uses
the nearest `cloudflare.config.ts` file.

When an API command reads account defaults, `cf` executes the module and
resolves the default export. If the default export is a function, `cf` calls it
with `isPreview: false` and the mode passed with `--mode`. Without `--mode`, the
mode is `undefined`, while a Vite build of the same project uses `production`.
If `accountId` depends on the mode, pass `--mode` explicitly to API commands so
they target the same account as your builds.

API commands do not evaluate nested `worker` or `containers` factories, and they
do not validate Worker fields. Syntax errors, import errors, and top-level
runtime errors in the module still break them.

### Select a mode

Pass `--mode <NAME>`, or `-m <NAME>`, to evaluate function-form configuration
for a named mode. Project commands also pass the mode to the build:

```sh
cf build --mode staging
cf deploy --mode staging
```

When you omit `--mode`, the default depends on the tool that evaluates the
configuration:

| Command                                                          | Default mode  |
| ---------------------------------------------------------------- | ------------- |
| `cf dev` with the Cloudflare Vite plugin                         | `development` |
| `cf build`, `cf deploy`, and other commands that build with Vite | `production`  |
| `vitest` with the Workers Vitest integration                     | `test`        |
| Commands that build with Wrangler                                | `undefined`   |
| API commands, such as `cf d1 list`                               | `undefined`   |

When `cf` runs a framework's own command, only Vite and Astro accept `--mode`.
For other frameworks, the command stops with an error that says the detected
command does not currently support `--mode`.

Build Output records the mode in its root `config.json`. A deploy with
`--prebuilt` uses the recorded mode unless you pass `--mode`, which must match
it. For the rule and examples, refer to
[Deploy a prebuilt build](./projects.md#deploy-a-prebuilt-build).

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Text and code come from the MDX partial `src/content/partials/workers/cloudflare-config.mdx` at the pinned commit. The annotations of the rendered page are omitted.
- Only the npm form of the install command is listed. The yarn and pnpm variants are omitted.

## Related

- [Configure the Worker](./config-worker.md)
- [Bindings](./config-bindings-1.md)
- [Develop, build, and deploy](./projects.md)
- [Configuration types](./config-explorer.md)
