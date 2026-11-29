---
source: https://docs.cloud.google.com/dialogflow/es/docs/agents-settings
---

# Dialogflow ES agent settings

Agent settings in the Dialogflow ES console (settings button next to the agent name): edition, general, languages, ML settings, export and import, environments, speech, share and advanced.

## Signature / Usage

### Change the edition through the API

Call `setAgent` on the Projects resource. Provide `"TIER_ENTERPRISE"` to the `tier` field to upgrade to the Dialogflow Essentials edition, or `"TIER_STANDARD"` to revert to the Dialogflow Trial edition. The minimal permission required is `dialogflow.agents.create`.

### Export the agent as a zip file (gcloud, alpha)

The **Export and Import** tab exports and imports the agent as a `zip` file. The `gcloud alpha dialogflow agent export` help example for a local file:

```bash
gcloud alpha dialogflow agent export \
    --destination="path/to/agent.zip"
```

## Notes

- General tab: **Description**; **Default Time Zone** (used to resolve date and time requests when the API request has no time zone); **Agent Avatar URI** (used by some integrations); **Google Project** (linked GCP project); **Agent Webhook Protocol Version** (visible only in V1 API legacy agents; switches to the V2 API webhook format); **Beta Features**; **Log Settings**; **Delete Agent**.
- Log interactions to Dialogflow: to view or change it with the console you need the IAM Project Owner role (`roles/owner`); with the API, one of IAM Dialogflow API Admin (`roles/dialogflow.admin`), IAM Editor (`roles/editor`) or IAM Owner (`roles/owner`), or a custom role containing `dialogflow.agents.create`.
- Log interactions to Google Cloud: the console needs the IAM Project Owner role (`roles/owner`); not available in the API. Only available if **Log interactions to Dialogflow** is enabled; disabling Dialogflow's logging also disables it.
- `roles/owner` and `roles/editor` are project-wide basic roles that open far more than Dialogflow; `roles/dialogflow.admin` or a custom role with `dialogflow.agents.create` is narrower.
- Languages tab: default language, multiple additional languages, and one or more locales for some root languages.
- ML Settings tab: **ML Classification Threshold** (minimum intent detection confidence required for a match; try negative examples before adjusting it), **Automatic Spell Correction**, **Automatic Training**, **Agent Validation**. By default the ML model is updated every time you change intents and entities, import or restore an agent, or train it. After restore or import the agent is retrained even if automatic training is disabled.
- Automatic Spell Correction: if original and corrected input match different intents, the intent matching the original input is selected. It can't correct ASR errors (not recommended for agents using ASR inputs), corrected input may match the wrong intent (add commonly mismatched phrases to negative examples), it increases response time slightly, should not be used with Actions on Google (per the source; the Dialogflow Google Assistant integration has since been removed, see the Deprecated line below), and is trained on general queries (domain-specific jargon may be corrected undesirably). Available for all languages supported by Dialogflow.
- Export and Import options: **Export as ZIP** exports the agent as a `zip` file; **Restore from ZIP** overwrites the current agent with the supplied `zip` file; **Import from ZIP** adds intents and entities from the `zip` file, replacing existing intents or entities with the same name. The options apply to the agent draft; to export a version, load it to draft first.
- Included in the export: intents, entities, most agent settings. Not included and not overwritten on import or restore: agent name, inline editor files `package.json` and `index.json`, integration settings, edition, knowledge bases and knowledge documents, speech settings, interaction logs.
- Maximum agent size (unzipped content) for agent import / restore should not exceed 50 MB.
- Dialogflow ES and Dialogflow CX agent types are incompatible; you cannot import an incompatible agent.
- Speech tab: **Improve Speech Recognition Quality** (**Enable Enhanced Speech Models and Data Logging**, **Enable Auto Speech Adaptation**) and **Text to Speech** (**Enable Automatic Text to Speech**; **Voice Configuration**: Agent Language, Voice, Speaking Rate, Pitch, Volume Gain, Audio Effects Profile).
- Environments tab: versions and environments. Share tab: share agent access with other developers (access control). Advanced tab: only one feature is controlled there, Sentiment Analysis.
- Agents default to Dialogflow Trial Edition. Only project owners can change the edition in the Dialogflow Console. With multiple projects, the consumer project determines the edition for quotas and charges.
- Destructive: **Delete Agent** completely deletes the agent and cannot be undone (users the agent is shared with must be removed first); **Restore from ZIP** overwrites the current agent. Try both in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/agent/export (gcloud 593.0.0 help)
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/agents-settings (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [agents-versions.md](./agents-versions.md)
- [agents-design.md](./agents-design.md)
