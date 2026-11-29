---
source: https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation
---

# Dialogflow CX Long-Running Operations

Some Dialogflow CX API methods return a long-running operation. These methods are asynchronous, so the operation may not be complete when the method returns; you can check status, wait for completion, or cancel operations.

## Signature / Usage

### REST: poll an operation

Call the `get` method of the `Operations` resource. When the operation has completed, the `done` field is set to true. Replace `REGION_ID` (your region ID), `PROJECT_ID` and `OPERATION_ID`.

```text
GET https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     "https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID"
```

A completed operation response looks like this (the `...` stands for omitted fields):

```text
{
  "name": "projects/PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.dialogflow.v3.SomeOperationType",
    "state": "DONE"
  },
  "done": true,
  ...
}
```

### Python: export an agent and wait for the result

```python
from google.cloud.dialogflowcx_v3.services.agents.client import AgentsClient
from google.cloud.dialogflowcx_v3.types.agent import ExportAgentRequest


def export_long_running_agent(project_id, agent_id, location):
    api_endpoint = f"{location}-dialogflow.googleapis.com:443"
    client_options = {"api_endpoint": api_endpoint}

    agents_client = AgentsClient(client_options=client_options)

    export_request = ExportAgentRequest()

    export_request.name = (
        f"projects/{project_id}/locations/{location}/agents/{agent_id}"
    )

    # export_agent returns a long running operation
    operation = agents_client.export_agent(request=export_request)

    # Returns the result of the operation when the operation is done
    return operation.result()
```

### Placeholders

- `REGION_ID`: Your region ID (used in the host and in the path).
- `PROJECT_ID`: Your Google Cloud project ID.
- `OPERATION_ID`: Your operation ID.

## Notes

- If you have many operations to check, rate limit your calls or use the `list` method instead.
- The Python client library handles the wait: `operation.result()` blocks until the operation is done. Authenticate with Application Default Credentials (set up for a local development environment).
- The curl form assumes `gcloud init` or `gcloud auth login` (or Cloud Shell) has logged in your user account. The source also shows PowerShell, Java and Node.js forms; the Java and Node.js samples were left out because the twin replaces identifiers inside the code with documentation URLs.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-overview.md](./api-overview.md)
- [intent-manage-api.md](./intent-manage-api.md)
