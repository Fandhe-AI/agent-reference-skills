# Upgrade with a coding agent

`next upgrade --agent` has a coding agent upgrade and verify a Next.js app (experimental; supports App Router and Pages Router projects).

## Signature / Usage

```bash filename="Terminal"
npx next@canary upgrade --agent=latest
```

```bash filename="Terminal"
npx next@canary upgrade apps/web --agent=latest
```

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    agentUpgrade: 'latest',
  },
}

export default nextConfig
```

## Options / Props

| Policy | Behavior |
|--------|----------|
| `security` | For an affected stable version, selects the latest safe release in the earliest eligible major |
| `latest` | Moves stable, RC, beta, and preview apps to npm's `latest` stable release, or a canary app to the `canary` release |
| `experimental-future` | Applies the `latest` policy, then adopts applicable Future Defaults |

## Notes

- Source: https://nextjs.org/docs/app/guides/upgrading/agent-upgrade (v16.5.1)

- Page front matter marks this guide `version: experimental`.
- Omit the policy to use the string value of `experimental.agentUpgrade`; otherwise the command uses `security`. `--agent` cannot be combined with `--revision`. Running `next upgrade` on its own starts the interactive codemod workflow.
- `security` supports stable installations; canary installations can use `latest` or `experimental-future`; RC, beta, and preview installations can use `latest`. Other prerelease channels are unsupported.
- Using `next@canary` runs the latest upgrade tooling even for an older app. The CLI picks a canary target only when the app already uses canary, and respects a package manager's minimum release age.
- Future Defaults are features Next.js plans to enable by default (Cache Components, Partial Prefetching). For App Router projects on Next.js 16.3 or later, `experimental-future` prepares the Cache Components guide and adoption Skill. Pages Router projects do not get Cache Components until they use the App Router.
- The CLI checks installed version, release metadata, and security data, then copies relevant migration guides to a temporary directory (every major crossed), prepares Skills, and creates a task. The task asks the agent to avoid duplicate work, use a separate Git worktree when available, run checks, verify the result, and save the policy as `experimental.agentUpgrade`.
- Inside a coding agent the CLI prints the task for that agent. In an interactive terminal it can start an installed Codex or Claude Code session or copy the prompt; non-interactive terminals print the task.
- Upgrade reminders are enabled by default with the `security` policy; set `experimental.agentUpgrade` to `false` to disable. `next dev` / `next build` buffer output while the reminder is open (Upgrade now / Skip / Skip until next version). During `next dev`, DevTools can show a Vulnerability Insight with a copyable `security` upgrade prompt.

### Scheduled upgrades on GitHub (v16.5.1 docs)

The agent upgrade can also run automatically in CI with GitHub Actions. Run the upgrade CLI with `--ci` from your app's directory to set up the workflow:

```bash filename="Terminal"
npx next@canary upgrade --ci
```

- The command uses the GitHub CLI to open a pull request that adds `.github/workflows/next-upgrade.yml`. If a setup pull request is already open or the workflow is already installed, the CLI gives you a link to it. Passing `--ci security` or `--ci latest` skips the policy question (verified: `--ci [policy]` is present in the `next@16.5.1` package).
- Setup requires a GitHub.com `origin` and a signed-in GitHub CLI account that can push to the repository and add workflow files, and a single app using npm, pnpm, or Yarn 1 with one lockfile committed alongside its `package.json` on the default branch. Workspaces, Yarn 2 and later, and Bun aren't supported.
- The CLI asks which upgrades to check for (`Security updates` or `Latest stable release`), which hosted agent and model to use (Codex or Claude Code with an OpenAI / Anthropic / Vercel AI Gateway API key, or Claude Code with a Claude subscription), the reasoning effort, and whether to open the setup pull request.
- Two GitHub Actions repository secrets are needed: `NEXT_UPGRADE_AGENT_CREDENTIAL` (an OpenAI API key for Codex, an Anthropic API key for Claude Code, a Vercel AI Gateway API key for either, or a Claude subscription token from `claude setup-token`) and `NEXT_UPGRADE_PUBLISH_TOKEN` (a fine-grained personal access token for the repository with read and write access to Contents and Pull requests). The CLI can store them with the GitHub CLI; you can also add them later with `gh secret set` or in Settings > Secrets and variables > Actions.
- The workflow pins the reusable workflow `vercel/next-upgrade-action/.github/workflows/next-upgrade.yml` to a specific commit and runs daily by default (edit the cron expression to change the schedule); start a run manually from Actions > Next.js upgrade > Run workflow.
- Each CI run stops if an upgrade pull request from an earlier run is still open, or if the app is already up to date for the selected policy; otherwise the hosted agent upgrades and verifies the app and the workflow opens a pull request for review.

## Related

- [AI Coding Agents](./ai-agents.md)
- [Codemods](./codemods.md)
- [Migrating to Cache Components](./migrating-to-cache-components.md)
- [Adopting Partial Prefetching](./adopting-partial-prefetching.md)
