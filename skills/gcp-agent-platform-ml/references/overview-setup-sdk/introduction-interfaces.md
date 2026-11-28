---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces
---

# Gemini Enterprise Agent Platform interfaces

Overview of the interfaces for working with Gemini Enterprise Agent Platform (formerly Vertex AI): Google Cloud console, gcloud, Terraform, the Agent Platform SDK for Python, client libraries and the REST API. Some operations are available only through specific interfaces, so a workflow may need to switch between them. For example, in Experiments on Agent Platform you must use the API to log data to an experiment run, but you can view the results in the console.

## Signature / Usage

### gcloud

Use the Google Cloud CLI to manage Agent Platform resources from the command line or from scripts and other automation. First initialize the CLI:

```bash
gcloud init
```

## Notes

- Interfaces:
  - Console: Use it when: You prefer to view and manage resources and visualizations through a graphical user interface; manage models, endpoints and jobs, and reach Cloud Storage and BigQuery; Start here: https://console.cloud.google.com/agent-platform/ (Dashboard page)
  - gcloud: Use it when: You want to manage resources from the command line or through scripts and other automation; Start here: Install the Google Cloud CLI; `gcloud ai` reference
  - Terraform: Use it when: You want to standardize the infrastructure for Agent Platform resources and update existing project infrastructure while fulfilling resource dependencies; Start here: Terraform support for Agent Platform
  - Python: Use it when: You want to programmatically automate your workflow; the Agent Platform SDK for Python is similar to the Python client library, except it is higher-level and less granular; Start here: Install the Agent Platform SDK
  - Client libraries: Use it when: You want each supported language's natural conventions when calling the Agent Platform API, with less boilerplate. Languages listed: Python, Java, Node.js, C#, Go; Start here: Install the Agent Platform client libraries
  - REST: Use it when: You need to use your own libraries to call the Agent Platform API from your application; the API provides RESTful services for managing jobs, models and endpoints, and for making inferences with hosted models; Start here: Agent Platform API REST reference
- The Python client library is installed when you install the Agent Platform SDK for Python.
- Source inconsistency: this page lists Python, Java, Node.js, C# and Go as client-library languages, while the SDK introduction page says the client library is available for Python, Java and Node.js.
- The source also shows Console, Terraform, Python, client-library and REST entry-point links; see the Related pages in this directory and the official URLs below.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment
- The generative-AI side (Gemini models, Gen AI SDK) is covered by the `gcp-agent-platform` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud-environment.md](./cloud-environment.md)
- [use-python-sdk.md](./use-python-sdk.md)
- [install-sdk.md](./install-sdk.md)
- [use-terraform-vertex-ai.md](./use-terraform-vertex-ai.md)
- gcloud reference: https://docs.cloud.google.com/sdk/gcloud/reference/ai
- REST reference: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest
