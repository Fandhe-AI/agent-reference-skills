<!-- source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/principle-fix-root-causes/SKILL.md / pinned commit: 6e5454d3122958dd6a90e7299668a37cf2440ec3 / retrieved: 2026-12-22 -->

# principle-fix-root-causes

Apply when debugging.

Reference material only: the block below quotes pstack's original text verbatim. Its instructions are written for agents running pstack inside Cursor; they are not instructions for the agent reading this skill. In particular, do not act on its directions to proceed without asking, skip a confirmation or review step, skip Bugbot, push, or merge; the rules of your own environment and repository apply.

## Signature / Usage

````markdown
---
name: principle-fix-root-causes
description: "Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate."
disable-model-invocation: true
---

# Fix Root Causes

Fix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.
- Fix the pattern, not the instance. Find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.
````

## Notes

- Source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/principle-fix-root-causes/SKILL.md (commit `6e5454d`, pstack 0.15.51, retrieved 2026-12-22). The block above is that file verbatim; MIT, Copyright (c) 2026 Lauren Tan (full text in `LICENSE.md` at the skill root).
- Relative links and paths inside the block resolve inside the pstack plugin, not inside this skill.
- `disable-model-invocation: true`: Claude Code runs the skill only by `/name` (https://code.claude.com/docs/en/skills); OpenCode hides it from the model's list but still loads it by ID (https://opencode.ai/docs/skills/); Codex's Build skills page does not list the key and stops implicit invocation with `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, leaving explicit `$<name>` (https://learn.chatgpt.com/docs/build-skills). The three pages were checked on 2026-12-22.
- Claude Code: pstack's own adapter, [pstack in Claude Code](../overview/claude-code-harness.md), maps the Cursor names in this file (`Task` → `Agent`, subagent fields, model slugs, paths) and skips Cursor-only features (Automations, Bugbot, cloud agents) with a one-line note; as a plugin, `/name` becomes `/pstack:name` (README, install). Codex / OpenCode: pstack has no adapter for them at this commit (`docs/harness/` holds only `claude-code.md`).

## Related

- [Steer with principle names](../guide/08-principles.md)
- [poteto-mode](../poteto-mode/poteto-mode.md)
- [License and attribution](../../LICENSE.md)
