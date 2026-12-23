---
source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/introduction-to-connectors-and-data-stores
---

# Introduction to Connectors and Data Stores, and third-party data sources

Connectors get data from Google and third-party data sources into Gemini Enterprise (formerly Agentspace), storing it in dedicated data stores. This page covers the core concepts (entity data stores, federation versus ingestion, schemas, regions, data syncs), the sync types and schedules, the checklists for Google and third-party data sources, and the official list of connectors by launch stage (third-party sources and some Google data sources) with the value used in the `discoveryengine.managed.allowedDataSources` organization policy. When you connect a third-party data source, Gemini Enterprise creates a data store and associates entity data stores with it for each specified entity; entity types are specific to the data source (for example Jira Cloud entities include issues, attachments, comments and worklogs).

## Signature / Usage

### Create a data store (REST)

Snippet taken from https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-cloud-storage: the `dataStores.create` call. It only creates an empty data store and connects no source: import Cloud Storage data as in [connect-cloud-storage.md](./connect-cloud-storage.md), and connect other sources on their own pages.

The data store this example creates sets no `aclEnabled`, so it does not enforce source-bucket or per-document access. For Cloud Storage the source warns: "When you import data from Cloud Storage into a Gemini Enterprise data store, Cloud Storage permissions aren't imported with the data. After import, any user with sufficient Gemini Enterprise permissions can view the data, even if they don't have permission to view the data in Cloud Storage." The setting cannot be added later: `DataStore.aclEnabled` in the `discoveryengine.v1` Discovery document is "Immutable. Whether data in the DataStore has ACL information. If set to `true`, the source data must have ACL." Not in the official docs: for per-document access, create the data store with `aclEnabled` set to `true` and import `acl_info` metadata instead, following the steps in the official Gemini Enterprise data source access control guide (https://docs.cloud.google.com/gemini/enterprise/docs/identity; for Agent Search apps, https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control); the create example here, like the one in [connect-cloud-storage.md](./connect-cloud-storage.md), sets no `aclEnabled`.

This `dataStores.create` body is for unstructured documents with content: `"contentConfig": "CONTENT_REQUIRED"` is "Only contains documents with Document.content." (`DataStore.contentConfig` in the `discoveryengine.v1` Discovery document). Not in the official docs: for structured data without content files (for example a `custom` or `csv` import such as the hotel NDJSON on prepare-data.md of this category, or a `document` import whose lines have no `content`, as described for `DATA_SCHEMA` on connect-cloud-storage.md), create the data store without `contentConfig`, as the `dataStores.create` example on the provide-schema page does (its source body has only `displayName` and `industryVertical`; in this skill `references/data-stores-ingestion/provide-schema.md`). Discovery says "If this field is unset, the server behavior defaults to ContentConfig.NO_CONTENT.", and `NO_CONTENT` is "Only contains documents without any Document.content.". The field is "Immutable.", so choose it when you create the data store.

The example is for the `global` location: its host is `discoveryengine.googleapis.com` and its path has `locations/global`. For a data store in `us` or `eu`, change both together and use the multi-region where the data store is (or is to be created): the host to `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, and the path to `locations/us` or `locations/eu`. The official streamAssist page describes the location as "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."; the `us-` host is written out in the official CMEK examples. Before you run it, replace `PROJECT_ID` (in the URL and the `X-Goog-User-Project` header) and `DATA_STORE_ID` (in the URL) in the command; see the request placeholders table of [connect-cloud-storage.md](./connect-cloud-storage.md#request-placeholders). The account that runs it needs `serviceusage.services.use` on `PROJECT_ID`, because the command sends it in `X-Goog-User-Project` (see the `PROJECT_ID` row of that table). Run the command by itself and type `DATA_STORE_DISPLAY_NAME` on one line after the prompt appears; `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the value. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the value on standard input, for example `printf '%s\n' "$DATA_STORE_DISPLAY_NAME" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the value and a line `EOF`.

Adapted (not in the official docs): removed the trailing comma after `"CONTENT_REQUIRED"`, which makes the JSON body invalid. Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`DATA_STORE_DISPLAY_NAME`), rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"DATA_STORE_DISPLAY_NAME"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN DATA_STORE_DISPLAY_NAME BODY; printf '%s: ' DATA_STORE_DISPLAY_NAME >&2 && IFS= read -r DATA_STORE_DISPLAY_NAME &&
[ -n "$DATA_STORE_DISPLAY_NAME" ] &&
BODY=$(printf '%s\n' "$DATA_STORE_DISPLAY_NAME" |
jq -Rn '[inputs] as [$data_store_display_name] | {
  "displayName": $data_store_display_name,
  "industryVertical": "GENERIC",
  "solutionTypes": ["SOLUTION_TYPE_SEARCH"],
  "contentConfig": "CONTENT_REQUIRED"
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/dataStores?dataStoreId=DATA_STORE_ID" \
--data @- )
```

Not in the official docs: `dataStores.create` returns a long-running operation. Before you use the data store, use the `name` field of that response as `OPERATION_NAME` and poll it as in "Poll an operation (REST)" on the long-running operations page of this skill (`references/agent-search-overview-setup/long-running-operations.md`), with `PROJECT_ID` in its `X-Goog-User-Project` header replaced by the same project as in the commands on this page, until the response shows `"done": true`; go on only if that response has no `error` field.

### Sync types

- A full sync captures the entire state of the third-party app or service, including additions, updates and deletions; it replaces the existing contents of the data store.
- An incremental sync periodically captures entity data that has been added or updated since the last sync. It does not sync identity data or deletions of entity data.
- A full sync can be scheduled separately for entity data (an entity sync captures data specific to the third-party data source, for example Jira issues, worklogs, comments and attachments, and excludes identity information) and identity data (an identity sync captures data about user accounts associated with an ACL group).

### Sync schedules

- Full syncs of all identity data and entity data can be scheduled simultaneously for every 3 hours, 6 hours, 12 hours, 1 day, or 3 days.
- Independent full syncs of entity data: every 3 hours, 6 hours, 12 hours, 1 day, 3 days, 5 days, and every 7 days.
- Independent full syncs of identity data: every 30 minutes, 1 hour, 3 hours, 6 hours, 12 hours, 1 day, 3 days, 5 days, and every 7 days.
- Incremental syncs of updated or added entity data: every 3 hours, 6 hours, 12 hours, 1 day, 3 days, 5 days, or every 7 days; by default every 3 hours.

### Checklist for Google data sources

- Set up access control for your data source (Identity and permissions).
- Decide whether data should be federated or ingested (indexed).
- Decide how often the data should be synced.
- If you are using customer-managed encryption keys (CMEK), create multi-region keys.
- If you have personally identifiable information (PII) and intend to use autocomplete for query suggestions, see "protect against PII leaks".

Supported Google data sources named on the source page: Google Drive, Gmail, Google Calendar, People search (the text also names BigQuery and Spanner); the full list is on create-data-store.md.

### Checklist for third-party data sources

- Specific scopes and permissions must be configured for certain data sources: an administrator of the third-party application must review the required credentials and set up authentication and permissions.
- Set up access control for your data store (Identity and permissions).
- Decide whether data should be federated or ingested (indexed).
- If data is ingested, make sure that resources aren't restricted for the user credential that you use to ingest data into the data source. Not in the official docs: the credential reads from the data source, and it needs access only to what Gemini Enterprise syncs: give it permission to read the entities you select to sync and the access control (ACL) information they need, and don't widen its access to resources outside the sync.
- Decide how often the data should be synced.
- If you are using CMEK, create multi-region and single-region keys (Register single-region keys for third-party data stores).
- If you have PII and intend to use autocomplete for query suggestions, see "protect against PII leaks".
- If you want outbound traffic from the data store to originate from a fixed set of IP addresses (for example to allowlist them on the source system), and if the data store supports it, see "Configure static IP egress".

Third-party data sources shown on the introduction page: Microsoft Entra ID, Microsoft OneDrive, Microsoft Outlook, Microsoft SharePoint, Jira Cloud, Confluence Cloud, ServiceNow. The complete list follows under Options / Props.

### Private preview third-party sources

To connect data sources that are in private preview, contact your Google account team and request to be added to the allowlist:

- Connect Confluence Data Center On-premises with data ingestion
- Connect Jira Data Center On-premises with data ingestion
- Connect Jira Service Management

## Options / Props

### Connector and data store concepts

| Concept | Description |
|---|---|
| Data stores | Each data source supports a set of entity types (for example Jira Cloud has issues, attachments, comments and worklogs, which are unique to the data source). Gemini Enterprise creates a separate data store for each entity, so creating a data store in the Google Cloud console gives a collection of data stores representing these ingested data entities. An entity here is a kind of record that you select to sync (such as Jira issues), not each record: one data store is created for each selected entity and holds the records of that kind (see Notes). |
| Data federation versus ingestion (indexing) | Data federation directly retrieves information from the data source; data isn't copied into the Gemini Enterprise index, so you don't need to worry about data storage, but because the data is not indexed search quality might be lower. Data ingestion (indexing) copies data into the Gemini Enterprise index, which can improve search quality but consumes more storage and time. If the connector supports both, select your preferred data connection method. |
| Unstructured data | The supported data format is specific to the data source and the entity type. If the content of an entity is stored in an unstructured format, such as PDF, HTML, DOCX, PPTX, XLSX and XLSM, Gemini Enterprise creates an unstructured data store. |
| Structured data | The supported data format is specific to the data source and the entity type. If the content of an entity is stored in a structured format, Gemini Enterprise creates a structured data store. |
| Data schemas | The data schema defines the data structure. When you import structured data, the system auto-detects the schema; you can use the auto-detected schema or define the schema using the API. |
| Data store regions | When ingesting data, select the region where you want to store the data, such as global, the US, or the EU. Data stored in the US or EU regions require data encryption: the default is Google-owned and Google-managed encryption keys; alternatively use customer-managed encryption keys. |
| Data syncs | A data sync pulls and updates identity data (such as roles, permissions and users) and entity data (such as data related to a specific data source) from the original data source. |

### Frequency recommendations (typical record counts)

| QPS | Record volume for 1-day sync | Record volume for 3-day sync | Record volume for 5-day sync | Record volume for 7-day sync |
|---|---|---|---|---|
| 5 | 432k | 1.296M | 2.16M | 3M |
| 10 | 864k | 2.592M | 4.32M | 6M |
| 20 | 1.7M | 5.1M | 8.5M | 11.9M |
| 50 | 4.3M | 12.9M | 21.5M | 30.1M |
| 100 | 8.6M | 25.8M | 43M | 60.2M |

### Connectors by launch stage: generally available

| Data source | Value for `allowedDataSources` |
|---|---|
| Adobe | `adobe` |
| Adobe Workfront | `adobe_workfront` |
| AirOps | `airops` |
| Airtable | `airtable` |
| Aiwyn Tax | `aiwyn_tax` |
| Alizé | `aliz` |
| AllTrails | `alltrails` |
| AODocs | `aodocs` |
| Apollo | `apollo` |
| Apollo GraphOS | `apollo_graphos` |
| Asana | `asana` |
| Atlan | `atlan_mcp` |
| Attio | `attio` |
| Autodesk Product Help | `autodesk_product_help` |
| AWS Marketplace | `aws-marketplace` |
| Bitly | `bitly` |
| Blockscout | `blockscout` |
| Box | `box` |
| Calendly | `calendly` |
| Campfire | `campfire` |
| Canvas | `instructure_canvas` |
| Cisco Workspaces | `cisco_workspaces` |
| Clay | `clay` |
| ClickUp | `clickup` |
| ClinicalTrials.gov Explorer (by BLEN) | `clinicaltrials_gov_explorer_by_blen` |
| Cloudflare Observability | `cloudflare_observability` |
| Cohesity | `cohesity` |
| CoinDesk | `coindesk` |
| Confluence Cloud | `confluence` |
| Confluence Data Center | `confluence_server` |
| CourtListener | `courtlistener` |
| Courtroom5 | `courtroom5` |
| Crossbeam | `crossbeam` |
| Crypto | `crypto` |
| D\&B Commercial Graph | `dun_and_bradstreet` |
| D\&B Finance Analytics | `d_b_finance_analytics` |
| D\&B Risk Analytics | `d_b_risk_analytics` |
| Daloopa | `daloopa` |
| Datadog | `datadog` |
| Descript | `descript` |
| Dice | `dice` |
| DirectBooker | `directbooker` |
| DirectCase Legal Search | `directcase_legal_search` |
| Docusign | `docusign` |
| Dropbox | `dropbox` |
| Dynamics 365 | `dynamics365` |
| Egnyte | `egnyte` |
| Everlaw | `everlaw` |
| Excalidraw | `excalidraw` |
| FactSet AI-Ready Data | `factset_ai_ready_data` |
| Federal Register | `federal_register` |
| Fibery | `fibery` |
| Finnhub | `finnhub` |
| Fiscal.ai | `fiscal_ai` |
| Fiverr | `fiverr` |
| Freshservice | `freshservice` |
| Fullstory | `fullstory` |
| Gamma | `gamma` |
| GitHub | `github` |
| GitLab | `gitlab` |
| Globalping | `globalping` |
| GoDaddy | `godaddy` |
| GoodRx | `goodrx` |
| Google Calendar | `google_calendar` |
| Compute Engine | `google_compute_engine` |
| Google Drive | `google_drive` |
| Google Mail | `google_mail` |
| Google Stitch | `googlestitch` |
| Grafana | `grafana` |
| Granted | `granted` |
| Guru | `guru` |
| Gusto | `gusto` |
| Harvey | `harvey` |
| Hex | `hex` |
| HubSpot | `hubspot` |
| Hugging Face | `huggingface` |
| iManage platform | `imanage_platform` |
| Intercom | `intercom` |
| Invideo | `invideo` |
| Jira Cloud | `jira` |
| Jira Data Center | `jira_server` |
| Kiwi | `kiwi` |
| Kiwi.com | `kiwi_com` |
| LegalZoom | `legalzoom` |
| Linear | `linear_mcp` |
| Linear (Legacy) | `linear` |
| Lovable | `lovable` |
| LumApps | `lumapps` |
| Mailchimp | `mailchimp` |
| MailerLite | `mailerlite` |
| Mercury | `mercury_mcp` |
| Mermaid Chart | `mermaid_chart` |
| Microsoft 365 | `msft` |
| Microsoft Entra ID | `azure_active_directory` |
| Microsoft Learn | `microsoft_learn` |
| Microsoft Outlook | `outlook` |
| Microsoft Teams | `teams` |
| Midpage | `midpage` |
| Miro | `miro` |
| Monday | `monday` |
| MongoDB Atlas | `mongodb_atlas` |
| Moody's | `moody_s` |
| MSCI | `msci` |
| MyGeotab | `mygeotab` |
| NetDocuments | `netdocuments_us_vault` |
| Nexla | `nexla_mcp_studio` |
| Notch | `notch` |
| Notion | `notion` |
| Omni Analytics | `omni_analytics` |
| OneDrive | `onedrive` |
| Open Targets | `open_targets` |
| Oracle NetSuite | `oracle_netsuite` |
| PagerDuty | `pagerduty` |
| PandaDoc | `pandadoc` |
| Pendo | `pendo_mcp` |
| pg-aiguide | `pg_aiguide` |
| Pigment | `pigment` |
| PitchBook Premium | `pitchbook_premium` |
| Pylon | `pylon` |
| Ramp | `ramp_mcp` |
| Relativity | `relativity` |
| S\&P Global - Adaptive Retrieval | `s_p_global_adaptive_retrieval` |
| S\&P Global - Deterministic Retrieval | `s_p_global` |
| Sanity | `sanity` |
| Semrush | `semrush` |
| ServiceM8 | `servicem8` |
| ServiceNow | `servicenow` |
| SharePoint | `sharepoint` |
| Slack | `slack` |
| Solve Intelligence | `solve_intelligence` |
| Sourcegraph | `sourcegraph` |
| Squarespace | `squarespace` |
| Starburst | `starburst` |
| Streak | `streak` |
| Stripe | `stripe` |
| Supabase | `supabase` |
| Superhuman Mail | `superhuman_mail` |
| Supermetrics | `supermetrics` |
| SurveyMonkey | `surveymonkey` |
| Syntheia | `syntheia` |
| Taskrabbit | `taskrabbit` |
| Tavily | `tavily` |
| Trellis Law | `trellis_law` |
| Trivago | `trivago` |
| Twilio Docs | `twilio_docs` |
| Viator | `viator` |
| Webex Meetings | `webex_meetings` |
| Windsor.ai | `windsor` |
| Wix | `wix` |
| Workday | `workday` |
| Wrike | `wrike` |
| Zapier | `zapier` |
| Zoho Books | `zohobooks` |
| Zoho CRM | `zohocrm` |
| Zoho Desk | `zohodesk` |
| Zoho Projects | `zohoprojects` |
| ZoomInfo | `zoominfo` |

### Connectors by launch stage: public preview

| Data source | Value for `allowedDataSources` |
|---|---|
| AlloyDB | `alloydb` |
| Alteryx | `alteryx` |
| Apify | `apify` |
| Ashby | `ashby` |
| Audioscrape | `audioscrape` |
| Base44 | `base44` |
| Bigdata.com | `bigdata_com` |
| BigQuery | `bigquery_mcp` |
| Brisk Teaching | `brisk_teaching` |
| Circleback | `circleback` |
| Clarity AI | `clarity_ai` |
| Clarivate IPOne CompuMark Trademarks | `clarivate_ipone_compumark_trademarks` |
| Cloud SQL | `cloudsql` |
| CMS Coverage | `healthcare_cms_coverage` |
| Common Room | `common_room` |
| Consensus | `consensus` |
| Custom MCP Server | `custom_mcp` |
| Customer.io | `customer_io` |
| ElevenLabs | `elevenlabs` |
| Epic EHR | `epic` |
| Expensify | `expensify` |
| Firecrawl | `firecrawl` |
| Gong | `gong` |
| Google Chat | `google_chat` |
| Google Cloud CLI | `google_cloud_cli` |
| Harmonic | `harmonic` |
| Highspot | `highspot` |
| ICD-10 Codes | `healthcare_icd10_cm` |
| Lastminute | `lastminute` |
| LDA Legal Data Hub | `lda_legal_data_hub` |
| Legora | `legora` |
| LILT Enterprise | `lilt_enterprise` |
| Lumin | `lumin` |
| LunarCrush | `lunarcrush` |
| Microsoft Outlook (OpenAPI) | `outlookopenapi` |
| Morningstar | `morningstar` |
| n8n | `n8n` |
| NPPES NPI Registry | `healthcare_nppes_npi` |
| Optiq Bridge US | `optiq_bridge_us` |
| Patlytics Patent Search | `patlytics_patent_search` |
| Pendo EU | `pendo_mcp_eu` |
| Pendo Japan | `pendo_mcp_jpn` |
| Plaud | `plaud` |
| Quantum Metric | `quantum_metric` |
| RxNorm Drug Vocabulary | `healthcare_rxnorm` |
| Salesforce | `salesforce` |
| Shopify | `shopify` |
| Smartsheet | `smartsheet` |
| Spanner | `spanner` |
| Synthpop | `synthpop` |
| Vanta | `vanta` |
| Webflow | `webflow` |
| Zendesk | `zendesk` |

### Connectors available only in the new version of Gemini

The source says the following connectors are in Preview only in the new version of Gemini (Enterprise, Enterprise Plus, and Pay-as-you-go plans) and aren't available in this version of Gemini Enterprise. Include these values in the `discoveryengine.managed.allowedDataSources` organization policy if your organization restricts allowed data sources.

| Data source | Value for `allowedDataSources` |
|---|---|
| Oracle AI Database@Google Cloud (Preview) | `oracledatabase` |

## Notes

- Microsoft 365 connector (`msft`, generally available; summary of https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365): one data store covers SharePoint sites, OneDrive files, Excel, Outlook mail, calendars, contacts and tasks, Microsoft Teams, and Microsoft Entra users and groups through the Microsoft Graph API, so you don't need a separate data store for each. Authentication is OAuth 2.0 with a Google-managed Microsoft Entra application (default) or your own application. Only "Get my profile" is enabled by default; select the other actions, read-only ones included, yourself. Actions are grouped as Users and groups, SharePoint and OneDrive (Excel included), Outlook (To Do tasks included) and Teams; many of them write or delete data, so enable only what users need. The full action tables are on the source page and are not reproduced here.
- Microsoft 365 limitations: supported only in the `global`, `us` and `eu` locations; one data store maps to one Microsoft 365 tenant; enforcing a VPC Service Controls perimeter on existing Microsoft 365 data stores is not supported (delete and recreate them); Google-managed OAuth supports only tenants in the commercial Microsoft cloud (including GCC) and doesn't support static IP egress; mailboxes must be fully migrated to Exchange Online.
- Federated search: when using federated search or federated connectors, your query string is sent to all enabled third-party search backends. The query string might contain parts of the data in your search request and conversation history, and the third-party system can link the query with your identity. Once data is in the third-party system it is subject to that system's Terms of Service and privacy policies, not Google Cloud's.
- Incremental syncs must be scheduled more frequently than full syncs; for full syncs every 12 hours, incremental syncs can only be every 3 hours or every 6 hours. If incremental and full sync use the same frequency, the incremental sync is automatically paused and requires manual intervention to resume.
- Identity sync with full sync (source example): an identity sync maps `user_1` to `group_1` and `user_2` to `group_2`; a full sync of `page_1` (linked to `group_1`) and `page_2` (linked to `group_2`) gives `user_1` access to `page_1` and `user_2` access to `page_2`.
- Frequency recommendations: choose a sync frequency that aligns with the volume of records fetched and the recommended QPS; the actual number of records may vary by data source and configuration.
- Pausing a sync type cancels ongoing syncs of that type and stops scheduling new ones. Resuming schedules a new sync based on the last scheduled sync time and does not continue the interrupted sync.
- Third-party supported actions: not all third-party data stores support actions, such as data stores supporting limited functionality (federated search only or search only). The connect-third-party-data-source source lists actions per data store with launch dates (for example Adobe, Asana, Box, Confluence Cloud, GitHub, Jira Cloud, Jira Service Management, Microsoft 365, Microsoft OneDrive / Outlook / SharePoint / Teams, MongoDB Atlas, Notion, Salesforce, ServiceNow, Slack, Supabase, Zendesk); that per-action list is not reproduced here. Box supports the tools exposed by Box as actions (see the Box MCP tools documentation).
- Some third-party actions in the source can mutate or delete external data (for example MongoDB Atlas `Drop database`, `Delete many`, Supabase `Execute SQL`, GitHub `Merge pull request`); try connectors against a disposable account first.
- Visit the source-specific page of each connector (linked from the official list) for how to connect it.
- Different product from Integration Connectors (`gcp-integration` skill): these are Gemini Enterprise data connectors.
- Corrected from the official docs: the borrowed Cloud Storage `curl` body ended with `"CONTENT_REQUIRED",` before the closing brace; the trailing comma was removed.
- Snippet taken from https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-cloud-storage
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"displayName": "DATA_STORE_DISPLAY_NAME"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Not in the official docs: the paragraph that limits the `dataStores.create` example to unstructured documents with content and points structured data to a data store without `contentConfig` (default `NO_CONTENT`) is added here; the `contentConfig` description and enum values are from the `discoveryengine.v1` Discovery document, and the body without `contentConfig` is from https://docs.cloud.google.com/generative-ai-app-builder/docs/provide-schema.
- Not in the official docs: the step after the `dataStores.create` example (poll the returned operation until `"done": true` without `error`) is added here, as on connect-cloud-storage.md.
- Not in the official docs: the access warning before the create example (no `aclEnabled`, so no per-document access; `aclEnabled` is immutable) is added here because the example is copied from connect-cloud-storage.md without its caution; the caution is quoted from https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-cloud-storage and the `aclEnabled` description from the `discoveryengine.v1` Discovery document.
- Entity data stores: the Apps and data stores page states the unit: "When you set up a new connector, you select a synchronization frequency. You also select which entities to sync. Entities vary depending on the source, such as issues for Jira and content and spaces for Confluence. A unique data store is created for each entity. Entity data stores are grouped by connector instance." The Data stores row reads "for each entity" in that sense (one data store per selected entity, such as issues).
- Connector tables (Options / Props): These tables are the "Sources by launch stage" lists of the official Connect a third-party data source page, with each source's value for `allowedDataSources`; rows are kept as written. Besides third-party sources they include Google data sources (Google Calendar, Google Drive, Google Mail, Compute Engine and Google Stitch as generally available; Google Chat, and AlloyDB, BigQuery, Cloud SQL and Spanner in federated query mode, in public preview), which the official Connect a Google data source page lists as Google data sources (see create-data-store.md in this category). For those, the checklist for Google data sources applies, not the checklist for third-party data sources.
- Source inconsistency (connector tables): the official Connect a third-party data source page lists Google Calendar, Google Drive, Google Mail, Google Chat, Compute Engine, Google Stitch, AlloyDB, BigQuery, Cloud SQL and Spanner in its launch-stage tables, while the official Connect a Google data source page lists them as Google data sources; the table headings here say "Connectors by launch stage" (the source: "Sources by launch stage") and the Connector tables line above states this scope.
- Not in the official docs: the third-party checklist item on the ingestion credential is kept as the source writes it ("make sure that resources aren't restricted for the user credential that you use to ingest data into the data source"); the added sentence limits it to read access for the selected entities and their ACL information, as Gemini Enterprise reads from the data source.
- Source inconsistency (Data Center connectors): the official Connect a third-party data source page lists "Confluence Data Center" (`confluence_server`) and "Jira Data Center" (`jira_server`) under "Generally available", and also lists "Connect Confluence Data Center On-premises with data ingestion" and "Connect Jira Data Center On-premises with data ingestion" under "Private preview" ("To connect data sources that are in private preview, contact your Google account team and request to be added to the allowlist."); both entries link to the same connector pages (`confluence-dc`, `jira-dc`; the "Private preview" list also has Jira Service Management), and the page does not say which connection method or feature each launch stage covers. Both are kept as written; confirm with Google whether your Data Center connection needs the allowlist.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the sentence before each REST example says that it is written for the `global` location and that for `us` or `eu` the host and `locations/...` change together; the source examples use `global` only.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/introduction-to-connectors-and-data-stores (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-third-party-data-source (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365 (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/create-data-store (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-cloud-storage (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/apps-data-stores (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/docs/quotas/set-quota-project (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/identity (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/provide-schema (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [create-data-store.md](./create-data-store.md)
- [set-up-custom-mcp-server.md](./set-up-custom-mcp-server.md)
- [prepare-data.md](./prepare-data.md)
