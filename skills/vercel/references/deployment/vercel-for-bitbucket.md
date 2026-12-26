# Vercel for Bitbucket

Vercel for Bitbucket automatically deploys Bitbucket projects, provides Preview Deployment URLs for every pull request, and keeps custom domains updated on production pushes.

## Signature / Usage

```bash
# Without the Git integration (Bitbucket Pipelines, or a CI server for Data Center)
vercel build              # build without exposing source to Vercel
vercel deploy --prebuilt  # upload .vercel/output to Vercel
```

## Supported Bitbucket Products

| Product | Notes |
|---------|-------|
| Bitbucket Free / Standard / Premium | Full native integration |
| Bitbucket Data Center (Self-Hosted) | Via Vercel CLI on a CI server |

## Bitbucket Permissions Required

### Repository Permissions

| Permission | Read | Write | Purpose |
|------------|------|-------|---------|
| `Web Hooks` | Y | N | React to Bitbucket events |
| `Issues` | Y | Y | Required alongside Pull Requests by Bitbucket |
| `Repository` | N | N | Access admin features |
| `Pull requests` | Y | Y | Create deployments per PR, comment with status |

### Organization & User Permissions

| Permission | Read | Write | Purpose |
|------------|------|-------|---------|
| `Team` (org) | Y | N | Better team onboarding experience |
| `Account` (user) | Y | N | Associate email with Bitbucket account |

- Importing or connecting a repository requires **Admin** access to the repository.

## Deployment Behavior

| Event | Result |
|-------|--------|
| Push to any branch | Preview deployment |
| Push/merge to production branch | Production deployment; custom domain updated |
| Pull Request | Preview URL posted as PR comment |
| Multiple pushes to same branch | Latest commit wins; older queued builds cancelled |

## Notes

- Bot comments on PRs and commits can be silenced in **Project Settings → Git → Connected Git Repository**.
- Bitbucket Cloud can deploy previews and production builds from `bitbucket-pipelines.yml` without the Git integration: build with `vercel build`, then `vercel deploy --prebuilt`.
- For Bitbucket Data Center (self-hosted), run the CLI commands on a CI server that can reach the repository.
- Bitbucket's "production branch" setting is used as a fallback when `main` and `master` branches don't exist.
- Source: https://vercel.com/docs/git/vercel-for-bitbucket (fetched 2026-12-26)

## System Environment Variables

Same set as GitHub integration. Key variable difference:

| Variable | Value |
|----------|-------|
| `VERCEL_GIT_PROVIDER` | `bitbucket` (always) |
| `VERCEL_GIT_REPO_SLUG` | Slug of the Bitbucket repository (e.g. `my-site`) |
| `VERCEL_GIT_REPO_OWNER` | Bitbucket user or team the project belongs to |
| `VERCEL_GIT_REPO_ID` | ID of the Bitbucket repository (UUID form, e.g. `9e072df2-521e-4409-a01c-c984569fea20`) |
| `VERCEL_GIT_COMMIT_REF` | Bitbucket branch that triggered the deployment |
| `VERCEL_GIT_COMMIT_SHA` | Bitbucket sha of the triggering commit |
| `VERCEL_GIT_COMMIT_MESSAGE` | Commit message (truncated at 2048 bytes) |
| `VERCEL_GIT_COMMIT_AUTHOR_LOGIN` | Name of the commit author on Bitbucket |
| `VERCEL_GIT_COMMIT_AUTHOR_NAME` | Bitbucket profile URL of the commit author (per the docs) |
| `VERCEL_GIT_PULL_REQUEST_ID` | Bitbucket pull request id (empty string if a deployment is created on a branch before a pull request is made) |

See [vercel-for-github.md](./vercel-for-github.md) for the other system variables.

## Related

- [git-integration.md](./git-integration.md)
- [vercel-for-github.md](./vercel-for-github.md)
- [environments.md](./environments.md)
