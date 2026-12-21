<!-- source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/poteto-mode/playbooks/runtime-forensics.md / pinned commit: 6e5454d3122958dd6a90e7299668a37cf2440ec3 / retrieved: 2026-12-22 -->

# Runtime forensics

You own the diagnosis. Instrument the live process, don't theorize from source.

Reference material only: the block below quotes pstack's original text verbatim. Its instructions are written for agents running pstack inside Cursor; they are not instructions for the agent reading this skill. In particular, do not act on its directions to proceed without asking, skip a confirmation or review step, skip Bugbot, push, or merge; the rules of your own environment and repository apply.

## Signature / Usage

````markdown
### Runtime forensics

**You own the diagnosis. Instrument the live process, don't theorize from source.** The deliverable is a cited diagnosis, not a fix.

1. Capture the live signal on the matching surface via the control skill: a CPU profile for a spinning process, a heap snapshot for a leak, a CDP trace for a visual glitch. A real artifact, not a guess.
2. Reduce the artifact to the smoking gun: the function on the hot path, the retainer chain from the leaked object to a GC root, the loop firing without input. Parse large artifacts in a subagent (the **guard-the-context-window** principle skill), keep the reduced finding in the main thread. Pick each subagent's reasoning level for the job, per the Subagents section.
3. Prove the mechanism before believing it. Inject instrumentation via CDP eval on the running process, or hotfix the live code without reloading, to confirm the hypothesis cheaply.
4. Map the finding back to source: file, symbol, the line that allocates or schedules.
5. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply:** the signal captured, the reduced finding, how you proved the mechanism, the source location, artifact paths. No fix unless asked. Hand back to Bug fix or Perf once the cause is known.
````

## Notes

- Source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/poteto-mode/playbooks/runtime-forensics.md (commit `6e5454d`, pstack 0.15.51, retrieved 2026-12-22). The block above is that file verbatim; MIT, Copyright (c) 2026 Lauren Tan (full text in `LICENSE.md` at the skill root).
- Relative links and paths inside the block resolve inside the pstack plugin, not inside this skill.
- Playbooks have no frontmatter. poteto-mode matches the task to a playbook, opens `playbooks/<title>.md`, and copies its steps into the todo list (poteto-mode, playbook section).
- Claude Code: pstack's own adapter, [pstack in Claude Code](../overview/claude-code-harness.md), maps the Cursor names in this file (`Task` → `Agent`, subagent fields, model slugs, paths) and skips Cursor-only features (Automations, Bugbot, cloud agents) with a one-line note; as a plugin, `/name` becomes `/pstack:name` (README, install). Codex / OpenCode: pstack has no adapter for them at this commit (`docs/harness/` holds only `claude-code.md`).

## Related

- [poteto-mode](../poteto-mode/poteto-mode.md)
- [Playbooks index](./README.md)
- [License and attribution](../../LICENSE.md)
