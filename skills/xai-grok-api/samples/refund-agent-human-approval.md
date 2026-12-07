---
source: https://docs.grok.com/cookbook/examples/refund-agent-human-approval
---

# Refund Agent with Human Approval

Cookbook support agent that stops before an irreversible function call, saves its state, and resumes the same run later with `previous_response_id`, exactly once.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/refund-agent-human-approval/typescript
npm install
npm run web
```

The terminal version runs the same flow, and every command is a new process:

```bash
npm start                               # sends Maya's email and stops at the approval
npm start -- approve --as "Dana Kim"    # approves it in a new process and finishes the run
npm start -- approve                    # nothing left to approve
```

The pending approval holds everything needed to continue (shown as in the source, where it is indented inside a list item):

```json
   {
     "id": "call-358bffbd-f436-43ec-8031-6a57f0ca0d93-2",
     "run": "run_ce2290f3",
     "response_id": "0ba8f3c0-ea96-9805-8bbb-01da7e9a74f7",
     "call_id": "call-358bffbd-f436-43ec-8031-6a57f0ca0d93-2",
     "arguments": { "order_id": "A1043", "amount": 48, "reason": "Glass pour-over coffee maker arrived cracked; full item price refunded within 30 days, no return required." },
     "status": "pending"
   }
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/refund-agent-human-approval/typescript` assumes you start there.
- The model gets four function tools: `lookup_order`, `check_refund_policy`, `issue_refund`, `send_customer_message`. When it calls `issue_refund`, the app does not run it: it saves a pending approval to `output/state.json` and the run stops.
- Each turn is a streamed `client.responses.create()` with `store: true` (the API keeps the response for 30 days; the SDK does not store unless asked). Later turns send only the function-call outputs with `previous_response_id` set to the response that made the calls.
- The API rejects `instructions` together with `previous_response_id`, so the system prompt goes in the first turn's input. `parallel_tool_calls: false` keeps each turn to one call. Every turn of a run shares one `prompt_cache_key`.
- The call ID is the idempotency key: `issueRefund()` returns the existing refund for a repeated key, so a double click or a crash after the refund does not refund twice. Saved call outputs are replayed instead of re-running calls.
- Reasoning effort is low; at the default effort the refund decision took 15 to 47 seconds instead of 2 to 9. The run cost about a cent.
- Function calling here is the xAI Grok API Responses-style `tools` array; it is not Claude Code or OpenAI Codex tooling.
- Source: https://docs.grok.com/cookbook/examples/refund-agent-human-approval (retrieved 2026-12-07)

## Related

- [Function calling](../references/tools/function-calling.md)
- [Conversation state](../references/text/conversation-state.md)
- [Multi-turn agentic state](../references/tools/multi-turn-agentic-state.md)
