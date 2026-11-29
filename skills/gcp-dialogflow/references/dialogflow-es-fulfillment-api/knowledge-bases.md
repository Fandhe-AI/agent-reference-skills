---
source: https://docs.cloud.google.com/dialogflow/es/docs/how/knowledge-bases
---

# Dialogflow ES Knowledge Bases and Knowledge Documents

A knowledge base is a collection of knowledge documents that you provide to Dialogflow; some features use them when looking for a response to an end-user expression. This feature is Beta (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). A knowledge base is applied at the agent level.

## Signature / Usage

### Create a knowledge base (REST, `v2beta1`)

Replace `PROJECT_ID` and `KNOWLEDGE_BASE_DISPLAY_NAME`.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/knowledgeBases
```

```json
{
  "displayName": "KNOWLEDGE_BASE_DISPLAY_NAME"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/knowledgeBases"
```

Response; the path segment after `knowledgeBases` is the knowledge base ID:

```json
{
  "name": "projects/PROJECT_ID/knowledgeBases/NDA4MTM4NzE2MjMwNDUxMjAwMA",
  "displayName": "KNOWLEDGE_BASE_DISPLAY_NAME"
}
```

### Create a knowledge base (Python)

```python
def create_knowledge_base(project_id, display_name):
    """Creates a Knowledge base.

    Args:
        project_id: The GCP project linked with the agent.
        display_name: The display name of the Knowledge base."""
    from google.cloud import dialogflow_v2beta1 as dialogflow

    client = dialogflow.KnowledgeBasesClient()
    project_path = client.common_project_path(project_id)

    knowledge_base = dialogflow.KnowledgeBase(display_name=display_name)

    response = client.create_knowledge_base(
        parent=project_path, knowledge_base=knowledge_base
    )

    print("Knowledge Base created:\n")
    print("Display Name: {}\n".format(response.display_name))
    print("Name: {}\n".format(response.name))
```

### Add a document (REST, `v2beta1`)

Replace `PROJECT_ID`, `KNOWLEDGE_BASE_ID` (from the previous response) and `DOCUMENT_DISPLAY_NAME`.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/knowledgeBases/KNOWLEDGE_BASE_ID/documents
```

Adapted (not in the official docs): `knowledgeTypes` is a repeated field (array of enum values) in the `v2beta1` Discovery document, so the value is written as an array.

```json
{
  "displayName": "DOCUMENT_DISPLAY_NAME",
  "mimeType": "text/html",
  "knowledgeTypes": ["FAQ"],
  "contentUri": "https://cloud.google.com/storage/docs/faq"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/knowledgeBases/KNOWLEDGE_BASE_ID/documents"
```

The response is a long-running operation; the path segment after `operations` is the operation ID:

```json
{
  "name": "projects/PROJECT_ID/operations/ks-add_document-MzA5NTY2MTc5Mzg2Mzc5NDY4OA"
}
```

## Options / Props

### Supported MIME types by Knowledge Type and Source

| Knowledge Type \\ Source | Uploaded file (`Document.content`) (NOT recommended) | Uploaded file (`Document.raw_content`) (recommended) | File from Cloud Storage (`Document.contentUri`) | File from public URL (`Document.contentUri`) |
|---|---|---|---|---|
| FAQ | `text/csv` | `text/csv` | `text/csv` | `text/html` |
| Extractive QA | `text/plain`, `text/html` | `text/plain`, `text/html`, `application/pdf` | `text/plain`, `text/html`, `application/pdf` | N/A |

## Notes

- Document limits: the maximum document size is 50 MB; FAQ: the number of QA pairs in one document should not exceed 2000; Extractive QA: the number of paragraphs in one document should not exceed 2000, and if an article is long (> 1000 words), try to break it down into multiple, smaller articles; the source states that Google Assistant responses have a 640 character limit per chat bubble, so long answers are truncated (the Google Assistant integration has since been removed, see the Deprecated line below).
- Document methods on the `Document` type: `create` (long-running operation), `list` (all knowledge documents of a knowledge base), `delete`, and `reload` (manually refresh Cloud Storage or public URL document content).
- Knowledge documents are only parsed when explicitly created or updated; update them when the source content changes. Content refreshes automatically only if provided as a public URL and **Enable Automatic Reload** is checked. Uploaded raw content is refreshed by `delete` then `create`.
- Creating a document is a long-running operation; poll it (https://docs.cloud.google.com/dialogflow/docs/how/long-running-operations). Once complete it contains the new document ID.
- Deleting knowledge documents is destructive; try it in a disposable project first.
- Supported types: **FAQ** (question and answer pairs as HTML or CSV; typical FAQ HTML formats are parsed accurately, but unusual formats may fail to be parsed; CSV must use commas, questions in the first column and answers in the second, with no header; CSV is always parsed accurately, so use it whenever possible; public HTML content with a single QA pair is not supported; duplicate questions with different answers are not supported) and **Extractive QA** (unstructured text is extracted and used for question answering; currently experimental; dense text works best; tables and lists are not supported).
- Files from public URLs must have been crawled by the Google search indexer (check with Google Search Console); the indexer does not keep content fresh.
- Confidence scores are not yet calibrated between FAQs and Knowledge Base Articles, so with both the best result may not always be the highest. Dialogflow removes HTML tags from content when creating responses.
- Cloud Storage: use public URIs or private URIs your user or service account can access. For non-public content Cloud Storage is recommended: select the project used for Dialogflow, grant read permission on the objects to the account that calls the Dialogflow API, use the Standard Storage class, and choose the bucket location nearest to you (note the location ID, for example `us-west1`). Set `contentUri` to `gs://bucket-name/object-name`.
- Corrected from the official docs: the source writes `"knowledgeTypes": "FAQ"` in the document create body; changed to `["FAQ"]` (array).
- Omitted: the source also shows Console steps, PowerShell, Java and Node.js samples, and a Python `create_document` sample (it references an undefined `KNOWLEDGE_TYPES` mapping; left out rather than guessed).
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/how/knowledge-bases (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The Python sample imports `dialogflow_v2beta1` from `google.cloud`. Cloud Storage buckets themselves are covered by the `gcp-storage` skill.

## Related

- [knowledge-connectors.md](./knowledge-connectors.md)
- [region.md](./region.md)
