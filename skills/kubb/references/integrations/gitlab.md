# GitLab CI

A GitLab job runs `kubb studio build` for each merge request and protected branch so the generated files can be compared with the target branch and the previous pipeline. Prerequisites are Kubb 5.6.2 or later, `@kubb/build`, and a CI token stored as `KUBB_TOKEN` (Prerequisites in [ci.md](./ci.md)).

Create the token in Studio under **Settings › Integrations › CI**, choosing the project to build. Because the token ties the pipeline to that project, the job passes neither a project name nor a package name. Each pair of GitLab project and Studio project needs its own token.

## Signature / Usage

Store `KUBB_TOKEN` in a masked and **Protected** CI/CD variable so only protected branch pipelines can receive it. If the npm lockfile is committed, setup is just `npm ci`:

```yaml
# .gitlab-ci.yml
kubb-build:
  stage: build
  image: node:22
  script:
    - npm ci
    - npx kubb studio build
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event" && $KUBB_TOKEN
    - if: $CI_COMMIT_BRANCH && $CI_COMMIT_REF_PROTECTED == "true" && $KUBB_TOKEN
```

- The second rule builds every protected branch such as `main`, so each merge request has a build of its target branch to compare against
- Kubb names a branch build after GitLab's branch slug, so `release/1.0` and `release-1.0` share one. Give protected branches names that stay distinct as slugs
- Both rules need `KUBB_TOKEN`, so when there is no token (such as pipelines of unprotected branches or forks), the job is skipped before `npm ci`

> [!IMPORTANT]
> By default, GitLab does not pass protected variables to merge request pipelines. On GitLab 18.1 and later, select **Allow merge request pipelines to access protected variables and runners** under **Settings › CI/CD › Variables**. The pipeline then gets `KUBB_TOKEN` only when both branches are protected and in the same project, and the user who triggered it can merge into the target branch. Official: https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/#control-access-to-protected-variables-and-runners

## Post the result as a merge request note

Save the `--json` output and run the script below. It updates one note per merge request and uses only Node:

```yaml
# .gitlab-ci.yml
script:
  - npm ci
  - npx kubb studio build --json > build.json
  - '[ -z "$CI_MERGE_REQUEST_IID" ] || [ -z "$GITLAB_API_TOKEN" ] || node scripts/kubb-note.mjs'
```

```js
// scripts/kubb-note.mjs
import { readFileSync } from 'node:fs'

const build = JSON.parse(readFileSync('build.json', 'utf8'))
const marker = '<!-- kubb-build -->'
const counts = (c) => `${c.added.length} added · ${c.modified.length} modified · ${c.deleted.length} deleted`
const lines = [marker, `Kubb build: \`npm i ${build.url}\``]

const { branchChanges: branch, changes } = build
if (branch) {
  if (branch.base) lines.push(`Changes against \`${branch.branch}\`: ${counts(branch)}`)
  else if (branch.baseFound) lines.push(`No build of \`${branch.branch}\` for this package yet`)
  else lines.push(`No build of \`${branch.branch}\` to compare with`)
}
if (changes?.base) lines.push(`Changes since ${changes.base.commit?.slice(0, 7) ?? changes.base.createdAt}: ${counts(changes)}`)

const { CI_API_V4_URL, CI_PROJECT_ID, CI_MERGE_REQUEST_IID, GITLAB_API_TOKEN } = process.env
const notes = `${CI_API_V4_URL}/projects/${CI_PROJECT_ID}/merge_requests/${CI_MERGE_REQUEST_IID}/notes`
const headers = { 'PRIVATE-TOKEN': GITLAB_API_TOKEN, 'Content-Type': 'application/json' }
const existing = (await (await fetch(`${notes}?per_page=100`, { headers })).json()).find((note) => note.body.startsWith(marker))
const response = await fetch(existing ? `${notes}/${existing.id}` : notes, {
  method: existing ? 'PUT' : 'POST',
  headers,
  body: JSON.stringify({ body: lines.join('\n\n') }),
})
if (!response.ok) throw new Error(`GitLab answered ${response.status}`)
```

> [!IMPORTANT]
> To write notes, store a project access token with the `api` scope as `GITLAB_API_TOKEN`. `CI_JOB_TOKEN` does not have that scope. Make `GITLAB_API_TOKEN` **Protected** like `KUBB_TOKEN`. Masked only hides the value in job logs; any code the job runs, including the install scripts of `npm ci`, can read it. If there is no token, the last line of the script skips the note. Give the token the lowest role that can comment on merge requests (such as Reporter) and an expiry date.

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/gitlab (docs/5.x/integrations/gitlab.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `kubb studio snapshot` became `kubb studio build` (5.34.0, #4918). The job name changed from `snapshot` to `kubb-build`, `tsdown` is no longer needed, and `@kubb/build` is a prerequisite. `rules` require `$KUBB_TOKEN` and cover protected branches only. In the note script, the array names in `--json` `changes` / `branchChanges` changed from `changed` / `removed` to `modified` / `deleted` (a diff of the official script; no individual changelog entry). The Protected variable and merge request pipeline caveat and making the note token Protected come from the docs diff 5.20 → 5.40
- Studio has no build diff view; get the changed files from `--json` `changes` / `branchChanges`
- A build expires after 7 days. Consider scheduling a default branch run. For installing a build and viewing it in Studio, see [ci.md](./ci.md)

## Related

- [ci.md](./ci.md)
- [studio.md](./studio.md)
- [github-actions.md](./github-actions.md)
