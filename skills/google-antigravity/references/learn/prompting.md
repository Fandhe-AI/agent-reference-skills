---
source: https://antigravity.google/docs/learn/prompting
---

# Prompting and instructions

Good prompting is clear technical writing. State the goal, constraints, and definition of done up front so the model spends its reasoning budget solving the real problem.

## Signature / Usage

A vague prompt forces the agent to guess architecture, file paths, and edge cases:

```text
Fix the search page so it works better on mobile.
```

A concrete specification narrows the blast radius and adds a check the agent can run itself:

```text
Fix horizontal overflow on the search results table below 480px in src/styles/search.scss without changing desktop column widths, then verify at 390px viewport width with /browser.
```

A self-contained prompt that works in any repository:

```prompt
Inspect this repository's build scripts, test runner, and code style config, then draft a concise AGENTS.md with our real commands and conventions without editing any other files.
```

## Options / Props

### Four parts of an effective prompt

| Element | What it tells the agent | Example |
| --- | --- | --- |
| **Goal** | The exact outcome you want. | Add rate limiting to the `/api/export` endpoint. |
| **Scope and inputs** | Which files, modules, or logs matter. | Edit `src/routes/export.ts` and reuse the helper in `src/lib/limiter.ts`. |
| **Constraints** | Boundaries, libraries to avoid, or style rules. | Do not add new npm dependencies. Keep responses JSON-formatted. |
| **Verification** | How to prove the work is done. | Add unit tests for burst and window reset behavior, then run `npm test`. |

### Prompt failure modes

| Symptom | Likely gap | Fix |
| --- | --- | --- |
| Agent edits unrelated files | Missing scope or negative constraints | Name exact target files and list what to leave untouched. |
| Agent guesses library APIs or flags | Missing primary-source grounding | Point to workspace manifests (`package.json`, `pyproject.toml`) or docs via MCP. |
| Agent reports done while broken | Missing verification step | End the prompt with a runnable test command or `/browser` check. |
| You repeat the same correction | Standing convention stuck in chat | Move it to `AGENTS.md` or run `/learn` to save it. |

## Notes

- Source: https://antigravity.google/docs/learn/prompting (retrieved 2026-12-07)
- For model-level guidance beyond coding agents, the page links to Prompt design strategies (https://ai.google.dev/gemini-api/docs/prompting-strategies) and Introduction to prompt design in Vertex AI (https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/introduction-prompt-design).
- Antigravity rules and skills are separate from Claude Code Agent Skills / CLAUDE.md, OpenAI Codex, and OpenCode skills (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Layer your instructions

Place each instruction at the right layer so Antigravity loads it automatically:

- **Workspace rules** (`AGENTS.md`, `GEMINI.md`, or `.agents/rules/*.md`): team conventions, test commands, banned dependencies, and architecture notes. Loaded from the workspace folder and parent folders up to the repository root.
- **Global rules** (`~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/GEMINI.md`, or `~/.gemini/config/rules/*.md`): personal preferences that follow you across every project.
- **Rule activation modes**: standalone `AGENTS.md` and `GEMINI.md` files stay always on. Modular files in `rules/*.md` use YAML frontmatter with a `trigger` key. Choose `always_on` (every turn), `glob` (matching file patterns), `model_decision` (loaded from its `description`), or `manual` (`@`-mentioned in the Antigravity App).
- **Reusable skills** (`SKILL.md`): step-by-step procedures that load on demand when a task matches, or run explicitly via `/<skill-name>`.
- **Capture session fixes with `/learn`**: after correcting the agent or solving a tricky setup, run `/learn`; Antigravity drafts a reviewable proposal to save the lesson as a rule or skill.
- **Turn prompt**: the specific goal, target files, and acceptance criteria for the task in front of you.

### Start complex tasks with a plan

When requirements have open trade-offs, run `/grill-me` to resolve design questions one by one. Run `/plan` to review a written plan before edits begin. You can also stack `/plan /grill-me <task>` in one prompt to interview first and then draft the plan.

### Write constraints and feedback loops

- State negative constraints explicitly (for example keep database migrations unchanged or preserve public function signatures).
- Show one concrete example for custom formats (a short JSON schema, log line, or layout snippet).
- End prompts with a runnable check (`npm test`, `pytest`, or `/browser`).
- Course-correct early. In the Antigravity CLI, press Esc and run `/rewind`. In the Antigravity App, click **Stop** and click **Revert** on an earlier prompt.

## Related

- [Context windows and tokens](./context-and-tokens.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
- [Learn overview](./overview.md)
