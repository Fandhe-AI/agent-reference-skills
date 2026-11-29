---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/data-store
---

# Data stores for Dialogflow CX agents

Data stores are collections of websites, documents or data in third-party systems that data store tools use to find answers to end-user questions. The agent searches the source content, summarizes findings into a response and provides supporting links; it can provide up to five answer snippets for a question. The Data Stores feature is excluded from the Dialogflow CX SLA.

## Signature / Usage

### FAQ data store (CSV)

Upload CSV with a header row describing the columns:

```text
"question","answer","title","url"
"Why is the sky blue?","The sky is blue because of Rayleigh scattering.","Rayleigh scattering","https://en.wikipedia.org/wiki/Rayleigh_scattering"
"What is the meaning of life?","42","",""
```

The `title` and `url` columns can be omitted:

```text
"answer","question"
"42","What is the meaning of life?"
```

### Data store with metadata (JSON Lines)

Provide one or more JSON Lines files in a Cloud Storage folder (no other files in that folder); each line describes one document and links to its Cloud Storage URI.

```text
{ "id": "d001", "content": {"mimeType": "application/pdf", "uri": "gs://example-import/unstructured/first_doc.pdf"}, "structData": {"title": "First Document", "url": "https://internal.example.com/documents/first_doc.pdf"} }
{ "id": "d002", "content": {"mimeType": "application/pdf", "uri": "gs://example-import/unstructured/second_doc.pdf"}, "structData": {"title": "Second Document", "url": "https://internal.example.com/documents/second_doc.pdf"} }
{ "id": "d003", "content": {"mimeType": "text/html", "uri": "gs://example-import/unstructured/mypage.html"}, "structData": {"title": "My Page", "url": "https://internal.example.com/mypage.html"} }
```

## Options / Props

### JSON Lines fields

| Field | Type | Description |
|---|---|---|
| id | string | Unique identifier of the document. |
| content.mimeType | string | MIME type of the document. "application/pdf" and "text/html" are supported. |
| content.uri | string | URI for the document in Cloud Storage. |
| structData | string | Single line JSON object with optional `title` and `url` fields. |

### Third-party data store sources (restricted access)

| Data Store Source | Description |
|---|---|
| Box | Import data from your organization's Box site. |
| Confluence Cloud | Import data from your Confluence Cloud workspace. |
| Dropbox | Import data from your Dropbox storage. |
| EntraID | Import data from your organization's EntraID system. |
| Jira Cloud | Import data from your Jira task management system. |
| OneDrive | Import data from your organization's OneDrive storage. |
| Microsoft Outlook | Import data from Microsoft Outlook. |
| Salesforce | Import data from Salesforce. |
| ServiceNow | Import data from ServiceNow. |
| SharePoint | Import data from your organization's SharePoint system. |
| Slack | Import data from Slack. |
| Microsoft Teams | Import data from Microsoft Teams. |

## Notes

- Data store sources: **Website URLs** (automatically crawl website content from a list of domains or web pages), **BigQuery** (import from a table), **Cloud Storage** (import from a bucket), **AlloyDB** (AlloyDB for PostgreSQL cluster), **Bigtable** (table), **Firestore** (collection), **Cloud SQL** (table), **Spanner** (table).
- Data import options: **Add/Update Data** adds the provided documents (a new document with the same ID as an existing document replaces the old one); **Override Existing Data** deletes all existing data and uploads new data, and this action is irreversible. Try overrides in a disposable project first.
- Website content: you can add and exclude multiple sites, using individual pages or `*` as a wildcard; all HTML and PDF content is processed. Up to 200,000 pages are indexed; if the data store contains more pages, indexing fails at that point, but content already indexed remains.
- Unstructured data store formats: HTML, PDF, TXT, CSV. Maximum file size: 2.5 MB for text-based formats and 100 MB for other formats.
- FAQ CSV limitations: an extra space character after a comma causes an error; blank lines (even at the end of the file) cause an error. During upload you can select a folder where each file is processed as a CSV file, regardless of the file extension.
- Third-party data stores: after you configure the data store and click **Create**, it can take up to an hour to appear in your data stores list.
- Website content: verify your domain; files from public URLs must have been crawled by the Google Search indexer (check with Google Search Console).
- FAQ data stores return the matched answer unmodified when the match confidence is high. CSV imported as unstructured content generates metadata if `title` and `url` columns exist; each Q&A pair is indexed separately, matching is less strict and the agent might rewrite the answer.
- Data without metadata: provide URI links to individual documents; the content type is determined by the file extension.
- Cross-project Cloud Storage import needs explicit read access for the import process; follow the instructions in the error message. For non-public content, use a Standard Storage class bucket in the agent's project and at the agent's location, with URLs `gs://bucket-name/folder-name`. See gcp-storage for Cloud Storage.
- Parse and chunk settings are defined by Agent Search (see gcp-agent-search). Languages: see the data store column of the language reference; create data stores in a single language; you may set a data store language that differs from the agent's language. Regions: see the Dialogflow CX region reference.
- Restricted access sources require an access request form. Third-party data stores use a connector, only user accounts (not service accounts) are supported, each region needs a single identity provider (Google Identity or a workforce pool, set in Agent Builder **Settings**), ACLs are stored per document (a user without read access to any entity gets an empty response), data must be periodically refreshed (hours or days), and `test@gmail.com` differs from `workforcePools/test-pool/subject/test@gmail.com`. A third-party identity provider can't be used with projects under the `@google.com` organization.
- Tracing: the simulator **execution** tab shows original input, rewritten query, quality signals (security, stability, grounding, safety checks), search snippets and supporting documents; the **latency** tab shows FAQ match, Query rewriting, Search, Summarization and Safety checks. Tracing is also in Conversation History (with history logging), Cloud Logging Logs Explorer (with Logging) and exported BigQuery tables (with BigQuery export; see gcp-bigquery).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/data-store (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-store-handler.md](./data-store-handler.md)
- [playbook-tool.md](./playbook-tool.md)
