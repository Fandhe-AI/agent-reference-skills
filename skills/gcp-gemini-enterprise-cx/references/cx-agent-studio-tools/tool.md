---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool
---

# Tools in CX Agent Studio

Tools connect a CX Agent Studio agent to external systems or to inline code supplied to the agent, so the agent can fetch, update, format, or analyze information. This page covers creating, attaching and testing a tool, the list of available tool types, the synchronous and asynchronous execution types, and Integration Connector tools.

## Signature / Usage

### Test a tool

Open the tool panel, click **Test Tool**, and provide input as defined by the tool schema. For a schema with `place` and `city` properties:

```json
{
  "place": "automobile repair center",
  "city": "austin texas"
}
```

### Asynchronous execution context tag

When the actual response of an asynchronous tool is available, it is included in the agent context as a context tag, for example:

```text
<context>function [<tool_name>] completed with response <response JSON></context>
```

### Conversation flow for asynchronous execution type

1. The agent triggers a function call and waits for the response, for example an order status tool.
2. The tool immediately returns a `function_response` containing a pending status, such as `"status": "pending"`.
3. The agent should be instructed how to handle pending responses, for example "Ask the user if they have any other questions while you are fetching order status".
4. The actual tool response becomes available to the agent as a context tag.

### Integration Connector tools: create a connection

Connector tools let an agent perform actions using Connections configured in Integration Connectors. Each connector tool is configured with a single Connection and one or more actions; several tools can be created for one Connection to group different actions for the agent.

- Navigate from the agent builder to **Tools** > **Create**.
- Select the **Integration connector** tool type.
- Select your chosen connector type.
- Use the **Create Connection** button, which opens Integration Connectors creation with a number of fields pre-filled. Alternatively create the connection directly in Integration Connectors.

Supported connector types: AlloyDB, Asana, Azure AD (Entra ID), BigQuery, Box, Cloud Search, Cloud Spanner, Cloud SQL - MySQL, Cloud SQL - PostgreSQL, Cloud SQL - SQL Server, Cloud Storage, Cloud Translation, Confluence, Couchbase, DocuSign, Dropbox, Dynamics 365, Elasticsearch, Email, Enterprise License Manager, Firestore, FreshBooks, FTP, GitHub, Gmail, Google Analytics, Google Calendar, Google Classroom, Google Cloud Natural Language, Google Contacts, Google Docs, Google Forms, Google Sheets, Google Slides, Greenplum, Instagram, Jira Cloud, Jira Service Management, Kintone, Magento, Mailchimp, MariaDB, Meta Ads, Microsoft Teams, Monday, MongoDB (version 2), Neo4j, OneDrive, Oracle DB (version 2), PayPal, PostgreSQL, Salesforce, Salesforce Marketing Cloud, SAP HANA, SAP SuccessFactors, ServiceNow, SharePoint, Shopify (version 1), Slack, Stripe, Trello, WordPress, Workday, Zendesk.

## Options / Props

### Available tools

| Tool | Description |
|---|---|
| A2A Protocol | Connect your agent to external agents using the A2A messaging standard. (Preview) |
| Agent as a tool | Reuse capabilities of agents without handing off to another agent. |
| Client function tools | Code tools that are executed on the client side, not by the agent. |
| Confluence tools | Connect your agent to a Confluence instance. |
| Data store tools | Provide AI-generated agent responses based on website content and uploaded data. |
| File search tools | Upload file or provide RAG knowledge base to an agent. |
| Google Maps tools | Connect your agent to Google Maps. (Preview) |
| Google Search tools | Connect your agent the power of grounding with Google Search. |
| Integration Connector tools | Create tools that utilize your configured Connections. |
| Jira tools | Connect your agent to a Jira instance. |
| MCP tools | Connect to a MCP server. |
| OpenAPI tools | Connect to an external API using an OpenAPI schema. |
| Python code tools | Provide Python code as a tool for your agent. |
| Salesforce tools | Connect your agent to a Salesforce instance. |
| Service Now tools | Connect your agent to a Service Now instance. |
| SharePoint tools | Connect your agent to a SharePoint instance. |
| System tools | Built-in tools that can be used by the agent to perform common tasks. |

## Notes

- To create a tool: click the tool icon on the right side of the agent builder, select a tool type, provide the requested information, use snake case for the tool name. Tool descriptions are supplied to agent models.
- To use a tool in an agent: hover over an agent, click **Add tool**, select a tool, and describe how the tool should be used in your agent instructions.
- Interactive UI components for agent responses are configured as Widgets under **Build** in the CX Agent Studio console, not as a tool type.
- After directly testing a tool you can also test it with Preview agent.
- The model extracts argument values from the conversation using the tool's parameter schema and descriptions, so give parameters clear names and descriptions. Supply session data with `$context` variables, `context.variables` or `before_tool_callback` instead of having the model copy it (see [variable.md](../cx-agent-studio-overview-build/variable.md)).
- Execution type is set in the **Advanced** tab of tool configuration. Synchronous (blocking): the agent does not generate any response until the tool response is available; these tools should ideally have low latency (less than 5 seconds). Asynchronous (non-blocking): the agent proceeds with a "pending" response and keeps talking to the user; ideally used for tools with 5-60 second response latencies.
- Best practices: write semantically meaningful tool names and high quality descriptions. For asynchronous tools, instruct the agent that the tool is asynchronous and initially returns a pending response, how to respond when it returns "pending", when the actual response is available, and when the tool returns an error.
- The source shows Console click-paths only; the Confluence, File search, Google Maps, Google Search, Jira, Salesforce, Service Now, SharePoint tool pages and the Widgets page are outside this scope.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Integration Connector tools: connections must be in the same location as your agent in order to use them to create a connector tool.
- Integration Connector actions, entity CRUD operations: each Connection has entities that correspond to objects of the data source (BigQuery: tables; Salesforce: objects such as Order or Case), with Create (creates an entity with specified field values), List (filter-based search of entity instances), Update (filter-based method for altering entity field values), Delete (deletes an entity) and Get (retrieves a single entity using the entityId). The Get operation can only fetch a single record from an entity that has a primary key; it is often more practical to use List with a `filterClause`.
- Integration Connector actions, connector-specific actions: many connectors support an `ExecuteCustomQuery` action that runs a SQL query against the data source, where entities can be referenced as tables; additional actions differ per connector type (for example the BigQuery and Salesforce connector actions).
- Integration Connector input / output fields: selecting specific input or output fields for an action limits its complexity for the agent. A set of output fields reduces the tool response size (helpful if token limits are a concern) and exposes only the relevant fields.
- Integration Connector authentication: if the connection allows authentication override, the tool can be configured to pass through credentials from specified session parameters. The agent builder is responsible for how these credentials are populated into the session parameters; the tool passes them through to the data source when its actions are called. Not in the official docs: do not put real credentials in the session parameters used for authentication override unless you have confirmed that they are not recorded in the conversation history or in traces; see the credential stop condition under [Injecting session context variables](./open-api.md#injecting-session-context-variables) and the `state update` quote there.
- Integration Connector Create/Update/Delete actions change data in the connected system; try them against a disposable data source first.
- Distance line: Integration Connector tools are the CX Agent Studio tool type on top of Integration Connectors; Integration Connectors and Application Integration themselves are covered by the gcp-integration skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/connector (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [open-api.md](./open-api.md)
- [python.md](./python.md)
- [function.md](./function.md)
- [data-store.md](./data-store.md)
- [a2a-protocol.md](./a2a-protocol.md)
- [agent-as-tool.md](./agent-as-tool.md)
- [system.md](./system.md)
