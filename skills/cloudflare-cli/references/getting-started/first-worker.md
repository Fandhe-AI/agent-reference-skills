---
source: https://developers.cloudflare.com/cf/get-started/first-worker/
---

# Deploy your first Worker

Create a [Worker](https://developers.cloudflare.com/workers/) with `cf init`, run it on your machine, and deploy it to your Cloudflare account. [Install `cf`](./get-started.md) and check the requirements first. You do not need to sign in until you deploy.

## Signature / Usage

### Create a project

```sh
cf init my-worker
```

`cf init` asks which package manager to use, creates the project in `my-worker`, installs its dependencies, and generates types for its bindings. If you leave out the directory, `cf init` asks for one.

The Worker reads a `WORLD` binding and returns a greeting, in `src/index.ts`:

```ts
import { env } from "cloudflare:workers";

export default {
	fetch() {
		return new Response(`Hello ${env.WORLD}!`);
	},
} satisfies ExportedHandler;
```

`cloudflare.config.ts` names the Worker, points to its entrypoint, and declares the `WORLD` text binding:

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "my-worker",
		compatibilityDate: "<COMPATIBILITY_DATE>",
		entrypoint,
		env: {
			WORLD: bindings.text("World"),
		},
	},
});
```

`cf init` sets `compatibilityDate` to a fixed, recent date that ships with your version of `cf`. The `cf-worker` import attribute points the configuration at your Worker module. `cf` reads the module path from it and does not load or run your Worker code.

### Develop locally

```sh
cd my-worker
cf dev
```

Open the local URL that `cf dev` prints, by default `http://localhost:5173/`. The Worker responds with `Hello World!`. The development server picks up a change to `src/index.ts` without a restart. `cf dev` passes other options to the development server, for example `cf dev --port 8788`.

### Deploy

In the project directory, run the `check` script to regenerate types and check formatting, lint rules, and TypeScript errors:

```sh
npm run check
```

If you have not signed in yet, sign in:

```sh
cf auth login
```

Deploy the Worker:

```sh
cf deploy
```

`cf deploy` builds the project, uploads the Worker, deploys it to your account, and prints the result. If you can access more than one account, `cf` asks which one to use. To check the build without deploying, run `cf deploy --dry-run`. A dry run makes no API requests, so it works before you sign in.

### Create a project without prompts

In a script or CI job, `cf init` cannot ask questions, so pass the directory. Choose the package manager with `--package-manager`, which accepts `npm`, `pnpm`, `yarn`, or `bun`. Without it, `cf init` uses npm, unless you ran `cf` through another package manager:

```sh
cf init my-worker --package-manager npm
```

To skip the installation, add `--no-install`. Then run your package manager's install command in the project before you run `cf dev`.

### Start from an existing project

In the project directory, install its dependencies, then run `cf init .`:

```sh
cf init .
```

`cf` detects the framework and shows the settings it found, including the Worker name, framework, build command, and output directory. After you confirm, `cf` changes the project. For a Vite app, it:

- Installs `cf` and `@cloudflare/vite-plugin` as development dependencies.
- Creates a missing `package.json` or `tsconfig.json` and installs required tooling, preserving existing scripts and compiler settings.
- Adds the Cloudflare plugin to `vite.config.ts`, or creates the file.
- Creates `cloudflare.config.ts`, with observability turned on.
- Adds a `deploy` script that runs `cf deploy`.
- Adds `.wrangler`, `.dev.vars*`, and `.env*` entries to `.gitignore`. In a Git repository without a `.gitignore` file, it creates one.

`cf` does not add `.cloudflare/`, where it writes builds and generated types, to `.gitignore`. Add it yourself:

```sh
echo ".cloudflare/" >> .gitignore
```

### Import a deployed Worker

`cf init --from-worker` downloads the active version's code of an existing Worker and generates a `cloudflare.config.ts` file, without modifying the deployed Worker:

```sh
cf init --from-worker my-worker
```

By default, the command creates a directory named after the Worker. To use a different new or empty directory, run `cf init ./local-project --from-worker my-worker`.

The import requires a single active ES module version. It does not support Python Workers, static assets, container-backed Durable Objects, or Node.js compatibility v1. It does not download secret values or data from linked resources.

## Options / Props

Apart from `node_modules` and the lockfile from the install, `cf init` creates these files:

| File | Purpose |
| --- | --- |
| `src/index.ts` | The Worker. |
| `cloudflare.config.ts` | Describes the Worker in TypeScript. |
| `vite.config.ts` | Adds the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/), which runs your code in the Workers runtime during development and builds it for deployment. The project uses [Vite+](https://viteplus.dev/), which includes Vite and Vitest. |
| `test/index.test.ts`, `vitest.config.ts` | Run a test against the Worker in the Workers runtime. |
| `package.json` | `dev`, `build`, and `deploy` scripts that run the matching `cf` commands, and `check`, `format`, `test`, and `typecheck` scripts that run Vite+. Lists `cf` and the Cloudflare Vite plugin 2.0 as development dependencies. |
| `.cloudflare/types/index.d.ts` | Generated binding and runtime types. The Vite plugin updates it when you run `cf dev` or `cf build`. The generated `.gitignore` excludes `.cloudflare/`. |
| `tsconfig.json`, `.gitignore` | Also created. |

With pnpm, `cf init` also writes `pnpm-workspace.yaml`, which approves the build scripts that the project's dependencies need. With Yarn, it writes `.yarnrc.yml`.

## Notes

- Source: https://developers.cloudflare.com/cf/get-started/first-worker/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Source: https://developers.cloudflare.com/changelog/post/2026-12-17-import-a-deployed-worker/ and the `cf@1.4.0` npm README, "Projects" section (cloudflare-docs production f49b5fc50, fetched 2026-12-26)
- The `cloudflare.config.ts` example is taken from the MDX source at the pinned commit because the rendered page splits it into annotations.
- `cf build` and `cf deploy` run the framework's build command, such as `vite build`, not the `build` script in `package.json`. To keep extra build steps, refer to [How cf runs your project](https://developers.cloudflare.com/cf/projects/#how-cf-runs-your-project).
- If you skip `cf init .`, then `cf dev`, `cf build`, and `cf deploy` run the same setup the first time you use them. In CI, they apply the changes without asking, so run `cf init .` locally and commit the result first. Refer to [Automatic configuration](https://developers.cloudflare.com/cf/projects/#automatic-configuration).
- `cf` detects plain Vite apps and frameworks such as Astro, React Router, and SvelteKit. For automatic configuration with Astro, use Astro 7 or later.
- In a project that has a `wrangler.jsonc`, `wrangler.json`, or `wrangler.toml` file without `cloudflare.config.ts`, `cf init .`, `cf dev`, `cf build`, and `cf deploy` detect the Wrangler file and offer to run `cf migrate` in a terminal, or stop without changing files when declined, when multiple Wrangler configs exist, or in CI. To convert a Wrangler project directly, run `cf migrate`. See [migrate.md](../wrangler-migration/migrate.md).
- To catch floating promises that can leave work unfinished, you can [add `@cloudflare/oxlint-config`](https://developers.cloudflare.com/workers/vite-plugin/vite-plus/#lint-a-worker-with-oxlint) with Vite+ 1.7.0 or later. Run `check` again after setup.
- Add resources with [bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings) and route traffic with [triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).
- The official page also shows yarn and pnpm variants of the `check` command and a JavaScript variant of the Worker.

## Related

- [get-started.md](./get-started.md)
- [resources.md](./resources.md)
- [ci.md](./ci.md)
- [migrate.md](../wrangler-migration/migrate.md)
