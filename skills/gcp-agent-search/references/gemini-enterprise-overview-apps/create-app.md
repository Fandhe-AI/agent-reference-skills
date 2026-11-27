---
source: https://docs.cloud.google.com/gemini/enterprise/docs/create-app
---

# Create a Gemini Enterprise app

Creates a Gemini Enterprise (formerly Agentspace) app in the Google Cloud console or with the `engines.create` REST method. In the API an app is an engine: a generic search engine whose `appType` is `APP_TYPE_INTRANET`.

## Signature / Usage

### Create an app with REST (`engines.create`, API version `v1`)

For the REST example below: an existing data store is required first: connect a Google data source or a third-party data source. The data store ID is on the Data page of the data store in the console (Data Stores in the navigation menu). If you have just created the data store with `dataStores.create`, wait first: that call returns a long-running operation; use its `name` as `OPERATION_NAME` and poll it as in "Poll an operation (REST)" on the long-running operations page of this skill (`references/agent-search-overview-setup/long-running-operations.md`) until the response shows `"done": true` without an `error` field. The console flow can create the app first and the data store afterwards: the quickstart page of this category creates the app, and then "Under **Complete your setup**, click **Create Data Store**".

Run the command by itself and type `APP_DISPLAY_NAME` on one line at the prompt; `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the value. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the value on standard input (it must be a single line: only the first line of the input is read and sent; that line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$APP_DISPLAY_NAME" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the value and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`APP_DISPLAY_NAME`), rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"APP_DISPLAY_NAME"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN APP_DISPLAY_NAME BODY; printf '%s: ' APP_DISPLAY_NAME >&2 && IFS= read -r APP_DISPLAY_NAME &&
[ -n "$APP_DISPLAY_NAME" ] &&
BODY=$(printf '%s\n' "$APP_DISPLAY_NAME" |
jq -Rn '[inputs] as [$app_display_name] | {
  "displayName": $app_display_name,
  "dataStoreIds": ["DATA_STORE_ENTITY_ID_1", "DATA_STORE_ENTITY_ID_2", "DATA_STORE_ENTITY_ID_3"],
  "solutionType": "SOLUTION_TYPE_SEARCH",
  "industryVertical": "GENERIC",
  "appType": "APP_TYPE_INTRANET"
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines?engineId=APP_ID" \
--data @- )
```

### Optional configuration in the JSON payload

`commonConfig.companyName` (see Options / Props):

```text
"commonConfig": {
  "companyName": "COMPANY_NAME"
}
```

