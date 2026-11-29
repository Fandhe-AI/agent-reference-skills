---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/tools
---

# Agent Assist OpenAPI and Integration Connectors Tools

Agent Assist features can use external APIs and data sources through two tool types: OpenAPI tools (connect a feature to external APIs described by an OpenAPI schema) and Integration Connectors tools (read and write the data sources behind an Integration Connectors connection). The walkthrough creates a tool, wires it into an AI coach generator, a conversation profile and a conversation, then verifies the tool call.

## Signature / Usage

### Before you begin

Enter your project ID and region, then run the following code to set up the environment for the Dialogflow `v2beta1` API:

Adapted (not in the official docs): the whole `Authorization` header, including the `$(gcloud auth print-access-token)` command substitution, is in one pair of double quotes, and the `API_ENDPOINT` value is in double quotes.

```bash
CLOUDSDK_CORE_PROJECT=YOUR_PROJECT_ID
REGION=YOUR_REGION
API_VERSION=v2beta1
API_ENDPOINT="https://${REGION}-dialogflow.googleapis.com/${API_VERSION}"

function gcurl () {
        curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "X-Goog-User-Project: ${CLOUDSDK_CORE_PROJECT}" -H "Content-Type: application/json; charset=utf-8" "$@"
}
```

### Create an OpenAPI tool

Use a `tool_key` value that is unique among all your tools within the project, and enter your own OpenAPI schema in `open_api_spec.text_schema`:

Adapted (not in the official docs): the request URL, which expands `API_ENDPOINT`, `CLOUDSDK_CORE_PROJECT` and `REGION`, is in double quotes, and the `$ ` shell prompts before `cat` and `gcurl` are removed.

```bash
cat > create-tool-request.json << EOF
{
  "tool_key": "UNIQUE_KEY",
  "description": "TOOL_DESCRIPTION",
  "display_name": "TOOL_DISPLAY_NAME",
  "open_api_spec": {
    "text_schema": "Your-Schema"
  }
}
EOF

gcurl -X POST "${API_ENDPOINT}/projects/${CLOUDSDK_CORE_PROJECT}/locations/${REGION}/tools" -d @create-tool-request.json | tee create-tool-response.json
```

Save the tool resource name in an environment variable:

```bash
TOOL_RESOURCE=$(cat create-tool-response.json | jq .name | tr -d '"')
```

### AI coach with an OpenAPI tool: create a generator

The following is the first part of the source's generator block (the heredoc and one POST); the rest of that block, a stray `_EOF_` line and a repeated POST, is left out (see Notes):

Adapted (not in the official docs): removed `"description":"agent coaching test",` from the instruction object, which has no `description` field, put the request URL in double quotes, and removed the `$ ` shell prompts before `cat` and `gcurl`.

```bash
cat > create-generator-request.json << _EOF_
{"agent_coaching_context":{"instructions":[{"agent_action":"help customer by using the tool to find information from library of congress","condition":"The customer asks about library of congress","display_name":"Search for information"}],"overarching_guidance":"Help customer with questions"},"description":"prober-generate-suggestions-with-agent-coaching-generator","inference_parameter":{"max_output_tokens":256,"temperature":0},"tools":["${TOOL_RESOURCE}"],"trigger_event":"CUSTOMER_MESSAGE"}
_EOF_

gcurl -X POST "${API_ENDPOINT}/projects/${CLOUDSDK_CORE_PROJECT}/locations/${REGION}/generators" -d @create-generator-request.json | tee create-generator-response.json
```

Save the generator resource name:

```bash
GENERATOR_RESOURCE=$(cat create-generator-response.json | jq .name | tr -d '"')
```

### Create an Integration Connectors tool

Create a BigQuery Integration Connectors connection in the Google Cloud console first. For `connector_spec.name`, use the resource name of that connector:

Adapted (not in the official docs): the request URL, which expands `API_ENDPOINT`, `CLOUDSDK_CORE_PROJECT` and `REGION`, is in double quotes.

```bash
cat > create-connector-tool-request.json << _EOF_
{
  "tool_key": "order_tool",
  "description": "order bigquery connector tool",
  "display_name": "order bigquery connector tool",
  "connector_spec": {
    "name": "projects/Your-Project-ID/locations/Your-Region/connections/Your-Connector-ID",
    "actions": [
                             {
                               "entityOperation": {
                                 "entityId": "Orders",
                                 "operation": "LIST"
                               }
                             }, {
                               "entityOperation": {
                                 "entityId": "Orders",
                                 "operation": "GET"
                               }
                             }
                           ]
  }
}
_EOF_


gcurl -X POST "${API_ENDPOINT}/projects/${CLOUDSDK_CORE_PROJECT}/locations/${REGION}/tools" -d @create-connector-tool-request.json | tee create-connector-tool-response.json
```

