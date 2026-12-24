---
source: https://developers.cloudflare.com/cf/wrangler/migrate/
---

# Migrate a Wrangler project

`cf migrate` converts a Wrangler configuration file to `cloudflare.config.ts` and adds `cf` to your project. It handles most of the conversion, then lists the items that you finish by hand.

## Signature / Usage

The examples migrate `orders-api`, a Worker with a D1 database, a queue, a cron trigger, a route, and a Durable Object:

```jsonc
{
	"name": "orders-api",
	"main": "src/index.ts",
	"upload_source_maps": true,
	"account_id": "<ACCOUNT_ID>",
	"compatibility_date": "2026-08-24",
	"compatibility_flags": ["nodejs_compat"],
	"vars": {
		"ENVIRONMENT": "production",
	},
	"d1_databases": [
		{
			"binding": "DB",
			"database_name": "orders-db",
			"database_id": "<DATABASE_ID>",
		},
	],
	"queues": {
		"producers": [{ "binding": "JOBS", "queue": "orders-jobs" }],
		"consumers": [{ "queue": "orders-jobs", "max_batch_size": 10 }],
	},
	"routes": [{ "pattern": "api.example.com/*", "zone_name": "example.com" }],
	"triggers": {
		"crons": ["0 * * * *"],
	},
	"durable_objects": {
		"bindings": [{ "name": "COUNTERS", "class_name": "Counter" }],
	},
	"migrations": [{ "tag": "v1", "new_sqlite_classes": ["Counter"] }],
}
```

### Before you begin

- [Install `cf`](../getting-started/get-started.md) and meet its requirements. You do not need to sign in until you deploy.
- With `cf` 1.3.0 and earlier, commit or stash every change, including untracked files: `cf migrate` does not write files when `git status` reports changes anywhere in the repository. Files that `.gitignore` excludes do not count. `cf` 1.4.0 and later do not stop on uncommitted changes.
- Install the project's dependencies. With the Wrangler bundler, the Worker's package needs the latest release of Wrangler installed. `cf migrate` uses it to write `wrangler.config.ts`, and `cf dev`, `cf build`, and `cf deploy` run it.
- Run `cf migrate --dry-run` before `cf dev`, `cf build`, or `cf deploy` if you want to preview changes first.

### Preview the migration

In the directory that contains the Wrangler configuration file, run:

```sh
cf migrate --dry-run
```

Without `--wrangler-config`, `cf migrate` looks for exactly one `wrangler.json`, `wrangler.jsonc`, or `wrangler.toml` file in the current directory. For a configuration file elsewhere, such as a package in a monorepo, pass its path. `cf migrate` writes its files next to the configuration file.

```sh
cf migrate --wrangler-config packages/api/wrangler.jsonc --dry-run
```

The dry run lists the files it would change and the follow-up items, not file contents. For `orders-api`, it prints:

```txt
Using the Wrangler bundler because @cloudflare/vite-plugin is not declared.
Would update 4 file(s):
├─ cloudflare.config.ts
├─ wrangler.config.ts
├─ package.json
└─ package-lock.json

Follow-up work:
├─ [required] durable_objects.bindings.0: Durable Object bindings require manual review after migration.
│  └─ https://developers.cloudflare.com/workers/runtime-apis/context/#exports
└─ [required] migrations: Wrangler Durable Object migrations are unsupported. Replace them with an exports lifecycle declaration, for example `exports: { MyDurableObject: exports.durableObject({ storage: "sqlite" }) }`.
   └─ https://developers.cloudflare.com/workers/runtime-apis/context/#exports

⚠ Migration requires follow-up work.
```

Like a real run, the dry run exits with status `1` while `[required]` items remain. It does not check whether the Git worktree is clean.

### Adopt the Vite bundler

To adopt the Vite bundler in a plain Worker project that does not use a framework or Vite yet, install Vite and the Cloudflare Vite plugin 2.0 before migrating (or migrate first and switch afterwards):

```sh
npm i -D vite @cloudflare/vite-plugin@2
```

Then create `vite.config.ts`:

```ts
import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite";

export default defineConfig({
	plugins: [cloudflare()],
});
```

