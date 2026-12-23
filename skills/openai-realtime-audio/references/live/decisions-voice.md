# Connect voice to Decisions

Use the native Decisions API integration in GPT-Live to make low-latency decisions while the user is still speaking, either by letting Live delegate to Decisions (`session.delegation`) or by reacting to transcript deltas (`session.triggers`).

## Signature / Usage

Native delegation (the guide's cabin-assistant example), placed under `session` in the WebRTC session request (alongside `transport`):

```json
{
  "model": "gpt-live-1.1",
  "instructions": "Delegate the driver’s whole request, including cabin controls, navigation, and local search. Wait for the app to report what happened, then tell the driver in natural language.",
  "delegation": {
    "type": "decisions",
    "decisions": {
      "model": "gpt-6-luna",
      "questions": [
        {
          "type": "choice",
          "name": "cabin_temperature",
          "instructions": "Choose temperature_up if the driver feels cold or wants more heat, temperature_down if they feel hot or want to cool down, or none if the request is unrelated.",
          "choices": [
            { "value": "temperature_up" },
            { "value": "temperature_down" },
            { "value": "none" }
          ]
        },
        {
          "type": "choice",
          "name": "windshield_defogger",
          "instructions": "Choose on if the driver reports a foggy windshield or asks to defog it, off if they say the glass is clear now or ask to turn the defogger off, or none if the request is unrelated.",
          "choices": [
            { "value": "on" },
            { "value": "off" },
            { "value": "none" }
          ]
        },
        {
          "type": "choice",
          "name": "needs_response",
          "instructions": "Choose yes if any part of the request goes beyond these cabin controls, such as getting directions or finding restaurants. Otherwise choose no.",
          "choices": [{ "value": "yes" }, { "value": "no" }]
        }
      ]
    }
  }
}
```

Add context for Decisions after `session.started` (wait for `decision.item.created`):

```json
{
  "type": "decision.item.create",
  "event_id": "evt_cabin_after_temperature_up_1",
  "item": {
    "type": "message",
    "role": "user",
    "content": [
      {
        "type": "input_text",
        "text": "Use the latest cabin state snapshot as the current state. Cabin temperature is set to 22 °C in automatic mode. Windshield defogger is off."
      }
    ]
  }
}
```

Transcript trigger (added to `session.triggers`):

```json
{
  "type": "decisions",
  "event_type": "session.input_transcript.delta",
  "decisions": {
    "questions": [
      {
        "type": "choice",
        "name": "expression",
        "instructions": "Choose your expression as you listen to the person's latest words.",
        "choices": [
          { "value": "neutral" },
          { "value": "happy" },
          { "value": "sad" },
          { "value": "concerned" }
        ]
      },
      {
        "type": "choice",
        "name": "intensity",
        "instructions": "Choose how strongly to show that expression.",
        "choices": [
          { "value": "low" },
          { "value": "medium" },
          { "value": "high" }
        ]
      },
      {
        "type": "choice",
        "name": "gesture",
        "instructions": "Choose a gesture that fits what you just heard.",
        "choices": [
          { "value": "none" },
          { "value": "nod" },
          { "value": "shake" },
          { "value": "lean" }
        ]
      }
    ]
  }
}
```

Trigger result:

```json
{
  "type": "decision.event",
  "delegation_id": null,
  "trigger_id": "trg_listening_1",
  "source_event_type": "session.input_transcript.delta",
  "source_event_id": "evt_input_42",
  "event": {
    "type": "decision.completed",
    "decision": {
      "answers": [
        { "type": "choice", "name": "expression", "choice": "happy" },
        { "type": "choice", "name": "intensity", "choice": "medium" },
        { "type": "choice", "name": "gesture", "choice": "nod" }
      ]
    }
  }
}
```

## Options / Props

| Event / field | Description |
|---------------|-------------|
| `session.delegation.type: "decisions"` | Native delegation; Live calls Decisions directly (fixed for the session) |
| `delegation.decisions.model` | Decisions model; the example uses `gpt-6-luna` |
| `delegation.decisions.questions[]` | `type: "choice"`, `name`, `instructions`, `choices[].value`; one request answers all questions independently |
| `session.triggers[]` | `type: "decisions"`, `event_type` (`session.input_transcript.delta` or `session.output_transcript.delta`), `decisions.questions`; Live supplies the model and trigger ID |
| `decision.item.create` / `decision.item.created` | Add context item; keep the returned `item.id` |
| `decision.item.delete` / `decision.item.deleted` | Remove old state before adding the new state |
| `decision.event` | Result; fields `delegation_id`, `trigger_id`, `source_event_type`, `source_event_id`, `event.type` `decision.completed`, `event.decision.answers` |
| `session.update` / `session.updated` | Change questions mid-session; wait for `session.updated` before adding a decision item |

## Notes

- The delegation example keeps `gpt-live-1.1`, as the official guide does (`.md` twin retrieved 2026-12-23).
- The Decisions API is generally available (changelog, Oct 22, 2026); `gpt-6-luna` is currently the only supported model. Requires `api.decisions.write` permission; the Responses call in the example needs `api.responses.write`. No Decisions-specific alpha header is needed.
- Native delegation skips the round trip through your app; with custom (client) delegation, Live notifies your app, which then calls Decisions.
- Save `delegation.id` from `session.delegation.created`; on the `decision.event` with that `delegation_id`, read `event.decision.answers` by question name. An answer of `none` is a no-op for that action. Report results with `session.commentary.append` and the delegation ID.
- If you filter WebRTC events, allow both `session.delegation.created` and `decision.event`; for triggers also allow the matching transcript event (Live only delivers a trigger result when its source transcript event is allowed).
- Transcript triggers run independently of delegation. Match `source_event_id` to the transcript delta; Live can combine pending deltas and results can arrive out of order, so apply the newest relevant result per direction and drive mouth movement from the audio.
- Example Responses explanation request in the guide uses model `gpt-6.2-sol` against `https://api.openai.com/v1/responses`.
- Source: https://developers.openai.com/api/docs/guides/decisions-voice (examples re-fetched 2026-12-23)
- Source: https://developers.openai.com/api/docs/guides/decisions (general availability, fetched 2026-12-23)

## Related

- [Overview](./overview.md)
- [Delegation](./delegation.md)
- [Sessions](./sessions.md)
- [Events](./events.md)
