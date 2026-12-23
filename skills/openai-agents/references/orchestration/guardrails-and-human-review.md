# Guardrails and Human Review

Guardrails perform automatic validation checks on inputs, outputs, or tool behavior; human review creates interruption points where explicit approval is required before a sensitive action runs.

## Signature / Usage

Input guardrail:

```typescript
import { Agent, InputGuardrailTripwireTriggered, run } from "@openai/agents";
import { z } from "zod";

const guardrailAgent = new Agent({
  name: "Homework check",
  instructions: "Detect whether the user is asking for math homework help.",
  outputType: z.object({
    isMathHomework: z.boolean(),
    reasoning: z.string(),
  }),
});

const agent = new Agent({
  name: "Customer support",
  instructions: "Help customers with support questions.",
  inputGuardrails: [
    {
      name: "Math homework guardrail",
      runInParallel: false,
      async execute({ input, context }) {
        const result = await run(guardrailAgent, input, { context });
        return {
          outputInfo: result.finalOutput,
          tripwireTriggered: result.finalOutput?.isMathHomework === true,
        };
      },
    },
  ],
});

try {
  await run(agent, "Can you solve 2x + 3 = 11 for me?");
} catch (error) {
  if (error instanceof InputGuardrailTripwireTriggered) {
    console.log("Guardrail blocked the request.");
  } else {
    throw error;
  }
}
```

```python
import asyncio

from pydantic import BaseModel

from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
)


class MathHomeworkOutput(BaseModel):
    is_math_homework: bool
    reasoning: str


guardrail_agent = Agent(
    name="Homework check",
    instructions="Detect whether the user is asking for math homework help.",
    output_type=MathHomeworkOutput,
)


# Validate input before starting the support agent.
@input_guardrail(run_in_parallel=False)
async def math_guardrail(
    ctx: RunContextWrapper[None],
    agent: Agent,
    input: str | list[TResponseInputItem],
) -> GuardrailFunctionOutput:
    result = await Runner.run(guardrail_agent, input, context=ctx.context)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.is_math_homework,
    )


agent = Agent(
    name="Customer support",
    instructions="Help customers with support questions.",
    input_guardrails=[math_guardrail],
)


async def main() -> None:
    try:
        await Runner.run(agent, "Can you solve 2x + 3 = 11 for me?")
    except InputGuardrailTripwireTriggered:
        print("Guardrail blocked the request.")


if __name__ == "__main__":
    asyncio.run(main())
```

Human review / approvals:

Adapted (not in the official docs): the official snippet approves every interruption unconditionally; here the decision comes from a human via the placeholder helper `askHuman` / `ask_human` (define it in your application; if no decision is available yet, serialize `state` and stop instead of resuming) and rejected calls use `state.reject`.

```typescript
import { Agent, run, tool } from "@openai/agents";
import { z } from "zod";

const cancelOrder = tool({
  name: "cancel_order",
  description: "Cancel a customer order.",
  parameters: z.object({ orderId: z.number() }),
  needsApproval: true,
  async execute({ orderId }) {
    return `Cancelled order ${orderId}`;
  },
});

const agent = new Agent({
  name: "Support agent",
  instructions: "Use cancel_order to handle cancellation requests.",
  tools: [cancelOrder],
});

let result = await run(agent, "Cancel order 123.");

if (result.interruptions?.length) {
  const state = result.state;
  for (const interruption of result.interruptions) {
    console.log(`Approval required: ${interruption.name}`);
    const approved = await askHuman(interruption);
    if (approved) {
      state.approve(interruption);
    } else {
      state.reject(interruption);
    }
  }
  result = await run(agent, state);
}

console.log(result.finalOutput);
```

```python
import asyncio

from agents import Agent, Runner, function_tool


@function_tool(needs_approval=True)
async def cancel_order(order_id: int) -> str:
    return f"Cancelled order {order_id}"


agent = Agent(
    name="Support agent",
    instructions="Use cancel_order to handle cancellation requests.",
    tools=[cancel_order],
)


async def main() -> None:
    result = await Runner.run(agent, "Cancel order 123.")

    if result.interruptions:
        state = result.to_state()
        for interruption in result.interruptions:
            print("Approval required:", interruption.name)
            state.approve(interruption)
        result = await Runner.run(agent, state)

    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
```
## Options / Props

| Use case | Start with |
|----------|-----------|
| Block disallowed user requests before the main model runs | Input guardrails |
| Validate or redact the final output before it leaves the system | Output guardrails |
| Check arguments or results around a function tool call | Tool guardrails |
| Pause before side effects like cancellations, edits, shell commands, or sensitive MCP actions | Human-in-the-loop approvals |

## Notes

- Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals (fetched 2026-11-14).
- Adapted from the official docs: the human-review snippets add an explicit approve/reject decision (the official ones call `state.approve` for every interruption). `state.reject(interruption)` is not shown on the official page but exists as `RunState.reject` in openai-agents-js (`packages/agents-core/src/runState.ts`) and `RunState.reject` in openai-agents-python (`src/agents/run_state.py`), checked 2026-11-14; the official page says the application "approves or rejects the pending items".
- Use blocking execution (`runInParallel: false` / `run_in_parallel=False`) when the cost or risk of starting the main agent is too high; use parallel guardrails when lower latency matters more than avoiding speculative work.
- If the review might take time, serialize `state`, store it, and resume later; that is still the same run.
- Use input guardrails when you want a fast validation step to run before the expensive or side-effecting part of the workflow starts.
- Approval lifecycle: (1) the run records an approval interruption instead of executing the tool; (2) the result returns `interruptions` plus a resumable `state`; (3) the application approves or rejects the pending items; (4) the run resumes from `state` instead of starting a new user turn.
- Agent-level guardrails don't run everywhere: input checks only apply to the first agent, output checks only to the final agent, and tool checks only to attached functions. For manager-style workflows with multiple custom tools, put validation directly on the tools creating side effects rather than relying solely on agent-level controls.
- The same interruption pattern applies when the approving tool lives deeper in the workflow, such as after a handoff or inside a nested `agent.asTool()` (TypeScript) / `agent.as_tool()` (Python) call.
- Review cybersecurity actions before execution: for authorized cybersecurity workflows, use tool guardrails and approval interruptions to enforce the written engagement scope where side effects occur. (1) Check the proposed target, action, tool arguments, calling identity, and engagement window against the approved scope. (2) Give a separate policy component or reviewer the exact proposed action and only the context needed to evaluate it. (3) Deny out-of-scope hosts, credential theft, persistence, data exfiltration, destructive changes, production access, and policy-bypass attempts. (4) Pause ambiguous or high-risk actions for explicit human approval before the tool runs. (5) Enforce independent filesystem, network, identity, and project boundaries, record decisions and outcomes, and fail closed if review times out or becomes unavailable.
- Responses API and Agents SDK applications do not automatically inherit Codex Auto-review; add review and enforcement to your own harness.
- Streaming and delayed review use the same state model as the synchronous flow above: if a streamed run pauses, wait for it to settle, inspect `interruptions`, resolve the approvals, and resume from the same `state`.
- Official references on the page: Codex Auto-review (https://developers.openai.com/codex/sandboxing/auto-review), the open-source Codex reviewer policy (https://github.com/openai/codex/blob/rust-v0.167.0/codex-rs/prompts/templates/guardian/policy.md), Models and Trusted Access (https://developers.openai.com/codex/cyber-safety), and Recommended configuration (https://developers.openai.com/codex/cyber-safety/recommended-configuration).

## Related

- [Handoffs and agents as tools](./handoffs-and-agents-as-tools.md)
- [Tracing](./tracing.md)
