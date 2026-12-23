---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent
---

# Dialogflow CX Agents

A Dialogflow CX agent is a virtual agent that handles concurrent conversations with end-users and is the top-level container for settings and data. This page covers creating, exporting, restoring and deleting agents, and smart endpointing.

## Signature / Usage

### Wait for an export or restore

The `export` and `restore` methods of the `Agent` type return a long-running operation (`GoogleLongrunningOperation` in the Dialogflow `v3` Discovery document). Poll it with the `get` method of the `Operations` resource; when the operation has completed, the `done` field is set to true.

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation

```text
GET https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID
```

### Create

- Console: Dialogflow CX console, create or choose a project, Create agent, select Auto-generate (data store agent) or Build your own, then display name, location, time zone and default language (the default language cannot be changed after creation), Save.
- API: use the `create` method of the `Agent` type. If you have not configured location settings for your project, configure them with the console first; they cannot be configured with the API.
- You can create multiple Dialogflow CX agents for one Google Cloud project.

### Export and restore

- Console: choose the project, open the menu for an agent, click Export or Restore.
- API: `export` and `restore` methods of the `Agent` type. If the agent size exceeds the maximum limit (https://docs.cloud.google.com/dialogflow/quotas#size), use the Cloud Storage option.
- If you use source control versioning, export in the JSON format. On restore, Dialogflow CX determines the file format automatically.
- An export includes all agent data except flow versions (only the flow versions used in the selected environment are exported) and environments other than the selected one.
- A restore overwrites all target agent data (including all flow versions) except: environments (custom environments remain unchanged; flow versions they reference keep existing but are not listed or selectable), the association to a Vertex AI Agents App (`engine` in `GenAppBuilderSettings`, so data store agents can only be restored into other existing data store agents), and data store references, which are overwritten as described in Notes.

### Delete

- Console: choose the project, open the menu for an agent, click the delete button, confirm.
- API: `delete` method of the `Agent` type. You need a role that provides full access or edit access.

### Agent data

Intents, entity types, webhooks, flows, pages and route groups are associated with an agent.

### Smart endpointing

- Supported STT models include any long-form model (for example, `phone_call`). Only the `en-US` language is supported. If using a short model, this enables the cloud speech endpointing.
- Waiting timeout: for a numeric parameter, the additional time Dialogflow CX waits for the user to provide more input; a grace period before the speech timeout is triggered.
- Faster Endpointing: real-time analysis distinguishes a natural pause from the completion of an utterance; if the user has finished speaking, Dialogflow CX terminates the stream early.
- Natural Conversational Feedback: Dialogflow CX can dynamically extend the STT timeout or inject backchanneling cues (for example "mm hmm") if the user pauses mid-utterance.

## Options / Props

### Agent reference (protocol and version)

| Protocol | V3 | V3beta1 |
|----------|----|---------|
| REST | Agent resource (https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents) | Agent resource (https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents) |
| RPC | Agent interface (`google.cloud.dialogflow.cx.v3.Agents`) | Agent interface (`google.cloud.dialogflow.cx.v3beta1.Agents`) |
| C++ | AgentsClient | Not available |
| C# | AgentsClient | Not available |
| Go | AgentsClient | Not available |
| Java | AgentsClient | AgentsClient |
| Node.js | AgentsClient | AgentsClient |
| PHP | Not available | Not available |
| Python | AgentsClient | AgentsClient |
| Ruby | Not available | Not available |

## Notes

- Warning: "Google will no longer export raw value credentials for OpenAPI Tools and Webhooks, starting Dec 14, 2026. You should migrate to store your credentials in Secret Manager." (see the Webhook and Tool documentation; Secret Manager itself is in `gcp-security`).
- If you previously exported agents, flows, playbooks or tools containing raw credentials, review those exports and rotate the exposed credentials (release notes, December 14, 2026).
- Caution: deleting an agent cannot be undone; export the agent for a backup first. Try deletion in a disposable project first. Deleting a project deletes all Dialogflow CX agents and data associated with the project immediately.
- Data store references on restore: if the target agent is not associated with an App, restoring an agent with data store references fails with an error. If it is associated, data store references get the target App's project ID and location; the collection ID and data store ID stay the same, so add matching data stores to the target App before the restore. Example: `projects/123/locations/eu-west2/collections/default_collection/dataStores/myDataStore1` becomes `projects/321/locations/us-east1/collections/default_collection/dataStores/myDataStore1`.
- To restore a data store agent, the target agent must have been created as a data store agent.
- In the API and exported data a Vertex AI Agents App is called a GenAppBuilder Engine (`genAppBuilderSettings.engine` in `agent.json`).
- The source also shows a GitHub export / restore guide (https://docs.cloud.google.com/dialogflow/cx/docs/concept/github).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/agent (retrieved 2026-11-28; export warning re-checked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [agent-settings.md](./agent-settings.md)
- [region.md](./region.md)
- [basics.md](./basics.md)