## Notes

- The generator fence is an excerpt: the source block continues with a second `_EOF_` line and the line `$ gcurl -X POST ${API_ENDPOINT}/projects/${CLOUDSDK_CORE_PROJECT}/locations/${REGION}/generators -d @create-generator-request.json | tee create-generator-response.json` again; running it would send a second create request, so that part is left out.
- Tool request fields: `tool_key` is unique among all tools in a project; `open_api_spec.text_schema` holds your OpenAPI schema; `connector_spec.name` is the resource name of the Integration Connectors connection (`projects/Your-Project-ID/locations/Your-Region/connections/Your-Connector-ID` in the source); `connector_spec.actions` lists `entityOperation` entries (`entityId` `Orders` with `operation` `LIST` and `GET` in the source).
- Continuation steps left out to keep the page short (all use `gcurl` and `jq .name | tr -d '"'` to save each resource name): create a conversation profile (`POST .../conversationProfiles` with `humanAgentAssistantConfig.humanAgentSuggestionConfig.generators` set to `${GENERATOR_RESOURCE}`), create a conversation (`POST .../conversations` with `conversationProfile`), create an `END_USER` and a `HUMAN_AGENT` participant (`POST ${CONVERSATION_RESOURCE}/participants`), send text with `POST ${END_USER_RESOURCE}:analyzeContent` and a `text_input`, and verify the tool call with `jq` on `.humanAgentSuggestionResults[0].generateSuggestionsResponse.generatorSuggestionAnswers[0].generatorSuggestion.toolCallInfo`.
- Step 8 of the source deletes the conversation profile, generator and OpenAPI tool with `gcurl -X DELETE` on the saved resource names. Run the walkthrough in a disposable project and delete only resources you created.
- The source also shows the JSON responses for each call; the `toolCallInfo` response example is malformed in the source and the human agent response example shows `.../conversations/Conversation-IDHuman-Agent-Participant-ID` (no `/participants/` segment). Neither is reproduced.
- Corrected from the official docs: the instruction object in the generator request was `{"agent_action":"help customer by using the tool to find information from library of congress","condition":"The customer asks about library of congress","description":"agent coaching test","display_name":"Search for information"}`. The `dialogflow` v2beta1 Discovery document (`dialogflow.v2beta1.json`, schema `GoogleCloudDialogflowV2beta1AgentCoachingInstruction`) has no `description` field (only `agentAction`, `condition`, `displayDetails`, `displayName`, `duplicateCheckResult`, `systemAction`, `triggeringEvent`), so the field is removed. The generator's own top-level `description` (a field of `GoogleCloudDialogflowV2beta1Generator`) is kept.
- Corrected from the official docs: the source writes the `gcurl` function header as `-H "Authorization: Bearer "$(gcloud auth print-access-token)` (command substitution outside the quotes), the assignment `API_ENDPOINT=https://${REGION}-dialogflow.googleapis.com/${API_VERSION}` and the request URLs unquoted, for example `gcurl -X POST ${API_ENDPOINT}/projects/${CLOUDSDK_CORE_PROJECT}/locations/${REGION}/tools -d @create-tool-request.json`; the page quotes the whole header, the assigned value and each URL so the expanded values are not split into words or globbed.
- Corrected from the official docs: the OpenAPI tool and generator blocks start their `cat > ... << EOF` / `cat > ... << _EOF_` and `gcurl` lines with a `$ ` shell prompt (for example `$ cat > create-tool-request.json << EOF`), which a shell would run as a command named `$`; the prompts are removed.
- The OpenAPI tool is used with the AI coach feature to access information outside Google Cloud and generate suggestions for contact center agents. For a complete list of supported Integration Connectors tools, the source points to the Dialogflow Connector tools list (https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/tool#connector).
- The API host is `https://${REGION}-dialogflow.googleapis.com/v2beta1`; the same `REGION` is used in the resource paths.
- Other skills: BigQuery is covered by `gcp-bigquery`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/tools (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools-data-store.md](./tools-data-store.md)
- [ai-coach-usage.md](./ai-coach-usage.md)
