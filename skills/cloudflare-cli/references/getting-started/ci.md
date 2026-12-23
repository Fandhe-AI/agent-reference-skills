---
source: https://developers.cloudflare.com/cf/ci/
---

# Use cf in CI

Run `cf` in continuous integration (CI) to check every pull request and deploy your Worker without a person present. In CI, `cf` authenticates with an API token and does not wait for input.

## Signature / Usage

### Deploy from GitHub Actions

This workflow builds the project once for every pull request and every push to `main`. It checks the build with a dry run, and deploys the same build only on pushes to `main`.

Add `cf` as a development dependency, so every run uses the same release (projects created with `cf init` or migrated with `cf migrate` already include it):

```sh
npm i -D cf
```

Commit `cloudflare.config.ts`, and add `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` as repository secrets. Grant the token only the permissions the workflow needs ([Create an API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/)). Then add `.github/workflows/deploy.yml`:

Adapted (not in the official docs): added a least-privilege `permissions:` block and pinned actions to commit SHAs; see Notes.

```yaml
name: Deploy

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  deploy:
    runs-on: ubuntu-latest
    env:
      CF_SEND_TELEMETRY: "false"
    steps:
      - uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v6
      - uses: actions/setup-node@249970729cb0ef3589644e2896645e5dc5ba9c38 # v6
        with:
          node-version: 24
          cache: npm
      - run: npm ci
      - run: npx cf build
      - run: npx cf deploy --prebuilt --dry-run
      - if: github.event_name == 'push'
        run: npx cf deploy --prebuilt
        env:
          CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          CLOUDFLARE_ACCOUNT_ID: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
```

The workflow assumes a project created with `cf init`, with `package-lock.json` committed. Only the final deploy step receives secrets, so the pull request steps also work for pull requests from forks. If you pass `--mode` to `cf build`, both `--prebuilt` deploy steps reuse the recorded mode automatically.

### Build once, then deploy the build

To deploy exactly what an earlier step built, build the project once:

```sh
npx cf build
```

Then deploy that build with `--prebuilt`:

```sh
npx cf deploy --prebuilt
```

`--prebuilt` skips the build and automatic configuration, and uses the Build Output in `.cloudflare/output`. Without `--mode`, it reuses the mode recorded in Build Output. If you pass `--mode`, it must match the recorded mode. When the modes do not match, the deploy stops before it uploads anything and prints the mode to use. If the Build Output contains more than one Worker, `cf` deploys the default Worker unless you pass `--worker <NAME>`. Refer to [Deploy a prebuilt build](https://developers.cloudflare.com/cf/projects/#deploy-a-prebuilt-build).

### Check pull requests with a dry run

`cf deploy --dry-run` builds the project and validates the result without uploading it or sending API requests. It needs no credentials, so it also works for pull requests from forks, where CI secrets are not available. To check a build from an earlier step instead, add `--prebuilt`.

```sh
npx cf deploy --dry-run
```

### Deploy previews from CI

`cf previews deploy` builds the project and deploys a Worker Preview. It needs credentials. `--dry-run` checks the arguments without building or uploading.

```sh
npx cf previews deploy
```

The preview name defaults to the current branch. In GitHub Actions, `cf` reads `GITHUB_HEAD_REF` or `GITHUB_REF_NAME`. In GitLab CI/CD, it reads `CI_COMMIT_REF_NAME`. Otherwise, it uses the current Git branch. On a detached checkout without these variables, pass `--preview-name` (it also overrides the detected branch name):

```sh
npx cf previews deploy --preview-name my-feature
```

Refer to [Deploy a preview](https://developers.cloudflare.com/cf/projects/#deploy-a-preview).

### Multiple accounts

If the token can access more than one account and no account is set, the command fails instead of prompting:

```txt
More than one account available but unable to select one in non-interactive mode.
Please set the appropriate account ID in your cloudflare.config.ts file or assign it to the `CLOUDFLARE_ACCOUNT_ID` environment variable.
Available accounts are (`<name>`: `<account_id>`):
  `(redacted)`: `<ACCOUNT_ID>`
```

In CI, `cf` replaces account names with `(redacted)`. To fix the error, set `CLOUDFLARE_ACCOUNT_ID`, or add `accountId` to the default export in `cloudflare.config.ts`.

## Options / Props

### Credentials

| Variable | Purpose |
| --- | --- |
| `CLOUDFLARE_API_TOKEN` | Authenticates API requests. Takes priority over any stored login. |
| `CLOUDFLARE_ACCOUNT_ID` | Selects the account. Without it, `cf` uses `accountId` from `cloudflare.config.ts`, then prompts you to choose if the token can access more than one account. For Build Output deploys, a value that differs from the recorded `accountId` fails. |
| `CLOUDFLARE_ZONE_ID` | Selects a zone for zone-level commands when you do not pass `--zone`. |

### Non-interactive behavior

`cf` treats a run as non-interactive when it has no terminal, or when it detects a CI environment, for example through the `CI` environment variable.

| Area | Behavior |
| --- | --- |
| Prompts | Use their default answer. Prompts without a default fail, so pass the value as an option instead. |
| Destructive commands | Abort without `--force`: print `Aborted.` to standard error, make no change, exit with status `1`. |
| `cf init` | Needs a directory, such as `cf init my-worker` or `cf init .`. A new project uses the package manager that started `cf`, or npm; `--package-manager` chooses another. |

## Notes

- Source: https://developers.cloudflare.com/cf/ci/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Adapted from the official docs: the workflow gains `permissions: contents: read` to limit the default `GITHUB_TOKEN`, and `actions/checkout` and `actions/setup-node` are pinned to the commit SHAs of their `v6` tags as of 2026-12-23 (tags are mutable).
- Do not switch the trigger to `pull_request_target`, so secrets are not exposed to fork pull requests.
- Before you pass `--force` in a job, read the command's `--help` output. For example, `cf deploy --force` replaces an active Worker traffic split without prompting and lets a deployment proceed even when the remote Worker has conflicting changes.
- In a project without `cloudflare.config.ts`, every command that builds runs automatic configuration first; in CI it accepts the detected settings, installs packages, and edits project files without asking. Run `cf init .` on your own machine, review the result, and commit it. Refer to [Automatic configuration](https://developers.cloudflare.com/cf/projects/#automatic-configuration).
- In a Wrangler project without `cloudflare.config.ts`, `cf` stops in CI instead. Run `cf migrate` locally and commit the result first; see [migrate.md](../wrangler-migration/migrate.md).
- With `cf` installed as a development dependency, `npx cf <COMMAND>` runs the project's copy, and a globally installed `cf` also hands each command to it. One-off runs such as `npx cf@<VERSION>` are not handed off. Use the latest version of a Node.js LTS release or the latest active release of Node.js.
- For scripts on your own machine, commands that call the Cloudflare API can also read credentials from `.env` files; see [get-started.md](./get-started.md). Do not commit a `.env` file that contains API tokens.
- `cf` sends anonymous usage telemetry, which records whether it runs in CI. To turn it off for a job, set `CF_SEND_TELEMETRY=false` or `DO_NOT_TRACK=1`. `cf` does not check npm for updates in CI.
- The official page also shows yarn and pnpm variants of these commands.

## Related

- [get-started.md](./get-started.md)
- [environment-variables.md](./environment-variables.md)
- [agents.md](./agents.md)
