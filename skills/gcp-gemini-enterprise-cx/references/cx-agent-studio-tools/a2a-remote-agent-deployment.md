---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol
---

# Deploy a remote sub-agent for A2A

Custom remote agents can be deployed on Google Cloud services to act as sub-agents for CX Agent Studio A2A Protocol tools. This page covers hosting an Agent Development Kit (ADK) agent on Cloud Run and on Agent Runtime (formerly Vertex AI Agent Engine). It belongs to the A2A Protocol tools page.

## Signature / Usage

### Deploy to Cloud Run

Create a `Dockerfile` in your agent project directory:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir "google-adk[a2a]==1.32.0" "a2a-sdk[all]==0.3.26"

COPY . .

ENV PORT=8080
ENV PYTHONUNBUFFERED=1

EXPOSE 8080

CMD ["python", "-m", "app.a2a_rest_server"]
```

Deploy the container to Cloud Run:

Adapted (not in the official docs): `--no-allow-unauthenticated` and `--invoker-iam-check` are added, so a redeploy of an existing service also turns off unauthenticated access and keeps the invoker IAM check on. GA `gcloud run deploy` help (gcloud 593.0.0): "Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable." and "Use --invoker-iam-check to enable and --no-invoker-iam-check to disable." The help does not say what a redeploy does to an existing setting when neither flag is given.

```bash
gcloud run deploy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --source=. \
  --memory=4Gi \
  --no-cpu-throttling \
  --no-allow-unauthenticated \
  --invoker-iam-check
```

Then grant the `roles/run.invoker` role on the Cloud Run service to your calling project's CX Agent Studio service agent (`service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com`; not in the official docs: grant it to that service agent only), and attach the Cloud Run service URL as described in Configure an A2A Protocol tool.

Not in the official docs: if you redeploy an existing service, check its IAM policy for broad `roles/run.invoker` bindings. `--no-allow-unauthenticated` handles only `allUsers` (gcloud 593.0.0 `command_lib/run/serverless_operations.py`: `ALLOW_UNAUTH_POLICY_BINDING_MEMBER = 'allUsers'`); a binding for `allAuthenticatedUsers` ("anyone who is authenticated with a Google account or a service account", GA `gcloud run services remove-iam-policy-binding` help) stays, and lets any such principal call the service.

Adapted (not in the official docs): the GA `gcloud run services get-iam-policy` help example (`gcloud run services get-iam-policy --region=us-central1 my-service`) with this page's service name and project.

```bash
gcloud run services get-iam-policy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1
```

Adapted (not in the official docs): the GA `gcloud run services remove-iam-policy-binding` help example, with this page's service name and project, the members `allAuthenticatedUsers` and `allUsers` instead of `user:test-user@gmail.com`, and `--all` ("Remove all bindings with this role and principal, irrespective of any conditions."). Run each command only if the policy shows that member with `roles/run.invoker`; a member that is not in the policy is not stated to be ignored.

```bash
gcloud run services remove-iam-policy-binding my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --member=allAuthenticatedUsers \
  --role=roles/run.invoker \
  --all
```

Adapted (not in the official docs): the same help example for the member `allUsers` ("anyone who is on the internet, with or without a Google account"), in case the redeploy with `--no-allow-unauthenticated` did not remove it.

```bash
gcloud run services remove-iam-policy-binding my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --member=allUsers \
  --role=roles/run.invoker \
  --all
```

### Deploy to Agent Runtime (Vertex AI Agent Engine)

Define your dependencies in `requirements.txt`:

```text
a2a-sdk==0.3.26
google-adk[a2a]>=1.15.0,<2.0.0
```

Deploy the engine using the Vertex AI SDK:

```python
import os
import sys
from google.protobuf import json_format
import vertexai
from vertexai.agent_engines import _agent_engines

sys.path.append("./")
from app.agent_runtime_app import agent_runtime

client = vertexai.Client(project="PROJECT_ID", location="us-central1")

ops = agent_runtime.register_operations()
class_methods_proto = _agent_engines._generate_class_methods_spec_or_raise(
    agent_engine=agent_runtime,
    operations=ops
)
class_methods_list = [
    json_format.MessageToDict(cm, preserving_proto_field_name=True)
    for cm in class_methods_proto
]

agent_config = {
    "entrypoint_module": "app.agent_runtime_app",
    "entrypoint_object": "agent_runtime",
    "source_packages": ["app", "requirements.txt"],
    "requirements_file": "requirements.txt",
    "class_methods": class_methods_list,
    "agent_framework": "google-adk",
    "env_vars": {
        "GOOGLE_CLOUD_LOCATION": "us-central1",
    },
    "min_instances": 1,
    "max_instances": 10,
    "resource_limits": {"cpu": "4", "memory": "8Gi"},
}

engine = client.agent_engines.create(config=agent_config)
print(f"Deployed Engine Resource Name: {engine.api_resource.name}")
```

Then grant the `roles/aiplatform.user` role on the target project to your calling project's CX Agent Studio service agent, and attach the Agent Engine endpoint as described in Configure an A2A Protocol tool.

## Notes

- Adapted from the official docs: the source's `gcloud run deploy` command has no `--allow-unauthenticated`, and leaving that flag out is not documented to remove an existing unauthenticated binding on a redeploy; the page adds `--no-allow-unauthenticated` and `--invoker-iam-check`. Grant `roles/run.invoker` on the service only to the calling project's CX Agent Studio service agent, `service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` (the outbound identity on the A2A Protocol tools page; `PROJECT_NUMBER` is the calling project's number), and not to `allUsers`, `allAuthenticatedUsers` or other principals. Do not make the service public. `--no-allow-unauthenticated` removes only the `allUsers` binding, so for an existing service the page also checks the policy with `gcloud run services get-iam-policy` and removes `allAuthenticatedUsers` and `allUsers` bindings for `roles/run.invoker` with `gcloud run services remove-iam-policy-binding ... --all` (commands adapted from the GA help examples; not in the official docs). `--no-cpu-throttling`, `--memory` and `--source` exist in GA `gcloud run deploy` (gcloud 593.0.0).
- Agent Runtime: the source calls it "Vertex AI Agent Engine"; it was renamed Agent Runtime on Gemini Enterprise Agent Platform. The sample uses the private helper `vertexai.agent_engines._agent_engines._generate_class_methods_spec_or_raise`, which is copied from the source and is not a documented public API. It does not use the deprecated Vertex AI SDK generative AI module.
- Creating an engine deploys a billable service with `min_instances` 1 and `max_instances` 10 and resource limits `cpu` 4 / `memory` 8Gi; try it in a disposable project first. `client.agent_engines.create` waits for the create operation to finish before returning (in the `google-cloud-aiplatform` 2.10.0 source, `vertexai/_genai/agent_engines.py` polls the operation with `_await_operation`). The private helper `_generate_class_methods_spec_or_raise` exists in `vertexai/agent_engines/_agent_engines.py` of the same release.
- Pinned versions in the source: `google-adk[a2a]==1.32.0` and `a2a-sdk[all]==0.3.26` in the Dockerfile; `a2a-sdk==0.3.26` and `google-adk[a2a]>=1.15.0,<2.0.0` in `requirements.txt` for Agent Runtime.
- Third-party endpoints (such as ServiceNow or Salesforce) are configured through the A2A tool with the authentication the endpoint requires and credentials stored in Secret Manager; see the A2A Protocol tools page.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [a2a-protocol.md](./a2a-protocol.md)
- [a2a-pass-through.md](./a2a-pass-through.md)
