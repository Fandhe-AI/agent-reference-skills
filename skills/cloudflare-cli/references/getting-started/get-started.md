---
source: https://developers.cloudflare.com/cf/get-started/
---

# Get started

Every `cf` workflow starts the same way: install the CLI, sign in, and run a command.

## Signature / Usage

### Requirements

- A Cloudflare account. If you do not have one, [sign up](https://dash.cloudflare.com/sign-up).
- Node.js. `cf` supports the latest versions of the Node.js [LTS releases](https://nodejs.org/en/about/previous-releases) and the latest active release of Node.js. Bun is not supported. When `cf` runs on Bun, commands that load `cloudflare.config.ts` fail.

### Install `cf`

Install `cf` globally so the command is available in every directory:

```sh
npm install --global cf
```

```sh
yarn global add cf
```

```sh
pnpm add --global cf
```

The package installs two commands that run the same CLI: `cf` and `cloudflare`. Use `cloudflare` if another tool named `cf` is already on your `PATH`.

Confirm the installation:

```sh
cf --version
```

To update an existing `cf` installation later, run:

```sh
cf self-update
```

`cf self-update` detects the package manager that installed `cf` and updates it to the latest release. Pass a release tag or exact version (such as `cf self-update 1.2.3`) to install a specific release, or `--dry-run` to preview the package manager command without running it. You can also update a global installation directly with your package manager:

```sh
npm install --global cf@latest
```

```sh
yarn global add cf@latest
```

```sh
pnpm add --global cf@latest
```

A project can also add `cf` as a development dependency. Inside that project, the global `cf` command runs the version installed in the project, so collaborators, coding agents, and continuous integration (CI) use the same release. Projects created with `cf init` already include it.

### Sign in

Start the sign-in flow:

```sh
cf auth login
```

`cf` prints a link and a one-time code, and opens the link in your browser. Approve the request to give `cf` access to your Cloudflare account. Then confirm that you are signed in:

```sh
cf auth whoami
```

On a remote machine, over SSH, or in a container, add `--no-browser`. `cf` prints the link without opening it, and you can approve the request from a browser on another device. To sign in again, add `--force`.

`cf` keeps its own credentials and does not reuse a Wrangler login. Sign in once, even if you already use Wrangler.

### Run your first command

List the zones you can access:

```sh
cf zones list
```

Results are JSON on standard output. Progress and status messages go to standard error, so you can redirect or pipe results without extra flags:

```sh
cf zones list > zones.json
```

To find the command for a task, describe the task to `cf cli search`. It prints up to five matching commands as JSON, runs locally, and does not need credentials. To browse instead, add `--help` to `cf`, to a product such as `cf dns`, or to any command.

```sh
cf cli search "create a DNS record"
```

### Set up shell completion

Write the completion script to `cf`'s configuration directory, then follow the printed instruction to load it from your shell profile and restart your shell:

```sh
cf complete zsh --install
```

`--install` writes a static script file that your shell sources on startup without running `cf` each time. `cf complete` supports `bash`, `zsh`, `fish`, and `powershell`. Run `cf complete --help` for examples.

### Select a zone

Zone-scoped commands accept `--zone` or `-z`. The value can be a zone ID or a domain name:

```sh
cf dns records list --zone example.com
```

For a domain name, `cf` looks up the matching zone in the selected account. The `--zone` option takes priority over the `CLOUDFLARE_ZONE_ID` environment variable.

### Use named profiles

Profiles keep separate credentials, for example for work and personal accounts. `cf auth create` creates the profile and starts a sign-in for it:

```sh
cf auth create work
```

To use the profile in a project, bind it to the project directory:

```sh
cf auth activate work
```

`cf auth activate` binds the profile to the current directory and its subdirectories. To bind a different directory, pass it after the profile name. To remove the binding, run `cf auth deactivate`. To use a profile for a single command, pass `--profile <NAME>`. To see your profiles, run `cf auth list`.

`cf auth create`, `cf auth activate`, `cf auth deactivate`, and `cf auth delete` do not run while `CLOUDFLARE_API_TOKEN` is set, because the token takes priority over every profile.

### Authenticate automation

In CI and other non-interactive environments, set an API token instead of running `cf auth login`:

```sh
export CLOUDFLARE_API_TOKEN=<API_TOKEN>
export CLOUDFLARE_ACCOUNT_ID=<ACCOUNT_ID>
```

Give the token only the permissions the job needs. To create one, refer to [Create an API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/).

### Load credentials from a `.env` file

API commands read these variables from `.env` files in the current directory:

- `CLOUDFLARE_API_TOKEN`
- `CLOUDFLARE_ACCOUNT_ID`
- `CLOUDFLARE_ZONE_ID`
- `CLOUDFLARE_COMPLIANCE_REGION`
- `CLOUDFLARE_ACCESS_CLIENT_ID`
- `CLOUDFLARE_ACCESS_CLIENT_SECRET`
- `CLOUDFLARE_DEPENDENCIES_INSTRUMENTATION`

For example, `.env`:

```txt
CLOUDFLARE_API_TOKEN=<API_TOKEN>
CLOUDFLARE_ACCOUNT_ID=<ACCOUNT_ID>
```

`cf` reads `.env`, then `.env.local`. When you pass `--mode`, it also reads `.env.<MODE>` and then `.env.<MODE>.local`. A value in a later file overrides the same variable in an earlier one. Variables already set in your environment override every file.

Commands run with `--local` do not read `.env` files. `cf deploy`, `cf previews deploy`, `cf workers versions create`, and `cf workers triggers deploy` read them after the build finishes, and also load `.env.<MODE>` and `.env.<MODE>.local` for the mode recorded in Build Output when you omit `--mode` (for example, `.env.production` for a default Vite build, or `.env.staging` for a `--prebuilt` staging build).

Do not commit API tokens to version control. Check that `.gitignore` excludes `.env`. Projects created with `cf init` ignore `.env*` files.

## Options / Props

### Credential order

`cf` uses the first credential it finds:

| Order | Source |
| --- | --- |
| 1 | The `CLOUDFLARE_API_TOKEN` environment variable, including a value loaded from a `.env` file. |
| 2 | The profile selected with `--profile <NAME>`. |
| 3 | The profile named by the `CLOUDFLARE_AUTH_PROFILE` environment variable. |
| 4 | The profile bound to the current directory, or to its nearest parent, with `cf auth activate`. |
| 5 | The default profile, which `cf auth login` signs in to. |

`cf` does not support the Global API Key.

### Account selection order

When a command needs an account, `cf` selects one in this order:

| Order | Source |
| --- | --- |
| 1 | The `CLOUDFLARE_ACCOUNT_ID` environment variable. |
| 2 | The `accountId` field in the default export of `cloudflare.config.ts`. |
| 3 | The only account your credentials can access. If there are several, `cf` asks you to choose one. |

## Notes

- Source: https://developers.cloudflare.com/cf/get-started/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- For commands that deploy Build Output (`cf deploy`, `cf previews deploy`, `cf workers versions create`, and `cf workers triggers deploy`), `cf` uses the `accountId` recorded in Build Output. Setting `CLOUDFLARE_ACCOUNT_ID` to a different account from the recorded `accountId` fails with an error before any API requests are sent.
- When your credentials can access several accounts and neither the environment nor `cloudflare.config.ts` sets one, `cf` asks each time it runs. In a non-interactive session, the command fails instead.
- To use the same account across several projects or your whole machine, sign in to a named profile with credentials that can access only that account, then bind it with `cf auth activate` to the parent directory of those projects (or your home directory). Other profiles keep their own sign-in.
- To set a default account for a project, refer to [Set account defaults](https://developers.cloudflare.com/cf/projects/cloudflare-config/#set-account-defaults).
- Beta releases of `cf` do not include `cf self-update`. If you are updating from a beta release, install `cf` 1.0 or later manually with your package manager.

## Related

- [first-worker.md](./first-worker.md)
- [resources.md](./resources.md)
- [environment-variables.md](./environment-variables.md)
- [ci.md](./ci.md)
