---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/system
---

# System tools

System tools are built-in tools the agent can use for common tasks; they are not editable. As with other tools, provide agent instructions for when to use the tool and provide tool arguments. The tools are `customize_response` (voice agents only) and `end_session`.

## Signature / Usage

### customize_response: collect a phone number with DTMF

DTMF is explicitly enabled here, possibly overriding the agent application setting. Alternatively set `enable_dtmf` explicitly to `False`, or omit it and rely on agent application settings.

```text
make the tool call customize_response(content="Please type your phone number",
enable_dtmf=True,
dtmf_endpointing_timeout_modes='long')
```

### customize_response: collect an order number with DTMF

Adapted (not in the official docs): the prompt asks for an order number instead of the full credit card number, so the example does not collect card data.

```text
make the tool call customize_response(
content="Using your keypad, please enter your 8-digit order number, then press the pound key when you are finished.",
enable_dtmf=True,
dtmf_finish_digit='#',
dtmf_endpointing_timeout_modes='long')
```

### customize_response: read terms while not allowing barge-in

```text
make the tool call customize_response(
content="By proceeding, you agree to the terms and condition...",
disable_barge_in=True)
```

### end_session: finish the conversation

```text
If the user has no more questions execute the tool end_session(reason="success")
```

### end_session: escalate to a human

```text
If the user wants to talk to a human, execute the tool
end_session(reason="escalate_to_human", session_escalated=True)
```

### end_session: unsupported input language

Adapted (not in the official docs): `session_escalated=true` became `session_escalated=True`, as in the argument table and the other `end_session` example.

```text
If the user speaks a language that is not English or Spanish, escalate by
calling: end_session(
reason='Encountered an unsupported language, escalating to a human agent.',
session_escalated=True).
```

## Options / Props

### customize_response arguments

| Argument | Required/Optional | Description | Default |
|---|---|---|---|
| content | Required | The text content of the agent response. |   |
| enable_dtmf | Optional | Whether to enable keyboard input (DTMF). | Determined by agent application settings |
| dtmf_endpointing_timeout_modes | Optional | Rolling wait time after the last digit or end of playback before submitting keypad input: `"short"` (1 second), `"mid"` (3 seconds), or `"long"` (5 seconds). Resets to `"mid"` on each new turn. | `"mid"` |
| dtmf_finish_digit | Optional | The DTMF digit that immediately finishes DTMF collection, such as `"#"` or `"*"`. Passing an empty string falls back to `"#"`. | `"#"` |
| disable_barge_in | Optional | Disallow user barge-in when agent is speaking. | False |

### end_session arguments

| Argument | Required/Optional | Description | Default |
|---|---|---|---|
| reason | Required | The reason for ending the session. |   |
| session_escalated | Optional | Whether the session is escalated to a human agent. | False |
| params | Optional | Other parameters to pass to the end session handler. | None |

## Notes

- `customize_response` only applies to voice agents. It generates an agent voice response with granular control over parameters including disabled barge-in and DTMF parameters.
- `customize_response` doesn't support a `max_digits` parameter; unknown arguments are ignored without an error. DTMF digits pressed while `disable_barge_in=True` is active are dropped rather than buffered, and pressing only the finish digit returns that digit. To collect multi-digit keypad input reliably, pass `dtmf_endpointing_timeout_modes='long'` on both initial and retry turns.
- `end_session` ends the conversation to escalate to a human agent or to end the session when the user has no more requests. If the session ends because of a problem and the user had to be escalated, pass `True` for `session_escalated`; use `params` to forward data to the end session metadata of the final response.
- Adapted from the official docs: the source's heading is "collect a credit card number with DTMF" and its prompt is `content="Using your keypad, please enter your 16-digit credit card number, then press the pound key when you are finished."`; the page asks for an 8-digit order number instead. Collecting a full card number through an agent puts card data in the conversation; whether CX Agent Studio redacts DTMF input is not stated in the official docs.
- Adapted from the official docs: the last `end_session` example in the source writes `session_escalated=true` in lowercase while the argument table and the other examples use `True`; the page writes `True`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/system (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [tool.md](./tool.md)
- [python.md](./python.md)
