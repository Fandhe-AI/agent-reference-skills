# GitHub Actions

[kubb-labs/action](https://github.com/kubb-labs/action) publishes a Studio build for each pull request. The comment lists the generated files that changed relative to the base branch and the previous run. Requires Kubb 5.6.2 or later; if you add the repository to Kubb Studio, the `KUBB_TOKEN` secret is not needed.

## Signature / Usage

If you write the workflow yourself, add the repository to Studio first (link the project under Projects › Edit). Then place the following workflow:

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
# .github/workflows/kubb.yml
name: Kubb build

on:
  pull_request:
    # `closed` deletes the pull request's Studio runner. GitHub leaves it out by default.
    types: [opened, synchronize, reopened, closed]
  # Each pull request compares with a build of its base branch, so list every branch pull requests target.
  push:
    branches: [main, 'release/**']

permissions:
  contents: write
  pull-requests: write
  # Lets the run prove to Kubb Studio which repository it is, in place of a KUBB_TOKEN secret.
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
      - uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

Workflows for pull requests from forks receive neither secrets nor an ID token, so the action skips that build and logs the reason.

## Options / Props

| Permission | Lets the action |
|------------|-----------------|
| `pull-requests: write` | Post and update the build comment |
| `id-token: write` | Obtain a GitHub ID token, which Studio exchanges for a key valid for 1 hour. Not needed when you pass `token` |
| `contents: write` | Open an initialization pull request when the repository has no Kubb config. Also enable **Allow GitHub Actions to create and approve pull requests** under Settings › Actions › General |

### Add the repository to Studio

Have Studio open a pull request that adds the workflow:

1. Connect the GitHub account that owns the repository under **Settings › Organization › Integrations › GitHub** in Kubb Studio
2. Choose the repository with **Add repository** and select **Open pull request**
3. Merge that pull request (it adds `.github/workflows/kubb.yml`)
4. If the repository has no `kubb.config.ts`, the first run opens a second pull request, `chore: initialize Kubb`. Merge that too

No token is created or stored. Each run asks GitHub for an ID token and exchanges it in Studio for a key valid for 1 hour and only for that repository.

### Trusted workflow

Studio trusts one workflow file per repository. The pull request from Studio pins `.github/workflows/kubb.yml`. A run from a different workflow file is rejected with a message that shows the trusted file name. If you rename the workflow file or run the action from a different file, change the pin by selecting **Change workflow** on the row in the **Repositories** tab of Studio's GitHub page.

### Use a CI key

Use a stored key when the repository is not added to Studio, or when Studio cannot reach GitHub, as with a self-hosted Studio without a GitHub App. Create a CI key as described in Prerequisites of [ci.md](./ci.md), store it as the Actions secret `KUBB_TOKEN`, and pass it as `token`. The job does not need `id-token: write`:

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
  with:
    token: ${{ secrets.KUBB_TOKEN }}
```

### Remove the token

A repository published with `KUBB_TOKEN` can be moved off it:

1. Add the repository to Studio (link the project under Projects › Edit). The row on the GitHub page shows **Uses KUBB_TOKEN**
2. Add `id-token: write` to the workflow's `permissions` and remove the `token` input of `kubb-labs/action`
3. Merge. After the next build, the row becomes **Connected**
4. Select **Pin workflow** on the row and enter the workflow file path
5. Delete the `KUBB_TOKEN` secret in GitHub and revoke the key under **Settings › Organization › Integrations › CI** in Studio

### Dependencies

`kubb.config.ts` imports plugins, so the action installs the project's dependencies before the build. If `dependencies` / `devDependencies` in `package.json` list Kubb and there is no `node_modules`, it installs them. For the command for each lockfile, see Dependency install in [reference/github-actions](../reference/github-actions.md). If a step before the action has already installed dependencies, the action skips its own install. Set `install: false` to disable installing.

> [!WARNING]
> Install scripts run as the same user as the action. The action removes inputs such as `token` and the runtime token from the environment, but the rest (such as a `GITHUB_TOKEN` set in `env:`) is passed through. Do not put secrets in the job's `env:`.
>
> An earlier install step does not protect the ID token. If the job has `id-token: write`, every `run` step can ask GitHub for an ID token and exchange it for the repository's key. If you cannot trust the dependencies' install scripts, let the action do the install, or install in a separate job without `id-token: write`.

To install with caching and speed up runs, add a step before the action. The example is for npm. For pnpm / Yarn / Bun, use that manager's setup step and install command:

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
- uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
  with:
    node-version: 24
    cache: npm
- run: npm ci
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

### Supply-chain protection

The action runs `npm` / `npx` / `pnpm` / `yarn` / `bun` by name from `PATH`, so scanners that shim them, such as [Aikido Safe Chain](https://github.com/AikidoSec/safe-chain), inspect the packages that get installed. The pnpm / Yarn releases that corepack downloads are not inspected. To inspect those too, install pnpm / Yarn in a setup step.

Install Safe Chain in a step before the action, and verify the shim for each package manager the action runs (npm, npx as the fallback when there is no local `kubb`, and the one your lockfile uses). Safe Chain shims per manager, so a working npm shim does not guarantee a working pnpm shim. For pnpm / Yarn, install them in a setup step before this verification.

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
- uses: pnpm/action-setup@b906affcce14559ad1aafd4ab0e942779e9f58b1 # v4
- name: Install Safe Chain
  run: |
    curl -fsSL https://github.com/AikidoSec/safe-chain/releases/download/1.5.20/install-safe-chain.sh -o /tmp/install-safe-chain.sh
    echo "0ad25efe15d1fa56105157a454d647223e78eb0c53d1f85e3d10afcd722e7bfd  /tmp/install-safe-chain.sh" | sha256sum -c -
    sh /tmp/install-safe-chain.sh --ci
- name: Verify Safe Chain
  # Each line fails unless that manager's shim reports success. Keep npm, and add the manager your
  # lockfile uses, such as pnpm.
  run: |
    npm safe-chain-verify | grep -F 'OK: Safe-chain works!'
    # Check that npx is the shim before running it, or npx would fetch a registry package.
    test "$(command -v npx)" = "$(dirname "$(command -v npm)")/npx"
    npx safe-chain-verify | grep -F 'OK: Safe-chain works!'
    pnpm safe-chain-verify | grep -F 'OK: Safe-chain works!'
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/github-actions (docs/5.x/integrations/github-actions.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `snapshot` became `build` (workflow name `Kubb build`, step id and outputs such as `build-id`, rename to `runner`, 5.34.0, #4918). `token` / `KUBB_TOKEN` is no longer required, and OIDC exchange via `id-token: write` is now the standard. The Trusted workflow, Remove the token, Dependencies, and Supply-chain protection sections come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog)
- The official 5.40.0 examples use mutable tags (`@v5` / `@v0` / `setup-node@v5` / `pnpm/action-setup@v4`). The examples on this page are pinned to the commit SHA each tag points to (resolved 2026-12-10, see the Adapted line above). The sha256 `0ad25efe…` of the Safe Chain install script is the value from the official page and was not recomputed here
- To pass the tarball URL to another step, give the action an `id` and read `steps.<id>.outputs.tarball-url`. For inputs, outputs, and runtime behavior, see [reference/github-actions](../reference/github-actions.md)
- A build expires after 7 days. Consider a scheduled run on the default branch ([ci.md](./ci.md))

## Related

- [ci.md](./ci.md)
- [studio.md](./studio.md)
- [gitlab.md](./gitlab.md)
- [reference/github-actions](../reference/github-actions.md)
