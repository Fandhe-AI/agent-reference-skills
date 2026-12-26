# GitHub Action (inputs / outputs)

## Signature / Usage

Reference for kubb-labs/action. Its build and download runs, inputs, outputs, the Kubb version it runs, and the build comment it writes on pull requests.

`kubb-labs/action@v0` has two kinds of run. A build run publishes a Studio build with `kubb studio build` and comments on the pull request. A download run, which is a `workflow_dispatch` run with a `build-id` input, downloads that release build. [Publish Kubb builds with GitHub Actions](https://kubb.studio/docs/builds/github-actions) has the workflow and permissions.

Snippet taken from https://kubb.studio/docs/builds/github-actions:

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

## Options / Props

### Build

On a build run, the action:

1. Skips a pull request from a fork, because GitHub hides secrets from forks.
1. Deletes the [CI runner](https://kubb.studio/docs/builds/publish-from-ci#ci-runner) of a closed pull request and stops. If that fails, the action logs a warning, and Studio's idle cleanup removes the runner later.
1. Opens a `kubb/init-*` pull request and stops when there is no config file, unless one is already open.
1. [Installs dependencies](#dependency-install) when needed.
1. Runs `kubb studio build`, sets the outputs, and writes the [pull request comment](#pull-request-comment).

All builds of a pull request share one CI runner and one comment. All pushes to a branch share one CI runner and get no comment. A failed build fails the step, and its comment shows the error and links the run.

#### Inputs

| Input | Default | What it does |
| --- | --- | --- |
| `token` |  | Optional CI token. Without it, the job needs `id-token: write`, and the action swaps a GitHub ID token for a one-hour token at Studio. Either token is masked in logs and passed to the CLI as `KUBB_TOKEN`. |
| `github-token` | `${{ github.token }}` | Opens the init pull request and writes the comment |
| `working-directory` | `.` | Folder with the Kubb config and `package.json` |
| `config` | `kubb.config.ts` | Config path, relative to `working-directory` |
| `install` | `true` | Runs the [dependency install](#dependency-install). `false` turns it off. |
| `package-version` |  | Exact build version, new and higher than the last release. Without it, the action uses `bump`, then `version` in `package.json`, then a patch bump of the last release, or `1.0.0`. Pull request builds ignore `package-version` and `bump` and get a prerelease, such as `1.0.29-pr.42.186`. |
| `bump` |  | `patch`, `minor`, or `major`. Refused with date versions. |

#### Outputs

| Output | Value |
| --- | --- |
| `build-id` | The id Studio stores the build under |
| `package-name`, `package-version` | The package name, from the project, and version |
| `tarball-url` | The URL that installs the latest release, or this version on a pull request preview |
| `tarball-version-url` | The URL that installs this version. Needs Kubb 5.41.0 or later. |
| `integrity` | The SHA-512 integrity of the tarball |
| `runner-url`, `editor-url` | The Studio CI runner that holds the build, and the read-only editor for the output |
| `files-added`, `files-changed`, `files-removed` | Generated file counts since the previous build on the pull request, or `0` |

#### Kubb version

The build needs Kubb 5.38.0 or later. The action runs `node_modules/.bin/kubb` from `working-directory`, or from the lockfile folder when a workspace hoists it. Without a local install, it runs `npx` with `@kubb/cli@^5.38.0`, `@kubb/studio@^5.38.0`, and `@kubb/build@^5.38.0`.

With a local Kubb but no `@kubb/build`, the action installs the matching one into a temporary folder and passes it as `KUBB_BUILD_PATH`, which Kubb 5.40.0 and later read. When that fails, such as behind a registry guard with a minimum package age, add `@kubb/build` as a devDependency.

#### Dependency install

The action installs dependencies when `node_modules` is missing and `kubb` or an `@kubb/*` package is a dependency. It looks for that dependency in the `package.json` of `working-directory` or next to the lockfile. It installs from the closest lockfile, up to the repository root.

| Lockfile | Command |
| --- | --- |
| `package-lock.json`, `npm-shrinkwrap.json` | `npm ci --no-audit --no-fund` |
| `pnpm-lock.yaml` | `pnpm install --frozen-lockfile` |
| `yarn.lock` with a `__metadata` entry | `yarn install --immutable` (Yarn 2 and later) |
| `yarn.lock` without one | `yarn install --frozen-lockfile` (Yarn 1) |
| `bun.lock`, `bun.lockb` | `bun install --frozen-lockfile` |

- With several lockfiles in a folder, `packageManager` picks one. Afterward, the action runs the `kubb` the lockfile pins.
- Package managers run from `PATH`, so a shim such as Safe Chain [checks installs](https://kubb.studio/docs/builds/github-actions#scan-installs-with-safe-chain). When `packageManager` names a missing pnpm or Yarn, the action runs `corepack enable`, which stays for later steps. Safe Chain does not check the pnpm or Yarn release that corepack downloads.
- Yarn 2 and later need `nodeLinker: node-modules`, because Kubb does not load plugins through Plug'n'Play.
- A failed install shows in the pull request comment. Without a lockfile, the step fails and asks you to commit one or install in an earlier step.

Install scripts run as the same user as the action. The action strips `INPUT_*` variables, such as `token` and `github-token`, and the `ACTIONS_*` token and URL variables, but the rest of the step's environment, such as a `GITHUB_TOKEN` in `env:`, still reaches them. Keep secrets out of the job's `env:`. With `id-token: write`, any step of the job can request an ID token, so run install scripts you do not trust through the action, or in a job without `id-token: write`.

#### Pull request comment

The comment shows the package name and version, install commands, download and editor links, the expiry date, and the source commit. A release gets two `npm i` commands, with `tarball-version-url` and `tarball-url`. A preview, or a build without a version, gets one.

Two sections compare the generated files, each listing up to 50 files:

- Changes against the base branch use the base branch's latest build from the `push` trigger and link its commit.
- Changes since the previous build use the pull request's previous build and link its commit or show its date. A first build reports its file count.

The base branch comparison needs a build of the base branch, so run the workflow on pushes to that branch too.

### Download

With Send releases to GitHub on, Studio starts a download run after each release, which builds nothing and writes no comment. [Download release builds](https://kubb.studio/docs/builds/github-actions#download-release-builds) has the setup.

The action gets its token as a build run does, downloads the package from `GET /v1/builds/{build-id}/package`, and checks its SHA-512 against the integrity Studio sends. It writes the file to `RUNNER_TEMP` with its `npm pack` name, such as `acme-api-1.2.0.tgz` for `@acme/api` at `1.2.0`.

#### Inputs

Studio sends these as `workflow_dispatch` inputs, which the workflow must declare.

| Input | Holds |
| --- | --- |
| `build-id` | The build to download. When it is empty, the action runs a build. |
| `version` | The build's version, for your own steps |
| `package-name` | The build's package name, for your own steps |

#### Outputs

| Output | Value |
| --- | --- |
| `tarball` | The path of the downloaded `.tgz` |
| `build-id`, `package-name`, `package-version`, `integrity` | The same values as on a build run |

#### Failures

The step fails when:

1. `build-id` is invalid.
1. Studio refuses the download, such as for another repository's build.
1. The package name, version, or integrity is missing or invalid.
1. The SHA-512 does not match.

### Environment variables

`KUBB_STUDIO_URL` sets the Studio URL for a self-hosted deployment. Default: `https://kubb.studio`.

## Notes

- The official page moved from kubb.dev to kubb.studio (#5040). This page follows the kubb.studio page, which has no version pin.
- Migration (5.20 → 5.40): `snapshot` was renamed to `build` (`kubb studio build`, output `snapshot-id` → `build-id`, `agent-url` → `runner-url`, comment `Changes since the previous snapshot` → `Changes since the previous build`, the Studio terminology change in 5.34.0). `token` became optional and can be exchanged for a 1-hour key by OIDC (`id-token: write`). The `install` and `bump` inputs, `package-version` being an exact version that is "new and higher than the last release", the Dependency install table, the removal of `INPUT_*` / `ACTIONS_*`, and the automatic setting of `KUBB_BUILD_PATH` come from the docs diff 5.20 → 5.40 (no individual changelog entry). The `package-name` input is not in the 5.40.0 inputs table (whether it was removed is unconfirmed in the official docs)
- Adapted (not in the official docs): Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.
- Adapted (not in the official docs): the advice about untrusted install scripts follows the official "Publish Kubb builds with GitHub Actions" page instead of "install in an earlier step", which leaves the ID token of the job reachable.
- Source: https://kubb.studio/docs/builds/github-action-reference (unversioned product docs, retrieved 2026-12-26)

## Related

- [github-actions (integrations)](../integrations/github-actions.md)
- [studio](../integrations/studio.md)
- [ci](../integrations/ci.md)
