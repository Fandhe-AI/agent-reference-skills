---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-models
---

# Dialogflow CX Speech Models

Dialogflow CX voice agents use Speech-to-Text for speech recognition, which is included in Dialogflow CX pricing. Dialogflow CX automatically selects a speech recognition model, but you can optionally specify the model for an agent, playbook, flow, page, playbook handler fulfillment, request, or conversation profile.

## Signature / Usage

Specify the model in the agent / playbook / flow / page / playbook handler fulfillment **model selection** setting (see [advanced-speech.md](./advanced-speech.md)), or set `InputAudioConfig.model` when calling `Sessions.detectIntent`, `Sessions.streamingDetectIntent`, `Participants.analyzeContent` or `Participants.streamingAnalyzeContent`, or set `stt_config.model` on the `ConversationProfile` (see Notes for when it applies). The `detectIntent` REST request line (v3):

```text
POST https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION_ID/agents/AGENT_ID/sessions/SESSION_ID:detectIntent
```

## Options / Props

### Session API reference (V3 and V3beta1)

| Protocol | V3 | V3beta1 |
|---|---|---|
| REST | [Session resource](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.sessions) | [Session resource](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.sessions) |
| RPC | [Session interface](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#google.cloud.dialogflow.cx.v3.Sessions) | [Session interface](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3beta1#google.cloud.dialogflow.cx.v3beta1.Sessions) |
| C++ | [SessionsClient](https://googleapis.dev/cpp/google-cloud-dialogflow_cx/latest/classgoogle_1_1cloud_1_1dialogflow__cx_1_1SessionsClient.html) | Not available |
| C# | [SessionsClient](https://docs.cloud.google.com/dotnet/docs/reference/Google.Cloud.Dialogflow.Cx.V3/latest/Google.Cloud.Dialogflow.Cx.V3.SessionsClient) | Not available |
| Go | [SessionsClient](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/dialogflow/latest/cx/apiv3#cloud_google_com_go_dialogflow_cx_apiv3_SessionsClient) | Not available |
| Java | [SessionsClient](https://docs.cloud.google.com/java/docs/reference/google-cloud-dialogflow-cx/latest/com.google.cloud.dialogflow.cx.v3.SessionsClient) | [SessionsClient](https://docs.cloud.google.com/java/docs/reference/google-cloud-dialogflow-cx/latest/com.google.cloud.dialogflow.cx.v3beta1.SessionsClient) |
| Node.js | [SessionsClient](https://googleapis.dev/nodejs/dialogflow-cx/latest/v3.SessionsClient.html) | [SessionsClient](https://googleapis.dev/nodejs/dialogflow-cx/latest/v3beta1.SessionsClient.html) |
| PHP | Not available | Not available |
| Python | [SessionsClient](https://docs.cloud.google.com/python/docs/reference/dialogflow-cx/latest/google.cloud.dialogflowcx_v3.services.sessions.SessionsClient) | [SessionsClient](https://docs.cloud.google.com/python/docs/reference/dialogflow-cx/latest/google.cloud.dialogflowcx_v3beta1.services.sessions.SessionsClient) |
| Ruby | Not available | Not available |

## Notes

- Models that typically have the best performance and broad regional serving capacity: `telephony_short` (best for single-utterance telephony Dialogflow CX); `telephony` (best for telephony Agent Assist); `phone_call` (good for Agent Assist and telephony Dialogflow CX); `latest_short` (best for single-utterance non-telephony Dialogflow CX); `latest_long` (best for non-telephony Agent Assist); `command_and_search` (best for languages where other models aren't available). When you enable advanced timeout-based end of speech sensitivity or smart endpointing, `telephony` automatically replaces `telephony_short` and `latest_long` automatically replaces `latest_short`. With both turned off, the mapping depends on `InputAudioConfig.singleUtterance` (see model remapping in [advanced-speech.md](./advanced-speech.md)).
- All available models are listed on the Speech-to-Text models page. Select a model suited to your domain that supports your agent language and speech features. If no model is specified, Dialogflow CX auto-selects one based on the audio configuration in API requests and agent settings.
- A request that sets `InputAudioConfig.model` uses that model instead of the agent settings by default. **Override request-level speech model** on the active agent resource applies the configured model instead only if that resource defines a model for the request language (exact BCP-47 tag such as `en-US`, normalized region tag, or base language such as `en`; otherwise the request model is used) and session state is initialized (on an initial audio turn before any runtime turn, the setting takes effect from the next turn).
- If the request omits a model, the active agent resource's **Model selection** for that language applies, or the Speech-to-Text default if none is set. `Participants.bidiStreamingAnalyzeContent` has no per-request `model` field, so it always resolves the model this way.
- Agent resource order, highest priority first: parameter (API only, `Form.Parameter.advanced_settings` fields beyond smart endpointing and digit collection), page or running playbook handler fulfillment, flow, playbook (for playbook turns, unless one of the more specific resources applies), agent. Environments don't change speech models.
- Choosing **Customize** on a playbook, flow, page or playbook handler fulfillment (or setting API parameter speech settings beyond smart endpointing) replaces the parent's whole **Model selection** map and **Override request-level speech model** setting; languages aren't merged. If the agent defines `en-US` and `es-ES` and a page customizes only `en-US`, `es-ES` turns on that page have no configured agent model.
- Select **Enable advanced speech settings** on the agent and on every flow or playbook that uses or customizes speech models. If it's off on a flow, that flow doesn't inherit agent speech models.
- How `ConversationProfile.stt_config.model` applies depends on the integration mode:
  - Direct `Participants` API calls to a Dialogflow CX virtual agent ignore it and resolve the model from request `InputAudioConfig.model` and the agent settings.
  - Dialogflow CX Phone Gateway and managed telephony integrations pass it as the request-level `InputAudioConfig.model`. When it is unset, the gateway defaults `en-US` and `es-US` calls to `phone_call` and passes that as the request model, so it also wins over the agent settings unless **Override request-level speech model** applies. Phone Gateway doesn't forward it when `v2beta1` `ConversationProfile.use_bidi_streaming` is enabled.
  - Agent Assist (human-agent assist stage) uses it, taking precedence over request `InputAudioConfig.model` in `StreamingAnalyzeContent`, and the Dialogflow CX agent **Model selection** settings don't apply.
- Virtual-agent `Participants` requests still inherit other `stt_config` settings, such as audio encoding, sample rate and phrase sets; `stt_config.use_gemini_asr` applies only during human Agent Assist stages.
- No longer on the source page: the 2026-11-28 version said that Speech-to-Text V2 (`chirp_3`) in the console needs access approval (plus a capacity review for high-volume production), that `us-central1` agents route Speech-to-Text V2 traffic to the `us` multi-region endpoint, and that the V2 `short` model shouldn't be used for 8 kHz `MULAW` audio. The 2026-12-24 page has none of these; confirm with Google Cloud before relying on them.
- The request line is borrowed from the playbook tool page, where it starts a detect intent request with a text query; the source page has no code block.
- Distance: Speech-to-Text itself (models, languages, request fields) is covered by `gcp-ai-apis`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-models (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool

## Related

- [advanced-speech.md](./advanced-speech.md)
- [speech-adaptation.md](./speech-adaptation.md)
- [phone-gateway.md](./phone-gateway.md)
