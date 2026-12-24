---
source: https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html
---

# Configuration reference

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Amplify apps are configured through an `amplify.jsonc` file in your app root. For more information about the `amplify.jsonc` file, see [use amplify.jsonc](https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.html).

The following document describes all available configuration options for the `amplify.jsonc` file.

> [!NOTE]
> Amplify reads your app’s settings from `amplify.jsonc` in your app root. By default, the `aws amplifygen3` commands read and write this file. Commands that take a `--config` option can read a file at another path instead. The file allows `//` and `/* */` comments.

The file is JSON with comments. Keep the following behaviors in mind:
- Some `aws amplifygen3` commands rewrite the file. `aws amplifygen3 create` adds a `deploy` block, and it warns you that this removes your comments. `aws amplifygen3 local init` and `aws amplifygen3 local backend add` rewrite the file with only `name`, `env`, `deploy`, and `backend`. They drop your comments and every other top-level key, such as `routes`, `cache_key`, and `spa_fallback`, without a warning.
- A deployment accepts a trailing comma after the last item. `aws amplifygen3 local run` rejects it, so leave trailing commas out if you run your backend locally.
- If the file isn’t valid, the deployment fails, and its status reason explains why.
- Inside a `backend` block, a property that Amplify doesn’t support fails the deployment. For the `auth` settings, see [Configure sign-in settings](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-config.html).

### Root properties

#### `name`

Your app’s name. It must be unique in your account, and you must set it. The `aws amplifygen3` commands use it to find your app.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `name`  | String | Yes | Lowercase letters, digits, `.`, `_`, and `-`, starting with a letter or a digit. 40 characters or fewer. | 

```jsonc
{
  "name": "my-awesome-app"
}
```

#### `deploy`

Build settings for static sites and SSR applications. You set `deploy` at the root only. You can’t override it for one environment.

```jsonc
{
  "name": "my-site",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": "dist"
  }
}
```

The following table lists the `deploy` properties.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `install`  | String | No | The command that installs dependencies, for example `npm ci`. | 
|  `build`  | String | No | The command that builds the app, for example `npm run build`. | 
|  `output_directory`  | String | No | The folder that the build writes its output to, relative to the folder that holds `amplify.jsonc`. It can’t start with `/`, contain `\`, or contain a `..` segment. `aws amplifygen3 deploy --prebuilt` with no path uploads this folder. | 

A property that you leave out, or leave empty, keeps the value stored on the app. `aws amplifygen3 create` and `aws amplifygen3 local init` detect your framework and package manager and write a `deploy` block for you.

The CLI uses the following output directories for common frameworks:

| Framework |  `output_directory`  | 
| --- | --- | 
| Next.js |  `.amplify`  | 
| Nuxt |  `.amplify`  | 
| Astro |  `.amplify`  | 
| SvelteKit |  `.amplify`  | 
| Remix (version 2) |  `build/client`  | 
| React Router |  `build`  | 
| Vite |  `dist`  | 
| Angular |  `dist`  | 
| Other npm projects |  `dist`  | 
| Next.js static export |  `out`  | 
| Nuxt static site |  `.output/public`  | 
| Astro static site |  `dist`  | 
| SvelteKit static site |  `build`  | 

The install command follows your lock file: `npm ci`, `pnpm install --frozen-lockfile`, `yarn install --frozen-lockfile` (Yarn 1), `yarn install --immutable` (Yarn 2 and later), or `bun install --frozen-lockfile`. Without a lock file, the CLI uses `npm install`.

##### Allowing dependency build scripts with pnpm

The build installs the latest version of pnpm. pnpm 11 and later run a dependency’s install script only when your project allows it, and the install fails with `ERR_PNPM_IGNORED_BUILDS` when a dependency’s script isn’t allowed. Framework apps often depend on packages that need their install scripts, such as `esbuild` and `sharp`.

To allow them, list each package that the error names under `allowBuilds` in a `pnpm-workspace.yaml` file at the root of your project, and commit the file. The following example allows the install scripts for `esbuild` and `sharp`:

```yaml
allowBuilds:
  esbuild: true
  sharp: true
