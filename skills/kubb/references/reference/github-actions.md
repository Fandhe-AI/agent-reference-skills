# GitHub Action (inputs / outputs)

`kubb-labs/action@v0` is an action that publishes a Studio build with `kubb studio build` and writes the result to a pull request. Covers the inputs / outputs / execution flow / runtime selection / dependency install / build comment specification.

## Signature / Usage

For the whole workflow and permissions, see the GitHub Actions page in integrations (official: Publish Kubb builds with GitHub Actions). Minimal input sketch:

Adapted (not in the official docs): the official `token` is optional (when omitted, OIDC with `id-token: write` is used). The snippet below is the minimal form that passes a CI API key; the same snippet is not on the official page.

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
- uses: kubb-labs/action@40d1558c0f8ad1cfe42af0842146f7867bbaa0e0 # v0
  with:
    token: ${{ secrets.KUBB_STUDIO_TOKEN }}
```

## Options / Props

### Inputs

| Name | Default | Description |
|------|---------|-------------|
| `token` | — | Optional. The organization's CI API key. When omitted, the job needs `id-token: write`, and the action exchanges the GitHub ID token for a key valid for 1 hour in Studio. Either key is masked in logs and passed to the CLI as `KUBB_TOKEN` |
| `github-token` | `${{ github.token }}` | Token used to open the init pull request and write the comment |
| `working-directory` | `.` | Folder containing the Kubb config and `package.json` |
| `config` | `kubb.config.ts` | Config file path relative to `working-directory` |
| `install` | `true` | When `package.json` lists Kubb and `node_modules` is missing, installs dependencies from the lockfile. `false` disables it |
| `package-version` | `version` of `package.json` | The exact version of the build. Must be new and higher than the last release. A pull request build becomes a prerelease such as `1.0.29-pr.42.186` instead |
| `bump` | — | `patch` / `minor` / `major` when `package-version` is not set. Rejected for projects with date versions |

### Outputs

| Name | Description |
|------|-------------|
| `build-id` | The ID under which Studio stored the build |
| `package-name` | The package name (taken by Studio from the project) |
| `package-version` | The package version |
| `tarball-url` | URL of the package tarball |
| `integrity` | tarball の SHA-512 integrity |
| `runner-url` | Studio URL of the CI runner that holds the build |
| `editor-url` | Read-only Studio editor for the output |
| `files-added`, `files-changed`, `files-removed` | Number of files added, changed, and removed since the previous build on the pull request. `0` if there is none |

### Environment variables

| Name | Default | Description |
|------|---------|-------------|
| `KUBB_STUDIO_URL` | `https://kubb.studio` | self-hosted デプロイ用の Studio URL |

### Run flow

- Pull requests from forks are skipped (GitHub hides secrets). When a pull request is closed, its CI runner is deleted. If the config file is missing, it opens a `kubb/init-*` pull request and stops
- If `install` is `true`, `package.json` lists Kubb, and there is no `node_modules`, it installs from the lockfile, then runs `kubb studio build`, sets the outputs, and writes the pull request comment
- Each pull request reuses one CI runner and one comment. Each branch push reuses one CI runner and writes no comment
- If the build fails, the comment shows the error and a link to the workflow run, and the step also fails

### Kubb version

The action runs `node_modules/.bin/kubb` in `working-directory` (or in the lockfile folder if the workspace hoists). The build uses the project's Kubb version, which must be 5.6.2 or later. Without a local install, it runs `@kubb/cli@^5.38.0`, `@kubb/studio@^5.38.0`, and `@kubb/build@^5.38.0` through `npx`. If the project's Kubb is 5.40.0 or later and `@kubb/build` is missing, it installs the `@kubb/build` matching the Kubb version into a temporary folder and passes it as `KUBB_BUILD_PATH`.

### Dependency install

When `install` is `true`, it installs dependencies from the nearest lockfile up to the repository root. It runs only when both of the following hold:

- `dependencies` / `devDependencies` of the `package.json` in `working-directory` or next to the lockfile list `kubb` or `@kubb/*`
- `node_modules` is missing

