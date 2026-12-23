---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/live-translation
---

# Live chat translation

Live chat translation is a large language model (LLM)-powered Agent Assist feature that provides bi-directional translation between agents and customers in real time for chat conversations (GA, release notes, December 18, 2026). As a standalone feature it offers more sophisticated prompting and more thorough evaluations than the translation included with Build your own assist. It supports all Gemini languages and includes a user-defined glossary of origin and target term pairs.

## Signature / Usage

### Create a translation generator

Call `create` on the `v2beta1` `generators` resource with the trigger event `END_OF_UTTERANCE` and `translationContext` (`agentLanguageCode`, `customerLanguageCode`, optional glossary in `translationCustomization.glossaryTerms`).

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/generators
```

```json
{
  "description": "test",
  "triggerEvent": "END_OF_UTTERANCE",
  "translationContext": {
    "agentLanguageCode": "en-US",
    "customerLanguageCode": "ja-JP",
    "translationCustomization": {
      "glossaryTerms": [
        {
          "agentLanguageGlossary": "Google Docs",
          "customerLanguageGlossary": "Google ドキュメント"
        }
      ]
    }
  }
}
```

In the console: **Live translation** > **Create**, name the generator, choose the agent and customer languages, **Save**, and test it in **Test generator**.

### Configure a conversation profile

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles
```

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",
  "displayName": "conversation-profile-with-generator",
  "humanAgentAssistantConfig": {
    "humanAgentSuggestionConfig": {
      "generators": ["projects/PROJECT_ID/locations/LOCATION_ID/generators/GENERATOR_ID"]
    }
  },
  "languageCode": "en-US"
}
```

In the console: **Conversation profiles**, select **Live translation**, add the generator name in **Generators**, **Save**. You can verify the profile in the Agent Assist simulator.

### Runtime

1. Create a conversation.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/conversations
```

```json
{
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID"
}
```

2. Create an `END_USER` participant whose language code matches the generator's customer language code, and a `HUMAN_AGENT` participant whose language code matches the agent language code.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/participants
```

```json
{
  "role": "END_USER",
  "languageCode": "ja-JP"
}
```

```json
{
  "role": "HUMAN_AGENT",
  "languageCode": "en-US"
}
```

3. Call `analyzeContent` to add and analyze a message. Don't make duplicate `analyzeContent` calls if it was already called for other Dialogflow features.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/participants/PARTICIPANT_ID:analyzeContent
```

```json
{"text_input":{"languageCode":"ja-JP","text":"予約を入れたいです。"}}
```

The translation is returned in `humanAgentSuggestionResults[].generateSuggestionsResponse.generatorSuggestionAnswers[].generatorSuggestion.translationSuggestion`, with `originalMessage` and `translatedMessage` (each `text` and `languageCode`).

4. Complete the conversation.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID:complete
```

## Options / Props

### Quotas

| **Quota limit name** | **Default value** | **Region** | **Charging resource/Consumer project** | **Description** |
|---|---|---|---|---|
| `GeneratorSuggestionOperationsPerMinutePerModelType` | 10 requests per minute | Global | Consumer project | Generator suggestion operations per model type |
| `GeneratorSuggestionOperationsPerMinutePerModelTypePerRegion` | 10 requests per minute | Regional | Consumer project | Generator suggestion operations per model type and region |

## Notes

- The source's example `analyzeContent` response is not reproduced: as printed it is not valid JSON (a comma is missing before `"translatedMessage"` and there is a trailing comma after the `generatorSuggestionAnswers` array). Only the field path above is taken from it.
- The Japanese strings in the examples are in the official English page.
- The live `dialogflow` `v2beta1` Discovery document (revision 20261213) has `TranslationContext`; this skill's `references/rest-schemas/` (revision 20261106) doesn't yet.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/live-translation (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/quotas (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/agent-assist-release-notes.xml (release notes, December 18, 2026; retrieved 2026-12-24)

## Related

- [summarization-with-custom-sections.md](./summarization-with-custom-sections.md)
- [languages.md](../agent-assist-overview-data/languages.md)