```

pnpm 11 and later don’t read the older `onlyBuiltDependencies` setting in `pnpm-workspace.yaml`, or the `pnpm` field in `package.json`. To find the packages and write the file locally, you can also run `pnpm approve-builds` with pnpm 11 or later.

#### `env`

Settings for each environment, keyed by environment name. For each new app, the CLI writes an empty object for the `production` and `preview` environments. For more information, see [Environments](https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html).

```jsonc
{
  "name": "my-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": "dist"
  },
  "env": {
    "production": {},
    "preview": {}
  }
}
```

The following table lists the properties of each environment.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `routes`  | Object | No | Routes for this environment. They replace the root `routes` for this environment instead of merging with them, so repeat any root rule that you still want. An empty object means that this environment has no custom routes. For the format, see [`routes`](https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html#config-ref-routes). | 
|  `backend`  | Object | No | Backend settings for this environment. It can contain `database` and `auth`. For the format and the order in which settings apply, see [`backend`](https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html#config-ref-backend). | 

To connect integrations to your environments, use `aws amplifygen3 integration connect`. You don’t add integrations to this file. For more information, see [Integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html).

#### `backend`

Backend settings for an app with a backend. A `backend` block makes `aws amplifygen3 create` and `aws amplifygen3 deploy` add a backend to your app, and an empty object (`{}`) is enough. `aws amplifygen3 local init --type fullstack` writes it for you. For more information, see [Backend](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html).

A deployment from a Git push doesn’t add a backend, so to add one without a deployment, run `aws amplifygen3 app edit --app my-app --backend add`. For an app that already has an `amplify.jsonc`, `aws amplifygen3 local backend add` writes the block. It keeps `name`, `env`, and `deploy`, and it drops comments and every other top-level key, such as `routes`, so copy those first and put them back afterwards. For more information, see [Develop locally](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local.html).

An app with a backend also needs a `deploy` block, because every app needs a web frontend. To deploy a frontend that you built yourself instead, use `aws amplifygen3 deploy --prebuilt` with the path to your build output.

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html

> **Warning:** When you delete the app, or remove the backend with `aws amplifygen3 deploy --allow-destroy`, Amplify deletes every database and its backups. Save a dump of the data that you want to keep first.

Without a `deploy` block, `aws amplifygen3 create` and `aws amplifygen3 deploy` stop before they create or upload anything.

> [!NOTE]
> **Removing the block doesn’t remove the backend**  
> If you remove the `backend` block from an app that has a backend, `aws amplifygen3 deploy` leaves the backend in place and warns you. To delete the backend and all of its data, deploy with `--allow-destroy`.  
> To keep the block’s settings for later, comment it out with `//` on each line instead of deleting it.

> [!WARNING]
> **Deleting the backend can’t be undone**  
> Deleting the backend deletes every branch in every environment, including `production`, with each branch’s database, automated backups, and sign-in users, and you can’t undo it. You can delete only the backend and keep the app and its website. After you remove or comment out the `backend` block, run `aws amplifygen3 deploy --allow-destroy`. The command lists each environment whose data it deletes and asks you to confirm, and `--yes` skips that prompt. Then it deploys your app without a backend. As long as the block is in `amplify.jsonc`, `--allow-destroy` has no effect. To delete the backend without a deployment, run `aws amplifygen3 app edit --app my-app --backend remove --allow-destroy`, which asks no question, and then remove the block, or the next deployment adds an empty backend again.

```jsonc
{
  "name": "my-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify"
  },
  "backend": {
    "database": {
      "maxBackendCapacityUnits": 4,
      "backupRetentionDays": 7
    }
  }
}
```

The following table lists the `backend` properties.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `database`  | Object | No | Settings for each environment’s database. Each deployment applies them to the environment that it deploys. They don’t change the value stored on the environment. | 
|  `database.maxBackendCapacityUnits`  | Integer | No | The most backend capacity units that the database can scale to, from 1 to 256. Your plan sets the limit: Basic 1, Pro 4, Pro Plus 16. | 
|  `database.backupRetentionDays`  | Integer | No | The number of days that Amplify keeps automated backups, from 1 to 35. This is also how far back you can restore the database. Your plan sets the limit: Basic 1, Pro 7, Pro Plus 14. | 
|  `auth`  | Object | No | Sign-in settings for your backend. This is the same object that `aws amplifygen3 env edit --auth-config` takes. For the settings, see [Authentication](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth.html). | 
|  `migrationsDir`  | String | No | Accepted, but it has no effect. A deployment reads your migrations from the `migrations` folder next to `amplify.jsonc`, and so does your local backend. | 

