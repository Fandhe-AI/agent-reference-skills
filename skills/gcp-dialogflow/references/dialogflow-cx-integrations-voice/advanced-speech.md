---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/advanced-speech
---

# Dialogflow CX Advanced Speech Settings

Advanced speech settings (Agent settings > Speech and IVR > Speech-to-Text > Advanced speech settings) tune model selection, end-of-speech detection, timeouts, barge-in, audio export, streaming text-to-speech and DTMF. They are only supported by telephony integrations. This page also summarizes the voice agent design best practices.

## Signature / Usage

Settings are available at agent level (whole agent), flow level (overrides agent), page level (overrides flow and agent) and fulfillment level (overrides page, flow and agent); a subset is available at each level, and playbooks and playbook handler fulfillments have their own (see the table). To configure them at a lower level, first turn on **Enable advanced speech settings** in the agent settings. Timeout-based end of speech sensitivity itself can then be enabled at a lower level without first enabling it at the agent level.

Several settings refer to bidirectional streaming sessions (`BidiStreamingAnalyzeContent`). The following excerpt from the Agent Assist bidirectional streaming sample sends the session's audio configuration in the first request and then the audio chunks; it uses names defined elsewhere in that sample (`dialogflow_v2beta1`, `SAMPLE_RATE`, `audio_request_iterator`, `time`):

```python
def request_iterator(participant : dialogflow_v2beta1.Participant, audios):
    """Iterate the request for bidi streaming analyze content
    """

    yield dialogflow_v2beta1.BidiStreamingAnalyzeContentRequest(
        config={
            "participant": participant.name,
            "voice_session_config": {
                "input_audio_encoding": dialogflow_v2beta1.AudioEncoding.AUDIO_ENCODING_LINEAR_16,
                "input_audio_sample_rate_hertz": SAMPLE_RATE,
            },
        }
    )
    print(f"participant {participant}")

    for i in range(0, len(audios)):
      audios_array = audio_request_iterator(audios[i])
      for chunk in audios_array:
        if not chunk:
            break
        yield dialogflow_v2beta1.BidiStreamingAnalyzeContentRequest(
        input={
            "audio":chunk
            },
        )
        time.sleep(0.1)
    time.sleep(0.1)
```

## Options / Props

### Settings availability by level

| Setting | Agent | Playbook | Flow | Page | Fulfillment |
|---|---|---|---|---|---|
| Model selection (Speech-to-Text) | ✔ | ✔ | ✔ | ✔ | Playbook handlers |
| End of speech sensitivity | ✔ | ✔ | ✔ | ✔ | Playbook handlers |
| Advanced timeout-based end of speech sensitivity | ✔ | ✔ | ✔ | ✔ | Playbook handlers |
| Enable smart endpointing | ✔ |   |   |   |   |
| No speech timeout | ✔ | ✔ | ✔ | ✔ | Playbook handlers |
| Barge-in | ✔ |   | ✔ |   | ✔ |
| Allow cancellation of partial response playback |   |   |   |   | ✔ |
| Audio export bucket | ✔ |   | ✔ |   |   |
| DTMF | ✔ | ✔ | ✔ | ✔ | Playbook handlers |

## Notes

### Setting details

