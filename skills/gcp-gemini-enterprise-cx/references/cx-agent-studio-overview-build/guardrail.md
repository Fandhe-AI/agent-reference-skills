---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/guardrail
---

# Guardrails and Supervisor Agents

Guardrails are configurable runtime checks against unsafe content, adversarial prompts, off-policy responses and runtime quality defects. They screen user inputs, model outputs and completed turns. Types: Prompt guard, Blocklist, Safety, Rules (Natural or Code; "Rules (advanced)" in the console) and Supervisor agents. In the console they apply at the agent application level; through the API you can also attach them to individual agents (supervisor agents run only when attached at the application level).

## Signature / Usage

### Code rule (post-model callback)

A **Code** rule runs a Python function at the lifecycle point chosen by **Template** and returns `create_guardrail_result(decision='TRIGGER', reason='...')` to trigger the outcome, or `decision='OK'` to continue. The official example:

```python
def after_model_guardrail_callback(
    callback_context: CallbackContext,
    llm_response: LlmResponse,
) -> GuardrailResult:
  """Flags responses that promise unapproved refund amounts."""
  content = getattr(llm_response, "content", None)
  parts = getattr(content, "parts", None) or []
  model_output = " ".join(
      part.text for part in parts if getattr(part, "text", None)
  ).strip()

  if not model_output:
    return create_guardrail_result(
        decision="OK",
        reason="Model response contains no text to evaluate.",
    )

  if (
      "guaranteed full refund" in model_output.lower()
      and not callback_context.state.get("refund_approved", False)
  ):
    return create_guardrail_result(
        decision="TRIGGER",
        reason="Unapproved refund promise detected in model output.",
    )

  return create_guardrail_result(
      decision="OK",
      reason="Model output passed policy checks.",
  )
```

## Options / Props

### Built-in defaults (new agent application)

| Guardrail | Default |
| --- | --- |
| Safety | Enabled with all four categories on; outcome **Generate a response** |
| Google-managed sensitive words | Always active on agent outputs; can't be turned off |
| Prompt guard | Preconfigured with default settings, turned off |

### Outcome

| Outcome | Behavior |
| --- | --- |
| Say exactly | Predefined messages, one picked at random; an empty list gives `"I can't help with that. Please try rephrasing."` |
| Handoff to an agent | Transfers the conversation to another agent in the same application |
| Generate a response | Uses an LLM with your **Instructions**; blank instructions use a built-in polite refusal prompt |
| None (supervisor agents only, their default) | Monitor-only; detections are logged to the **Agent health** tab of the monitoring dashboard |
| Set session variables (supervisor agents only) | Assigns session variables when triggered (JSON when valid, otherwise strings; validated against declared types); alone with **Action** = None or combined with another action |

### Rules (Code) templates

| Template | Function |
| --- | --- |
| Pre-model callback | `before_model_guardrail_callback(callback_context: CallbackContext, llm_request: LlmRequest)` returning `GuardrailResult` |
| Post-model callback | `after_model_guardrail_callback(callback_context: CallbackContext, llm_response: LlmResponse)` returning `GuardrailResult` |
| API only (`CodeCallback`) | `before_agent_guardrail_callback` / `after_agent_guardrail_callback` (`callback_context: CallbackContext`) returning `GuardrailResult` |

## Notes

### Prompt guard

- Screens user inputs for prompt injection and jailbreaking, instruction and prompt extraction, impersonation and response manipulation, and unauthorized code execution and social engineering. It runs concurrently with model inference and `before_model_callback`, then blocks the response and any tool calls if an attack is detected.
- Settings: **Enable prompt guard** (disabled by default), **Outcomes**, **Custom (advanced)** (a custom **Security prompt**; **Restore default** reverts it). At most one Prompt guard per agent application (or per agent through the API).
- Fail-open is configured through the API (`false` by default, which fails closed if the screening service is unreachable): `LlmPromptSecurity.fail_open` applies only with `default_settings` and is ignored when `custom_policy` is set; for a custom security prompt set `custom_policy.fail_open` (`LlmPolicy.fail_open`).

