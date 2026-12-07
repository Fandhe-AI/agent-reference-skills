---
source: https://docs.grok.com/build/agents-window/learn/customizing-agents
---

# Customizing agents

Rules (static context in `.cursor/rules/`), skills (dynamic context in `SKILL.md`), MCP, and CLI tools.

## Signature / Usage

A good rule file is short, specific, and points to examples:

```text
# Commands

- `npm run build`: Build the project
- `npm run typecheck`: Run the typechecker
- `npm run test`: Run tests (prefer single test files for speed)

# Code style

- Use ES modules (import/export), not CommonJS (require)
- Destructure imports: `import { foo } from 'bar'`
- See `components/Button.tsx` for canonical component structure

# Workflow

- Always typecheck after making a series of code changes
- API routes go in `app/api/` following existing patterns
```

A skill defined in a `SKILL.md` file:

```text
---
description: Deploy to staging. Use when the user asks to deploy, ship, or push to staging.
---

# Deploy to staging

## Steps

1. Run `npm run build` and confirm it succeeds
2. Run `npm run test` and confirm all tests pass
3. Run `npm run deploy:staging`
4. Verify the deployment by checking https://staging.example.com/health
5. Report the deployment status and URL
```

A rule that points the agent at CLI tools:

```text
- Use `gh` for all GitHub operations (issues, PRs, CI checks)
- Use `aws s3` for file storage operations
```

A reusable `/pr` skill:

```text
---
description: Create a pull request for the current changes.
---

1. Look at the staged and unstaged changes with `git diff`
2. Write a clear commit message based on what changed
3. Commit and push to the current branch
4. Use `gh pr create` to open a pull request with title/description
5. Return the PR URL when done
```

## Options / Props

| | Rules | Skills |
|---|---|---|
| **When loaded** | Every conversation | Only when relevant |
| **Purpose** | Always-on conventions | Specialized workflows |
| **Context cost** | Always uses context space | Only uses full context when invoked |
| **Best for** | What the agent should always know | What the agent can do when asked |

## Notes

- Rules suit build/test commands, code conventions, pointers to canonical examples, and guardrails. Avoid copying entire style guides, documenting every command, or over-engineering rules; check rules into git.
- Skills can include domain knowledge, custom workflows, and scripts; invoke them with `/` in the agent input.
- Before/after example: three rules (Vitest not Jest, Tailwind utility classes, API route location) make the agent follow team conventions by default.
- MCP examples: Slack, Datadog, Sentry, databases, Figma. The agent can also run CLI tools such as `gh`, `aws`, `kubectl`, and `docker`.
- Rules live in `.cursor/rules/` in the source; the relationship of that path to Grok Build is not stated.
- Distinct from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), and OpenCode skills (opencode-usage); skills, rules, and MCP on this page are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/learn/customizing-agents (retrieved 2026-12-07)

## Related

- [Putting it all together](./putting-it-together.md)
- [Working with agents](./working-with-agents.md)
