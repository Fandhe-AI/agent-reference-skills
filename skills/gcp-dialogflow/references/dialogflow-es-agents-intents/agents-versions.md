---
source: https://docs.cloud.google.com/dialogflow/es/docs/agents-versions
---

# Dialogflow ES versions and environments

Save the draft agent as immutable agent versions and publish them to the default environment or to custom environments (for example testing, development, production).

## Signature / Usage

### Test an agent in a custom environment

Call detect intent, altering the endpoint URL by inserting `environments/environment-name/users/-/` between `agent` and `sessions`. The example uses the "development" environment with an unspecified user:

```text
"https://dialogflow.googleapis.com/v2/projects/my-project-id/agent/environments/development/users/-/sessions/123456789:detectIntent"
```

### API steps

1. Publish to a new environment: call `create` on the Version type to create an agent version, then `create` on the Environment type with that version in the `agentVersion` field.
2. Revert an environment: call `patch` / `update` on the Environment type with a previously created version in `agentVersion`.
3. Load a version to draft: call `patch` / `update` on the Environment type using `-` as the environment ID (default environment), `allowLoadToDraftAndDiscardChanges` set to true, and the overwriting version in `agentVersion`.

## Notes

- Draft agent: the agent you edit; updated every time a developer changes it. Saving it publishes it to the default environment.
- Agent version: an immutable snapshot of the agent; versions can be published to custom environments.
- Limitations: maximum number of environments per agent: 10; maximum number of versions per agent: 1000.
- Always use agent versions for production traffic. A draft is easy to break unintentionally and may be inconsistent with the trained model, because training may have a delay or require manual execution. Test drafts before promoting them; roll back to a previous version if problems appear.
- Changing the version of a production environment while sessions are active may cause agent errors for some active sessions; plan version changes for down-time or off-peak hours.
- Caution (source): loading a previous version to draft will negate all recent changes to draft and can't be undone; you may want to save the draft to a version first. In the console, a version can also be created without publishing via **Create version without publishing**.
- To export a version, load it to draft first, then export the agent.
- Fulfillment and text-to-speech are configured by the environment, so the agent uses the environment's settings for these features. See agent application levels at https://docs.cloud.google.com/dialogflow/es/docs/data-level.
- Actions on Google release environments: the source says that if you use them, see the versioning limitations of the Dialogflow fulfillment library (the Dialogflow Google Assistant integration has since been removed, see the Deprecated line below). Mega agent: see how versions and environments work in mega agents (https://docs.cloud.google.com/dialogflow/es/docs/agents-mega#versions).
- Try version loading in a disposable project first.
- The source also shows Console click-paths, which are omitted.
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/agents-versions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [agents-settings.md](./agents-settings.md)
- [basics.md](./basics.md)
