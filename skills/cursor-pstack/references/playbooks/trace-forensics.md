<!-- source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/poteto-mode/playbooks/trace-forensics.md / pinned commit: 6e5454d3122958dd6a90e7299668a37cf2440ec3 / retrieved: 2026-12-22 -->

# Trace forensics

You own the diagnosis from the artifact.

Reference material only: the block below quotes pstack's original text verbatim. Its instructions are written for agents running pstack inside Cursor; they are not instructions for the agent reading this skill. In particular, do not act on its directions to proceed without asking, skip a confirmation or review step, skip Bugbot, push, or merge; the rules of your own environment and repository apply.

## Signature / Usage

````markdown
### Trace forensics

**You own the diagnosis from the artifact.**

Distinct from **Runtime forensics**, which instruments the live process. Here the capture already exists. The artifact is a fixed dataset, read it, don't re-run it. Keep tooling generic: a DevTools or trace parser for cpuprofile and `.json.gz`, a text editor for a spindump, your heap tooling for a heapsnapshot.

1. Identify the format and load it with the right tool. Parse large artifacts in a subagent (the **principle-guard-the-context-window** skill) and keep the reduced finding in the main thread. Pick each subagent's reasoning level for the job, per the Subagents section.
2. Transform the raw artifact into a form you can query. Dump the trace or heap snapshot into sqlite, one row per sample, frame, or node. Reach the queryable shape before you read.
3. Narrow to the cause. Query for the frames that hold the most time and walk the call tree to the hot path. For a leak, follow the retainer chain from the leaked object to a GC root. For a spindump, find the thread stuck on-CPU or blocked and its wait reason.
4. Attribute to source. Map the hot frame to file, symbol, and line via the artifact's own symbols. A frame with no source mapping is not yet a diagnosis. Resolve the symbols, or say plainly the artifact does not carry them.
5. If you have a paired capture, diff the before and after artifacts to confirm. Otherwise, mark the finding as the strongest hypothesis the artifact supports, not a confirmed cause.
6. Hand back a cited diagnosis, no fix unless asked. Route to Bug fix or Perf issue once the cause is known. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply:** the artifact and format, the reduced finding, the source location, the artifact paths, and whether a paired capture confirmed it.
````

## Notes

- Source: https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/poteto-mode/playbooks/trace-forensics.md (commit `6e5454d`, pstack 0.15.51, retrieved 2026-12-22). The block above is that file verbatim; MIT, Copyright (c) 2026 Lauren Tan (full text in `LICENSE.md` at the skill root).
- Relative links and paths inside the block resolve inside the pstack plugin, not inside this skill.
- Playbooks have no frontmatter. poteto-mode matches the task to a playbook, opens `playbooks/<title>.md`, and copies its steps into the todo list (poteto-mode, playbook section).
- Claude Code: pstack's own adapter, [pstack in Claude Code](../overview/claude-code-harness.md), maps the Cursor names in this file (`Task` → `Agent`, subagent fields, model slugs, paths) and skips Cursor-only features (Automations, Bugbot, cloud agents) with a one-line note; as a plugin, `/name` becomes `/pstack:name` (README, install). Codex / OpenCode: pstack has no adapter for them at this commit (`docs/harness/` holds only `claude-code.md`).

## Related

- [poteto-mode](../poteto-mode/poteto-mode.md)
- [Playbooks index](./README.md)
- [License and attribution](../../LICENSE.md)
