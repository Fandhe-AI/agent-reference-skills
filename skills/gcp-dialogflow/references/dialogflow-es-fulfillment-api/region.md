---
source: https://docs.cloud.google.com/dialogflow/es/docs/how/region
---

# Dialogflow ES regions and data residency

Dialogflow data residency keeps your data-at-rest physically within a geographical region or location; when a region is specified, data-at-rest is not replicated outside the region. Pricing is the same for all regions. Regionalization and data residency do not apply to data-in-use or data-in-transit.

## Signature / Usage

### REST endpoints

Supply a `location` URL path parameter (`global` for the global region). For the `global` region use the hostname `dialogflow.googleapis.com`; for all other regions use `[REGION_ID]-dialogflow.googleapis.com`. Examples:

Adapted (not in the official docs): the source's `/agents/` path segment is replaced with the singular `/agent` resource that the ES (v2) API uses.

```text
https://dialogflow.googleapis.com/v2/projects/PROJECT/locations/global/agent
https://asia-northeast1-dialogflow.googleapis.com/v2/projects/PROJECT/locations/asia-northeast1/agent
```

### Client libraries

Set the Dialogflow service endpoint to one of:

```text
dialogflow.googleapis.com:443
REGION_ID-dialogflow.googleapis.com:443
```

Set the session name to:

```text
projects/PROJECT_ID/locations/REGION_ID/agent/sessions/SESSION_ID
```

## Options / Props

### Available regions

| Country grouping | Geographical location | Region ID |
|---|---|---|
| Europe | Belgium | `europe-west1` |
| Europe | London | `europe-west2` |
| Asia Pacific | Sydney | `australia-southeast1` |
| Asia Pacific | Tokyo | `asia-northeast1` |
| Global | Dialogflow serving is global, data-at-rest is within US | `global` (preferred) or no region (default) \* |

## Notes

- Corrected from the official docs: the source's examples are "`https://dialogflow.googleapis.com/v2/projects/PROJECT/locations/global/agents/`" and "`https://asia-northeast1-dialogflow.googleapis.com/v2/projects/PROJECT/locations/asia-northeast1/agents/`". In the local `dialogflow.v2.json` and `dialogflow.v2beta1.json` Discovery documents no method path contains `/agents`; the ES agent is the singleton `agent`, for example `dialogflow.projects.locations.getAgent` (`GET v2/projects/{projectsId}/locations/{locationsId}/agent`), with child resources under it such as `dialogflow.projects.locations.agent.intents.list` (`v2/projects/{projectsId}/locations/{locationsId}/agent/intents`) and `dialogflow.projects.locations.agent.sessions.detectIntent` (`v2/projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}:detectIntent`). The plural `agents` collection belongs to the CX (v3) API.
- Footnote `*` on the `global` row: calls to the `global` region may have higher latency when called from outside of the US. Prefer a more specific region that is closer to your services and end-users, if possible.
- Regions are used for regulatory or policy requirements on where data must reside, and for latency (for example, UK customers using `europe-west2` can expect better latency).
- Data-at-rest includes all Dialogflow developer user and end-user data, for example: all agent resources set with console or API (intents, entities, etc.); all agent settings set with console or API; query history; validation results; model creation tasks; training tasks; long-running operation tasks.
- Every agent has an immutable region specified on creation. The console has a region drop-down (top left); you can only list or create agents for the selected region. The default region is `global`. You can create one agent per region for a Google Cloud project.
- If your agent was created in a non-default region, you must specify that region for both design-time and runtime API requests.
- Credentials: use the `GOOGLE_APPLICATION_CREDENTIALS` environment variable for client library credentials. If you manually provide a credentials file in code, set the scope to `https://www.googleapis.com/auth/cloud-platform` when generating your authentication credentials for a regionalized endpoint. The source also shows a Java fragment that does this when creating a `GoogleCredentials` object (`GoogleCredentials.fromStream(...)` with `.createScoped(...)`); omitted.
- Limitations: when a non-default region is selected in the Dialogflow Console, these features are not available: Integrations, Knowledge Connectors, Prebuilt Agents, Small Talk, Training tool.
- The APIs Explorer on the REST reference pages only supports the `global` region for API calls.
- To control the region in which logs are stored, see the Cloud logging guide (https://docs.cloud.google.com/dialogflow/es/docs/logging).
- This page covers Dialogflow ES regions; Dialogflow CX is covered by the CX categories of this skill.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/how/region (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-overview.md](./api-overview.md)
- [knowledge-connectors.md](./knowledge-connectors.md)
