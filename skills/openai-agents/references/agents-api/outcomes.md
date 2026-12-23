# Outcomes

An outcome defines what success looks like for a session: after the main agent completes a turn successfully, a separate evaluator checks the work against your criteria, and the agent revises while evaluations remain.

## Signature / Usage

Send `agent.session.input.set_outcome` in `events` when creating the session:

```python
from openai import OpenAI

client = OpenAI()
sessions = client.beta.agents.sessions
max_iterations = 2

stream = sessions.create(
    agent={"model": "gpt-6-astra"},
    environment={"type": "openai_hosted"},
    input=(
        "Write /workspace/outputs/pi.py to compute pi from scratch "
        "and print it to 20 decimal places. Run the script and save "
        "its output to /workspace/outputs/pi.txt."
    ),
    events=[
        {
            "type": "agent.session.input.set_outcome",
            "outcome": {
                "model": "gpt-6-astra",
                "input": (
                    "Read pi.py and pi.txt in /workspace/outputs/. Check that "
                    "pi.txt contains only 3.14159265358979323846 and pi.py "
                    "computes pi without hardcoding the answer or using a "
                    "precomputed value like math.pi."
                ),
                "max_iterations": max_iterations,
            },
        }
    ],
    stream=True,
)
```

Read the verdict (the evaluator reports after the turn ends, so keep reading the stream):

```python
outcome_id = None
with stream:
    for event in stream:
        if event.type == "agent.session.outcome.set":
            session_id, outcome_id = event.session_id, event.outcome_id
            print("Session and outcome:", session_id, outcome_id)
        elif event.type == "agent.session.turn.completed":
            turn_id = event.turn_id
            print("Turn:", turn_id)
        elif event.type == "agent.session.outcome.evaluation.completed":
            evaluation = event.evaluation
            if evaluation.outcome_id != outcome_id:
                continue
            print(evaluation.turn_id, evaluation.verdict, evaluation.feedback or "")
            if evaluation.verdict == "pass" or evaluation.iteration >= max_iterations:
                turn_id = evaluation.turn_id
                break
        elif event.type in (
            "agent.session.outcome.evaluation.failed",
            "agent.session.outcome.evaluation.interrupted",
            "agent.session.turn.failed",
            "agent.session.turn.cancelled",
            "agent.session.failed",
        ):
            raise RuntimeError(event.type)
    else:
        raise RuntimeError("Stream closed before the final verdict")
```

Retrieve a saved evaluation:

```python
evaluations = sessions.outcome_evaluations
for item in evaluations.list(outcome_id, session_id=session_id):
    if item.turn_id != turn_id:
        continue
    check = evaluations.retrieve(item.id, session_id=session_id, outcome_id=outcome_id)
    if check.status == "completed":
        print(check.turn_id, check.verdict, check.feedback or "")
    else:
        print(check.status)
    break
else:
    print("No evaluation found for this turn")
```

Clear the outcome before starting an unrelated task:

```python
sessions.events.create(
    session_id,
    events=[{"type": "agent.session.input.clear_outcome"}],
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `outcome.input` | string | What the evaluator reviews, what evidence to use, and when to request a revision |
| `outcome.model` | string | Model for the evaluator |
| `outcome.max_iterations` | integer `1`-`10` | Completed evaluations, including the first check; `1` gives feedback only, `2` allows one revision and a second check |
| `agent.session.outcome.set` | event | Carries the session ID and `outcome_id` |
| `agent.session.outcome.evaluation.completed` | event | `evaluation` with `outcome_id`, `turn_id`, `iteration`, `status`, `verdict`, `feedback` |
| `agent.session.outcome.evaluation.failed` / `.interrupted` | event | The evaluation did not produce a verdict |

## Notes

- The evaluator can read files in the shared workspace but cannot see the agent's conversation. Put the facts to verify in `outcome.input` or point to source files.
- Use outcomes for checks that require judgment; a test can verify what a script prints, an evaluator can also review how it computes the result.
- Each attempt has its own turn ID.
- Evaluation status `queued` or `in_progress`: retrieve it again later by ID. Read `verdict` only when `status` is `completed`.
- A session can have one active outcome. A `pass` stops revisions but leaves the outcome in place; later turns use any `remaining_iterations`.
- Sending `set_outcome` again replaces the outcome (new ID, limit reset). Clearing or replacing an outcome interrupts a pending evaluation without canceling the agent's current turn.
- To review actions before they run, use automatic review instead.
- Source: https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes (fetched 2026-12-23).

## Related

- [Run and Continue Sessions](./sessions.md)
- [Events and Items](./session-events.md)
- [Automatic review](./approvals.md)