To use a secret in `auth`, write a `${env:NAME}` reference to a backend environment variable instead of the secret itself. Set the variable with `aws amplifygen3 var set NAME --secret --scope BACKEND`. For more information about secrets, see [Manage secrets](https://docs.aws.amazon.com/amplify/latest/userguide/environment-secrets.html).

A value above your plan’s limit, or a property that `backend` or `database` doesn’t support, fails the deployment. The status reason names the property. `aws amplifygen3 deploy` checks the root `backend.auth` before it uploads your app, and stops if a setting isn’t valid.

Such a deployment fails with `CONFIG_RETRIEVAL_FAILED`. `aws amplifygen3 local run` checks the same block before it starts your local backend.

##### How backend settings combine

You can set `database` and `auth` at the root, under `env.<name>.backend`, or both.
- **`database`** – Merges setting by setting. For each setting, Amplify uses the environment’s block, then the root `backend.database`, then the value stored on the environment. A setting that none of them sets keeps the database’s current value. A new database starts at 1 capacity unit and 1 day of backups.
- **`auth`** – Applies as a whole, with no merge. Amplify uses the environment’s `auth` if it has one, then the root `backend.auth`, then the sign-in settings stored on the environment. With none of them, the backend uses its default sign-in settings. An `auth` object that you set replaces the defaults, so to keep email and password sign-in, include `"emailAndPassword": { "enabled": true }`.

  Your local backend reads only the root `backend.auth`.

When a deployment changes a `database` setting, its Migration step waits until the database applies the new value. This can restart the database and take several minutes. For more information, see [Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html).

The following example keeps 7 days of backups in every environment and lets production scale to 16 capacity units:

```jsonc
{
  "name": "my-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify"
  },
  "backend": {
    "database": { "maxBackendCapacityUnits": 4, "backupRetentionDays": 7 }
  },
  "env": {
    "production": {
      "backend": {
        "database": { "maxBackendCapacityUnits": 16 }
      }
    },
    "preview": {}
  }
}
```

#### `routes`

Custom redirect and rewrite rules, keyed by path pattern. Amplify checks the rules in the order that you write them, before your framework’s own routes, so a broad pattern can hide pages of your app. For more information, see [Redirects and rewrites](https://docs.aws.amazon.com/amplify/latest/userguide/redirects.html).

A pattern must start with `/`. In a pattern, `*` matches any characters and `:name` matches one path segment. Every other character is literal, so you can’t match a literal `*` or `:name`.

```jsonc
{
  "name": "my-app",
  "routes": {
    "/old/:slug": { "to": "/new", "status": 301 },
    "/app/*": { "to": "/app/index.html", "status": 200 }
  }
}
```

The following table lists the properties of each rule.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `to`  | String | Yes | The destination path, or an absolute URL for a redirect. Amplify uses it exactly as you write it: it doesn’t copy `:name` or `*` from the pattern into it, and a redirect doesn’t keep the request’s query string. It can’t be empty or a Lambda function ARN. | 
|  `status`  | Integer | No |  `301`, `302`, `307`, or `308` redirects to `to`. `200`, the default, serves `to` in place of the requested path without changing the URL in the browser. | 

A rule without `to`, or with any other `status`, fails the deployment. To set different rules for one environment, use `env.<name>.routes`. Routes can’t set response headers. To add headers, see [Set response headers](https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html).

#### `spa_fallback`

The page that Amplify serves for a request that matches no built file and no rule in `routes`, for a single-page app that routes in the browser. A string that starts with `/`, up to 1,024 characters. The setting takes effect on the next deployment. For more information, see [Serve a single-page app for its client-side routes](https://docs.aws.amazon.com/amplify/latest/userguide/redirects.html#redirects-example-spa).

```jsonc
{
  "name": "my-app",
  "spa_fallback": "/index.html"
}
```

#### `cache_key`

Controls which parts of a request are part of the CDN cache key. You can control cookies only. For more information, see [Cookies and the cache key](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html#caching-cookies).

```jsonc
{
  "name": "my-app",
  "cache_key": {
    "cookies": { "include": ["*"] }
  }
}
```

The following table lists the `cache_key` properties.

| Property | Type | Required | Description | 
| --- | --- | --- | --- | 
|  `cookies`  | Object | No | How cookies affect the cache key. | 
|  `cookies.include`  | Array of strings | No |  `["*"]` caches a separate response for each combination of request cookies. `[]` ignores cookies. You can’t use other values. | 

### Framework-specific configuration

Some supported frameworks need an Amplify adapter, which makes the build write its output to `.amplify`. When `aws amplifygen3 create` detects one of these frameworks, it prints the steps for your app.

#### Next.js

Next.js needs no change to your `next.config` file. The build command runs the Amplify adapter. For more information, see [Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html).

```jsonc
{
  "name": "my-nextjs-app",
  "deploy": {
    "install": "npm ci",
    "build": "npx @aws-amplifygen3/adapter-nextjs",
    "output_directory": ".amplify"
  },
  "env": {
    "production": {},
    "preview": {}
  }
}
```

#### Astro

Install the `@aws-amplifygen3/adapter-astro` package, and add the adapter to `defineConfig` in `astro.config.mjs`. For the steps, see [Astro](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html).

```jsonc
{
  "name": "my-astro-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify"
  },
  "env": {
    "production": {},
    "preview": {}
  }
}
```

#### Nuxt and SvelteKit

Install the adapter as a development dependency: `@aws-amplifygen3/adapter-nuxt` for Nuxt, or `@aws-amplifygen3/adapter-sveltekit` for SvelteKit. Then set the adapter in your framework’s configuration file, and use `.amplify` as the `output_directory`. For the steps, see [Nuxt](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html) and [SvelteKit](https://docs.aws.amazon.com/amplify/latest/userguide/sveltekit-support.html).

### Complete example

The following is a complete example of an `amplify.jsonc` file.

```jsonc
{
  "name": "my-full-stack-app",

  // Build configuration
  "deploy": {
    "install": "npm ci",
    "build": "npx @aws-amplifygen3/adapter-nextjs",
    "output_directory": ".amplify"
  },

  // Backend settings for every environment
  "backend": {
    "database": { "maxBackendCapacityUnits": 4, "backupRetentionDays": 7 }
  },

  // Redirects and rewrites, checked in order
  "routes": {
    "/old/:slug": { "to": "/new", "status": 301 }
  },

  // Vary cached responses by request cookies
  "cache_key": {
    "cookies": { "include": ["*"] }
  },

  // Environment-specific configuration
  "env": {
    "production": {
      "backend": {
        "database": { "maxBackendCapacityUnits": 16, "backupRetentionDays": 14 }
      }
    },
    "preview": {}
  }
}
```

To connect integrations to your environments, use `aws amplifygen3 integration connect` after creating the integration. For more information, see [Integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html).

### Custom configuration files

You can specify a custom configuration file path using the `--config` flag:

```bash
aws amplifygen3 deploy --config ./configs/eu.amplify.jsonc
```

The path is relative to the current folder, or to the `--filter` folder when you set `--filter`. The deployment uploads the file as `amplify.jsonc`, in place of any `amplify.jsonc` in your files, so the build uses it too. Your local files don’t change. Each config file is independent and follows the same structure as `amplify.jsonc`. For apps in a monorepo, see [Configure build settings](https://docs.aws.amazon.com/amplify/latest/userguide/build-settings.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html (retrieved 2026-12-24): the warning about deleting the app or the backend is added before the first mention of `--allow-destroy`.
- Corrected from the official docs: the source says "` ` matches any characters and `:name` matches one path segment. Every other character is literal, so you can’t match a literal `` or `:name`."; https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html (retrieved 2026-12-24) shows that the asterisks were lost: the example on the same page uses the pattern `/app/*`, and the `to` row names `:name` and `*` as the parts of a pattern.
- Corrected from the official docs: the source says "** `database` **"; https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html (retrieved 2026-12-24) shows the property name in bold. <!-- markdownlint-disable-line MD037 -->
- Corrected from the official docs: the source says "** `auth` **"; https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html (retrieved 2026-12-24) shows the property name in bold. <!-- markdownlint-disable-line MD037 -->
- Source inconsistency: this page gives Basic a `database.backupRetentionDays` limit of 1 and says that this is also how far back you can restore the database; https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html (retrieved 2026-12-24) gives Basic no point-in-time recovery (`None`).
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; in-page links are written as absolute URLs of the source page; spaces just inside emphasis markers (`** text **`) are removed; the wording is unchanged.

## Related

- [README](./README.md)
- [Pricing and spend limits](./pricing.md)
- [Build settings](../create-and-deploy-an-app/build-settings-configuration.md)
- [Redirects and rewrites](../customize-your-app/redirects.md)
- [Backups and restore](../amplify-backend/backend-backups.md)
