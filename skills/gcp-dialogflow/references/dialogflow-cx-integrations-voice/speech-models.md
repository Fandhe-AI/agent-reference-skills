---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-models
---

# Dialogflow CX Speech Models

Dialogflow CX voice agents use Speech-to-Text for speech recognition, which is included in Dialogflow CX pricing. Dialogflow CX automatically selects a speech recognition model, but you can optionally specify the model for an agent, playbook, flow, page, playbook handler fulfillment, request, or conversation profile.

## Signature / Usage

Specify the model in the agent / playbook / flow / page / playbook handler fulfillment **model selection** setting (see [advanced-speech.md](./advanced-speech.md)), or supply it when calling the `Sessions.detectIntent` or `Sessions.streamingDetectIntent` methods, or when configuring the `ConversationProfile` for Agent Assist. The `detectIntent` REST request line (v3):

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

- Models that typically have the best performance and broad regional serving capacity: `telephony_short` (best for telephony Dialogflow CX); `telephony` (best for Agent Assist; also good for telephony Dialogflow CX when advanced timeout-based end of speech sensitivity is enabled); `phone_call` (good for Agent Assist and telephony Dialogflow CX); `latest_short` (best for non-telephony Dialogflow CX); `command_and_search` (best for languages where other models aren't available).
- All available models are listed on the Speech-to-Text models page. Select a model suited to your domain that supports your agent language and speech features. If no model is specified, Dialogflow CX auto-selects one based on the audio configuration in API requests and agent settings.
- To select Speech-to-Text V2 (`chirp_3`) in the Dialogflow CX console, your project requires access approval. High-volume production deployments also require an advance capacity review with your Google Cloud account team.
- Dialogflow CX agents in `us-central1` route Speech-to-Text V2 traffic to the `us` multi-region endpoint, except for `chirp_2` requests. The single-region `chirp` model isn't available on that endpoint. For 8 kHz `MULAW` telephony audio, use `chirp_3`, `telephony`, or `telephony_short` instead of the broadband Speech-to-Text V2 `short` model.
- Specifying the model in a detect intent or conversation profile API call overrides model selections on the agent, flow, or page, unless **Override request-level speech model** is enabled. If you specify the model with a conversation profile, Agent Assist and the associated virtual agent use that model for all speech recognition.
- The request line is borrowed from the playbook tool page, where it starts a detect intent request with a text query; the source page has no code block.
- Distance: Speech-to-Text itself (models, languages, request fields) is covered by `gcp-ai-apis`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-models (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/speech-models (model selection levels, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool

## Related

- [advanced-speech.md](./advanced-speech.md)
- [speech-adaptation.md](./speech-adaptation.md)
- [phone-gateway.md](./phone-gateway.md)
