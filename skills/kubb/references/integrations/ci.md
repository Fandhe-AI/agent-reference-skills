# CI builds

## Signature / Usage

Run kubb studio build in GitHub Actions, GitLab CI, or any CI to publish an installable package of your generated code per pull request.

`kubb studio build` packs your generated code as an installable npm package and uploads it to [Studio](https://kubb.studio/docs/runners/connect-a-project). Run it on pull requests and their base branch, so each request has a build to compare with. To fail on stale committed code, use [`kubb generate --check`](../guides/recipes.md#check-generated-code-in-ci) instead.

### Prerequisites

- Kubb 5.38.0 or later, the first release with `kubb studio build`.
- `@kubb/build` as a devDependency at the same version as `kubb` (`npm i -D @kubb/build`). The [GitHub Action](https://kubb.studio/docs/builds/github-action-reference) installs it for you on Kubb 5.40.0 or later.
- Two Studio tokens from Settings › Organization › Integrations: a CI token and an npm token. A CI token builds the one project you pick, and the package takes that project's name.

| Token | Store it as | Used for |
| --- | --- | --- |
| CI | `KUBB_TOKEN`, a secret only trusted pipelines read | [Publishing builds](#publish-a-build) |
| npm | `KUBB_REGISTRY_KEY`, read by `.npmrc` | [Installing a build](#install-the-build) |

A job that calls `kubb studio build` itself always needs a CI token. [kubb-labs/action](https://kubb.studio/docs/builds/github-actions#add-the-repository-in-studio) needs none for a repository added in Studio.

### Publish a build

Add a job that installs your dependencies and runs `kubb studio build` with the CI token in `KUBB_TOKEN`:

```shell
npm ci
KUBB_TOKEN=<ci-token> npx kubb studio build
```

Run the job on pull requests and on their base branch, such as `main`. The base branch build is what a pull request build is compared with. Skip the job when `KUBB_TOKEN` is not set, so forks and untrusted branches do not fail. A missing `KUBB_TOKEN` exits with code `2`.

Each run uploads one package to the project the CI token belongs to. [Supported providers](#supported-providers) links the setup for each CI, and [Build versions](#build-versions) says which version the build gets.

#### CI runners

A CI runner is the runner Studio creates for one pull request or one branch that builds in CI. Its builds show under that runner in Studio. An id tells CI runners apart, and Kubb reads the id from the CI provider where it can.

### Supported providers

| Provider | Runner identity | Base branch | Setup |
| --- | --- | --- | --- |
| GitHub Actions | Detected | Detected | [GitHub Actions](https://kubb.studio/docs/builds/github-actions) |
| GitLab CI | Detected | Detected | [GitLab CI](./gitlab.md) |
| Bitbucket Pipelines, CircleCI | Detected | Pass `--base-id` | `kubb studio build` with `KUBB_TOKEN` |
| Other | Pass `--id` | Pass `--base-id` | [Other providers](#other-ci-providers) |

#### Other CI providers

Pass a stable `--id` on the base branch, and the same id as `--base-id` on pull request runs:

```shell
kubb studio build --id jenkins:api:main                              # on main
kubb studio build --id jenkins:api:pr-12 --base-id jenkins:api:main  # on a pull request
```

`kubb studio build --json | jq -r '.versionUrl // .url'` prints the build's tarball URL for another step. [CI runner identity](../commands/studio.md#ci-runner-identity) and [Build output](../commands/studio.md#build-output) list every field.

### Build versions

| Build | Version |
| --- | --- |
| Semver project | `version` in `package.json`, or a patch bump of the last release |
| Date-versioned project | The next date version, ignoring `package.json` |
| Pull request on GitHub Actions | A preview prerelease, such as `1.0.29-pr.42.186` for build 186 of PR 42. Ignores `--bump` and `--package-version` |
| Merge request on another provider | A release. Kubb reads pull request numbers on GitHub Actions only. |

The build fails when its version already exists. Raise `version` in `package.json`, or pass `--bump` or `--package-version` ([Build](../commands/studio.md#build)). A config [array](../reference/configuration.md#multiple-configurations-array) packs every entry's output into one package.

### Review the build

The CI runner's editor in Studio shows its latest unexpired package, with line comments and HTML previews. To see what changed, [compare two builds](https://kubb.studio/docs/builds/build-from-studio#compare) in Studio. The GitHub Action also lists the changed files in its comment, and `--json` reports them in `changes` and `branchChanges`.

A preview, which is a pull request build on GitHub Actions or a prerelease version, expires after seven days. A release build does not expire. On other providers, a merge request build is a release.

### Install the build

Studio serves builds as an npm registry. Add your scope and npm token to `.npmrc`, which pnpm and Yarn also read:

```ini [.npmrc]
@acme:registry=https://kubb.studio/packages/
//kubb.studio/:_authToken=${KUBB_REGISTRY_KEY}
```

Then install by name or dist-tag:

```shell
npm i @acme/api           # the latest release
npm i @acme/api@1.2.0     # one version
npm i @acme/api@preview   # the newest preview
```

A package without a scope installs by the URL the build result prints, such as `https://kubb.studio/packages/api/-/api-1.2.0.tgz`, or `https://kubb.studio/packages/api.tgz` for the latest release.

### Fix token and runner errors

| Error | Cause | Fix |
| --- | --- | --- |
| "Create a token for a project" | The CI token names no project | Create a token for the project and replace `KUBB_TOKEN` |
| "This CI runner belongs to project …" | A CI runner stays in its first project | Use that project's token, pass another `--id`, or delete the runner |

#### Build two projects from one repository

The CLI derives one CI runner identity per pull request, and a CI runner stays in the project it first built. Give each project its own CI token, `--id`, and `--base-id`. On GitLab CI, for the project `api`:

```yaml [.gitlab-ci.yml]
build-api:
  variables:
    KUBB_TOKEN: $KUBB_TOKEN_API
  script:
    - npx kubb studio build --id "api:mr-$CI_MERGE_REQUEST_IID" --base-id "api:$CI_MERGE_REQUEST_TARGET_BRANCH_NAME"
```

## Notes

- The official page moved from kubb.dev to kubb.studio (#5040). This page follows the kubb.studio page, which has no version pin.
- Migration (5.20 → 5.40): "CI agent" was renamed to "CI runner" (5.34.0, #4918), and `kubb studio snapshot` to `kubb studio build` (5.38.0, #4952). The assumption of putting `tsdown` in devDependencies was replaced by `@kubb/build`. The build version rules, the requirement that a CI token belong to a project, the pinning of the runner, the merging of array configs, and the pointer to `kubb generate --check` come from the docs diff 5.20 → 5.40 (no individual changelog entry)
- Source: https://kubb.studio/docs/builds/publish-from-ci (unversioned product docs, retrieved 2026-12-26)

## Related

- [studio.md](./studio.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [github-actions (reference)](../reference/github-actions.md)
- [configuration](../reference/configuration.md)
