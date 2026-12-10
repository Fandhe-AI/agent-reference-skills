# CI builds

A build is an installable npm package of the generated code. `kubb studio build` creates it on the CI runner, uploads it to Studio, and exits. Run it on pull requests / merge requests and their base branch so each request has a build to compare against. If you want the pipeline to fail when the committed code is out of date, use `kubb generate --check` instead.

## Signature / Usage

On CI without automatic identification that needs no pairing, use a stable `--id` on the base branch and pass the same id as `--base-id` in pull request runs:

```shell
kubb studio build --id jenkins:api:main                              # on main
kubb studio build --id jenkins:api:pr-12 --base-id jenkins:api:main  # on a pull request
```

tarball URL を別ステップに渡す:

```shell
kubb studio build --json | jq -r '.url'
```

To install a build (put the registry key in `.npmrc` and run the install command for the build result; pnpm and Yarn use the same URL and the same `.npmrc`):

```ini
//kubb.studio/:_authToken=${KUBB_REGISTRY_TOKEN}
```

```shell
npm i https://kubb.studio/packages/<runner>/<package>.tgz
```

Yarn 1 also needs a registry for the package's scope; without it the install fails with HTTP 403:

```ini
@<scope>:registry=https://kubb.studio/
```

## Options / Props

| Provider | Runner identity | Compares with the base branch | Setup |
|----------|-----------------|-------------------------------|-------|
| GitHub Actions | Detected | Detected | [github-actions.md](./github-actions.md) |
| GitLab CI | Detected | Detected | [gitlab.md](./gitlab.md) |
| Bitbucket Pipelines, CircleCI | Detected | Pass `--base-id` | Set `KUBB_TOKEN` and run `kubb studio build` |
| Other | Pass `--id` | Pass `--base-id` | The code example above |

## Prerequisites

- Kubb 5.6.2 以降で動作する `kubb.config.ts` のあるリポジトリ
- Put `@kubb/build` in devDependencies at the same version as `kubb` (`npm i -D @kubb/build`). With Kubb 5.40.0 or later, the GitHub Action installs it instead
- Two Studio API keys (created in Settings › Integrations). The CI token is for the builds of one project, and you pick that project when creating it. Studio names the build's package after that project

| Key type | Store it as | Used for |
|----------|-------------|----------|
| CI | `KUBB_TOKEN`. Store it as a secret readable only by trusted pipelines | Publishing the project's build |
| Registry | `KUBB_REGISTRY_TOKEN` (read by `.npmrc`) | Installing the build |

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/ci (docs/5.x/integrations/ci.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `kubb studio snapshot` was renamed to `kubb studio build`, and "CI agent" to "CI runner" (5.34.0, #4918). The assumption of putting `tsdown` in devDependencies was replaced by `@kubb/build`. The build version rules, the requirement that a CI token belong to a project, the pinning of the runner, the merging of array configs, and the pointer to `kubb generate --check` come from the docs diff 5.20 → 5.40 (no individual changelog entry)
- On GitHub Actions, if you have added the repository to Studio, `kubb-labs/action` needs no CI key (the action exchanges the run's ID token for a key, and the build goes into that repository's project). A job that runs `kubb studio build` itself needs `KUBB_TOKEN`
- Studio rejects a CI token with no project with "Create a token for a project". Recreate it for that project and replace `KUBB_TOKEN`. A CI runner stays with the project it first built; if a token for another project sends the same identity, it fails with "This CI runner belongs to project ...". Use that project's token, pass a different `--id`, or delete the runner in Studio
- For semver projects, the build version is the `version` in `package.json`, or else the previous release with the patch incremented. A date-version project ignores `package.json` and gets the next date version. An existing version makes the build fail, so bump it or pass `--bump` / `--package-version` (official `reference/commands/studio#build`)
- If the config exports an array ([configuration](../reference/configuration.md)), the build combines the output of all entries into one package
- Opening the CI runner's editor lets you browse the latest unexpired package, comment on source lines, and preview the generated HTML. Rerun the pipeline to update the output
- Studio has no build diff view. The GitHub Action lists the changed generated files in the comment, and on any provider `--json` reports them as `changes` / `branchChanges`. For the result fields, see "CI runner identity" and "Build output" in the official `reference/commands/studio`
- A build expires after 7 days. If periods without a push may exceed a week, schedule a run on the default branch

## Related

- [studio.md](./studio.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [github-actions (reference)](../reference/github-actions.md)
- [configuration](../reference/configuration.md)
