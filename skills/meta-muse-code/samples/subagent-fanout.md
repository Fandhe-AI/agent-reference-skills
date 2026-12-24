---
source: https://dev.meta.ai/docs/cookbook/subagent-fanout
---

# Subagent fanout

Fan one job out to parallel write-capable subagents, each in its own isolated git worktree, and steer or stop them from the lead session.

## Signature / Usage

Launch with worktree isolation enabled (the directory must be a git repository):

```bash
cd /path/to/your/repo         # must be a git repository
muse --subagent-worktree-isolation
```

Spawn one child per task:

```text
This repo (Bastion Breaker) is a brick-out x space-invaders game. World rule:
the player breaks bricks, but ENEMY lasers must NOT destroy bricks. There is a
bug where enemy lasers do destroy bricks (game/engine.py _resolve_laser). Fan
this work out to parallel subagents, each in its OWN isolated git worktree.
Spawn one write-capable subagent WITH worktree_isolation for EACH task:
(1) fix the enemy-laser-destroys-bricks bug, (2) add high-score persistence,
(3) make bricks multi-colored by row from assets/bricks/*.png, (4) add a
brick-shatter particle effect, (5) add a combo multiplier, (6) add a power-up
drop from a broken brick. Spawn all 6 now, then call subagent_status and show
me the full set.
```

Steer one child and stop another while they run:

```text
While they run, steer subagent-A: "After your loop, name the file
ENGINE_NOTES.md and add a 'World Rules' section." Then STOP subagent-B with
subagent_cancel, reason "descoping render notes". Then show subagent_status.
```

## Options / Props

| Tool | Type | Default | Description |
| --- | --- | --- | --- |
| `subagent_spawn` | — | — | Takes a `role`, an `objective`, and `worktree_isolation: true` for a write-capable child |
| `subagent_status` | — | — | Returns each child's state and task |
| `subagent_send_message` | — | — | Queues a message, or interrupts the child's current turn (the recipe's example output shows `Delivery mode: queue`) |
| `subagent_cancel` | — | — | Requests cooperative cancellation and records the reason |
| `subagent_wait` | — | — | Blocks up to a deadline; `subagent_read_result` reads a finished child |

## Notes

- Without `--subagent-worktree-isolation`, a spawn with `worktree_isolation: true` is rejected (`isolation_not_enabled_in_profile`). The runtime creates worktrees under `.muse/worktrees/` in detached-HEAD state from the parent's `HEAD`; this recipe states the concurrency limit as roughly `cores - 2`, clamped to 4-8, with extra spawns queued.
- A queued steer applies only on the child's next turn (use `interrupt` for a hard redirect), and `subagent_cancel` is cooperative: a child already writing its result may still finish. Use `/subagents` to see child state.
- These are Muse Code subagents with worktree isolation, separate from Claude Code subagents (anthropic-claude-code-extend), Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Source inconsistency: this recipe says a `worktree_isolation: true` spawn is rejected without `--subagent-worktree-isolation` and that concurrency scales as roughly `cores - 2`, clamped to 4-8, with extra spawns queued; the Muse Code reference (https://dev.meta.ai/docs/muse-code/extending#multi-agent, retrieved 2026-12-24) states that the flag is accepted only for compatibility and does not force isolation (it is selected per child), and that one agent tree runs eight agents at once by default, set with `agents.execution_capacity` from 1 through 64, and that a spawn attempted when the tree is full is rejected (an accepted child can still wait for a scheduler slot). Follow the reference for current behavior; see [Subagents](../references/extending/subagents.md).
- Source: https://dev.meta.ai/docs/cookbook/subagent-fanout (retrieved 2026-12-24)

## Related

- [Subagents](../references/extending/subagents.md)
- [Workflow requests](./workflow-requests.md)
- [Custom agents with --agents](./custom-agents-json.md)
