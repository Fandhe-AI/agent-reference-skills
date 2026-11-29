---
source: https://docs.cloud.google.com/dialogflow/es/docs/agents-design
---

# Dialogflow ES agent design best practices

General best practices for designing all types of Dialogflow ES agents: considerations before building, greetings, machine learning and training, intent naming, helpful intent features, conversation repair, persona, voice, privacy, the knowledge base connector, API use and testing.

## Signature / Usage

Agents should support contextual requests: if a user asks "Weather in San Francisco", add contexts to support further requests like "How about tomorrow?". Contexts can store parameter values; a parameter value obtained from an active context is referenced with this format (from the actions and parameters guide):

```text
#context-name.parameter-name
```

### Intent naming scheme (example)

Segment intent names with punctuation, with specificity increasing from left to right; an intent name should reflect the end-user's intention for a conversational turn. The source's example: `phone-service.order.cancel`, `phone-service.order.create`, `phone-service.order.change`, `tv-service.order.cancel`, `tv-service.order.create`, `tv-service.order.change`, `account.balance.get`, `account.balance.pay`, `account.address.get`, `account.address.update`.

## Notes

- Before building: consider the objective, the platforms users will use (some integrations support rich messages), build large or complex agents iteratively starting with top-level requests, and consider pre-built agents (hotel booking, navigation, online shopping), system entities and the optional small talk feature.
- Greetings and goodbyes: the welcome intent should inform the user of 2-3 tasks the agent can help with; provide a suitable exit message that summarizes the completed task.
- Training phrases: at least 10-20 (depending on complexity of intent) per intent; at least three times as many training phrases as parameters; each parameter used in at least 5 training phrases; vary questions, commands, verbs and synonyms, and vary annotated values (for example "7 a.m.", "8 p.m.", "9 o'clock" for `@sys.time`); do not use similar training phrases in different intents.
- Annotations: keep them consistent and pointing to the correct entities; the span should include all of, and no more than, the text needed to match an entity; use semantically meaningful annotations for system entities ("I am 7 years old" is an age, "valid for 7 years" is a duration).
- Machine learning: disable ML for as few intents as possible (raise the ML classification threshold instead if you have false positives); do not set a high ML classification threshold with little training data; provide a fallback intent (without one, unmatched queries give empty responses); provide negative examples; enable automatic spell correction for text input.
- Entities: custom entities should cover a broad range of examples (use the define synonyms option); do not define entities that match virtually anything (consider `@sys.any`; composite entities should not contain a single `@sys.any` as a synonym) or entities of filler words; keep each entity to a limited scope; one training phrase shouldn't contain two consecutive `@sys.any` or a total of three `@sys.any` entities; do not use more than one level of nesting in composite entities.
- Special characters in training phrases, like `{`, `_`, `#` and `[`, are ignored; emojis work as expected.
- Helpful intent features: follow-ups for yes, no, cancel, next, back; at least one text response per intent (variations are shuffled); make necessary parameters required (slot filling); repeat information for confirmation, including all combinations of repeated entities and parameters.
- Conversation repair: helpful recovery prompts for each step; customized, brand-specific default fallback intent; for customized fulfillment, an intent that lets users repeat information; steer users to the answer you expect (not "Would you like A or B?").
- Persona: a consistent style and tone that fits your brand; be sensitive about cultures, genders, religious beliefs, abilities and ages.
- Voice: avoid content that requires visualization or keyboard and mouse interaction (hyperlinks, tables, images, abbreviations); always end with a question; write compact dialogues; use SSML. In an agent with voice and text, don't use SSML in default platform responses (a text response would include the raw SSML code); use SSML in platform-specific responses or generate it in a webhook.
- Privacy: disabling logging of interactions in the agent settings stores no PII in Dialogflow but makes features such as analytics unavailable; storing chat data in BigQuery (via Cloud Logging or the Dialogflow API) gives control over the storage region.
- Knowledge base connector: use valid HTML5 markup with schema.org Question / Answer notation; the FAQ website must be indexed by Google Robots (sites like pages.github will not work); use 1-200 FAQs (more than one Q&A pair and not more than 200 per knowledge base; load multiple knowledge bases if you need more).
- APIs: do not expose your service account private key in client codebases for mobile or web applications; let an API proxy server handle the Google Cloud authentication.
- Testing: test with someone not involved in development, and on all platforms you plan to support.
- Related guides in the source: voice agent design, Dialogflow best practices, Google Cloud Well-Architected Framework, the Actions on Google conversation design guide and SSML guide.
- The source mentions the Data Loss Prevention API for masking sensitive information (now Sensitive Data Protection, formerly Cloud DLP; covered by the `gcp-sdp-fraud-defense` skill), BigQuery (`gcp-bigquery`) and service account keys (`gcp-foundation`).
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Actions on Google team's conversation design guide and SSML guide are listed by the source as design references; the Dialogflow Google Assistant integration itself is no longer available.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/agents-design (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-training-phrases.md](./intents-training-phrases.md)
- [entities-overview.md](./entities-overview.md)
- [contexts-input-output.md](./contexts-input-output.md)
- [agents-settings.md](./agents-settings.md)
