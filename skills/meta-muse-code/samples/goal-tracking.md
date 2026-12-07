---
source: https://dev.meta.ai/docs/cookbook/goal-tracking
---

# Goal tracking

Pin an objective once with `/goal` so Muse Code keeps working toward it and audits completion against acceptance checks.

## Signature / Usage

Pin the objective at the start of the session, before the first prompt that does any work:

```bash
cd perigord_gateway
muse --yolo
```

```text
/goal Migrate the Perigord API gateway from the legacy Kestrel token scheme to the
Falcon request-signing scheme in SPEC.md. Done ONLY when all six checks in
test_falcon_acceptance.py pass.
```

The acceptance oracle the goal points at:

```bash
cd perigord_gateway
python3 -m pytest -q test_gateway.py            # 4 passed  — legacy Kestrel unit tests
python3 -m pytest -q test_falcon_acceptance.py  # 5 failed  — the migration target
```

## Notes

- A `Goal(…)` indicator in the status line tracks the objective. About every 10 model calls with no progress, a step probe queues a "Continue working toward the active session goal" note, and the completion audit gates `update_goal`.
- Name the oracle (a command or test) in the objective; otherwise the agent may call `update_goal` with `status: "complete"` while tests are still red. The recipe's text says "six checks" while its sample output shows `5 failed`; both are reproduced as stated.
- `--yolo` disables approval and the sandbox and trusts the workspace for the run; run it only inside an already-isolated container or VM that holds no real credentials, never on a workstation; limiting the run to a demo folder does not keep the agent away from other files or credentials on the host (see [Run without guardrails](../references/configuration/run-without-guardrails.md)). The sample project (`perigord_gateway/`) lives in the cookbook repository.
- Source: https://dev.meta.ai/docs/cookbook/goal-tracking (retrieved 2026-12-07)

## Related

- [Goals and loops](../references/usage/goals-and-loops.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)
- [Loop and cron](./loop-and-cron.md)