- End of speech sensitivity: 0 (low sensitivity, less likely to end speech) to 100 (high sensitivity, more likely to end speech). By default it only supports the `phone_call` speech model for the `en-US` language tag unless advanced timeout-based sensitivity is enabled.
- Advanced timeout-based end of speech sensitivity (`use_timeout_based_endpointing`, `useTimeoutBasedEndpointing` in REST): can be enabled independently at the agent, playbook, flow, page, parameter (API) and playbook handler fulfillment levels, without enabling it at the agent level first; disabled by default. When enabled, the sensitivity value sets a relative audio silence timeout and works for all Dialogflow-supported languages and models (lower values can add a multi-second post-speech wait); when disabled, the Speech-to-Text ML model uses the sensitivity value to detect the end of speech. Setting it to `false` in the API does not disable an inherited agent-level setting; clear the checkbox at the lower level in the console. On customized lower-level resources that configure only short-form models (such as `telephony_short` or `latest_short`), the cleared checkbox stays disabled until a default or long-form model is chosen for at least one language.
- Enable smart endpointing: agent level only; `en-US` language tag only; disabled by default. It is a legacy option that appears in the console only on agents where it is already enabled, so that you can disable it; for a specific parameter, configure Smart endpointing in the parameter's form. It applies agent-wide on `Sessions.streamingDetectIntent` and virtual-agent `Participants.streamingAnalyzeContent` streams when `InputAudioConfig.singleUtterance` is `true`, works with supported Speech-to-Text V1 streaming models (not V2 `chirp_3`), and doesn't apply to `Participants.bidiStreamingAnalyzeContent`. On open-ended prompts it can cut off hesitant callers early, especially with a high end of speech sensitivity such as `85`.
- Model remapping: smart endpointing remaps `telephony_short` to `telephony` and `latest_short` to `latest_long`; other models keep their configured name. If you clear both smart endpointing and timeout-based sensitivity, the mapping depends on `InputAudioConfig.singleUtterance`: virtual-agent `Participants.bidiStreamingAnalyzeContent` streams and streams where it is `true` map `telephony` to `telephony_short` and `latest_long` to `latest_short`; when it is `false` (the default for `Sessions.streamingDetectIntent` and `Participants.streamingAnalyzeContent`), streams keep the long models and remap the short ones to them.
- To avoid early cutoffs on opening prompts, choose one: (1) to keep `telephony_short` or `latest_short`, clear both smart endpointing and timeout-based sensitivity and set `singleUtterance` to `true` or use virtual-agent `Participants.bidiStreamingAnalyzeContent` (Speech-to-Text then ignores end of speech sensitivity for these models); (2) to use a silence timeout, clear smart endpointing, enable timeout-based sensitivity and set end of speech sensitivity between `70` and `75` (3.0 to 2.5 seconds; the short models are remapped to the long ones).
- No speech timeout: default 5 seconds, maximum 60 seconds; invokes a no-input event.
- Audio export bucket: agent and flow levels; saves end-user audio input and synthesized TTS audio for DetectIntent, StreamingDetectIntent, AnalyzeContent, StreamingAnalyzeContent and BidiStreamingAnalyzeContent. Grant the **Storage Object Creator** role (`roles/storage.objectCreator`) to the integration's service account: `one-click@df-cx-ALPHANUMERIC_VALUE-ALPHANUMERIC_VALUE.iam.gserviceaccount.com` for a partner built-in telephony integration, `service-PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com` for Dialogflow CX Phone Gateway (in IAM check **Include Google-provided role grants**). Cloud Storage itself is covered by gcp-storage.
- Streaming text-to-speech (`Chirp3-HD` voices): requires access approval; then select **Enable streaming text-to-speech** in Agent settings > Speech and IVR > Text-to-Speech; uses `StreamingSynthesize`.

### Recommendations for Speech-to-Text V2 `chirp_3`

- End of speech sensitivity: start with `75`, or `80` on noisy 8 kHz telephony audio; don't set `100`. Keep **Enable advanced timeout-based end of speech sensitivity** enabled (API: `useTimeoutBasedEndpointing` = `true`).
- Enable smart endpointing: keep disabled; not compatible with `chirp_3` and adds a 5-second post-speech delay.
- No speech timeout: 8 seconds recommended.

### Behaviour

