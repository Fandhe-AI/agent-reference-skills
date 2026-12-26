<!-- source: https://code.claude.com/docs/en/pr-steward-setup.md / last verified: 2026-12-26 -->

# Set up PR Steward

Turn PR Steward on for the Claude organization, then for each repository. Needs an Owner role or the Claude Ship Admin permission.

## Signature / Usage

Prerequisites: usage credits, the GitHub connector on (**Organization settings > Connectors**), the Claude GitHub App installed by a GitHub organization Owner and linked to the Claude organization, repository Admin to add branch rules (a private repository also needs a paid GitHub plan), and push access to each added repository. Add branch rules first: require at least one approval, dismiss stale approvals on new commits (or require approval of the most recent push), keep the Claude GitHub App off ruleset bypass lists (and a self-hosted runner's git identity), and protect other branches.

To start PR Steward from a test pull request:

Commands as the official page writes them inline:

```text
@claude steward
```

Example `.claude/skills/steward/SKILL.md` on the default branch that lists a bot and sets a spending limit:

```markdown
---
name: steward
description: House rules for PR Steward in this repository
user-invocable: false
disable-model-invocation: true
steward:
  bot_authors: ["bot:renovate"]
  max_usd_per_pr: 10
---
```

## Options / Props

Per-repository **Steward** setting:

| Option | When PR Steward starts |
|--------|------------------------|
| **Manual (@claude steward)** | When a person with write access comments `@claude steward` or adds the `claude-pr-steward-watching` label |
| **On** | When an eligible pull request is opened, reopened, or marked ready; also at the next push to an open one not started on before. A listed bot's pull request only after a check fails or when asked |
| **On (including drafts)** | Same as **On**, plus drafts |
| **Off** | Doesn't start |

Other settings:

| Setting | Description |
|---------|-------------|
| **Runs for** | **All eligible authors** or **Listed users only** (GitHub usernames; on GHES use the instance username) |
| **Excluded users** | Authors to skip |
| Monthly limit | **Organization settings > Usage > Services > PR Steward** (needs Owner) |
| **Steward spend cap** | Per-repository cap in US dollars, in the repository's **Edit** dialog |
| `bot_authors` | Up to 20 bots, written `bot:<login without [bot]>`; omit `claude[bot]` (the whole list is rejected) |
| `max_usd_per_pr` | Per bot pull request, $10 default, 5 to 50; covers all sessions on it |
| `allow_auto_merge: true` | Lets PR Steward start by itself on a bot pull request with auto-merge on |
| **Default environment** | Organization-shared environment under **Where it runs**; override per repository with **Environment** |

## Notes

- Adding a repository can start Code Review there (billed); with no repository listed yet, selecting **Steward** in the dialog turns PR Steward on before a spend limit exists. Up to 256 repositories.
- Spend: at the monthly or usage-credit limit PR Steward pauses; at the spend cap it stops on that pull request (spend can pass it). A person with write access can restart with the full cap. Work lasting more than about a week can start a new cloud session, where the full cap applies again. With no credits left it doesn't start.
- Bot pull requests: list a bot only if you trust it like a teammate with write access, because PR Steward can run the repository's installs, builds, and tests (including the updated dependency's code). The repository must be on github.com. It starts when a check fails or times out within 24 hours of open, reopen, ready, or push. It doesn't start by itself on `github-actions[bot]` pull requests.
- Workflows: PR Steward's pushes and labels can trigger GitHub Actions with the same `GITHUB_TOKEN` permissions and secrets as a teammate's run, unlike Dependabot's restricted runs; a `github.actor != 'dependabot[bot]'` condition can run when PR Steward triggers it. If the app grants write on workflows, a session can push a workflow file to a new branch that runs with your Actions secrets.
- A change to `bot_authors` or `max_usd_per_pr` can take up to five minutes; a first `steward:` block up to an hour.
- With auto-merge on (and in other cases) a fix can merge before anyone reads it; branch rules decide.
- **Skip reviews of Steward's own pushes** (with Code Review and PR Steward both on): in **Organization settings > Claude Ship**, turn on the switch for the organization (under the **Steward** switch) or for one repository (**Edit**; overrides the organization). The check run title is **Code review skipped: PR Steward's own push**; review skipped commits with `@claude review`. Skipped commits can merge unreviewed because a required **Claude Code Review** check still passes, so require an approval after each push first. A billed review can still start if one is already queued or running, or if someone else's commit is unreviewed. If an Approvals condition uses Code Review's result, Approvals can reuse an earlier result, start a billed review itself, or fail the check.
- Self-hosted environment: runners need Claude Code v2.1.317+ (from 2027-02-16, v2.1.345+). PR Steward doesn't load `CLAUDE.md` or rules from the runner or its checkout, or a managed `CLAUDE.md`. A GitHub credential readable by a session can be used to reach GitHub directly (such approvals can't be refused by Anthropic's service).
- Claude Tag bundle credentials: turn on the **PR Steward** switch under **Where it applies** in **Organization settings > Claude Tag > Bundles**; the switch covers every credential in the bundle for every pull request PR Steward works on. A host whose bundle isn't turned on fails with `denied by policy: this host's bundle of logins and rules isn't turned on for PR Steward`.
- Turning it off: it keeps working for a time on pull requests that already have the label (about a week for one author); remove the label first to stop it there.

## Related

- [PR Steward](./pr-steward.md)
- [Work with PR Steward on a pull request](./pr-steward-pull-requests.md)
- [What PR Steward can access](./pr-steward-security.md)
- [Code Review costs and usage](../cicd/code-review-costs.md)
