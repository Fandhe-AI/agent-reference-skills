---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/version
---

# Versions, environments, and change history

You can create multiple versions of agent flows, playbooks and tools and deploy them to separate serving environments. Editing changes the draft; a version is an immutable snapshot. Saving a draft deploys it to the default environment; versions are deployed to custom environments (for example testing, development, production). Dialogflow also keeps a change history of all agent modifications.

## Signature / Usage

### Specify an environment for session calls

For `detectIntent`, `streamingDetectIntent`, `matchIntent` and session entity REST calls, insert `environments/environment-id` between the `agent` and `sessions` path parameters. If no environment is specified, the default environment is used.

Adapted (not in the official docs): the host is `us-dialogflow.googleapis.com`, because the path names `locations/us`.

```text
https://us-dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/agents/my-agent-id/environments/6db409d7-57ac-41d7-83bd-89b8768e2745/sessions/my-session-id:detectIntent
```

### Specify flow versions for session calls

Provide the chosen flow versions in the `queryParams.flowVersions` field of the request body (REST JSON; `query_params.flow_versions` in the RPC request). The versions need not be referenced in any environment. In the console simulator choose **Test agent with specific flow versions**; for environments choose **Test agent in environment**.

### Manage versions and environments

- Versions: console **Shared Resources** > **Versions** (flows) or **Version History** on a playbook / tool; API methods of the `Version` type (V3 REST resource `projects.locations.agents.flows.versions`; V3beta1 also available).
- Environments: console **Shared Resources** > **Environments**; API methods of the `Environment` type (`projects.locations.agents.environments`).
- Load to draft: **Load to draft** on a flow version offers an option to overwrite agent-level data; the API `load` method has `allowOverrideAgentResources`.
- Compare versions: side-by-side tool for flow versions or the draft (not available for playbooks); REST `compareVersions` method.
- Version contents: for flows, intents, entities, webhooks, pages, route groups; for playbooks, only examples.
- Version list columns: Display name, Version ID, NLU Type, Creation timestamp, Status (a flow version is not ready to use until the status is **Ready**).
- To reference a draft flow, use `0` as the flow version ID.

### Change history

Each change history entry identifies what was changed, when the update occurred, and who performed it.

1. Open the Dialogflow CX console, select a project and find your agent.
2. Select the **Manage** tab, then **Change History**.
3. View and filter the results; select a change to open the diff view.

In the Conversational Agents console, the **Change history** button is in the upper-right menu ribbon of the project. In the API, use the `Changelog` type (table below).

## Options / Props

### Changelog API references

| Protocol | V3 | V3beta1 |
|---|---|---|
| REST | `projects.locations.agents.changelogs` | `projects.locations.agents.changelogs` |
| RPC | `Changelogs` (`google.cloud.dialogflow.cx.v3`) | `Changelogs` (`google.cloud.dialogflow.cx.v3beta1`) |
| C++ | `ChangelogsClient` | Not available |
| C# | `ChangelogsClient` | Not available |
| Go | `ChangelogsClient` | Not available |
| Java | `ChangelogsClient` (v3) | `ChangelogsClient` (v3beta1) |
| Node.js | `ChangelogsClient` (v3) | `ChangelogsClient` (v3beta1) |
| PHP | Not available | Not available |
| Python | `ChangelogsClient` (`dialogflowcx_v3`) | `ChangelogsClient` (`dialogflowcx_v3beta1`) |
| Ruby | Not available | Not available |

## Notes

- Always use versions for production traffic; a draft can break or be inconsistent with the trained model. Test drafts before promoting, and roll back to a previous version if problems are found.
- Always use environment-specific webhooks to test agent updates against webhook code without deploying that code to production.
- Changing a production version while sessions are active may cause agent errors for some sessions; plan the change during down-time or off-peak hours.
- Restoring a playbook version overwrites the draft playbook and its examples; restoring a tool overwrites the draft tool.
- To delete a version via API you must first remove all references to it in environments data.
- **Compare versions** is limited by 2MB response size; use the REST `compareVersions` method to overcome this limitation.
- Corrected from the official docs: the example URL starts with `https://dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/`. The regionalization page says that for REST calls "you must do both of the following": provide the region ID in the `location` path parameter, and "For the `global` region, use `dialogflow.googleapis.com` for the hostname. For all other regions, use `[region-id]-dialogflow.googleapis.com` for the hostname." (https://docs.cloud.google.com/dialogflow/cx/docs/concept/region, retrieved 2026-11-28). The URL above uses `us-dialogflow.googleapis.com` for `locations/us`; the same page also allows the US multi-regional endpoint for the `us` location.
- Corrected from the official docs: the source says to "provide the chosen flow versions in the `query_parameters.flow_versions` field of the request". In the `dialogflow.v3.json` and `dialogflow.v3beta1.json` Discovery documents, the request schemas of `dialogflow.projects.locations.agents.sessions.detectIntent` and `dialogflow.projects.locations.agents.sessions.matchIntent` (and the `environments.sessions` variants), `GoogleCloudDialogflowCxV3DetectIntentRequest` and `GoogleCloudDialogflowCxV3MatchIntentRequest` (`...V3beta1...` in v3beta1), have no `queryParameters` property; the field is `queryParams` (`GoogleCloudDialogflowCxV3QueryParameters`), whose `flowVersions` property is an array of strings. The RPC field name `query_params` is the one the playbook page uses (`DetectIntentRequest.query_params.llm_model_settings.model`, https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook, retrieved 2026-11-28).
- The source also links client library references (C++, C#, Go, Java, Node.js, Python) for `VersionsClient` and `EnvironmentsClient`; V3beta1 has no C++, C#, Go clients and PHP / Ruby are not available.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/version (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/change-history (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/region (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [test-case.md](./test-case.md)
- [experiments.md](./experiments.md)
- [access-control.md](./access-control.md)
