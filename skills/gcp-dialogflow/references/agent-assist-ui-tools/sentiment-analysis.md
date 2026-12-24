---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sentiment-analysis
---

# Agent Assist Sentiment Analysis

Sentiment analysis analyzes messages during a conversation between a human agent and an end user to determine the end user's emotional intent. It uses live audio streams, text messages and conversation context to score end user messages. Version 4 (GA) uses Gemini 3.5 Flash Lite for multimodal audio and text analysis (release notes, December 17, 2026). Results are returned as `score` and `magnitude` values.

## Signature / Usage

Enable sentiment analysis when you create or edit a conversation profile. Changes to an existing profile apply only to conversations created after the update. In the Agent Assist console, toggle **Enable sentiment analysis** and pick the **Model version** (**Sentiment Analysis V4 (default)**).

With the API, set `sentimentAnalysisConfig` in `MessageAnalysisConfig` with `version: "V4"`:

```json
{
  "humanAgentAssistantConfig": {
    "messageAnalysisConfig": {
      "sentimentAnalysisConfig": {
        "version": "V4"
      }
    }
  }
}
```

If `sentimentAnalysisConfig` is provided without `version` (or with `VERSION_UNSPECIFIED`), the server selects `V4`. Setting `sentimentAnalysisConfig` enables sentiment analysis and supersedes the legacy boolean flags.

1. Send a `createConversation` request using a `ConversationProfile` with this feature enabled.
2. View sentiment results in `AnalyzeContentResponse.message.sentimentAnalysis` or `StreamingAnalyzeContentResponse.message.sentimentAnalysis`.
3. If you enabled Pub/Sub integration in Agent Assist, you can also view sentiment results in the `NewMessagePayload`.

## Notes

- Interpreting results: the `score` ranges between -1.0 (negative) and 1.0 (positive) and corresponds to the overall emotional leaning of the text or audio; the `magnitude` indicates the overall strength of emotion (both positive and negative) within the given text or audio and ranges between `0.0` and `1.0`.
- Example 1 in the source: *I'm not happy.* returns `score` -0.9 and `magnitude` 0.9, a very strong negative emotional leaning with low-to-moderate strength of emotion.
- Example 2: *Google Cloud is the cloud service from Google.* returns 0 for both `score` and `magnitude` (no emotion or strength of feelings).
- Example 3: a two-sentence text (*I'm extremely angry and disappointed for the result. On the other hand, I'm happy to see our team was working very hard and show professional attitude.*) returns document-level metrics plus per-sentence metrics. The document `score` is 0 and `magnitude` 1.0: the relatively high `magnitude` means mixed, not truly neutral, sentiment (one sentence strongly positive at 0.8, the other strongly negative at -0.8). Text with a truly neutral sentiment has a `magnitude` equal to or close to 0.
- Deprecated: sentiment analysis version 3 ("**Version 3 (audio-based, deprecated)**" in the source, which gives no shutdown date). Use version 4. Earlier versions (V1 and V3, and V2 for preview-allowlisted projects) "remain available for existing configurations".
- Previous version 3 (audio-based): end-user messages, audio and conversation context; `sentimentAnalysisConfig: { version: "V3" }` or the legacy `enableSentimentAnalysisV3: true` field.
- Previous version 2 (transcript-based, preview): end-user messages from text transcripts; only for preview-allowlisted projects in the console and the `v2beta1` API (not exposed in the public `v2` API).
- Previous version 1 (transcript-based, legacy): human agent and end-user messages from text transcripts only; `enableSentimentAnalysis: true`. The 2026-11-28 version of the source gave the version 1 `magnitude` range as 0.0 to +inf; the current page gives only `0.0` to `1.0` and doesn't say which versions it covers.
- To migrate a profile back to a legacy boolean flag with the API, explicitly clear `sentimentAnalysisConfig` (for example with `updateMask`), because it takes precedence over the boolean flags.
- Quota limits are managed per version. A quota increase for one version doesn't transfer to another; after switching versions you must request a new increase.
- Discovery: the live `dialogflow` `v2` and `v2beta1` documents (revision 20261213, retrieved 2026-12-24) list `sentimentAnalysisConfig` on `HumanAgentAssistantConfig.MessageAnalysisConfig` with `version` values `VERSION_UNSPECIFIED`, `V3` and `V4`. The pinned documents behind this skill's `references/rest-schemas/` (revision 20261106) don't have it.
- For how to interpret `score` and `magnitude`, the source points to the Natural Language sentiment analysis documentation. The Natural Language API itself is covered by `gcp-ai-apis`; Pub/Sub by `gcp-messaging-workflows`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sentiment-analysis (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/agent-assist-release-notes.xml (release notes, December 17, 2026; retrieved 2026-12-24)
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v2 (and `v2beta1`; retrieved 2026-12-24)

## Related

- [tools.md](./tools.md)
- [ui-modules-events-documentation.md](./ui-modules-events-documentation.md)
