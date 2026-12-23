---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool
---

# Playbook tools

Tools connect playbooks to external systems to augment their knowledge and execute complex tasks. Use built-in tools or build customized ones: OpenAPI tools, data store tools, connector tools (Integration Connectors) and function tools (executed by your client). To test a tool, click **Test** above the tool pane, provide tool input and click **View Output**; the same feature is available when you add a tool to an example.

## Signature / Usage

### Built-in tool: Code Interpreter

Built-in tools are hosted by Google and can be activated without manual configuration. The agent is optimized to determine how and when to invoke them, but you can provide additional examples. Example schema:

Adapted (not in the official docs): `inputParameters` / `outputParameters` (arrays of `name` / `value` objects) were rewritten as the `ToolUse` fields `inputActionParameters` / `outputActionParameters` (objects keyed by the parameter name).

```json
{
  "toolUse": {
    "tool": "projects/PROJECT_ID/locations/LOCATION_ID/agents/AGENT_ID/tools/df-code-interpreter-tool",
    "action": "generate_and_execute",
    "inputActionParameters": {
      "generate_and_execute input": "4 + 4"
    },
    "outputActionParameters": {
      "generate_and_execute output": {
        "output_files": [
          {
            "name": "",
            "contents": ""
          }
        ],
        "execution_result": "8",
        "execution_error": "",
        "generated_code": "GENERATED_CODE"
      }
    }
  }
}
```

## Notes

- Built-in `Code Interpreter`: a Google first-party tool that combines code generation and code execution (data analysis, data visualization, text processing, solving equations or optimization problems).
- OpenAPI tools (schema, limitations, schema generation): [playbook-tool-openapi.md](./playbook-tool-openapi.md). OpenAPI inputs from session parameters, default values, authentication and private network access: [playbook-tool-openapi-auth.md](./playbook-tool-openapi-auth.md). Function tools and client-side execution: [playbook-tool-function.md](./playbook-tool-function.md). Data store tools: [data-store-handler.md](./data-store-handler.md).
- Corrected from the official docs: the source writes `"inputParameters": [{"name": "generate_and_execute input", "value": "4 + 4"}]` and `"outputParameters": [{"name": "generate_and_execute output", "value": {...}}]`. `ToolUse` in the `dialogflow` v3 and v3beta1 Discovery documents (`dialogflow.v3.json` and `dialogflow.v3beta1.json`, revision 20261106, `google-api-python-client` v2.202.0) has no `inputParameters` / `outputParameters`; its fields are `inputActionParameters` and `outputActionParameters`, each an object (`map<string, any>`). The adapted example renames the fields and turns each `name` / `value` pair into an object key and value. The Discovery documents confirm only the field names and the object type, not the keys inside; the keys are the source's parameter names.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### Connector tools

- Connector tool OpenAPI schemas are restricted strictly to in-document local references (release notes, December 14, 2026).
- Connector tools perform actions through connections configured in Integration Connectors. Each connector tool is configured with a single connection and one or more actions; you can create multiple tools for one connection to group different actions. Examples help agents call connector tools and use their responses.
- Supported connector types: AlloyDB for PostgreSQL, Asana, Azure AD (Entra ID), BigQuery, Box, Cloud Search, Cloud Spanner, Cloud SQL - MySQL, Cloud SQL - PostgreSQL, Cloud SQL - SQL Server, Cloud Storage, Cloud Translation, Confluence, Couchbase, DocuSign, Dropbox, Dynamics 365, Elasticsearch, Email, Enterprise License Manager, Firestore, FreshBooks, FTP, GitHub, Gmail, Google Analytics, Google Calendar, Google Classroom, Google Cloud Natural Language, Google Contacts, Google Docs, Google Forms, Google Sheets, Google Slides, Greenplum, Instagram, Jira Cloud, Jira Service Management, Kintone, Magento, Mailchimp, MariaDB, Meta Ads, Microsoft Teams, Monday, MongoDB (version 2), Neo4j, OneDrive, Oracle DB (version 2), PayPal, PostgreSQL, Salesforce, Salesforce Marketing Cloud, SAP HANA, SAP SuccessFactors, ServiceNow, SharePoint, Shopify (version 1), Slack, Stripe, Trello, WordPress, Workday, Zendesk.
- Create a connection from **Tools** > **Create** (select the **Connector** tool type and connector type, then **Create Connection**), or directly in Integration Connectors. Connections must be in the same location as the agent; connector tools can't be used in multi-region agents because Integration Connectors doesn't support multi-region connections.
- Actions: entity CRUD operations (**Create**, **List**, **Update**, **Delete**, **Get**; Get fetches only a single record from an entity that has a primary key, and List with a `filterClause` is often more practical) and connector-specific actions (many connectors support `ExecuteCustomQuery`, a SQL query against the data source where entities are referenced as tables). Additional actions differ by connector type.
- Selecting specific input / output fields for a CRUD action simplifies the action for the agent; specifying output fields reduces the tool response size to mitigate token limits.
- Authentication: if the connection allows authentication override, configure the tool to pass through credentials from specified session parameters; the tool passes them to the data source when calling actions.
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 14, 2026; retrieved 2026-12-24)

## Related

- [playbook-tool-openapi.md](./playbook-tool-openapi.md)
- [playbook-tool-openapi-auth.md](./playbook-tool-openapi-auth.md)
- [playbook-tool-function.md](./playbook-tool-function.md)
- [playbook.md](./playbook.md)
- [playbook-example.md](./playbook-example.md)
- [data-store-handler.md](./data-store-handler.md)
