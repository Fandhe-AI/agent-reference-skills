---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent-settings
---

# Dialogflow CX Agent Settings

Agent settings influence agent behavior and differ per console. This page covers the Conversational Agents console settings (general, generative AI, deterministic flows, connectivity, speech and IVR, UI, security), the settings of the deprecated Dialogflow CX console, and Generative AI App Builder agent app settings.

## Signature / Usage

### Access settings

- Console: open the Conversational Agents console (https://conversational-agents.cloud.google.com), choose your project, select your agent, click the Settings icon on the toolbar, update, Save.
- API: `get` and `patch/update` methods of the `Agent` type (REST v3 `projects.locations.agents`, also v3beta1).

A REST `get` of an agent (`TOKEN` is an access token of the calling service account):

Adapted (not in the official docs): added the missing `\` line continuations; without them the shell runs `curl -X GET` alone.

```bash
curl -X GET \
    -H "Authorization: Bearer TOKEN" \
    "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID"
```

### General settings (Conversational Agents console)

- Display name, Time zone (default time zone), Conversation start (whether the agent starts with a generative playbook or a deterministic flow), Agent location (the region selected at creation).
- Lock the agent: a locked agent cannot be edited.
- Enable Cloud Logging: whether Cloud Logging is enabled.
- Enable conversation history: Google collects and stores redacted end-user queries for quality improvement. Experiments, Conversation history, BigQuery export, Analytics, and NLU model improvement require it because they rely on traffic logs.
- Cloud Storage URI for voice conversations: with conversation history enabled, conversation audio is saved there; synchronized with the Audio export bucket advanced speech setting.
- Enable consent-based end-user input redaction: uses the boolean session parameter `$session.params.conversation-redaction` (default `true`). If the setting is disabled, no redaction occurs. If enabled and the parameter is `false`, no redaction occurs (other redaction strategies still apply); if enabled and `true`, redaction occurs.
- BigQuery export (requires conversation history): Enable BigQuery export, Project name, BigQuery dataset, BigQuery table.
- Intent suggestions and User feedback (thumbs up / thumbs down answer feedback): both require conversation history.
- Git integration: adds a Git integration.

### Generative AI settings

- Banned phrases: if a banned phrase appears in the prompt or generated response, generation fails. The list affects every query and LLM call, which increases latency. Match requirements: Allow partial match (default) or Require full match.
- Safety filters: Block none, Block few, Block some, or Block most for each category (see the table below).
- Prompt security: Enable prompt security checks for playbooks and data stores; the agent rejects queries that trigger the security filter, using an additional LLM prompt for classification. Options: Prompt security settings (Default or Customize), Security prompt model (with Default, the model might automatically change as improved models become available), Security prompt (Default, which might update automatically, or Customize with a Custom security prompt), Input threshold (Minimum query length (1-60); shorter queries bypass security checks).
- Generative fallback: Template and Text prompt sent to the generative model.
- Playbook: Generative model selection (model used by playbooks), input / output token limits (smaller limits have lower latency), Temperature (low value: more predictable responses; high value: more creative or random), context token limits (the agent preserves at least two conversation turns; set an input token limit first).
- Data store: see the data store agent settings.

### Deterministic flow settings

- Spell correction: the intent is matched as though the input were written correctly, and the detect intent response contains the corrected input. Available in English, French, German, Spanish, and Italian, in all Dialogflow CX regions. If original and corrected input match different intents, the intent matching the original input is selected.
- NLU type: Advanced NLU (default) or Standard NLU. Auto train trains the flow whenever it is updated in the console; disable it for large flows and train manually.
- Classification threshold: minimum intent detection confidence; below it a no-match event is invoked. Set per flow and per language. Training status and Train show and trigger flow training.
- Language: supported languages; Enable language auto detection and switching (must also be enabled in the flow settings).

### Connectivity, speech and IVR, UI and security

- Custom payload template; Client certificate settings (SSL certificate in PEM format, Private key secret and optional Passphrase secret as Secret Manager secret version resource names).
- Languages and voices: Standard, WaveNet, Neural2, `Chirp3-HD`, Custom Voice, and voice cloning; voice pitch, speaking rate and pronunciation (IPA or X-SAMPA) per language.
- Override request-level synthesized speech configuration: agent TTS settings override the voice configuration in the API request or conversation profile.
- Enable streaming text-to-speech: requires access approval; streams synthesized audio for `Chirp3-HD` voices.
- Enable auto speech adaptation, Enable advanced speech settings, DTMF settings, Call companion.
- UI Settings for Messenger and call companion; Encryption (CMEK status, location, and key for the agent's region); Data security (location-specific redaction and data retention); Permissions for agent.

### Custom voice name pattern

The custom voice name must follow the pattern `projects/PROJECT_ID/locations/LOCATION/models/MODEL_NAME` (`PROJECT_ID`: your custom voice project; `LOCATION`: the location of your custom voice model; `MODEL_NAME`: the name of your custom voice model).

### Change the default language

The default language cannot be changed directly after creation. Export the agent to JSON, extract the file, find `agent.json`, update `defaultLanguageCode` and `supportedLanguageCodes`, restore the agent to the same or a different agent, then update language-specific training phrases and entity values.

## Options / Props

### Safety filter categories

| Category | Description |
|---|---|
| Hate speech | Negative or harmful comments targeting identity, protected attributes, or both. |
| Dangerous content | Content that promotes or enables access to harmful goods, services, or activities. |
| Sexually explicit content | Content that contains references to sexual acts or other lewd content. |
| Harassment | Malicious, intimidating, bullying, or abusive comments targeting another individual. |

## Notes

- Deprecated: "The Dialogflow CX console has been replaced by the Conversational Agents console." (this source page, linking https://docs.cloud.google.com/dialogflow/docs/release-notes#October_16_2025). The source still documents its settings in a separate section: general, ML settings (Allow ML to correct spelling, NLU type, Auto train, Classification threshold, Training status, Train NLU), generative AI settings, speech and IVR, DTMF, multimodal, share, languages, security, and an advanced setting for sentiment analysis.
- Standard NLU: "This NLU type no longer receives quality improvements or new features" (this source page, linking https://docs.cloud.google.com/dialogflow/docs/release-notes#February_20_2024).
- Spell correction cannot correct ASR errors; do not enable it for agents that use ASR inputs. Corrected input might match the wrong intent (add negative examples), it slightly increases response time, and domain jargon may be corrected unintentionally. Before adjusting the classification threshold, try adding negative examples.
- Truncating context might cause some parameters to be lost if they are part of culled turns; evaluate playbook interactions after enabling it.
- `Chirp3-HD`: unary synthesis supports a subset of SSML tags; inside SSML commas are normalized to spaces (use `<break>` tags for pauses); with streaming text-to-speech enabled SSML tags are stripped; cloned voices do not support SSML and require plain text. Custom pronunciations cannot be combined with SSML input for `Chirp3-HD`, and reject standalone symbol-only phrases such as `#` (but match `#1`). Standard, WaveNet, Neural2, and Studio voices support custom pronunciations with SSML but do not match phrases that start or end with symbols such as `#`.
- Spanish: `AnalyzeContent`, `StreamingAnalyzeContent` and `BidiStreamingAnalyzeContent` resolve `es-419` to `es` when selecting a voice; direct V3 `Sessions` calls such as `DetectIntent` and `StreamingDetectIntent` do not support `es-419` for text-to-speech (use `es-US` or `es-ES`).
- Custom voice: with a telephony gateway grant the AutoML Predictor role (`roles/automl.predictor`) to the Dialogflow Service Agent; for regular API calls grant it to the service account that calls Dialogflow CX.
- Generative AI App Builder agent app settings (source section): General, Logging, GenAI and Git.
- Corrected from the official docs: the request block (from the multi-project page) writes `curl -X GET` and `-H "Authorization: Bearer TOKEN"` on lines without a trailing `\`.
- Gemini model lifecycle is in `gcp-agent-platform`; BigQuery export destinations are in `gcp-bigquery`; Secret Manager is in `gcp-security`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent-settings (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project

## Related

- [agent.md](./agent.md)
- [console-conversational-agents.md](./console-conversational-agents.md)
- [region.md](./region.md)
