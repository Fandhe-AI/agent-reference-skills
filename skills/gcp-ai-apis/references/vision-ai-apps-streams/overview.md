---
source: https://docs.cloud.google.com/vision-ai/docs/overview
---

# Agent Platform Vision overview

Gemini Enterprise Agent Platform Vision (formerly Vertex AI Vision) is an AI-powered platform to ingest, analyze and store video data. It lets users build and deploy applications with a simplified user interface, and lets you build a high level app from low level APIs, then execute the workflow as a unit with a single deploy request to the Agent Platform Vision platform server.

## Signature / Usage

### Deploy an app (the single deploy request that runs the workflow)

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:deploy"
```

See `deploy-app.md` for the placeholders, the operation status call and undeploy.

## Options / Props

### Workflow

| Step | Description |
|------|-------------|
| Ingest real-time data | Stream real-time video ingestion infrastructure in a public Cloud. |
| Analyze data | Access and orchestrate a portfolio of general, custom and specialized analysis models. |
| Store and query output | Send app output to a storage destination (Vision Warehouse or BigQuery), or receive the data live. |

### Capabilities

| Capability | Description |
|------------|-------------|
| Ingest | Ingest real-time video data. |
| Analyze | Analyze data for insights using general and custom vision AI models. |
| Store | Store insights in Vision Warehouse for simplified querying and metadata information. |

## Notes

- The product integrates with Live Video Analytics, data streams, and Vision Warehouse.
- The source includes a Responsible AI note: bias testing during development (for example, looking at performance across different skin tones) and product features to enhance privacy and limit personal identification, like person and face blur; customers are encouraged to apply fairness, interpretability, privacy and security best practices, especially when building custom or AutoML trained models.
- The source links the model guides (Occupancy analytics, Person blur, Person/vehicle detector, Motion filtering) and the "Build an app in the console" quickstart: https://docs.cloud.google.com/vision-ai/docs/build-app-console-quickstart
- Names: the source writes "Gemini Enterprise Agent Platform Vision (formerly Vertex AI Vision)".
- Distance: AutoML / custom model training on Agent Platform is covered by `gcp-agent-platform-ml`; BigQuery is covered by `gcp-bigquery`.
- Snippet taken from https://docs.cloud.google.com/vision-ai/docs/deploy-app
- Source: https://docs.cloud.google.com/vision-ai/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud-environment.md](./cloud-environment.md)
- [build-app.md](./build-app.md)
- [deploy-app.md](./deploy-app.md)
- [create-manage-streams.md](./create-manage-streams.md)
