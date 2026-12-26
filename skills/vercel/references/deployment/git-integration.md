# Git Integration

Vercel automatically deploys on every branch push and merge to the production branch for GitHub, GitLab, Bitbucket, Origin, and Azure DevOps repositories.

## Signature / Usage

```bash
# Connect a repo: use the Vercel Dashboard → New Project
# Then push normally:
git push origin feature-branch   # → preview deployment
git push origin main              # → production deployment
```

## Supported Git Providers

| Provider | Plans | Notes |
|----------|-------|-------|
| GitHub Free / Team / Enterprise Cloud | All | Full integration with PR comments, checks |
| GitHub Enterprise Server | All | Via GitHub Actions only |
| GitLab Free / Premium / Ultimate / Enterprise | All | Full integration with MR comments |
| Self-Managed GitLab | All | Via GitLab Pipelines |
| Bitbucket Free / Standard / Premium | All | Full integration with PR comments |
| Bitbucket Data Center (Self-Hosted) | All | Via Vercel CLI on a CI server |
| Origin | All | Public beta; see Notes |
| Azure DevOps Pipelines | All | Via Vercel Deployment Extension |

## Deployment Behavior

| Event | Result |
|-------|--------|
| Push to non-production branch | Preview deployment; unique URL posted as PR/MR comment |
| Push to production branch (default: `main`) | Production deployment; custom domain updated |
| Pull/Merge Request | Preview deployment per PR; URL in comment |
| Multiple simultaneous pushes to same branch | Latest commit wins; intermediate builds are cancelled |

## Production Branch Configuration

Vercel selects the production branch in this order: `main` → `master` → Bitbucket "production branch" setting → repository default branch.

To customize: **Project Settings → Environments → Production → Branch Tracking → change branch name**.

## Deploying from a Git Reference (Dashboard)

1. Go to **Project → Deployments → Create Deployment**.
2. Enter a commit SHA (targeted) or a branch name (branch-based).
3. Select **Create Deployment**.

## Private Repositories

| Plan | Requirement |
|------|-------------|
| Hobby | Commit author must be the Hobby team owner; private repositories in a GitHub organization, GitLab group, or Bitbucket workspace cannot deploy to a Hobby team |
| Pro / Enterprise | Commit author must be a member of the Vercel team (Auto Approval or Manual Approval for private-repository committers) |

With **Auto Approval**, Vercel adds the commit author with the Developer role, a paid seat on Pro and Enterprise, without confirmation; with **Manual Approval** (team **Settings** > **Members** > **Collaboration**) no seat is added until a team owner approves.

For forks of public repositories, Vercel requires authorization from a team member before deploying a PR.

## Protected Git Scopes (Enterprise)

Restrict which Vercel accounts and teams can access organization-level Git repositories. Team Owners can add up to five scopes per team (**Settings** > **Security & Privacy** > **Protected Git Scopes**); GitHub requires `admin`, GitLab and Bitbucket require `owner` in the namespace.

## Limits

| Plan | Deployments per day | Concurrent builds |
|------|---------------------|-------------------|
| Hobby | 100 | 1 |
| Pro | 6,000 | Up to 500 on demand; 3 by default without on-demand concurrency unless a limit is configured |
| Enterprise | Custom | Custom |

## Commits Not Triggering Deployments

- Check the author's Git login connection and author email against the provider's verified addresses, and the author's access to the project
- A `CANCELED` deployment: check the Ignored Build Step (exit code `0` skips the build, `1` continues it)
- Check `git.deploymentEnabled` in `vercel.json`, and skipping of unaffected monorepo projects
- Verify webhook permissions, then reconnect the repository; reinstall the GitHub App only if delivery still fails
- Compare usage with the daily deployment and concurrent build limits

## Notes

- Origin is listed as a supported Git provider in public beta (Vercel for Origin page; not distilled in this skill).
- Notification sources: Git provider emails are managed in the provider's own notification settings; Vercel bot comments and the GitHub `deployment_status` events control are in the project's **Git** settings; Vercel-sent notifications are in Vercel notification preferences. Changing bot-comment or deployment-event settings affects everyone on the project.
- The private-repository check applies to every private GitHub or Bitbucket repository connected to a Vercel project (personal account, organization or workspace), and to commits of forks targeting them. If the author has a Vercel account but is not a team member, they may be added automatically or need approval per the team's collaboration settings; authors without an account must create one and link their Git provider.
- Providers not listed can deploy through the Vercel CLI.
- Source: https://vercel.com/docs/git (fetched 2026-12-26)
- Configure `github.autoJobCancelation = false` in `vercel.json` to disable automatic cancellation of queued builds.
- Vercel sends `repository_dispatch` events to GitHub on deployment status changes (`vercel.deployment.ready`, `.success`, `.error`, `.canceled`, `.pending`, `.failed`, `.promoted`, `.skipped`, `.ignored`).
- Commit authors on private repositories must have a Vercel account with linked Git credentials.
- Azure DevOps (Azure Pipelines) repositories use the Vercel Deployment Extension; see [vercel-for-azure-pipelines.md](./vercel-for-azure-pipelines.md).
- Before disabling GitHub `deployment_status` events (Project Settings → Git), check whether any GitHub Actions workflows depend on them, and migrate to `repository_dispatch` where appropriate (see vercel-for-github.md).
- Staging phase example (docs): create a `staging` Git branch, add a domain such as `staging.example.com` and assign it to that branch, add Preview environment variables for the phase; pushing to `staging` updates the phase with the domain and variables. For Custom Environments see environments.md.

## Related

- [vercel-for-github.md](./vercel-for-github.md)
- [vercel-for-gitlab.md](./vercel-for-gitlab.md)
- [vercel-for-bitbucket.md](./vercel-for-bitbucket.md)
- [environments.md](./environments.md)
