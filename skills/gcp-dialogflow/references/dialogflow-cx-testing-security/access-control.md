---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/access-control
---

# Access control

Roles control the access granted to principals who collaborate on an agent or call it. Configure access with the Conversational Agents console (Dialogflow CX agent roles, agent-level) or with the Google Cloud console and IAM (project-level and agent-level IAM roles).

## Signature / Usage

### IAM condition restricting a role to one agent

```json
{
    "expression": "resource.name.startsWith(\"projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID\")",
    "title": "For Dialogflow CX Agent AGENT_ID"
}
```

A service account with this condition can only call the Dialogflow CX API for the specified agent, not for other agents in the project. Add it in the Google Cloud console: select principal > edit > **Add condition**, title `For Dialogflow CX Agent AGENT_ID`, condition editor expression above.

### Agent sharing in the Conversational Agents console

**Agent Settings** > **Share** tab > **Add**: email, type (User / Group / Service Account), **Dialogflow Reader** is added by default (required for console access), choose role types; Flow Editor and Environment Editor roles can be scoped to specific flows / environments (default **All**); optional expiration date.

### Grant users access to query an agent

When users call the agent with their own credentials (such as an authenticated Dialogflow CX Messenger integration), use a least-privilege custom role with only `dialogflow.sessions.detectIntent` and `dialogflow.sessions.streamingDetectIntent` instead of **Dialogflow API Client** (`roles/dialogflow.client`). These commands create the role, grant it for one agent, and grant **Service Usage Consumer** in a separate, unconditional binding (agent-scoped conditions don't match `serviceusage.services.use`, which is checked on the project). To grant access to all agents in the project, set the first `--condition` flag to `None`.

```bash
gcloud iam roles create dialogflowEndUser --project=PROJECT_ID \
    --permissions=dialogflow.sessions.detectIntent,dialogflow.sessions.streamingDetectIntent
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="group:END_USER_GROUP_EMAIL" \
    --role="projects/PROJECT_ID/roles/dialogflowEndUser" \
    --condition='expression=resource.name.startsWith("projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID"),title=AGENT_ID'
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="group:END_USER_GROUP_EMAIL" \
    --role="roles/serviceusage.serviceUsageConsumer" --condition=None
```

## Options / Props

### Dialogflow CX agent roles (Conversational Agents console)

| Agent role | Summary | IAM role |
|---|---|---|
| Conversational Reader | Read access to query (not detect intent) the agent from console or API. | Dialogflow > Dialogflow API Reader (`roles/dialogflow.reader`) |
| Conversational Admin | Full access to create, update, query, detect intent, and delete the agent. | Dialogflow > Dialogflow API Admin (`roles/dialogflow.admin`) |
| Conversational Client | Access to detect intent. | Dialogflow > Dialogflow API Client (`roles/dialogflow.client`) |
| Service Agent | See Service Agents docs. | See Service Agents docs. |
| Flow editor | Update, query a specific flow; create, update, delete, query its pages, route groups and versions. | Dialogflow > Dialogflow Flow editor (`roles/dialogflow.flowEditor`) |
| Environment editor | Update, query a specific environment; create, update, delete, query its experiments. | Dialogflow > Dialogflow Environment editor (`roles/dialogflow.environmentEditor`) |
| Entity Type Admin | Create, update, delete, query entity types. | Dialogflow > Dialogflow Entity Type Admin (`roles/dialogflow.entityTypeAdmin`) |
| Intent Admin | Create, update, delete, query intents. | Dialogflow > Dialogflow Intent Admin (`roles/dialogflow.intentAdmin`) |
| Test Case Admin | Create, update, delete, query test cases. | Dialogflow > Dialogflow Test Case Admin (`roles/dialogflow.testCaseAdmin`) |
| Webhook Admin | Create, update, delete, query webhooks. | Dialogflow > Dialogflow Webhook Admin (`roles/dialogflow.webhookAdmin`) |

### Common IAM roles

| IAM role | Permission summary |
|---|---|
| Project > Owner (`roles/owner`) | Full access to all project resources and agents; can detect intent. |
| Project > Editor (`roles/editor`) | Edit access to all project resources and agents; can detect intent. |
| Project > Viewer (`roles/viewer`) | Read access; cannot use the simulator; cannot detect intent. |
| Project > IAM Admin (`roles/resourcemanager.projectIamAdmin`) | Edit access to Dialogflow CX agent roles configuration. |
| Project > Browser (`roles/browser`) | Read project hierarchy; no agent access in the console; cannot detect intent. |
| Dialogflow > Dialogflow API Admin (`roles/dialogflow.admin`) | Full access to Dialogflow CX resources; can detect intent. |
| Dialogflow > Dialogflow API Client (`roles/dialogflow.client`) | Session access (detect intent); limited console access; can list and read conversation history across all agents in the project (for end users, use a custom role instead). |
| Dialogflow > Conversational Agents console Agent Editor (`roles/dialogflow.consoleAgentEditor`) | Full access via Google Cloud console; edit access to most agent data in the Conversational Agents console; can detect intent. |
| Dialogflow > Dialogflow API Reader (`roles/dialogflow.reader`) | Read access; cannot use the simulator; cannot detect intent. |
| Discovery Engine Admin (`roles/discoveryengine.admin`) | For users creating data store agents with the Vertex AI Agents user interface. |

## Notes

- OAuth scopes: access to the Dialogflow CX API requires one of `https://www.googleapis.com/auth/cloud-platform` (access to all project resources) or `https://www.googleapis.com/auth/dialogflow` (access to Dialogflow CX resources). Google client libraries handle OAuth for you; a client of your own may need its own OAuth flow, and when it uses OAuth for requests that access Cloud Storage it must use the `cloud-platform` scope.
- The role IDs in the tables are given next to the source's display names (from the IAM roles reference); the IAM roles reference names `roles/dialogflow.consoleAgentEditor` "Dialogflow Console Agent Editor". The source's table also links the IAM role definition pages in a third column, not reproduced here.
- Project Owner and Editor give full or edit access to all Google Cloud project resources and agents, and Dialogflow API Admin full access to all Dialogflow CX resources; the agent roles and the IAM condition above restrict access to one agent or its child resources.
- Access terms: Full access (modify access, create, delete, edit, read), Edit access, Session access (runtime methods such as detecting intent, updating context / session entities, Agent Assist interactions), Read access. Modifying agent access needs full access; deleting an agent needs full or edit access.
- The console simulator calls `detectIntent`, which writes session state, so using the console or `detectIntent` / `streamingDetectIntent` needs full, edit or session access.
- The Conversational Agents console shows only principals with these agent roles and agent-specific conditions; principals added in the Google Cloud console with other roles or conditions do not appear there. Grant agent roles to user emails for console access in the Conversational Agents console. Role changes can take a delay to apply. Opening agent-role configuration needs the Project IAM Admin role.
- The Project Owner role is granted by default to the project creator; project-level access and roles without a CX agent-role counterpart need the Google Cloud console.
- Requests that access Cloud Storage use the caller's authentication, so it needs both Dialogflow CX and Cloud Storage permissions.
- Playbook tool access: search permissions for `dialogflow.tools` and build custom roles.
- The **Dialogflow API Client** role and the **Conversational Client** agent role are intended for trusted clients; they include `dialogflow.conversations.list` and `dialogflow.conversations.get`. IAM bindings are additive, so when updating an existing integration also remove any such bindings for users.
- Anyone who can detect intent on the agent and knows a session ID can access that session. Generate each session ID with a cryptographically secure random generator (such as `crypto.randomUUID()`), use a new one per conversation and never share it across users.
- Distance line: IAM in general, service accounts and ADC belong to `gcp-foundation`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/access-control (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [multi-project.md](./multi-project.md)
- [security-settings.md](./security-settings.md)