### Example command and result

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: my-project-123" \
"https://discoveryengine.googleapis.com/v1/projects/my-project-123/locations/global/collections/default_collection/engines?engineId=my-app" \
-d '{
  "displayName": "my-app",
  "dataStoreIds": ["slack_1234567890123_conversation", "slack_1234567890123_file", "slack_1234567890123_message"],
  "solutionType": "SOLUTION_TYPE_SEARCH",
  "industryVertical": "GENERIC",
  "appType": "APP_TYPE_INTRANET"
}' )
```

```json
{
  "name": "projects/123456/locations/global/collections/default_collection/operations/create-engine-12345678901234567890",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.discoveryengine.v1.Engine",
    "name": "projects/123456/locations/global/collections/default_collection/engines/my-app",
    "displayName": "my-app",
    "dataStoreIds": [
      "slack_1234567890123_conversation",
      "slack_1234567890123_file",
      "slack_1234567890123_message"
    ],
    "solutionType": "SOLUTION_TYPE_SEARCH",
    "searchEngineConfig": {
      "searchTier": "SEARCH_TIER_STANDARD"
    },
    "industryVertical": "GENERIC",
    "appType": "APP_TYPE_INTRANET"
  }
}
```

Not in the official docs: the response above is an operation that has already finished (`"done": true`). If your response has no `"done": true`, the app is still being created: poll the operation named in its `name` field with `operations.get` (`discoveryengine.projects.locations.collections.operations.get`) until `done` is `true`, then check `error` (the creation failed) or `response` (the created `Engine`) before you use the app. The Discovery document describes `done` as "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available." The REST commands to get and poll an operation are on this skill's `references/agent-search-overview-setup/long-running-operations.md` page; their prompt accepts an operation name of this form, such as `projects/123456/locations/global/collections/default_collection/operations/create-engine-12345678901234567890`.

### Console steps and fields

On the **Apps** page of the Gemini Enterprise console, click **Create app**, then:

- **App name**: the name of your app.
- **ID**: generated automatically; click **Edit** to change it. The app ID cannot be updated after you create the app.
- **Choose a location**: select a **Multi-region**. Use the default **global (Global)** multi-region unless you need to restrict your data to a specific geography.
- **Advanced options** (optional): **Company name** (your company's external name, omitting suffixes such as Inc or LLC; this helps the LLM identify the company the app represents) and, if you are connecting a **Google Drive** data store, **Include cross-domain documents** (allows the app to search documents outside your organization).

Click **Create**.

## Options / Props

| Name | Description |
|---|---|
| `PROJECT_ID` | The ID of the project in which the app is created (request URL); the example also sends it as the `X-Goog-User-Project` quota project. |
| `APP_ID` | The ID of the app that you want to create. |
| `APP_DISPLAY_NAME` | The display name of the app that you want to create. |
| `DATA_STORE_ENTITY_ID` | If your data store contains entities, use the specific entity IDs. If your data store does not contain entities, use the data store ID instead. These are the IDs of the data stores that the connector created, one for each entity that it syncs (for example `slack_1234567890123_message` in the example command), not the IDs of individual items such as Jira issues or Slack files (see Notes). |
| `COMPANY_NAME` | Your company's external name, omitting suffixes such as Inc or LLC. |
| `commonConfig.companyName` | Optional. Company external name (omit suffixes such as Inc or LLC). |

## Notes

- CMEK: to protect the app's data with customer-managed encryption keys you must register your CMEK key before creating the app. Apps created prior to key registration remain unprotected.
- You can't connect website data stores to Gemini Enterprise search and assistant apps.
- The app ID cannot be updated after you create the app.
- Warning (source): enabling cross-domain documents (the console checkbox **Include cross-domain documents**) increases exposure to security risks, such as prompt injection from external documents and potential manipulation of search results.
- Adapted from the official docs: the source also shows a REST fragment `"includeCrossDomainDocuments": true` for a Google Drive data store. The field does not appear in the `discoveryengine` Discovery documents (`v1`, `v1beta`, `v1alpha`), so its name and placement in the Engine body are not confirmed and the fragment is left out; use the console option **Include cross-domain documents** under **Advanced options**. The `commonConfig` fragment is tagged `text` because it is not a complete JSON document.
- Third-party data: create the connector and ingest the data in the console first. The app itself can then be created in the console or with `engines.create`: the source's REST step needs "an existing data store" from a Google or a third-party data source, and its example attaches existing Slack entity data stores (see apps-data-stores.md).
- The source also shows next steps (connect an existing data store, StreamAssist preview, manage web app features).
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"displayName": "APP_DISPLAY_NAME"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: added the wait for a data store that was just created. `dataStores.create` returns `GoogleLongrunningOperation` in the `discoveryengine.v1` Discovery document, whose `done` field reads "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available."
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Adapted from the official docs: the source defines `PROJECT_ID` as "the ID of your project"; here the definition names the project in which the app is created.
- Adapted from the official docs: the source defines `DATA_STORE_ENTITY_ID` only as "if your data store contains entities, use the specific entity IDs"; the apps and data stores page says for connectors "You also select which entities to sync. Entities vary depending on the source, such as issues for Jira and content and spaces for Confluence. A unique data store is created for each entity. Entity data stores are grouped by connector instance." (https://docs.cloud.google.com/gemini/enterprise/docs/apps-data-stores), and the source's example command passes `"slack_1234567890123_conversation", "slack_1234567890123_file", "slack_1234567890123_message"`, so the IDs are entity data store IDs.
- Adapted from the official docs: the source puts the data store requirement in its REST section ("Before you use the command line to create an app, you must have an existing data store."), and its Console steps create the app without selecting a data store; the console order (app first, then the data store) is from https://docs.cloud.google.com/gemini/enterprise/docs/quickstart-gemini-enterprise, which says "Once the app is created, you are redirected to the **Overview** page of your app." and then "Under **Complete your setup**, click **Create Data Store**."
- Not in the official docs: the paragraph after the `engines.create` response example (poll the operation until `done` is `true`, then check `error` or `response`) is added here; the source shows only a completed response. The `Operation` field description is from the `discoveryengine` `v1` Discovery document (`GoogleLongrunningOperation.done`), and the method is `discoveryengine.projects.locations.collections.operations.get` (path pattern `^projects/[^/]+/locations/[^/]+/collections/[^/]+/operations/[^/]+$`).
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/create-app (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [apps-data-stores.md](./apps-data-stores.md)
- [quickstart-gemini-enterprise.md](./quickstart-gemini-enterprise.md)
- [configure-assistant.md](./configure-assistant.md)
