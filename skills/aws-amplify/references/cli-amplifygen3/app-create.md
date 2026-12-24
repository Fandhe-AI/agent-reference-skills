---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/create.html
---

# create

## Signature / Usage

### Description

Initialize a new Amplify app by resolving an app name, validating AWS credentials, provisioning cloud resources (IAM roles, app creation), and writing an amplify.jsonc configuration file.

### Synopsis

```
  create
[--name <value>]
[--git <value>]
[--git-owner <value>]
[--git-branch <value>]
[--config <value>]
[--filter <value>]
[--role-permissions-mode <value>]
[--yes]
[--tags <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**To create an app**

The following `app create` example registers a new Amplify app from the
current directory. The command resolves the app name, validates your
credentials, provisions the IAM roles the service needs, registers the app, and
writes an `amplify.jsonc` configuration file beside your project. It also
creates the two built-in environments, `preview` and `production`.

No website URL exists yet; one is created by the first deployment.

`aws amplifygen3 create` is a shorter alias for this command.

```bash
aws amplifygen3 app create \
    --name my-app
```

Output:

```
App 'my-app' created successfully.

Configuration file created:
    /home/user/my-app/amplify.jsonc

Website URL will be created after the first deployment.

Environments created:
  - preview  (default)
  - production

Next:
  Deploy to preview:
    aws amplifygen3 deploy
  Deploy to production:
    aws amplifygen3 deploy -e production
  Change app settings (build commands, WAF):
    aws amplifygen3 app edit

Using an AI coding agent? Install the Amplify Gen 3 skill so the agent knows the Gen 3 commands and config:
    aws agent-toolkit add-skill --skill-name aws-amplify
```

For a Next.js, Nuxt, Astro, SvelteKit or Remix project, `amplify.jsonc` sets
`output_directory` to `.amplify`, the folder the framework adapter builds
into. The command then also adds `/.amplify/` to the `.gitignore` beside
`amplify.jsonc`, creating the file if there is none, so a local build is not
committed. The output says so after the configuration file:
`Added /.amplify/ to .gitignore (build output).` If a line in that
`.gitignore` already ignores the folder, or un-ignores something in it, the
file is left as it is.

Remix, TanStack Start, SolidStart and Analog have no adapter of their own,
so their server is packaged by `@aws-amplifygen3/adapter-nodejs`, which the
command offers to install. A Remix project also needs a `server.mjs`, whose
contents the command prints, and TanStack Start and SolidStart need the Nitro
plugin in their Vite config. For TanStack Start and SolidStart,
`output_directory` is `.output/.amplify`, and for Analog it is
`dist/analog/.amplify`: the adapter writes its output inside the folder
their framework builds into, which their own `.gitignore` already lists.
A React Router project that renders on the server cannot be deployed yet:
the command warns, and says to set `ssr: false` to deploy it as a
single-page app.

A project whose own configuration makes it a static site needs no framework
adapter. Its framework builds the whole site into one folder, and
`amplify.jsonc` sets `output_directory` to that folder:

- Next.js with `output: 'export'` in `next.config`: `out`, or its
  `distDir`.
- Nuxt with `ssr: false` in `nuxt.config`: `.output/public`, built by
  the `generate` script.
- Astro with no adapter and no page rendered on demand: `dist`, or its
  `outDir`.
- SvelteKit with `@sveltejs/adapter-static`: `build`, or the adapter’s
  `pages`.
- Remix with `ssr: false` in the Remix Vite plugin: `build/client`.
- Analog with `static: true` in the Analog Vite plugin:
  `dist/analog/public`.
- React Router with `ssr: false` in `react-router.config`: `build/client`.
- TanStack Start without the Nitro plugin, with `prerender` turned on in
  `tanstackStart()`’s options, or its single-page shell written to
  `/index`: `dist/client`.

For these, the command does not offer to install an adapter and does not
change `.gitignore`. If the configuration sets one of these options in a
way the command cannot read, such as a value computed in code, the project
keeps the adapter build.

If you omit `--name`, the command derives the app name from
`amplify.jsonc`, then from the `name` field in `package.json`, then from
the current directory name. The first non-empty source wins.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string | — | Custom app name. Takes precedence over the name in amplify.jsonc, package.json, and the current directory name. |
| `--git` | string | — | Use a git repository as the asset source. Pass "." to infer the URL from the local git remotes, or pass an explicit URL. SSH URLs are normalized to HTTPS automatically. |
| `--git-owner` | string | — | GitLab account that owns the repository passed to `--git`. Needed only when multiple GitLab accounts are connected and the command can’t prompt (e.g., CI=true); otherwise Amplify asks interactively. Ignored for GitHub repositories. |
| `--git-branch` | string | — | Production branch of the repository passed to `--git`. Pushes to this branch deploy to the production environment, and pushes to other branches deploy to the preview environment. A single branch name, not a pattern. Defaults to the repository’s default branch, or main if it can’t be read. |
| `--config` | string | — | Path to the configuration file. Defaults to amplify.jsonc in the current directory. |
| `--filter` | string | — | Create the app from a subdirectory of a monorepo. Later builds and deploys run from that subdirectory, while npm/yarn still resolve dependencies from the workspace root. |
| `--role-permissions-mode` | string | — | How much of its IAM role your app can use: ‘scoped’ (the default) or ‘full’. ‘scoped’ limits the role to what the app’s integrations need. ‘full’ gives the app every permission attached to the role; use it for custom integrations, or when the scoped policy would be longer than the 2,048-character limit AWS sets for it. |
| `--yes` | boolean | — | Install the framework adapter without asking. Next.js, Nuxt, Astro and SvelteKit need an adapter package before the build can write its output directory, and create offers to install it. Pass this to accept up front, which is the only way to accept in a headless (CI=true) session, where there is no prompt to answer; without it a headless run prints the steps instead. Setting the adapter in the framework config is printed either way, to do by hand. Shorthand: -y. |
| `--tags` | map | — | Tags to add to the app, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. Amplify also adds the tags to the preview and production environments it creates with the app, and the command adds them to the IAM role it creates for each environment, which needs the iam:TagRole permission.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/create.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/create.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [app](./app.md)
- [app-delete](./app-delete.md)
- [app-edit](./app-edit.md)
- [app-get](./app-get.md)
- [app-list](./app-list.md)
