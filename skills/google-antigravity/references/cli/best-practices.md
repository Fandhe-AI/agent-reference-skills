---
source: https://antigravity.google/docs/cli/best-practices
---

# CLI best practices

Workflows, prompt architectures, and local configuration choices to maximize agent velocity while maintaining control.

## Signature / Usage

```bash
agy -p "Review this git diff and draft a conventional commit message"
```

Establish verification loops by giving the agent a local mechanism (unit tests, build commands, formatting scripts):

```text
> Implement feature X in main.py. Run npm test afterward to verify the build.
```

Explore, plan, then execute:

```text
> Explore how our router resolves `/docs/:page`. Write down an implementation plan to add `/docs/best-practices`.
```

Set a permission preset in `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "toolPermission": "proceed-in-sandbox",
    "enableTerminalSandbox": true
}
```

## Notes

- Verification loop: ensure a test suite exists (or have the agent write a test block first), then instruct the agent to run the local test command and iterate on the output.
- Phases: Exploration (explain how the codebase solves a problem), Planning (implementation plan artifact listing files, dependencies, logic overrides), Execution (apply edits after you approve the plan).
- Context: type `@` for file or directory path suggestions (see Mentions and quoting at https://antigravity.google/docs/at-mentions?tab=cli); press Ctrl + V to attach a screenshot or video.
- Rule file: create a `GEMINI.md` or `AGENTS.md` at the workspace root with directory standards, style, test commands, and deprecations; the agent parses it on startup.
- `toolPermission` values: `request-review` (default; outside `auto` mode prompts before write operations, Bash commands, or remote network calls), `proceed-in-sandbox` (outside `auto` mode, sandboxed commands run autonomously while commands outside the sandbox prompt), `strict` (always prompts for all non-read operations; overrides `auto` mode). For fewer prompts, switch to `auto` mode.
- Session control: Esc interrupts the current turn; `/rewind` (or `/undo`) rolls back; `/compact` (or `/compact <next-step>`) summarizes earlier turns; `/fork` branches a duplicate session and `/resume` swaps back.
- For large sweeps, direct the primary agent to spawn concurrent background subagents.
- Antigravity subagents, rules, and `AGENTS.md` handling are specific to Antigravity; they are separate from Claude Code (anthropic-claude-code*), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/best-practices (retrieved 2026-12-07)

## Related

- [modes.md](./modes.md)
- [conversations.md](./conversations.md)
- [headless.md](./headless.md)
- [command-compact.md](./command-compact.md)
