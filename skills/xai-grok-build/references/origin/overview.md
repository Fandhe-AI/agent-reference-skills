---
source: https://docs.grok.com/build/agents-window/origin
---

# Origin overview

Origin is Grok Build's git forge for storing and sharing code: host repositories, sync projects from GitHub, and browse a team's repos in the browser. Currently in early beta.

## Signature / Usage

Repository web URL shape (the `{owner}` is the claimed codebase name):

```text
https://cursor.com/codebase/{owner}/{repo}
```

What you can do in early beta:

- Create Origin repositories, including from Grok Build agents
- Clone, push, and pull with standard git
- Mirror a GitHub repository into Origin
- Open, review, and merge pull requests, with Code Tours to walk reviewers through each one
- Browse and search code at cursor.com/codebase
- Run checks on pull requests and pushes with Origin CI
- Review pull requests with Bugbot
- Manage repository settings and codebase settings
- Install Origin Apps from codebase settings; create private Origin Apps that build integrations through the Public API
- Connect automations and cloud agents to Origin repos
- Install the Origin CLI for terminal workflows

### Who can access

Origin code storage is available on Premium, Super, Ultra, Teams, and Enterprise, and on the legacy Start, Pro, Pro Student, Pro+, and Ultra plans. It is not available on Free or Plus.

### Enable Origin

Before your team can use Origin, someone has to claim a codebase name. The codebase name is the namespace your repositories live under, the `{owner}` in `https://cursor.com/codebase/{owner}/{repo}`.

- Any team member can claim the codebase name: open cursor.com/codebase, select **Get Started**, and follow the setup flow
- Admins can disable Origin for the team at any time from the dashboard
- Teams on legacy privacy mode cannot enable Origin; switch to Privacy Mode first

Once the codebase name is claimed, admins can create repositories and grant repository access to the rest of the team from codebase settings.

### Repo list

After Origin is enabled, cursor.com/codebase shows your team's repositories. Search with **Find repo...**, create with **New**, or bring one over with **Sync from GitHub**. Repo icons show how each repo is hosted: Origin-hosted repos, and repos synced from GitHub. For Origin-hosted repos, Origin is the source of truth. For synced repos, GitHub stays the source of truth and Origin is the mirror.

## Notes

- Origin is currently released in early beta.
- You can rename the codebase after it's claimed (see [Settings](./settings.md) and https://docs.grok.com/build/agents-window/origin/settings#rename-the-codebase); old repository links and clones keep redirecting, and the old name stays reserved for it.
- Origin follows the Privacy Mode of the namespace owner: the team or the individual who owns the repo.
- Origin isn't limited to Grok Build agents. Coding agents such as Claude Code and Codex can clone, push, and pull with standard git, and open, review, and merge pull requests with the Origin CLI. This is a git forge, not the Claude Code (anthropic-claude-code-* skills) or OpenAI Codex (openai-codex skill) products themselves.
- The remote name `origin` in git and the `origin` CLI binary are unrelated concepts; the CLI is documented in `cli-install.md`.
- Source docs keep Cursor-branded URLs (`cursor.com`, `origin.cursor.com`) verbatim; the docs do not state the relationship further.
- Source: https://docs.grok.com/build/agents-window/origin (retrieved 2026-12-24)

## Related

- [Install the CLI](./cli-install.md)
- [Create a repository](./create-repository.md)
- [Mirror a GitHub repository](./mirror-github.md)
- [Pull requests](./pull-requests.md)
- [Browse & search](./browse.md)
- [Settings](./settings.md)
- [Agents and automations](./agents.md)
