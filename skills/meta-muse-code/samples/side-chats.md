---
source: https://dev.meta.ai/docs/cookbook/side-chats
---

# Side chats

Branch off the main thread with `/side` for a multi-turn conversation that never enters the main history.

## Signature / Usage

Create the sample project:

```bash
mkdir -p /tmp/sidechat_demo && cd /tmp/sidechat_demo
cat > widget.py <<'EOF'
"""Frobnicator widget: computes a stability score for a Quibbex reading."""

def stability_score(reading: float) -> float:
    """Return the Frobnicator stability score for a Quibbex sensor reading.

    The score is the reading scaled by the Wozzle constant (0.73) and clamped
    to the range [0.0, 1.0].
    """
    WOZZLE = 0.73
    scaled = reading * WOZZLE
    if scaled < 0.0:
        return 0.0
    if scaled > 1.0:
        return 1.0
    return scaled
EOF
cat > test_widget.py <<'EOF'
from widget import stability_score

def test_midrange():
    assert abs(stability_score(1.0) - 0.73) < 1e-9

def test_clamped_high():
    assert stability_score(5.0) == 1.0

def test_clamped_low():
    assert stability_score(-2.0) == 0.0
EOF
```

Start a long task on the main thread:

```bash
cd /tmp/sidechat_demo && muse --yolo
```

```text
Run this exact bash command and wait for it to finish: for i in $(seq 1 20);
do echo "build step $i/20"; sleep 3; done . This simulates a slow build. After
it completes, add a function batch_score(readings) to widget.py that returns a
stability score for each reading, then run pytest.
```

Ask on the side channel while it works, then follow up:

```text
/side While that build runs, quick side question: in widget.py what is the
Wozzle constant and what range does stability_score clamp to?
```

```text
Follow-up on this side channel: if I pass a reading of 2.0, what score comes
back and why?
```

After returning with Ctrl+C, check that the main thread never saw it:

```text
Back on the main thread. Did we discuss anything about the Wozzle constant or
a reading of 2.0 on this main conversation? Answer only from this main thread
history.
```

## Notes

- `/btw` is an alias of `/side`; both open the same side chat. The side chat reads the main thread as reference but never writes back, and the main run keeps going; Ctrl+C returns to the unchanged main transcript.
- Side chats are scoped to investigation: subagents and workflows are denied (`side chat cannot start subagents or workflows`) and mutation happens only when you ask.
- `/side` right after a new session can fail with `source session log is unavailable` until the main thread has a committed turn. 
- `--yolo` disables approval and the sandbox and trusts the workspace for the run; run it only inside an already-isolated container or VM that holds no real credentials, never on a workstation; limiting the run to a demo folder does not keep the agent away from other files or credentials on the host (see [Run without guardrails](../references/configuration/run-without-guardrails.md)).
- Source: https://dev.meta.ai/docs/cookbook/side-chats (retrieved 2026-12-24)

## Related

- [Slash commands](../references/usage/slash-commands.md)
- [Context control](../references/usage/context-control.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)
