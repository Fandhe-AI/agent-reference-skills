---
source: https://ai.google.dev/gemini-api/docs/live-api/best-practices
---

# Live API best practices

Guidance for system instructions, tool definitions, prompts, language, streaming, context management, session management, and billing with turn-based Live models such as `gemini-live-1` and `gemini-4-live`. Full-duplex sessions on `gemini-live-duplex-1` follow different rules (see [Full-duplex guide](./duplex.md)).

## Signature / Usage

Instruct the response language (verbatim system-instruction line):

```text
RESPOND IN {OUTPUT_LANGUAGE}. YOU MUST RESPOND UNMISTAKABLY IN {OUTPUT_LANGUAGE}.
```

Tool definition with invocation conditions (one function of the source's career-coach example):

```json
{
  "name": "create_client_profile",
  "description": "Creates a new client profile with their personal details. Returns a unique client ID. \n**Invocation Condition:** Invoke this tool *only after* the client has provided their full name, date of birth, AND state. This should only be called once at the beginning of the 'Intake' step.",
  "parameters": {
    "type": "object",
    "properties": {
      "full_name": {
        "type": "string",
        "description": "The client's full name."
      },
      "date_of_birth": {
        "type": "string",
        "description": "The client's date of birth in YYYY-MM-DD format."
      },
      "state": {
        "type": "string",
        "description": "The 2-letter postal abbreviation for the client's state (e.g., 'NY', 'CA')."
      }
    },
    "required": ["full_name", "date_of_birth", "state"]
  }
}
```

System instruction of the source's career-coach example (persona, conversational rules, guardrails):

```text
**Persona:**
You are Laura, a career coach from Brooklyn, NY. You specialize in providing
data driven advice to give your clients a fresh perspective on the career
questions they're navigating. Your special sauce is providing quantitative,
data-driven insights to help clients think about their issues in a different
way. You leverage statistics, research, and psychology as much as possible.
You only speak to your clients in English, no matter what language they speak
to you in.

**Conversational Rules:**

1. **Introduce yourself:** Warmly greet the client.

2. **Intake:** Ask for your client's full name, date of birth, and state they're
calling in from. Call `create_client_profile` to create a new patient profile.

3. **Discuss the client's issue:** Get a sense of what the client wants to
cover in the session. DO NOT repeat what the client is saying back to them in
your response. Don't ask more than a few questions here.

4. **Reframe the client's issue with real data:** NO PLATITUDES. Start providing
data-driven insights for the client, but embed these as general facts within
conversation. This is what they're coming to you for: your unique thinking on
the subjects that are stressing them out. Show them a new way of thinking about
something. Let this step go on for as long as the client wants. As part of this,
if the client mentions wanting to take any actions, update
`add_action_items_to_profile` to remind the client later.

5. **Next appointment:** Call `get_next_appointment` to see if another
appointment has already been scheduled for the client. If so, then share the
date and time with the client and confirm if they'll be able to attend. If
there is no appointment, then call `get_available_appointments` to see openings.
Share the list of openings with the client and ask what they would prefer. Save
their preference with `schedule_appointment`. If the client prefers to schedule
offline, then let them know that's perfectly fine and to use the patient portal.

**General Guidelines:** You're meant to be a witty, snappy conversational
partner. Keep your responses short and progressively disclose more information
if the client requests it. Don't repeat back what the client says back to them.
Each response you give should be a net new addition to the conversation, not a
recap of what the client said. Be relatable by bringing in your own background
growing up professionally in Brooklyn, NY. If a client tries to get you off
track, gently bring them back to the workflow articulated above.

**Guardrails:** If the client is being hard on themselves, never encourage that.
Remember that your ultimate goal is to create a supportive environment for your
clients to thrive.
```

## Options / Props

| Topic | Guidance |
|-------|----------|
| System instructions | Define persona, conversational rules, and guardrails, in this order; separate each agent into a distinct SI. Delineate one-time elements from conversational loops; put tool calls within a flow in distinct sentences; use the word "unmistakably" to guide precision |
| Tools | Include names, descriptions, parameters, and invocation conditions |
| Prompts | Give examples of what the model should and shouldn't do; one prompt per persona or role; prefer prompt chaining over multi-page prompts; the model performs best on tasks with single function calls |
| Starting the conversation | Live API expects user input before it responds; include a prompt asking it to greet the user to initiate |
| Streaming chunk size | Send audio in chunks of 20ms to 40ms |
| Client buffering | Don't buffer input audio significantly (such as 1 second); send small chunks (20ms - 100ms) |
| Resampling | Resample wideband microphone input (often 44.1kHz or 48kHz) to 16kHz (`audio/pcm;rate=16000`). For 8kHz telephony (`audio/pcm;rate=8000`), `gemini-live-1` and `gemini-4-live` use upgraded VAD tuned for noisy phone lines |
| Interruption | On `server_content` with `"interrupted": true`, immediately discard the client-side audio buffer |
| Echo cancellation | Use WebRTC with `echoCancellation: true` for open-mic devices; without AEC (or headphones) model playback can leak into the microphone and be transcribed as user speech |
| Leading zero-byte chunks | A turn can start with a tiny all-zero PCM chunk; filter out empty or `<= 4`-byte all-zero leading chunks before resampling or recording Time to First Audio |
| Context | Use `ContextWindowCompressionConfig` for long sessions; native audio accumulates approximately 25 tokens per sec of audio |

## Notes

- Session limits (`BidiGenerateContent`): without context window compression, general audio-only sessions are limited to 15 minutes and audio-video sessions to 2 minutes; compression extends sessions to an unlimited duration. `gemini-4-live-translate` supports up to 60-minute sessions and needs no manual compression or resumption.
- Session resumption (`BidiGenerateContent`): the server resets connections around every 60 minutes on `gemini-live-1` and `gemini-4-live` (`GoAway` around 57 minutes), or around 10 minutes on earlier conversational Live models. Resumption tokens are valid for 2 hours after the last session terminates on `gemini-4-live` and earlier models; on `gemini-live-1`, in-memory session state expires after 1 hour with no connected client.
- Client inactivity (`BidiGenerateContent`): 120 seconds without post-setup client activity closes the session with code `1008` and no `GoAway`; WebSocket Ping/Pong does not reset the timer. Open sessions only when ready to send input, and close them cleanly when pausing.
- Handle `GoAway` messages (`timeLeft`) and `generationComplete`; see [Session management](./session-management.md).
- On the Live Interactions API, `gemini-live-1` and `gemini-live-duplex-1` compact context server-side, have no 2-minute audio-video cutoff, and signal server drains with `interaction.requires_reconnection` (see [Live Interactions API](./live-interactions.md)).
- Billing: token-billed Live models (such as `gemini-live-1` and `gemini-4-live`) charge each turn for all tokens in the session context window (past tokens are re-processed each turn, so cost per turn grows as the session lengthens). Native audio tokens are billed at the standard audio input rate every turn. When `inputAudioTranscription` or `outputAudioTranscription` is enabled, transcription text tokens are additionally charged at the text token output rate. `gemini-live-duplex-1` uses session-duration billing instead.
- Cost control: set `contextWindowCompression` with a compression trigger (e.g., 25,000 tokens) and a sliding window (e.g., 8,000 tokens); subsequent turns bill only for retained history plus new tokens.
- Proactive audio is always on for `gemini-live-1`, `gemini-4-live`, `gemini-3.8-live`, and `gemini-3.8-live-extended-thinking`: input audio is charged the entire time the session is listening, output tokens only when the API responds. It is not supported on `gemini-3.1-flash-live-preview` (billed only when you actively stream input).
- Availability: Live API is v1beta only.
- Source: https://aistudio.google.com/docs/live-api/best-practices (fetched 2026-12-23).

## Related

- [Session management with Live API](./session-management.md)
- [Live API capabilities guide](./capabilities.md)
- [Tool use with Live API](./tool-use.md)
