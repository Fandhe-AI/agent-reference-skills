---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/flow
---

# Dialogflow CX flows

Flows define conversation topics and their conversational paths in a Dialogflow CX agent. Every agent has one Default Start Flow; more complex agents add flows (for example *food order*, *customer information*, *confirmation* for a pizza delivery agent), which different team members can build and maintain.

## Signature / Usage

### Default Start Flow ID

The Default Start Flow is created automatically when an agent is initialized and cannot be deleted. In the API it is referenced with this flow ID:

```text
00000000-0000-0000-0000-000000000000
```

### Start page

Every flow has a **Start** page that becomes the active page when the flow is activated. A start page has no parameters and no response messages; it can still send a message through intent propagation, a `true` condition route with a fulfillment response (or a transition to a normal page with entry fulfillment), or custom events. To reference a flow's start page in runtime API requests, use `START_PAGE` as the page ID. To change a start page at design time, use `get` and `patch/update` on the `Flow` type.

### Operations (REST resource `Flow`, versions v3 and v3beta1)

- Create a flow: `create`
- Read / update flow data and settings: `get`, `patch/update`
- Delete a flow: `delete`
- Train a flow: `train`
- Export a flow: `export`
- Import a flow: `import`

Pages of a flow use the `get` and `patch/update` methods of the `Page` type. REST references: [Flow v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.flows), [Flow v3beta1](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3beta1/projects.locations.agents.flows), [Page v3](https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest/v3/projects.locations.agents.flows.pages).

### Data associated with a flow

- Pages: Pages that make up the flow.
- Routes: Routes available when the flow's start page is active. Intent-based routes can also be triggered while other flow pages are active.
- Event handlers: Handlers that may be called when the flow is active.

### Flow settings

- Display name: A human-readable name of the flow.
- Description: A description of the flow.
- ML settings: Also accessed and described in Agent ML settings.
- Language auto detection: Languages in which Dialogflow CX should automatically recognize and respond.
- Flow lock: A locked flow cannot be edited (see below). Cannot be changed if the lock is enabled at the agent level.
- Advanced speech settings: Can optionally override the same agent speech settings.
- Speech adaptation settings: Flow-level speech adaptation settings.
- Input parameters: Parameters from the task playbook that are made available to the flow.
- Return parameters: Parameters that the flow returns to a task playbook.

### Flow lock effects

- Pages: Cannot be created, edited, or deleted.
- Versions: Cannot be created, edited, or deleted.
- Flow-level route groups: Cannot be created, edited, or deleted.
- Agent-level route groups referenced by a locked flow or any page under it: Cannot be deleted, but can still be edited.

### Export options

- Data export (select the **raw data** format): Exports the flow as raw data for import into any agent. Resources referenced by the flow (intents, entities, and webhooks) are included.
- Diagram export (Preview; select the **XML** format): Exports the flow as a visual diagram in draw.io XML format, importable into tools such as Lucidchart or diagrams.net. Not available for agents using CMEK.
- Include referenced flows: Exports the target flow and all recursively referenced flows with no maximum depth. All exported flows and their transitions are preserved during import.

### Import conflict resolution

Importing a flow also imports its referenced global resources (intents, entities, webhooks). If the target agent has resources with the same display names, Dialogflow CX shows a summary and offers:

- Replace existing resources: Source agent resources overwrite target agent resources.
- Import as new resources: Source agent resources are added with a distinctive suffix in the name.
- Keep original resources: Target agent resources are unchanged.

## Notes

- The Default Start Flow cannot be deleted.
- Deleting a flow is destructive; try it in a disposable project first. Replacing existing resources on import overwrites the target agent's resources.
- Import validation (release notes, December 7, 2026): `Flows.ImportFlow` runs the same full webhook validation as `Webhooks.CreateWebhook` / `UpdateWebhook` on every webhook written by `IMPORT_STRATEGY_CREATE_NEW`, `IMPORT_STRATEGY_THROW_ERROR`, `IMPORT_STRATEGY_REPLACE` and non-conflicting `IMPORT_STRATEGY_KEEP`. The import fails if a written webhook uses a non-HTTPS webhook or OAuth `token_endpoint` URL, a malformed Secret Manager secret version path, a cross-region Service Directory configuration, or a configuration exceeding agent system limits. Conflicting webhooks skipped under `IMPORT_STRATEGY_KEEP` are not re-validated.
- The source also shows Console steps for each task and a table of client library links (C++, C#, Go, Java, Node.js, Python; PHP and Ruby are "Not available"; v3beta1 clients exist only for Java, Node.js and Python).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/flow (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 7, 2026; retrieved 2026-12-24)

## Related

- [page.md](./page.md)
- [handler.md](./handler.md)
- [condition.md](./condition.md)
- [intent.md](./intent.md)
