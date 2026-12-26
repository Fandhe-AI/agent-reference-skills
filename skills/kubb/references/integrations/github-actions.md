# GitHub Actions

## Signature / Usage

Add kubb-labs/action to publish a Kubb Studio build on each pull request, then download each release build to publish it to npm or copy it to S3.

[kubb-labs/action](https://github.com/kubb-labs/action) publishes a Studio build per pull request, lists the changed files in a comment, and downloads release builds. The [reference](https://kubb.studio/docs/builds/github-action-reference) lists its inputs and outputs.

Watch [Preview packages for every pull request with GitHub Actions](https://www.youtube.com/watch?v=SKa1R6hxaLQ) on YouTube (2 min).

The action needs Kubb 5.38.0 or later. With Kubb 5.40.0 or later, it installs the matching `@kubb/build` for you. On older releases, add `@kubb/build` as a devDependency.

### How builds move

Builds move in two directions. A pull request or a push publishes a build to Studio. With Send releases to GitHub on, Studio starts the same workflow after each release, and the workflow downloads that build.

### Build on pull requests

#### Add the repository in Studio

You store no token. Each run swaps a GitHub ID token for a token that works for one hour and one repository.

1. In Kubb Studio, open Settings › Organization › Integrations › GitHub and connect the repository's GitHub account.
1. Choose Add repository, pick the repository, and choose Open pull request.
1. Merge that pull request. It adds `.github/workflows/kubb.yml`.
1. Without a `kubb.config.ts`, the first run opens a second pull request, `chore: initialize Kubb`. Merge that one too.

#### Add the workflow by hand

In Studio, open the project, choose Edit, and pick the repository under Repository. Then add this workflow file:

```yaml [.github/workflows/kubb.yml]
on:
  pull_request:
    # `closed` deletes the pull request's Studio runner. GitHub leaves it out by default.
    types: [opened, synchronize, reopened, closed]
  # List every branch that pull requests target. A pull request build is compared with that branch's build.
  push:
    branches: [main, 'release/**']

permissions:
  contents: write
  pull-requests: write
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
      - uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

| Permission | Lets the action |
| --- | --- |
| `pull-requests: write` | Post the build comment |
| `id-token: write` | Swap the ID token for a Studio token. Leave the permission out when you pass `token`. |
| `contents: write` | Open the initialization pull request. Also turn on Allow GitHub Actions to create and approve pull requests under Settings › Actions › General. |

Fork pull requests get no secrets or ID token, so the action skips them.

A repository you add with Add repository has a [pinned workflow](https://kubb.studio/docs/integrations/github#trusted-workflow), `.github/workflows/kubb.yml`. Only that workflow file can publish without a stored token. A repository you only pick in a project's Edit dialog lets any workflow publish until you choose Pin workflow on its row. After you rename the pinned file, choose Change workflow on the row.

### Download release builds

After each release, Studio can start the pinned workflow, or `.github/workflows/kubb.yml` when none is pinned, with the inputs `build-id`, `version`, and `package-name`. The action downloads that build and sets the `tarball` output to its path for the template steps below.

1. Declare the inputs, since GitHub refuses undeclared ones. Optional inputs keep manual runs working:

```yaml [.github/workflows/kubb.yml]
on:
  workflow_dispatch:
    inputs:
      build-id: { required: false }
      version: { required: false }
      package-name: { required: false }
```

1. Add `id: kubb` to the `kubb-labs/action` step. After that step, add one of the templates below.
1. Merge the workflow to the default branch.
1. In Studio, turn on Send releases to GitHub in the project's Edit dialog. A GitHub account owner must accept the App's actions: write permission.

```yaml
# NPM_TOKEN holds an npm token with publish rights.
- if: inputs.build-id != ''
  uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
  with: { node-version: 24, registry-url: https://registry.npmjs.org }
- if: inputs.build-id != ''
  run: npm publish "$TARBALL" --provenance --access public
  env:
    TARBALL: ${{ steps.kubb.outputs.tarball }}
    NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}
```

```yaml
# AWS_ROLE_ARN trusts GitHub OIDC and can write to the bucket.
- if: inputs.build-id != ''
  uses: aws-actions/configure-aws-credentials@61815dcd50bd041e203e49132bacad1fd04d2708 # v5
  with: { role-to-assume: '${{ vars.AWS_ROLE_ARN }}', aws-region: eu-west-1 }
- if: inputs.build-id != ''
  run: aws s3 cp "$TARBALL" "s3://acme-packages/$(basename "$TARBALL")"
  env:
    TARBALL: ${{ steps.kubb.outputs.tarball }}
```

```yaml
- if: inputs.build-id != ''
  run: |
    rm -rf generated && mkdir generated
    tar -xzf "$TARBALL" -C generated --strip-components=1
    git switch -c "kubb/$VERSION" && git add generated
    git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
      commit -m "chore: update $PACKAGE to $VERSION"
    git push origin "kubb/$VERSION"
    gh pr create --title "chore: update $PACKAGE to $VERSION" --body "Kubb Studio build $BUILD_ID."
  env:
    TARBALL: ${{ steps.kubb.outputs.tarball }}
    GH_TOKEN: ${{ github.token }}
    VERSION: ${{ inputs.version }}
    PACKAGE: ${{ inputs.package-name }}
    BUILD_ID: ${{ inputs.build-id }}
```

Studio sends releases only, never a preview, and does not track the workflow run. The build's page shows whether Studio started it:

| The build page shows | Do this |
| --- | --- |
| Sent to owner/repo | Nothing |
| No connected GitHub account covers owner/repo | Check that the Kubb GitHub App covers the repository |
| The Kubb app may not start workflows on owner/repo | Ask an owner of the GitHub account to accept actions: write |
| .github/workflows/kubb.yml is not on the branch | Merge the workflow to the default branch |
| GitHub refused to start kubb.yml | Declare the three inputs under `workflow_dispatch` |
| GitHub did not let the Kubb app start kubb.yml | Run the workflow by hand with the ID of the build |
| GitHub did not answer | Run the workflow by hand with the ID of the build |

The templates pass the inputs through `env`, so an input value cannot run as a shell command. The pull request template also needs Allow GitHub Actions to create and approve pull requests.

## Options / Props

### Use a CI token instead

Without the repository in Studio, or when Studio cannot reach GitHub, store a [CI token](https://kubb.studio/docs/builds/publish-from-ci#prerequisites) as the secret `KUBB_TOKEN` and drop `id-token: write`:

```yaml
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
  with:
    token: ${{ secrets.KUBB_TOKEN }}
```

### Remove the token

1. In Studio, open the project, choose Edit, and pick the repository. Its row on the GitHub page shows Uses KUBB_TOKEN.
1. Add `id-token: write`, remove the `token` input, and merge. The next build shows Connected.
1. Choose Pin workflow on the row and enter the workflow path.
1. Delete the `KUBB_TOKEN` secret and revoke the token under Settings › Organization › Integrations › CI.

### Install dependencies

The action installs from the lockfile when `node_modules` is missing, unless `install: false` ([commands](https://kubb.studio/docs/builds/github-action-reference#dependency-install)).

Install scripts run as the action's user and get the job's `env:`, so keep secrets out of it. With `id-token: write`, any `run` step can request an ID token. Run install scripts you do not trust through the action, or in a job without `id-token: write`.

To cache the install, run these before the action:

```yaml
- uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
  with: { node-version: 24, cache: npm }
- run: npm ci
```

#### Scan installs with Safe Chain

The action runs package managers from `PATH`, so a shim such as [Aikido Safe Chain](https://github.com/AikidoSec/safe-chain) checks what they install. Safe Chain does not check the pnpm or Yarn release that corepack downloads, so install pnpm or Yarn with a setup step. Verify each manager's shim:

```yaml
- uses: pnpm/action-setup@b906affcce14559ad1aafd4ab0e942779e9f58b1 # v4
- run: |
    curl -fsSL https://github.com/AikidoSec/safe-chain/releases/download/1.5.31/install-safe-chain.sh -o /tmp/install-safe-chain.sh
    echo "ab26b19f236e475fcde7d0c5ece39d981061c46babd02a31eb20ad016c86fb0b  /tmp/install-safe-chain.sh" | sha256sum -c -
    sh /tmp/install-safe-chain.sh --ci
- run: |
    npm safe-chain-verify | grep -F 'OK: Safe-chain works!'
    # Check npx is the shim first, or npx fetches a registry package.
    test "$(command -v npx)" = "$(dirname "$(command -v npm)")/npx"
    npx safe-chain-verify | grep -F 'OK: Safe-chain works!'
    pnpm safe-chain-verify | grep -F 'OK: Safe-chain works!'
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
```

## Notes

- The official page moved from kubb.dev to kubb.studio (#5040). This page follows the kubb.studio page, which has no version pin.
- Migration (5.20 → 5.40): `snapshot` became `build` (workflow name `Kubb build`, step id and outputs such as `build-id`, `build` 5.38.0 #4952; rename to `runner` 5.34.0 #4918). `token` / `KUBB_TOKEN` is no longer required, and OIDC exchange via `id-token: write` is now the standard. The Trusted workflow, Remove the token, Dependencies, and Supply-chain protection sections come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog)
- Adapted (not in the official docs): Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10, `aws-actions` 2026-12-26) instead of a mutable tag.
- Source: https://kubb.studio/docs/builds/github-actions (unversioned product docs, retrieved 2026-12-26)

## Related

- [ci.md](./ci.md)
- [studio.md](./studio.md)
- [gitlab.md](./gitlab.md)
- [reference/github-actions](../reference/github-actions.md)
