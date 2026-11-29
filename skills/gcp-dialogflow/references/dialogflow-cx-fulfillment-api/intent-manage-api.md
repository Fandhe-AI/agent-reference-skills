---
source: https://docs.cloud.google.com/dialogflow/cx/docs/how/intent-manage-api
---

# Manage Dialogflow CX Intents with the API

Intents are normally created and deleted in the console, but in advanced scenarios the API can be easier. This page shows the REST calls for the `Create` and `Delete` methods of the `Intent` type (V3); updating individual fields is described in the field mask guide.

## Signature / Usage

### Create an intent

Request URL (replace `PROJECT_ID`, `REGION_ID`, `AGENT_ID`):

```text
POST https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID/intents
```

Request JSON body, saved in a file named `request.json`:

```json
{
  "displayName": "My intent display name"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID/intents"
```

Response similar to:

```json
{
  "name": "projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID/intents/INTENT_ID",
  "displayName": "My intent display name",
  "priority": 500000
}
```

### Delete an intent

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/agents/AGENT_ID/intents/INTENT_ID"
```

A successful delete returns a 2xx status code and an empty response.

### Placeholders

- `PROJECT_ID`: Your Google Cloud project ID.
- `REGION_ID`: Your region ID (same value in the host and in the path).
- `AGENT_ID`: Your agent ID.
- `INTENT_ID`: Your intent ID, found in the create response.

## Notes

- Deleting an intent is destructive; try it in a disposable project first.
- Update: see the field mask guide at https://docs.cloud.google.com/dialogflow/cx/docs/how/field-mask.
- The source also shows PowerShell forms and API reference tables (REST, RPC, C++, C#, Go, Java, Node.js, Python) for the `Intent` type in V3 and V3beta1.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/how/intent-manage-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [long-running-operation.md](./long-running-operation.md)
- [api-overview.md](./api-overview.md)