If the project already uses the Cloudflare Vite plugin, install `@cloudflare/vite-plugin@2` in the same way. Version 2.0 reads `cloudflare.config.ts` and has no `configPath` option. Remove `configPath` if `vite.config.ts` passes it to `cloudflare()`. `cf` supports the latest release of the Cloudflare Vite plugin 2.0.

### Run the migration

Run `cf migrate` with the same arguments as the dry run, without `--dry-run`:

```sh
cf migrate
```

### Read the output

Each follow-up item has one of two levels:

- `[required]`: you must resolve it before the project builds. While any required item remains, `cf migrate` exits with status `1`. This does not mean that the migration failed.
- `[info]`: context that needs no change.

`cf migrate` also writes each required item into `cloudflare.config.ts` as a `TODO(@cloudflare)` comment. When required items remain, it adds a `throw` statement at the top of the file. Until you delete that statement, `cf dev`, `cf build`, and `cf deploy` fail with this error:

```txt
Error: Migration incomplete. Resolve every cf migrate TODO in `cloudflare.config.ts`.
```

For `orders-api`, `cf migrate` generates this `cloudflare.config.ts`:

```ts
import { bindings, defineConfig, triggers } from "cf/config";

/**
 * This migration needs manual work. Resolve every TODO in this file, then remove the error below.
 */
/**
 * TODO(@cloudflare): cf migrate: durable_objects.bindings.0: Durable Object bindings require manual review after migration.
 * @see https://developers.cloudflare.com/workers/runtime-apis/context/#exports
 */
/**
 * TODO(@cloudflare): cf migrate: migrations: Wrangler Durable Object migrations are unsupported. Replace them with an exports lifecycle declaration, for example `exports: { MyDurableObject: exports.durableObject({ storage: "sqlite" }) }`.
 * @see https://developers.cloudflare.com/workers/runtime-apis/context/#exports
 */
throw new Error("Migration incomplete. Resolve every cf migrate TODO in `cloudflare.config.ts`.");

export default defineConfig({
	accountId: "<ACCOUNT_ID>",
	worker: {
		name: "orders-api",
		compatibilityDate: "2026-08-24",
		compatibilityFlags: [
			"nodejs_compat",
		],
		entrypoint: "src/index.ts",
		triggers: [
			triggers.fetch({
				pattern: "api.example.com/*",
				zone: "example.com",
			}),
			triggers.scheduled({
				schedule: "0 * * * *",
			}),
			triggers.queue({
				maxBatchSize: 10,
				name: "orders-jobs",
			}),
		],
		env: {
			ENVIRONMENT: bindings.text("production"),
			DB: bindings.d1({
				name: "orders-db",
				id: "<DATABASE_ID>",
			}),
			JOBS: bindings.queue({
				name: "orders-jobs",
			}),
			COUNTERS: bindings.durableObject({
				worker: "orders-api",
				exportName: "Counter",
			}),
		},
		/**
		 * TODO(@cloudflare): cf migrate: Durable Object bindings require manual review after migration.
		 * @see https://developers.cloudflare.com/workers/runtime-apis/context/#exports
		 */
		/**
		 * TODO(@cloudflare): cf migrate: Wrangler Durable Object migrations are unsupported. Replace them with an exports lifecycle declaration, for example `exports: { MyDurableObject: exports.durableObject({ storage: "sqlite" }) }`.
		 * @see https://developers.cloudflare.com/workers/runtime-apis/context/#exports
		 */
	},
});
```

When you have resolved every item, delete the `TODO(@cloudflare)` comments, the comment that starts with `This migration needs manual work`, and the `throw` statement.

### Durable Objects

A project with Durable Objects always has required items: one for each Durable Object binding and one for the `migrations` history. `cf migrate` converts each binding, but it does not convert `migrations`.

1. Import `exports` from `cf/config`. Under `worker`, add an `exports` entry for each Durable Object class that is live today. Match the storage that the class already uses: `"sqlite"` for classes created with `new_sqlite_classes`, and `"legacy-kv"` for classes created with `new_classes`.
2. Review each generated binding. In `bindings.durableObject({ worker, exportName })`, `worker` is the name of the Worker that defines the class and `exportName` is the class name.
3. Delete the TODO comments for these items.