| Lockfile | Command |
|----------|---------|
| `package-lock.json`, `npm-shrinkwrap.json` | `npm ci --no-audit --no-fund` |
| `pnpm-lock.yaml` | `pnpm install --frozen-lockfile` |
| `yarn.lock` with `__metadata` | `yarn install --immutable` (Yarn 2 and later) |
| `yarn.lock` without `__metadata` | `yarn install --frozen-lockfile` (Yarn 1) |
| `bun.lock`, `bun.lockb` | `bun install --frozen-lockfile` |

- If one folder has multiple lockfiles, it picks the one for the manager indicated by `packageManager`
- After install, it runs the `kubb` pinned by the lockfile (including one the workspace hoisted to the root)
- pnpm / Yarn / Bun are used from `PATH`. If `packageManager` indicates pnpm / Yarn and it is not on `PATH`, it runs `corepack enable` for that manager (the shim persists into later steps)
- Yarn 2 and later need `nodeLinker: node-modules` (Kubb does not load plugins through Plug'n'Play)
- The package manager is run by name from `PATH`, so a shim such as [Aikido Safe Chain](https://github.com/AikidoSec/safe-chain) can inspect the packages being installed. The pnpm / Yarn releases that corepack downloads are not inspected
- If the install fails, the comment shows the error (same as a build failure). If there is no lockfile, the step fails and asks you to commit a lockfile or to install in a separate job without `id-token: write`

> [!WARNING]
> Install scripts run as the same user as the action. The action removes `INPUT_*` (`token` / `github-token`, etc.) and the `ACTIONS_*` token / URL variables from the environment, but the rest of the step's environment (such as `GITHUB_TOKEN` set in `env:`) reaches them. Do not put secrets in the job's `env:`. If the dependencies' install scripts are not trusted, installing in an earlier step of the same job does not protect `id-token: write` (every `run` step in that job can request an ID token). Let the action do the install, or install in a separate job without `id-token: write`.

### Build comment

The comment shows the package name and version, the `npm i <tarball-url>` command, and the generated-file changes against the base branch and the previous build. Each section is a collapsed list of up to 50 files:

| Section | Compared with | Without a base |
|---------|---------------|----------------|
| Changes against the base branch | The latest base branch build from a `push` trigger. The heading links to that commit | Prompts you to run the workflow on pushes to the base branch |
| Changes since the previous build | The previous build on the same pull request. The heading links to that commit or shows a date | Reports the file counts as the first build |

At the end of the comment are links to the package download and the editor, the expiry, and the source commit. Comparing with the base branch needs a build of the base branch, so run the workflow on pushes to that branch too.

## Notes

- Source: https://kubb.dev/docs/5.x/reference/github-actions (docs/5.x/reference/github-actions.md of kubb@5.40.0, retrieved 2026-12-10). `secrets.KUBB_STUDIO_TOKEN` is an illustrative secret name, not a value from the original
- Migration (5.20 → 5.40): `snapshot` was renamed to `build` (`kubb studio build`, output `snapshot-id` → `build-id`, `agent-url` → `runner-url`, comment `Changes since the previous snapshot` → `Changes since the previous build`, the Studio terminology change in 5.34.0). `token` became optional and can be exchanged for a 1-hour key by OIDC (`id-token: write`). The `install` and `bump` inputs, `package-version` being an exact version that is "new and higher than the last release", the Dependency install table, the removal of `INPUT_*` / `ACTIONS_*`, and the automatic setting of `KUBB_BUILD_PATH` come from the docs diff 5.20 → 5.40 (no individual changelog entry). The `package-name` input is not in the 5.40.0 inputs table (whether it was removed is unconfirmed in the official docs)
- The official page uses the mutable tag `kubb-labs/action@v0`. This page's example is pinned to the commit SHA that `v0` points to (resolved 2026-12-10, see the Adapted line above)
- The behaviors described on the official page for "Without a base" and "A pull request build gets a prerelease" are as in the original and have not been verified in practice

## Related

- [github-actions (integrations)](../integrations/github-actions.md)
- [studio](../integrations/studio.md)
- [ci](../integrations/ci.md)
