---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project
---

# Multiple projects (consumer and resource projects)

You might create one Google Cloud project for authentication, quotas and billing, and additional projects for agent data. The project of the service account used for an API call is the consumer project; the project named in the request (the agent's project) is the resource project. One project can play both roles.

## Signature / Usage

In this request, the project of `AGENT_ID` is the resource project and the project of the service account used to generate `TOKEN` is the consumer project.

Adapted (not in the official docs): added the missing `\` line continuations so the command is a single valid shell command.

```bash
curl -X GET \
    -H "Authorization: Bearer TOKEN" \
    "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID"
```

## Options / Props

| Description | Consumer project (service account project) | Resource project (agent project) | Notes |
|---|---|---|---|
| Project that charges are incurred for | ✔ | | |
| Project that's bound to quotas | ✔ | | |
| Project that contains all agent data | | ✔ | |
| Projects for which you must enable the Dialogflow API | ✔ | ✔ | The Dialogflow CX API must be enabled for both project types. |
| Project that shows API usage on the Cloud console API dashboard | ✔ | | |

## Notes

- Corrected from the official docs: the original `curl -X GET` example continued onto the next lines without `\`, which the shell would run as separate commands.
- When consumer and resource projects are the same, agent data, charges and quotas are associated only with that project.
- Service accounts are owned by one project but can be given roles on other projects' resources (see access control).
- Pricing and quotas are on the Conversational Agents pricing and Dialogflow quotas pages.
- Distance line: service accounts and IAM in general belong to `gcp-foundation`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [access-control.md](./access-control.md)
- [export-bq.md](./export-bq.md)