```ts
exports: {
	Counter: exports.durableObject({ storage: "sqlite" }),
},
```

Do not copy renames or deletions that have already been applied. For classes that you still need to rename, delete, or transfer, see [reference-config.md](./reference-config.md) (Convert Durable Object migrations). For isolated Durable Objects in Previews, use [`ctx.exports` with `cf` configuration](https://developers.cloudflare.com/workers/previews/resources/#use-cf-configuration). A named `bindings.durableObject()` binding targets the deployed Worker.

### Environments

`cf migrate` converts each `env.<NAME>` block into a `case` of a `switch (ctx.mode)` statement. Each case returns a complete configuration. It follows Wrangler's inheritance rules: bindings, `vars`, and secrets from the top level are not copied into environments. An environment without its own `name` gets `<NAME>-<ENVIRONMENT>`. The generated configuration has this shape:

```ts
export default defineConfig((ctx) => {
	switch (ctx.mode) {
		case "staging": {
			return {
				worker: {
					name: "orders-api-staging",
					// ...
				},
			};
		}
		default: {
			return {
				worker: {
					name: "orders-api",
					// ...
				},
			};
		}
	}
});
```

Replace `--env <NAME>` with `--mode <NAME>`:

```sh
cf build --mode staging
cf deploy --mode staging
```

`cf` does not use `CLOUDFLARE_ENV` to select a mode. If your scripts or CI set `CLOUDFLARE_ENV=staging` for Wrangler, pass `--mode staging` to each `cf` command that needs that mode. Setting `CLOUDFLARE_ENV` alone leaves the command's default mode unchanged.

A required item that applies to the top-level configuration appears again for each environment that inherits it.

Without `--mode`, the Wrangler bundler uses the `default` branch. The Vite bundler uses the `development` mode for `cf dev` and `production` for `cf build` and `cf deploy`. With the Vite bundler, an environment named `production` or `development` would be selected without `--mode`, so `cf migrate` marks it as required. Rename that `case`, for example to `"prod"`, and pass the new name with `--mode`. For mode defaults across all commands, see [reference-commands.md](./reference-commands.md).

### Build settings

Wrangler build fields, such as `build`, `minify`, `alias`, and `assets.directory`, do not belong in `cloudflare.config.ts`. With the Wrangler bundler, `cf migrate` moves them to `wrangler.config.ts` with camelCase keys, and no follow-up item is needed. For example:

```ts
import { defineWranglerConfig } from "wrangler/experimental-config";

export default defineWranglerConfig({
	alias: {
		lodash: "lodash-es",
	},
	minify: true,
	uploadSourceMaps: true,
	build: {
		command: "npm run build:css",
	},
	dev: {
		port: 8788,
	},
	types: {
		generate: false,
	},
	assetsDirectory: "./public",
});
```

`wrangler.config.ts` is experimental and can change.

With the Vite bundler, `cf migrate` lists these fields in a required item and does not move them. Move each setting to its Vite equivalent in `vite.config.ts`, such as `alias` to `resolve.alias`; see [reference-config.md](./reference-config.md) (Build settings). A custom `build` command does not carry over to the Vite bundler. `cf build` runs Vite directly, so run the command yourself first, for example `npm run build:css && cf build`.

### Source maps

With the Vite bundler, `cf migrate` does not move `upload_source_maps` and reports it as a follow-up item. `cf deploy` uploads every source map in the build output, and the Cloudflare Vite plugin generates source maps for the Worker's Vite environment by default from version 1.64.0. You do not need to replace `upload_source_maps: true`.

To stop uploading source maps, set `build.sourcemap` to `false` for the Worker's Vite environment. By default, the Cloudflare Vite plugin 2.0 names the Worker's environment `ssr`:

```ts
import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite";

export default defineConfig({
	plugins: [cloudflare()],
	environments: {
		ssr: {
			build: {
				sourcemap: false,
			},
		},
	},
});
```

On earlier versions of the Cloudflare Vite plugin, set `build.sourcemap` to `true` to generate source maps.

### D1 migrations

`cf migrate` does not convert the `migrations_dir`, `migrations_pattern`, or `migrations_table` fields of a D1 binding. Pass them to `cf d1 migrations apply` instead:

```sh
cf d1 migrations apply <DATABASE_ID> --dir db/migrations
```

`cf d1 migrations apply` takes the database ID. Unlike Wrangler, it applies migrations to the remote database unless you add `--local`.

### Workflows and Containers

`cf migrate` does not convert Workflow bindings or Containers configuration. It reports both as required items. Add them to `cloudflare.config.ts` by hand, then delete the TODO comment for each item:

- For a Workflow, declare the class with `exports.workflow({ name })` in the Worker that defines it. Bind to it with `bindings.workflow({ name, worker, exportName })`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).
- For a Container, define it with `defineContainer()`, add it to the top-level `containers` array, and reference it from an `exports.durableObject({ storage: "sqlite", container })` entry. Refer to [Attach a Container](https://developers.cloudflare.com/cf/projects/cloudflare-config/#attach-a-container).

### Secrets

`cf migrate` never reads secret files. It lists any `.dev.vars` or `.env` files that it finds as an `[info]` item. `cf dev` still loads `.dev.vars` for local development.

Entries in `secrets.required` become `bindings.secret()` values. Declare any other secret that the Worker reads the same way:

```ts
env: {
	API_TOKEN: bindings.secret(),
},
```

To upload secrets with a new version, pass `--secrets-file <PATH>` to `cf deploy` or `cf workers versions create`. The file can be JSON or `.env` format.

### Finish the project

Replace Wrangler commands in the `package.json` scripts. Wrangler commands read the Wrangler configuration file and ignore `cloudflare.config.ts`.

```json
{
	"scripts": {
		"dev": "cf dev",
		"build": "cf build",
		"deploy": "cf deploy"
	}
}
```

`cf build` runs Vite or Wrangler directly, not your `build` script. To run extra steps, chain them yourself, for example `tsc -b && cf build`. Then:

1. Add `.cloudflare/` to `.gitignore`. The directory holds Build Output, generated types, and other files that `cf` generates.
2. Set `"type": "module"` in `package.json`. Without it, Node.js prints a `MODULE_TYPELESS_PACKAGE_JSON` warning each time `cf` loads `cloudflare.config.ts`.
3. Generate types. With the Vite bundler, `cf dev` and `cf build` write `.cloudflare/types/index.d.ts`. With the Wrangler bundler, `cf migrate` sets `types: { generate: false }` in `wrangler.config.ts`; change it to `true`, or run `cf workers types`. Then add the generated types to `tsconfig.json`:

```json
{
	"include": ["src", "cloudflare.config.ts", ".cloudflare/types"]
}
```

Optionally, replace the string `entrypoint` with an import that uses the `cf-worker` attribute:

```ts
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
```

Under `worker`, replace `entrypoint: "src/index.ts"` with `entrypoint`. With a string path, `Env` binding types are still inferred, but the types of your Worker module exports are not. To type-check a `.ts` import path, set `allowImportingTsExtensions` in `tsconfig.json`. A finished version of `orders-api` is in [reference-config.md](./reference-config.md) (Complete example).

### Validate and deploy

Start the project locally with `cf dev` and check that it responds. Then stop the development server, build the project, and run a dry-run deployment:

```sh
cf build
cf deploy --dry-run
```

None of these commands need you to sign in. `cf deploy --dry-run` builds the project, prints the bindings it would deploy, and uploads nothing. If the project has environments, also validate each mode:

```sh
cf build --mode staging
cf deploy --dry-run --mode staging
```

Sign in, then deploy:

```sh
cf auth login
cf deploy
```

`cf deploy` builds the project, uploads a new Worker Version, and deploys it. See [ci.md](../getting-started/ci.md) for CI.

Once `cloudflare.config.ts` exists, `cf` ignores the Wrangler configuration file. Delete the Wrangler file after you deploy with `cf` and your scripts and CI use `cf`. If you still run Wrangler commands in the project, keep the file until you no longer need them.

### Install `cf` manually

To install `cf` as a development dependency, run:

```sh
npm i -D cf
```

## Options / Props

### `cf migrate` options

| Option | Description |
| --- | --- |
| `--wrangler-config` | Path to the Wrangler configuration file. Defaults to the only `wrangler.json`, `wrangler.jsonc`, or `wrangler.toml` in the current directory. |
| `--dry-run` | Lists the files that would change without writing them. |
| `--force` | Skips setup's questions and uses the detected settings (`cf` 1.4.0 and later). In earlier versions, it runs the migration even if the Git worktree is not clean. |

### Bundler selection

| Bundler | Chosen when | Builds with | Build settings live in |
| --- | --- | --- | --- |
| Vite | `@cloudflare/vite-plugin` is declared | Vite and the Cloudflare Vite plugin | `vite.config.ts` |
| Wrangler | `@cloudflare/vite-plugin` is not declared | Wrangler, installed in the project | `wrangler.config.ts`, which `cf migrate` writes |

When `cf migrate` detects a framework, it runs project setup automatically and uses the bundler that setup selects, installing required dependencies and updating or creating configuration files such as `vite.config.ts`. Otherwise, it chooses from the `package.json` file beside the Wrangler configuration file as in the table.

### Changed files

| File | Change |
| --- | --- |
| `cloudflare.config.ts` | Created next to the Wrangler configuration file |
| `wrangler.config.ts` | Created with the Wrangler bundler only. It holds Wrangler build settings. |
| `package.json` and the lockfile | Updated to add `cf` (and any packages required by project setup) as development dependencies |
| Framework configuration files | Updated or created (such as `vite.config.ts` and `.gitignore`) when framework setup runs |
| The Wrangler configuration file | Unchanged |
| Worker source files | Unchanged |

### D1 migration fields

| Wrangler field | `cf d1 migrations apply` option |
| --- | --- |
| `migrations_dir` | `--dir`, which defaults to `./migrations` |
| `migrations_pattern` | `--pattern` |
| `migrations_table` | `--table`, which defaults to `d1_migrations` |

### Other required items

Resolve the remaining items as follows, then delete each TODO comment:

| Item | What to do |
| --- | --- |
| Preview resources: `preview_id`, `preview_bucket_name`, `preview_database_id` | `cloudflare.config.ts` has no preview resource fields. During `cf dev`, bindings use local resources unless you set `dev: { remote: true }` on the binding. |
| A route that uses `zone_id` | `cf migrate` copies the zone ID into the `zone` option of `triggers.fetch()`, which accepts a zone name or a zone ID. Confirm the value. |
| A service binding to a legacy service environment | `cf migrate` rewrites the target to `<SERVICE>-<ENVIRONMENT>`. Confirm that this is the Worker to bind to. |
| Workers Sites (`site`) | Not supported. Move the site to [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/). |
| `previews` | Converted to a branch on `ctx.isPreview`. Review the branch. For more information, refer to [Deploy a preview](https://developers.cloudflare.com/cf/projects/#deploy-a-preview). |
| A missing `name` or `compatibility_date` | Replaced with the placeholders `"TODO"` and `"YYYY-MM-DD"`. Set real values. |
| Unsupported or unknown fields, such as `keep_vars` | Remove them, or find an equivalent in the [configuration reference](https://developers.cloudflare.com/cf/projects/cloudflare-config/). |
| Installing `cf` | Appears after a failed install or when no `package.json` is beside the configuration file. Install `cf` in the Worker's package. |

## Notes

- Source: https://developers.cloudflare.com/cf/wrangler/migrate/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- The project needs its own `cf` dependency because `cloudflare.config.ts` imports from `cf/config`. `cf migrate` installs it with the package manager that the project uses, based on the `packageManager` field or the lockfile. With npm, the install also rewrites `package.json` with two-space indentation. If the only `package.json` is in a parent directory, such as a workspace root, `cf migrate` does not change it.
- `cf migrate` never overwrites files. It stops if `cloudflare.config.ts` exists, or if `wrangler.config.ts` exists and you use the Wrangler bundler. `--force` does not change this.
- Review the changes with `git status` and `git diff`.
- Since `cf` 1.4.0, `cf migrate` no longer stops when the Git worktree has uncommitted changes, and `--force` skips setup's questions instead of the worktree check. The official page (0601837) still describes the earlier behavior. Source: https://github.com/cloudflare/cf/releases/tag/cf%401.4.0 (retrieved 2026-12-24)
- The dry-run output above is the official page's example. The npm package `cf` 1.4.0 no longer contains the text of its first line (`Using the Wrangler bundler because ...`), so the output of 1.4.0 can differ. It was not run for this page.
- The official page also shows a `wrangler.toml` version of the example and yarn and pnpm variants of the install commands.
- For `wrangler d1` and other Wrangler commands, see the cloudflare-wrangler skill.

### Troubleshooting

#### No Wrangler configuration found

```txt
No Wrangler config found in <DIRECTORY>. Pass its path with cf migrate --wrangler-config <file>.
```

Run `cf migrate` in the directory that contains the Wrangler configuration file, or pass `--wrangler-config <PATH>`. If the directory contains more than one Wrangler configuration file, `cf migrate` reports `Multiple Wrangler configs found in <DIRECTORY>. Choose one with cf migrate --wrangler-config <file>.`

#### Git worktree is not clean

```txt
Git worktree is not clean. Commit or stash your changes before running a codemod, or rerun with `--force` to bypass this safety check.
```

The message is quoted from the official page and applies to `cf` 1.3.0 and earlier. Commit or stash every change, including untracked files, then run the migration again.

#### `cloudflare.config.ts` already exists

The error starts with `Cannot migrate because <PATH>/cloudflare.config.ts already exists.` The existing file is not overwritten. If an earlier `cf migrate` run created it, finish that migration by resolving its TODO comments. If another tool created an empty or default `cloudflare.config.ts`, remove it before running `cf migrate`.

#### Wrangler is missing or too old

With the Wrangler bundler, `cf migrate` needs a local Wrangler installation, even for a dry run. Without one, it reports:

```txt
Generating wrangler.config.ts requires wrangler 4.100.0 or newer because earlier versions do not export wrangler/experimental-config. No local Wrangler installation was found. Update Wrangler and retry the migration.
```

After the migration, `cf dev`, `cf build`, and `cf deploy` need the latest release of Wrangler. With an older version, their error includes:

```txt
cf requires wrangler@4.163.0 or newer for cf dev, cf build, cf deploy, and cf previews deploy.
```

Install the project's dependencies or update Wrangler, then run the command again.

#### Migration incomplete

```txt
Error: Migration incomplete. Resolve every cf migrate TODO in `cloudflare.config.ts`.
```

Resolve the follow-up items, then delete the `throw` statement at the top of `cloudflare.config.ts`.

#### Wrangler migration did not run

```txt
cf can't run this project until its Wrangler config is migrated. Run this command again and accept the migration, or run cf migrate first. If migrating the config doesn't work, please open an issue at https://github.com/cloudflare/cf.
```

`cf init .`, `cf dev`, `cf build`, or `cf deploy` ran in a Wrangler project without `cloudflare.config.ts`, and migration was declined or could not prompt (for example, in CI). Run `cf migrate` to convert the project, or continue using Wrangler.

#### Wrangler is not installed

```txt
wrangler is declared in <PATH>/package.json but is not installed.
```

Install the project's dependencies. `cf` looks for Wrangler only in the Worker package's own `node_modules` directory. In a monorepo, a copy hoisted to the workspace root does not count. If `package.json` declares neither package, for example because you use a global Wrangler installation, the error starts with `No Cloudflare dev-server is installed in this project`. Add Wrangler as a development dependency, or install Vite and the Cloudflare Vite plugin.

#### Unknown command: migrate

A global `cf` runs the copy of `cf` installed in the project. If the project pins an older `cf` without `cf migrate`, update the project's `cf` dependency, or run the latest version once with `npx cf@latest migrate`.

## Related

- [wrangler.md](./wrangler.md)
- [reference-commands.md](./reference-commands.md)
- [reference-config.md](./reference-config.md)
