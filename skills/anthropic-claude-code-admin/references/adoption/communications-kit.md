<!-- source: https://support.claude.com/en/articles/14555877-claude-code-communications-kit / last verified: 2026-12-23 -->

# Communications kit

Ready-to-send messages for Slack, Teams and email: launch communications, a twenty-message tips-and-tricks drip campaign, and a quick-reference FAQ. All copy is draft material: rewrite it in your organization's voice, use real tasks from your codebase, and replace the [bracketed placeholders].

## Signature / Usage

Before you send: create a `#claude-code` channel, test Claude Desktop sign-in (and the terminal install) on a machine in your environment, prepare a data-handling link, pick one concrete first task, name a channel owner for the first 48 hours, and line up an executive sponsor.

Standard announcement, email version:

Adapted (not in the official docs): the official copy pipes the installer into `bash`; this one downloads, inspects, then runs it. A repeated "Where your code goes." is removed.

```text
Subject: Claude Code is live for [Engineering / your team]

Team —

As of today you have access to Claude Code — an AI coding agent that reads your actual codebase and works through real tasks end-to-end: debugging, refactors, tests, PRs. It’s not autocomplete and it’s not a chat window. It edits files and runs your commands.

Get running in two minutes: download Claude Desktop, sign in with your company account, and open the Code tab. Claude Code is built in. Prefer the terminal?

curl -fsSL https://claude.ai/install.sh -o install.sh
less install.sh
bash install.sh
cd <your-repo>
claude

Then run /init once — Claude reads your project and writes a CLAUDE.md with your build commands and conventions, so you stop re-explaining the basics.

Then try one of these on the repo you’re already in:
- “The test in [file] is flaky — figure out why and fix it”
- “Walk me through how [module] handles [X]”
- “Look at my working diff and tell me what’s risky before I push”

Where your code goes. Claude Code runs on your machine and talks directly to Anthropic’s API — no third-party servers in the loop. In auto mode, where new terminal and VS Code sessions start by default, it works without routine prompts, and a classifier checks actions such as shell commands and network requests. Under our Enterprise agreement, Anthropic does not use your code or prompts to train its models. Details: Data Usage · Security

Where to go with questions: #claude-code. [Owner name] is watching it this week.

— [Name]

P.S. Prefer your editor or terminal? There’s a VS Code extension, a JetBrains plugin, and a terminal CLI — same agent.
```

Slack / Teams version:

Adapted (not in the official docs): the installer is downloaded and inspected before it runs.

```text
🚀 Claude Code is live for [team]

AI coding agent, reads your repo, does real work — bugs, refactors, tests, PRs. In auto mode, the default for new terminal and VS Code sessions, it works without routine prompts, and a classifier checks actions such as shell commands.

Get started: download Claude Desktop, sign in with your [company] account, open the Code tab.

Terminal instead?
curl -fsSL https://claude.ai/install.sh -o install.sh
less install.sh
bash install.sh
cd <your-repo>
claude

First thing to try → run /init, then: “the test in [file] is flaky — figure out why and fix it.”

🔒 Runs in your terminal, talks only to Anthropic’s API. Under our Enterprise plan your code and prompts aren’t used to train models. Data usage →

📚 Quickstart · VS Code · Free 1-hr course

Questions → this thread. [Owner] is on point.
```

## Options / Props

| Part | Content |
| --- | --- |
| Launch announcement | Email and Slack / Teams versions (above) |
| Executive sponsor variant | One ask: install it and run one real task |
| Pilot variant | One real task this week, then feedback in `#claude-code-pilot` |
| Champion recruitment DM | For the two or three most active posters |
| Drip campaign | 20 posts: models, first tasks, CLAUDE.md, `@` references, memory, permission modes, `/rewind`, MCP, IDEs, skills, hooks, subagents, effort, images, git, background tasks, plugins, shortcuts, security, habits |
| FAQ and prompt templates | One-line replies and task prompts (below) |

| Question | Draft reply |
| --- | --- |
| Does it work in VS Code? | Yes, VS Code extension and JetBrains plugin |
| Do I have to configure anything first? | No: sign in to Claude Desktop and open the Code tab, or run `claude` in a repo, then `/init` |
| Where does my code go? | Claude Code runs on your machine and sends context to Anthropic's API; under an Enterprise plan code and prompts are not used to train models |
| Can it see my whole repo? | It reads what you give it access to; in manual mode, prompts gate edits, shell commands and anything outside the working directory |
| How is this different from Copilot? | Claude Code is an agent that reads files, runs commands and makes multi-file edits |
| What should I try first? | A bug you have been putting off |

Prompt templates:

| Task | Prompt |
| --- | --- |
| Fix a bug | “the tests in [file] are failing — figure out why and fix it” |
| Understand code | “walk me through how [module] works, then tell me where the entry point is” |
| Safe refactor | “refactor [module] to [goal] — use plan mode so I can review first” |
| Write tests | “write tests for [file] that cover the edge cases around [scenario]” |
| Review before commit | “look at my working diff and tell me what looks risky” |
| Open a PR | “fix [issue], write a conventional commit, and open a PR with a summary” |
| Make a skill | “make me a /ship skill that runs tests and lint before commit” |
| Debug a stack trace | “here’s the stack trace — find the root cause, don’t just paper over it” |

## Notes

- Adapted (not in the official docs): the install step in both announcements downloads the script for inspection instead of piping it into `bash`.
- Links behind the announcement text: Data Usage https://code.claude.com/docs/en/data-usage, Security https://code.claude.com/docs/en/security, Quickstart https://code.claude.com/docs/en/quickstart, VS Code https://code.claude.com/docs/en/vs-code, Free 1-hr course https://anthropic.skilljar.com/claude-code-in-action.
- The "where does my code go" copy assumes a direct connection to Anthropic's API on an Enterprise plan; rewrite it for cloud providers or gateways (see [data-usage](../permissions-security/data-usage.md)).
- In auto mode, the default for new terminal and VS Code sessions, Claude works without routine prompts and a classifier checks actions such as shell commands and network requests.
- Four habits in the final drip post: start in plan mode for multi-file changes, run `/init` early, review diffs before committing, verify changes on critical paths.
- Previously published at https://code.claude.com/docs/en/communications-kit, which now redirects (HTTP 307, checked 2026-12-23).
- Source: https://support.claude.com/en/articles/14555877-claude-code-communications-kit (fetched 2026-12-23)

## Related

- [champion-kit](./champion-kit.md)