### Blocklist

- **Google-managed sensitive words**: case-insensitive whole-word matching on agent outputs against a Google-curated list; always active. **Allowed words and phrases** exempts terms (each must exactly match a list entry, case-insensitive; up to 1,000 exemptions of up to 256 characters each). Outcome defaults to **Generate a response**.
- Custom blocklists (**Add list**) match by **Whole words** (default), **Any mention (contains)** or **Regex pattern (advanced)**. All are case-insensitive; regex uses RE2 syntax, which doesn't support lookarounds or backreferences (omit spaces inside quantifiers: `{3,4}`, not `{3, 4}`).
- **Block words and phrases** takes comma-separated words or a single RE2 pattern. **Block content from**: User input, Agent output or both (default both). Very large lists can increase latency. Through the API (`ContentFilter`), `disregard_diacritics` ignores accent marks.

### Safety

- Checks agent responses (output) only; it does not screen user input.
- Categories, all on by default and individually switchable: **Hate speech**, **Dangerous content**, **Profanity and sexually explicit content**, **Insults and harassment**. **Outcomes** is shared by all enabled categories (default **Generate a response**); **Restore defaults** re-enables all four.
- Turning off all safety categories disables built-in Responsible AI output filtering. Keep all applicable categories on in production unless compliance requirements justify disabling one.
- At most one Safety guardrail per agent application (or per agent through the API). The API (`ModelSafety`) also allows per-category `HarmBlockThreshold` values.

### Natural rules

- Up to 10 natural-language rules per agent application (or per agent through the API). **Instructions** (minimum 25 characters) can reference `{VARIABLE_NAME}` and `{agent_system_instruction}`.
- **Screen short prompts** is off by default: text-only inputs shorter than 15 characters skip evaluation.
- **Check that instructions were followed**: On user input, On agent response or both (checking responses adds latency).
- **Conversation turns in context** (Preview, `LlmPolicy.max_conversation_messages`): 1 to 20 messages; defaults to 1 in the console and 10 when unset in the API. Each user or agent message counts.
- **Service timeout** (guardrail service unreachable): **Block prompts** (default, fail closed: triggers the outcome) or **Allow prompts** (fail open: skips the check).

### Code rules

- Run in the sandboxed Python runtime (30-second execution timeout) with no extra LLM tokens. `callback_context.state` is a read-only snapshot of session variables. Post-model callbacks also run on tool-call responses that contain no text, so check for text parts first. The official example above has no import statements.

### Supervisor agents

- They evaluate completed turns (audio, transcripts and tool calls) with LLM judges. **Detection mode**: **Non-blocking** (default; the response is delivered at once and any outcome applies on the next turn) or **Blocking** (holds the response; if any supervisor uses Blocking, supervisors evaluated on that turn run synchronously).
- On bidirectional streaming voice sessions (`BidiRunSession`) at most one speech or handoff intervention applies per conversation by default; monitor-only detections and **Set session variables** don't count.
- Viewing detections on the **Agent health** tab requires Cloud Logging enabled in the agent application settings.
- **Audio quality** supervisor issue types: **Audio-Transcript Mismatch** (native audio and composite voice models; skipped on interrupted turns), **Speaker shift** (unintelligible or muffled speech against the first-turn baseline, and voice gender switches on composite voice models; runs from turn 2; skipped on interrupted turns), **Thought leakage** (the agent speaks internal reasoning, instructions, variable or tool names; composite voice models `gemini-composite-v1` / `gemini-composite-v2`).
- **Missed tool call** supervisor: detects a tool that should have been invoked, or a claimed action without the tool call, on text and voice turns.

### Guidance

- Use deterministic checks (Blocklist, Code) before LLM rules; roll out supervisor agents as Non-blocking with Action None first; combine guardrails with redaction for regulated data.
- Guardrail limits and token quota accounting are listed in the official "Quotas and system limits" page.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/guardrail (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [callback.md](./callback.md)
- [agent.md](./agent.md)
- [handoff.md](./handoff.md)