- Selecting **Customize** under **Speech settings** at a lower level initializes it from the inherited upper level: flows and playbooks inherit from the agent, pages from their flow (or the agent if the flow isn't customized), playbook handler fulfillments from their playbook (or the agent if the playbook isn't customized). Later updates at higher levels don't propagate to a customized level. If you clear **Enable advanced speech settings** on a flow, it doesn't inherit agent speech or **Barge-in** settings; keep it selected on flows such as `Default Start Flow` that inherit agent settings.
- Model selection is language-specific. **Override request-level speech model** applies the active agent-resource model instead of a request-level `InputAudioConfig.model` (including one forwarded from a `ConversationProfile`), provided the active level defines a model matching the request language.
- If you use a `ConversationProfile`, verify the **End of speech sensitivity** in agent, flow and page settings; low values such as `35` can add multi-second endpointing delays.
- Barge-in: the end user can interrupt response audio; Dialogflow CX stops sending audio and processes the next input. If a message was queued by a fulfillment with barge-in enabled, all following queued messages also have it. For custom telephony or streaming integrations, include `barge_in_config` in `InputAudioConfig` on every `StreamingAnalyzeContent` turn (otherwise barge-in stops after the first turn) and trim trailing silence from prerecorded `.wav` prompts in `<audio>` tags. Enabling barge-in increases billable duration: you are billed for both Input Seconds and Output Seconds simultaneously during playback, even if the user stays silent.
- Allow cancellation of partial response playback: fulfillment level only; requires **Enable advanced speech settings** and partial response enabled at the fulfillment level. Playback of a queued message is cancelled if another message is added to the queue.
- Streaming text-to-speech with **Barge-in** requires `BidiStreamingAnalyzeContent`; it isn't supported on per-turn `StreamingAnalyzeContent` calls. Within a turn, consecutive text `responseMessages` are concatenated into one synthesis request.
- DTMF: if your `StreamingDetectIntent` client intercepts out-of-band DTMF digits, don't cancel the active gRPC audio stream (it stays open until the no-speech timeout). Stop sending audio frames, send the DTMF `queryInput` on the same stream, and half-close the stream.
- The audio export mechanisms and file formats are on the Audio export page, which is outside this category.

### Voice agent design

- Goal: help end users achieve a task without escalating to a human agent, in a natural, interactive and cooperative conversation. See also the general agent design guide and the Dialogflow best practices guide.
- Quality metrics: misroute (how many callers ended up in the wrong place), first call resolution (calls resolved on the first call or contact), average handling time (how long it takes to resolve the user's issue), customer satisfaction (score on a user survey), number of turns (exchanges needed to accomplish the task), user churn (how often users disengage).
- Conversation structure: an opening activity (the agent starts with a welcome message, for example "Hello, this is Travel Inc. How can I help you today?"), a main sequence (the task is defined by the user and completed by the agent, possibly over several turns) and a closing activity ("Is there anything else I can help you with?" when the request is fulfilled).
- Welcome message: keep it short and direct (answer the call, identify the agent, show availability); extend it only for legal reasons such as recording notices. Model the language you want users to use instead of instructing them how to speak, and focus on the user's task instead of telling users what the agent can do.
- Repair: be specific and reuse context ("Sorry, which country?") instead of "I'm having trouble. Can you rephrase?"; repeat only information that needs confirmation ("You mean $80?"); ask open-ended questions ("When are you traveling?") rather than yes / no questions such as "Do you know your travel dates?".
- Error handling: on the first No-Match, repeat the question shorter, focusing on the missing information (optionally add "sorry"); on the second, show more clearly that the agent is trying to listen ("Sorry, you're traveling to which country?"). On No-Input, repeat the question the same way; on the second, rephrase but keep all original components. Implement a No-Match / No-Input maximum of 3 for every page and escalate to a human agent on the third. Increase `no-speech-timeout` when users must review information or decide (a 2-second setting is too short to read an SMS and decide).
- Speech recognition tips: encourage long phrases or complete sentences, verify end-user input that may not be accurately recognized with a webhook, and use no-match events to ask the user to enunciate more slowly and clearly.
- Gain trust with acknowledgements ("No problem") and specific details ("on Monday"), address the request quickly without unnecessary steps, keep the conversation balanced (prefer Who / Where / What / When / How questions over Yes / No), anticipate implicit answers, and make escalation to a human agent smooth.
- Additional references listed in the source: the conversation design guide, the Voice Playbook for the Next Billion Users, the Cloud Text-to-Speech SSML guide (Text-to-Speech is covered by `gcp-ai-apis`), and speech acts.

### Other notes

- The source page has no code block; the excerpt is the `request_iterator` function of the Agent Assist bidirectional streaming sample, which uses the Dialogflow API (`dialogflow_v2beta1`).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/advanced-speech (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/voice-agent-design (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/bidi-stream-api

## Related

- [speech-models.md](./speech-models.md)
- [speech-adaptation.md](./speech-adaptation.md)
- [dtmf.md](./dtmf.md)
- [phone-gateway.md](./phone-gateway.md)
