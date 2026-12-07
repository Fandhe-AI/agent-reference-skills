---
source: https://geminicli.com/docs/releases
---

# Manual releases, rollback and patching

GitHub Actions workflows for manual releases (`Release: Manual`), dist-tag rollback (`Release: Change Tags`) and automated patch releases (`/patch`).

## Signature / Usage

Patch from a comment on a merged PR (`/patch [channel]`):

```text
/patch
```

```text
/patch both
```

```text
/patch stable
```

```text
/patch preview
```

Add more commits to a hotfix branch:

```bash
git fetch origin
git checkout hotfix/v0.5.1/stable/cherry-pick-abc1234  # Use the actual branch name from the PR
```

```bash
git cherry-pick <commit-sha-1>
git cherry-pick <commit-sha-2>
# Add as many commits as needed
```

```bash
git push origin hotfix/v0.5.1/stable/cherry-pick-abc1234
```

Troubleshooting older branch workflows:

```bash
# For a preview channel patch with tests skipped
gh workflow run release-patch-2-trigger.yml --ref <branch-with-updated-workflow> \
  --field ref="hotfix/v0.6.0-preview.2/preview/cherry-pick-abc1234" \
  --field workflow_ref=<branch-with-updated-workflow> \
  --field dry_run=false \
  --field force_skip_tests=true

# For a stable channel patch
gh workflow run release-patch-2-trigger.yml --ref <branch-with-updated-workflow> \
  --field ref="hotfix/v0.5.1/stable/cherry-pick-abc1234" \
  --field workflow_ref=<branch-with-updated-workflow> \
  --field dry_run=false \
  --field force_skip_tests=false

# Example using main branch (most common case)
gh workflow run release-patch-2-trigger.yml --ref main \
  --field ref="hotfix/v0.6.0-preview.2/preview/cherry-pick-abc1234" \
  --field workflow_ref=main \
  --field dry_run=false \
  --field force_skip_tests=true
```

```bash
git checkout hotfix/v0.6.0-preview.2/preview/cherry-pick-abc1234
git merge main
git push
```

```bash
# Replace channel and release_ref with appropriate values
gh workflow run release-patch-3-release.yml --ref main \
  --field type="preview" \
  --field dry_run=false \
  --field force_skip_tests=true \
  --field release_ref="release/v0.6.0-preview.2"
```

## Options / Props

`Release: Manual` inputs:

| Name | Description |
| --- | --- |
| Version | Exact version to release (for example, `v0.6.1`); valid semantic version with a `v` prefix. |
| Ref | Branch, tag, or full commit SHA to release from. |
| NPM Channel | `preview`, `nightly`, `latest` (for stable releases), and `dev`. Default is `dev`. |
| Dry Run | `true` runs all steps without publishing; `false` performs a live release. |
| Force Skip Tests | `true` skips the test suite. Not recommended for production releases. |
| Skip GitHub Release | `true` skips creating a GitHub release and creates an npm release only. |
| Environment | `dev` is intended for testing; `prod` is the default and requires authorization from a release administrator. |

`Release: Change Tags` inputs:

| Name | Description |
| --- | --- |
| Version | Existing package version to point the tag to (for example, `0.5.0-preview-2`); must already be published to npm. |
| Channel | The npm `dist-tag` to apply (for example, `preview`, `stable`). |
| Dry Run | `true` logs the action without changes; `false` performs the live tag change. |
| Environment | `dev` for testing; `prod` is the default and requires authorization from a release administrator. |

`Release: Patch (1) Create PR` inputs (manual trigger):

| Name | Description |
| --- | --- |
| Commit | The full SHA of the commit on `main` to cherry-pick. |
| Channel | The channel to patch (`stable` or `preview`). |

`/patch [channel]`:

| Channel | Effect |
| --- | --- |
| (none) | Patches both stable and preview channels (default, recommended for most fixes). |
| `both` | Patches both stable and preview channels. |
| `stable` | Patches only the stable channel. |
| `preview` | Patches only the preview channel. |

## Notes

- Manual release steps: open the Actions tab, select **Release: Manual**, click **Run workflow**, fill in the inputs, run. If a non-dry run fails, a GitHub issue with the failure details is created automatically.
- Rollback/rollforward: changing the npm `dist-tag` with **Release: Change Tags** is the preferred method and needs no full release cycle. It runs `npm dist-tag add` for the `gemini-cli`, `gemini-cli-core` and `gemini-cli-a2a-server` packages.
- Patching, Option A: after the fix PR is merged, a maintainer comments `/patch [channel]` on that PR. The `Release: Patch from Comment` workflow finds the merge commit SHA and triggers `Release: Patch (1) Create PR`; if the PR is not merged it comments the failure. Option B: run **Release: Patch (1) Create PR** manually.
- `Release: Patch (1) Create PR` finds the latest release tag for the channel, creates a release branch from that tag if needed (for example `release/v0.5.1-pr-12345`), creates a hotfix branch, cherry-picks the commit and opens a PR back to the release branch.
- `release/*` branches are protected: a PR requires at least one review from a code owner.
- Merging the patch PR triggers `Release: Patch (2) Trigger`, which starts `Release: Patch (3) Release`: build and test, publish the patch version to npm, create a GitHub release with patch notes.
- Multiple fixes in one patch: start with `/patch` on the primary fix, check out the hotfix branch, cherry-pick additional commits, push, test thoroughly and update the PR description.
- Troubleshooting: errors such as "Resource not accessible by integration" or references to non-existent workflow files (for example `patch-release.yml`) mean the hotfix branch holds outdated workflow files, because GitHub Actions runs the workflow definition from the source branch. Options: manually trigger the updated workflow (replace `<branch-with-updated-workflow>`, usually `main`), merge latest `main` into the hotfix branch then close and reopen the PR, or directly run the release workflow.
- A Google Cloud Build `release-docker.yml` (`.gcp/release-docker.yml`) publishes the sandbox docker image to match a release; it is planned to be combined with the main release file once service account permissions are sorted out.
- Source: https://geminicli.com/docs/releases (v0.72.1, retrieved 2026-12-07)

## Related

- [Release channels and cadence](./release-channels.md)
- [Release process internals](./release-process-internals.md)
