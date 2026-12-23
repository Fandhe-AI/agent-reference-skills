---
source: https://docs.cloud.google.com/apigee/docs/apihub/register-agents
---

# Register A2A agents

API hub catalogs AI agents that use the Agent2Agent (A2A) protocol alongside your APIs and MCP APIs (Preview). You register an agent as an API resource with the **A2A** API style and the **Agent** service type, then upload its A2A agent card as a specification; API hub parses the card and creates one skill for each skill that the card declares. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

In the Console: **API hub > APIs > Register > Agent** (the **Register Agent** page opens with API style `A2A` and service type `Agent`). Then add a version and upload the agent card with the **A2A Agent Card** specification type.

### Register an agent (Create API)

```bash
curl -X POST -H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis?api_id=API_ID" \
-d '{
  "display_name": "DISPLAY_NAME",
  "description": "DESCRIPTION",
  "owner": {
    "display_name": "OWNER_DISPLAY_NAME",
    "email": "OWNER_EMAIL"
  },
  "api_style": {
    "enum_values": {
      "values": [
        {
          "id": "a2a"
        }
      ]
    }
  },
  "service_type": {
    "enum_values": {
      "values": [
        {
          "id": "agent"
        }
      ]
    }
  }
}'
```

### Upload the agent card (Create Spec)

After you create a version for the agent:

```bash
curl -X POST -H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs?spec_id=SPEC_ID" \
-d '{
  "display_name": "SPEC_DISPLAY_NAME",
  "spec_type": {
    "enum_values": {
      "values": [
        {
          "id": "a2a-agent-card"
        }
      ]
    }
  },
  "contents": {
    "contents": "BASE64_AGENT_CARD",
    "mime_type": "application/json"
  }
}'
```

To reject an agent card that fails validation instead of storing it without skills, add `"parsing_mode": "STRICT"` to the request body.

## Options / Props

### How agents are represented

| Element | Description |
|---|---|
| API resource | System attributes **API style** = `A2A` (how you call the agent) and **Service type** = `Agent` (what the service is). |
| Specification | The A2A agent card (A2A protocol v0.3 or v1.0) on an API version, spec type **A2A Agent Card**. The card's endpoints and agent version are stored with the specification. |
| Skills | One per skill in the card, keeping ID, name, description, tags, examples, input and output modes, and security requirements. |

### Placeholders

| Name | Description |
|---|---|
| `HUB_PROJECT` / `HUB_LOCATION` | Project ID and location of the API hub instance. |
| `API_ID` / `VERSION_ID` / `SPEC_ID` | IDs of the agent's API resource, version and specification. |
| `DISPLAY_NAME` / `DESCRIPTION` | Display name and description of the agent. |
| `OWNER_DISPLAY_NAME` / `OWNER_EMAIL` | Display name and email address of the agent owner. |
| `SPEC_DISPLAY_NAME` | Display name of the specification. |
| `BASE64_AGENT_CARD` | Base64-encoded contents of the A2A agent card JSON file. |

### Parsing rules

| Rule | Detail |
|---|---|
| Matching | The **A2A Agent Card** type is parsed only for versions with the `A2A` API style, and an `A2A` version parses only that type. Other combinations are stored without parsing. |
| Size | An agent card can't exceed 10 MB. |
| Required fields | The fields the A2A protocol requires, such as the card's `name`, `description`, `version`, `capabilities`, `defaultInputModes`, `defaultOutputModes` and `skills`, and each skill's `id`, `name`, `description` and `tags`. |
| Validation failure | No skills are created. By default the card is still uploaded; to reject it, select **Restrict upload of specification file containing error(s)** or set `parsingMode` to `STRICT` in the API. |
| Skill lifecycle | Skills are created only by parsing an agent card (not with the Operations API). Deleting the agent card specification deletes its skills. |

## Notes

- Preview (agent registration), subject to the Pre-GA Offerings Terms.
- To view only agents in the API list, select the **Agent** filter tag (shown when the **Agent** service type is available in your instance). The **Skills** table of the version with the card lists ID, name, tags and spec name.
- Agents can also be discovered from AWS Bedrock AgentCore and Azure AI Foundry with plugins; see [plugin-instances.md](./plugin-instances.md).
- The manage-third-party-plugins page cautions that metadata imported by plugins (including full A2A agent cards) is stored in API hub and visible to users who have access to your API hub instance. The register-agents page has no such caution for a card you upload yourself; applying the plugin caution to it as well, don't put secrets or personal data in the card.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/register-agents (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/specs-intro (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-third-party-plugins (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [plugin-instances.md](./plugin-instances.md)
- [mcp-apis.md](./mcp-apis.md)
- [manage-specifications.md](../apihub-apis-specs-attributes/manage-specifications.md)
