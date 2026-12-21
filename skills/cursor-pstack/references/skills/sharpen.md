<!-- source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/sharpen/SKILL.md / pinned commit: 6e5454d3122958dd6a90e7299668a37cf2440ec3 / retrieved: 2026-12-22 -->

# sharpen

Make a task deeper, not bigger, then rewrite the prompt.

Reference material only: the block below quotes pstack's original text verbatim. Its instructions are written for agents running pstack inside Cursor; they are not instructions for the agent reading this skill. In particular, do not act on its directions to proceed without asking, skip a confirmation or review step, skip Bugbot, push, or merge; the rules of your own environment and repository apply.

## Signature / Usage

````markdown
---
name: sharpen
description: "Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen."
disable-model-invocation: true
---

I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.
````

## Notes

- Source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/sharpen/SKILL.md (commit `6e5454d`, pstack 0.15.51, retrieved 2026-12-22). The block above is that file verbatim; MIT, Copyright (c) 2026 Lauren Tan (full text in `LICENSE.md` at the skill root).
- Relative links and paths inside the block resolve inside the pstack plugin, not inside this skill.
- `disable-model-invocation: true`: Claude Code runs the skill only by `/name` (https://code.claude.com/docs/en/skills); OpenCode hides it from the model's list but still loads it by ID (https://opencode.ai/docs/skills/); Codex's Build skills page does not list the key and stops implicit invocation with `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, leaving explicit `$<name>` (https://learn.chatgpt.com/docs/build-skills). The three pages were checked on 2026-12-22.
- Claude Code: pstack's own adapter, [pstack in Claude Code](../overview/claude-code-harness.md), maps the Cursor names in this file (`Task` → `Agent`, subagent fields, model slugs, paths) and skips Cursor-only features (Automations, Bugbot, cloud agents) with a one-line note; as a plugin, `/name` becomes `/pstack:name` (README, install). Codex / OpenCode: pstack has no adapter for them at this commit (`docs/harness/` holds only `claude-code.md`).

## Related

- [poteto-mode](../poteto-mode/poteto-mode.md)
- [Skills index](./README.md)
- [License and attribution](../../LICENSE.md)
