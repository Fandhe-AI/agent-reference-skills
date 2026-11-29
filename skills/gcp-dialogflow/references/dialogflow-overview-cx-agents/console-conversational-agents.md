---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/console-conversational-agents
---

# Conversational Agents Console and Dialogflow CX Console (Deprecated)

The Conversational Agents console is a UI for creating agents that use generative playbooks, generative data stores, and deterministic flows. It includes the features of both the deprecated Dialogflow CX console and the Vertex AI Agent Builder console. This page also summarizes the deprecated Dialogflow CX console.

## Signature / Usage

### Same Dialogflow API for all consoles

Agents created with the Conversational Agents console, the Dialogflow CX console or the Vertex AI Agent Builder console use the same Dialogflow API. For example, a REST `get` of an agent (`TOKEN` is an access token of the calling service account):

Adapted (not in the official docs): added the missing `\` line continuations; without them the shell runs `curl -X GET` alone.

```bash
curl -X GET \
    -H "Authorization: Bearer TOKEN" \
    "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID"
```

### Create an agent

- With a prebuilt agent: open the Conversational Agents console (https://conversational-agents.cloud.google.com), select or create a project, click Create agent, click Use a prebuilt agent, select one and follow the installation instructions.
- With playbooks or flows: Create agent, Build your own, provide an agent name, location, time zone and default language, choose a Conversation start option (Playbook for a generative playbook, Flow for a deterministic flow), then Create. The console loads the editor page for the default playbook.
- With data store handlers: Create agent, Create a Q&A Agent; you are redirected to the Builder console.

### Simulator

- Settings: Agent environment; Start resource (playbook or flow to receive the first input); Model or page (the generative model if the start resource is a playbook, a page if it is a flow).
- Input types (type `@` in the simulator input): Channel (sent as a query parameter), DTMF (Touch-Tone input for telephony), End-user metadata (a contextual hint as a JSON object for generative AI, for example for data store fulfillment or tool input), Event, Cloud Storage uri (a file to upload for images and documents that provide context to the generative AI), Parameter (new parameters or preset values for existing parameters), Parameter scope.
- Controls: Debug trace, Original response, Show latency, Create test case, Undo, Replay conversation, Reset conversation, Options (webhook toggle, partial responses, sentiment analysis), Save as example.

### Dialogflow CX console (deprecated)

- The Dialogflow CX console graphs each flow as a conversational state machine diagram. It is different from the Google Cloud Console, which manages Google Cloud-specific settings such as billing.
- The agent selector selects, creates, creates prebuilt, exports and restores, and deletes agents, configures location settings, and filters agents by location.
- The agent builder has numbered panels: console menu (1), project and agent selection (2), search bar and task indicator (3), Build and Manage tabs (4; Build manages flows and pages, Manage holds intents, entity types, webhooks and other resources), graph settings (5), agent settings and simulator buttons (6), graph (7), editing and simulator panels (8).
- Graph transition colors: blue for intent requirements or intent and condition requirements; orange for condition requirements only; cyan for event handlers; grey for other transitions (for example, a mixture of the above).
- Simulator: in most cases use the draft environment and default start flow. Input types are Parameter, Event and DTMF. Session state (active flow and page, parameter values, execution steps) is shown next to the conversation. You cannot set a parameter value to null, and conversations created using the simulator are inaccessible using API methods.

## Options / Props

### Top row navigation

| X | Item |
|---|---|
| Project | The selected project. |
| Agent | The selected agent. |
| Language | The selected language to be used when entering language-specific data, and the Manage Languages option which brings you to flow language settings. |
| Search | Used to search, filter, and access core resources within the agent. |
| Collaborators | Collaborators that have access to the agent. |
| Export/Import agent | Agent export and import. |
| Change history | Agent change history. |
| Settings | Agent settings. |
| Publish agent | A convenience button for setting up Dialogflow CX Messenger. |
| Simulator | The simulator used for testing the agent. |
| Help | Links to documentation and other help content. |
| Feedback | Used to provide product feedback. |

### Left navigation

| X | Item |
|---|---|
| Playbooks | List, create, and edit generative playbooks. |
| Flows | Visualize, create, and edit deterministic flows. |
| Tools | List, create, and edit playbook tools. |
| Prebuilts | Import ready to use prebuilt agents for a variety of common use cases. |
| Test Cases | List and define test cases to regularly verify agent behavior. |
| Conversation History | View the conversation history. |
| Environments | Create and edit various deployment environments. |
| Versions | Snapshot flow and playbook versions. |
| Integrations | Integrate your agent with ready to use user interfaces and other conversation platforms. |
| Conversation Profiles | List, create, and edit conversational profiles for advanced telephony use cases. |

## Notes

- Deprecated: "The Dialogflow CX console has been replaced by the Conversational Agents console." (Dialogflow CX console source page, linking https://docs.cloud.google.com/dialogflow/docs/release-notes#October_16_2025)
- Agents previously built with the Dialogflow CX console or the Vertex AI Agent Builder console can be accessed by the Conversational Agents console.
- The console supports all regions previously supported by the Dialogflow CX console or the Vertex AI Agent Builder console.
- Pricing is the same as for agents created with the Dialogflow CX console; agents that use generative features such as playbooks, data stores, generators, or generative fallback for a request are charged as generative requests. See https://cloud.google.com/products/conversational-agents/pricing.
- The source gives `{"firstName": "John", "lastName": "Doe"}` as an End-user metadata example.
- Corrected from the official docs: the request block (from the multi-project page) writes `curl -X GET` and `-H "Authorization: Bearer TOKEN"` on lines without a trailing `\`.
- Distinct from CX Agent Studio (`gcp-gemini-enterprise-cx`); Agent Search data stores are in `gcp-agent-search`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/console-conversational-agents (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/console (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/multi-project

## Related

- [agent-settings.md](./agent-settings.md)
- [agent.md](./agent.md)
- [region.md](./region.md)
