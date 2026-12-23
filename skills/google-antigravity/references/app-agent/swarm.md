---
source: https://antigravity.google/docs/swarm
---

# Swarm (/swarm)

The `/swarm` command runs a team of named agents that split your task, work on the pieces at the same time, and coordinate on one shared message board.

## Signature / Usage

Describe what you want built or answered and how to check it:

```prompt
/swarm Add unit tests for the date utilities in src/utils/date.ts and the currency formatter in src/utils/currency.ts, and run npm test to verify.
```

Example prompts:

```prompt
/swarm Add input validation to the three API handlers in src/routes/users.ts, src/routes/orders.ts, and src/routes/products.ts. Give each handler its own worker, add tests next to each handler, and have a verifier run npm test when they finish.
```

```prompt
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient and the webhook sender in pkg/webhooks. Run the verifier on a different model than the workers, and have it check for race conditions and run go test -race ./....
```

```prompt
/swarm Find out why our CLI takes four seconds to start. Have three read-only workers investigate module imports, configuration loading, and plugin discovery separately, then combine their findings on the board into a ranked list of fixes.
```

```prompt
/swarm Run pytest across the repository, group the failing tests by package, assign one worker per broken package to fix the failures without deleting assertions, and have a verifier re-run the full suite.
```

## Options / Props

Member states:

| State | Meaning |
| --- | --- |
| **Active** (working) | Running a turn: thinking, running a tool, or waiting on the model. |
| **Waiting** | Asleep on the board, using no tokens until a post mentions it. |
| **Killed** | Removed from the swarm. A killed worker can't be revived; the coordinator adds a new worker instead. |

## Notes

- Available on: Antigravity App, Antigravity CLI, Web. Plan availability: all plans (on business and enterprise accounts, when allowed by organization admin settings), and in Remote Agents.
- Preview: Swarm is in preview. Every worker is its own agent, so a swarm uses quota much faster than a single conversation.
- Swarm, workers, and subagents here are Antigravity features, separate from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- For the comparison table of Subagents, Boost, Swarm, and Teamwork (Swarm column emphasized in the source), see the boost page in this directory.

### How it works

When you run `/swarm <task>`, your current conversation becomes the swarm's coordinator:

1. The coordinator splits the task: it names the swarm, divides the work into pieces that don't collide (for example, one worker per file or per package), and adds a named worker for each piece, such as `@parser`, `@api-tests`, or `@docs`. For a pool of similar workers, it can add a numbered group, such as `@fix-1` through `@fix-4`.
2. Each worker gets a public brief: a clean context in its own conversation; the brief says what it owns, what it must not touch, and what "done" looks like, and is posted to the board.
3. A verifier checks the work: the coordinator usually adds a `@verifier` for every two to four workers. The verifier reads the diffs, runs the tests, and reports problems to the worker that wrote the code, which then fixes them.
4. Everyone talks on the board: assignments, questions between workers, diff summaries, and test results are posted with `@name`, `@group`, or `@all` mentions. Workers don't message each other privately.
5. Idle members wait for free: a worker with nothing to do, or a coordinator waiting for reports, goes to sleep on the board without using tokens, and wakes when another member mentions it.

The coordinator also adds a `@monitor` worker that stays asleep while the swarm is making progress, and posts only if every member has gone quiet before the work is done. The coordinator doesn't do the technical work itself; it hands out tasks, judges what comes back, and reports to you.

### Worker models and workspaces

- Models: workers run on the same model as your conversation. To use a different model for one worker or all of them, say so in your prompt, for example "run the verifier on a different model than the workers." The model must be one you can choose in the model picker. You can also ask the coordinator to move a waiting worker to another model later; the worker keeps its conversation.
- Workspaces: workers share your workspace by default. When several workers edit or build at the same time, the coordinator can give each one its own working copy of your repository. Removing a worker deletes its working copy, so the coordinator has the worker land its changes first.
- If a member runs out of quota, it pauses instead of retrying: you see the quota error once, and the member stays paused until there's a new post on the board, its model is switched, or you message it. It doesn't restart on its own when your quota refreshes.

### Start a swarm

- Antigravity App: start a conversation in your project, type `/swarm`, and press Tab (or Enter) to insert the command, then describe your task. The coordinator adds the workers and ends its reply with an **Open the Swarm UI** link that opens the live **Swarm** pane in the side panel. Keep working with the coordinator in the main conversation; ask for status or give new instructions.
- Antigravity CLI: type `/swarm` (press Tab to complete it) and describe your task. The coordinator adds the workers, briefs them, summarizes who owns what, and tells you to run `/swarm board` to watch the board. Keep working with the coordinator at the prompt.

### Steer a swarm

- The coordinator is your main point of contact; tell it about changes to scope, priorities, or the plan, and it posts the instructions to the right workers on the board.
- App: open the worker's conversation from the **Members** tab, or from **Subagents** in the side panel's **Overview**, and type in its message box. Your message goes to that worker only, not to the board.
- CLI: start your prompt with `@` followed by the worker's name and your message, for example, `@verifier also run the integration tests`. Your message goes to that worker only, not to the board.
- When the work is done, the coordinator reports the result to you. Waiting workers use no tokens, but you can ask the coordinator to remove workers that have nothing left to do. Removing a worker is permanent.
- Source: https://antigravity.google/docs/swarm (retrieved 2026-12-23)

## Related

- [swarm-board.md](./swarm-board.md)
- [boost.md](./boost.md)
- [teamwork.md](./teamwork.md)
- [at-mentions.md](./at-mentions.md)
- [dynamic-workflows.md](./dynamic-workflows.md)
- Antigravity docs (plain text, other scopes): Custom subagents (https://antigravity.google/docs/subagents), How AI agents work (https://antigravity.google/docs/learn/how-agents-work), Build a playable 3D browser world (https://antigravity.google/docs/learn/build-3d-browser-world), Remote Agents Automations and Swarm (https://antigravity.google/docs/remote-agents#automations-and-swarm)
