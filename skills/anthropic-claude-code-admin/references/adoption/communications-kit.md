<!-- source: https://support.claude.com/en/articles/14555877-claude-code-communications-kit / last verified: 2026-12-23 -->

# Communications kit

Ready-to-send messages for Slack, Teams and email: launch communications, a twenty-message tips-and-tricks drip campaign, and a quick-reference FAQ. All copy is draft material: rewrite it in your organization's voice, use real tasks from your codebase, and replace the [bracketed placeholders].

## Signature / Usage

Before you send: create a `#claude-code` channel, test Claude Desktop sign-in (and the terminal install) on a machine in your environment, prepare a data-handling link, pick one concrete first task, name a channel owner for the first 48 hours, and line up an executive sponsor.

Terminal install step used in the announcement:

Adapted (not in the official docs): the official copy pipes the installer into `bash`; download, inspect, then run.

```bash
curl -fsSL https://claude.ai/install.sh -o install.sh
less install.sh
bash install.sh
cd <your-repo>
claude
```

First tasks to suggest:

```text
“The test in [file] is flaky — figure out why and fix it”
“Walk me through how [module] handles [X]”
“Look at my working diff and tell me what’s risky before I push”
```

## Options / Props

| Part | Content |
| --- | --- |
| Launch announcement | Email and Slack / Teams versions; run `/init` once after install |
| Executive sponsor variant | One ask: install it and run one real task |
| Pilot variant | One real task this week, then feedback in `#claude-code-pilot` |
| Champion recruitment DM | For the two or three most active posters |
| Drip campaign | 20 posts: models, first tasks, CLAUDE.md, `@` references, memory, permission modes, `/rewind`, MCP, IDEs, skills, hooks, subagents, effort, images, git, background tasks, plugins, shortcuts, security, habits |
| FAQ and prompt templates | One-line replies and task prompts |

| Question | Draft reply |
| --- | --- |
| Does it work in VS Code? | Yes, VS Code extension and JetBrains plugin |
| Do I have to configure anything first? | No: sign in to Claude Desktop and open the Code tab, or run `claude` in a repo, then `/init` |
| Where does my code go? | Claude Code runs on your machine and sends context to Anthropic's API; under an Enterprise plan code and prompts are not used to train models |
| Can it see my whole repo? | It reads what you give it access to; in manual mode, prompts gate edits, shell commands and anything outside the working directory |
| How is this different from Copilot? | Claude Code is an agent that reads files, runs commands and makes multi-file edits |
| What should I try first? | A bug you have been putting off |

## Notes

- Adapted (not in the official docs): the install step downloads the script for inspection instead of piping it into `bash`.
- The "where does my code go" copy assumes a direct connection to Anthropic's API on an Enterprise plan; rewrite it for cloud providers or gateways (see [data-usage](../permissions-security/data-usage.md)).
- In auto mode, the default for new terminal and VS Code sessions, Claude works without routine prompts and a classifier checks actions such as shell commands and network requests.
- Four habits in the final drip post: start in plan mode for multi-file changes, run `/init` early, review diffs before committing, verify changes on critical paths.
- Previously published at https://code.claude.com/docs/en/communications-kit, which now redirects (HTTP 307, checked 2026-12-23).
- Source: https://support.claude.com/en/articles/14555877-claude-code-communications-kit (fetched 2026-12-23)

## Related

- [champion-kit](./champion-kit.md)
