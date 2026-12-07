---
source: https://antigravity.google/docs/sdk/observability
---

# Token usage tracking (UsageMetadata)

The SDK reports token consumption through `UsageMetadata` (exported from both `google.antigravity` and `google.antigravity.types`) per turn, per session, and per trajectory.

## Signature / Usage

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig, UsageMetadata


async def main() -> None:
    turn_usages: list[UsageMetadata] = []

    async with Agent(LocalAgentConfig()) as agent:
        for prompt in [
            "List the Python modules in this directory.",
            "Delegate a quick summary of the largest module to a subagent.",
        ]:
            response = await agent.chat(prompt)
            await response.text()
            if response.usage_metadata is not None:
                turn_usages.append(response.usage_metadata)
                print(
                    f"Turn total={response.usage_metadata.total_token_count} "
                    f"(thoughts={response.usage_metadata.thoughts_token_count}, "
                    f"cached={response.usage_metadata.cached_content_token_count})"
                )

        # Session and per-trajectory breakdown (root + each subagent)
        print("Session total:", agent.conversation.total_usage.total_token_count)
        for traj_id, usage in agent.conversation.trajectory_usages.items():
            print(f"  trajectory {traj_id}: {usage.total_token_count} tokens")

    # UsageMetadata arithmetic: +, -, scalar *, and built-in sum()
    combined = sum(turn_usages, start=UsageMetadata())
    delta = turn_usages[1] - turn_usages[0] if len(turn_usages) == 2 else UsageMetadata()
    buffered_estimate = combined * 1.2
    print("Combined:", combined.total_token_count)
    print("Turn 2 - Turn 1:", delta.total_token_count)
    print("1.2x buffer:", buffered_estimate.total_token_count)


if __name__ == "__main__":
    asyncio.run(main())
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `prompt_token_count` | `int \| None` | Input tokens in the prompt (including any cached tokens). |
| `cached_content_token_count` | `int \| None` | Subset of `prompt_token_count` served from context cache. |
| `candidates_token_count` | `int \| None` | Generated output tokens, excluding thinking tokens. |
| `thoughts_token_count` | `int \| None` | Tokens consumed by internal model reasoning/thinking. |
| `total_token_count` | `int \| None` | Sum of prompt, candidate, and thought tokens. |
| `service_tier` | `ServiceTier \| None` | Effective inference tier (`STANDARD`, `PRIORITY`, or `FLEX`), useful for detecting priority-tier fallback to `STANDARD`. |

## Notes

- Granularities: per turn `response.usage_metadata` (accumulated across all model calls in that turn, snapshotted onto each `ChatResponse` and `WorkflowResult` when its stream completes); `agent.conversation.last_turn_usage` (most recent turn's delta, or `None` if zero tokens); cumulative session `agent.conversation.total_usage`; per trajectory `agent.conversation.trajectory_usages` (`dict[str, UsageMetadata]` mapping the root trajectory ID and each subagent trajectory ID).
- `Step.usage_metadata` is deprecated because a single model call can emit multiple steps.
- Fields are `None` when not reported and `0` when the model explicitly recorded zero tokens.
- `UsageMetadata` supports addition (`u1 + u2`), subtraction (`u2 - u1` and `0 - u1`), non-negative finite scalar multiplication (`u * 1.5` and `1.5 * u`, rounding counts), and `sum(items, start=UsageMetadata())` (or `sum(items)` when non-empty). Adding records with different non-`None` `service_tier` values defaults the merged tier to `ServiceTier.STANDARD`.
- To enforce limits proactively, configure `types.BudgetConfig`.
- Sample: `observability.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [budgets.md](./budgets.md)
- [conversation.md](./conversation.md)
- [opentelemetry.md](./opentelemetry.md)
