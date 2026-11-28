---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access
---

# Manage access to a Workbench instance

Grant access to a specific Workbench instance by setting an IAM policy on the instance: retrieve the current policy, edit its bindings, and set the updated policy. Granting access on the instance instead of a parent resource follows least privilege; a grant on a parent (for example a project) implicitly grants access to all its child resources.

## Signature / Usage

### gcloud: retrieve the current policy

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION
```

Example response:

```json
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

### gcloud: edit and update the policy

Edit the policy to add or remove principals and their roles. For example, to grant the `notebooks.admin` role to `eve@example.com`, add a binding in the `"bindings"` section; the policy might then look like the following. Save the updated policy in a file named `request.json`:

```json
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    },
    {
      "role": "roles/notebooks.admin",
      "members": [
        "user:eve@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Then set it on the instance. gcloud reads the file as the policy itself, not nested inside `"policy"` (see Notes):

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    request.json --format=json
```

### REST: retrieve the current policy

```text
GET https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy"
```

### REST: update the policy

```text
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy
```

In the request body, provide the updated policy nested inside a `"policy"` section, and save it as `request.json`:

```json
{
  "policy": {
    "bindings": [
      {
        "role": "roles/notebooks.viewer",
        "members": [
          "user:email@example.com"
        ]
      },
      {
        "role": "roles/notebooks.admin",
        "members": [
          "user:eve@example.com"
        ]
      }
    ],
    "etag": "BwWWja0YfJA=",
    "version": 3
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy"
```

The response body is a `Policy` (the `setIamPolicy` response type in the `notebooks.v2` Discovery document), not an empty body.

## Notes

- Replacements: `INSTANCE_NAME` is the name of your instance, `PROJECT_ID` your Google Cloud project ID, `LOCATION` the zone where your instance is located.
- Methods: gcloud `gcloud workbench instances get-iam-policy` / `set-iam-policy`; REST (Notebooks API v2) `projects.locations.instances.getIamPolicy` (`GET ...:getIamPolicy`) and `projects.locations.instances.setIamPolicy` (`POST ...:setIamPolicy`), as in the `notebooks.v2` Discovery document.
- Corrected from the official docs: for gcloud the source says "In the body of the request, provide the updated IAM policy from the previous step, nested inside a `"policy"` section" and passes that wrapped `request.json` to `gcloud workbench instances set-iam-policy`. The gcloud 593.0.0 help describes `POLICY_FILE` as "Path to a local JSON or YAML formatted file containing a valid policy. The output of the get-iam-policy command is a valid file, as is any JSON or YAML file conforming to the structure of a Policy". In the gcloud 593.0.0 source, the generated `set-iam-policy` command parses the file with `iam_util.ParsePolicyFileWithUpdateMask` / `ParseYamlOrJsonPolicyFile` (`googlecloudsdk/command_lib/iam/iam_util.py`), which converts the file directly into a `Policy` message. A file wrapped in `"policy"` is not rejected: it becomes a Policy with no bindings and no etag, with `policy` kept as an unrecognized field (a local conversion with the bundled Notebooks v2 messages produced the request body `{"policy": {"policy": {...}}}`). This page therefore gives gcloud the unwrapped policy from the source's own step "Save the updated policy in a file named `request.json`", and keeps the wrapped form for the REST body only. How the API answers the wrapped gcloud request was not tested.
- Corrected from the official docs: after the `setIamPolicy` request the source says "You should receive a successful status code (2xx) and an empty response."; in the `notebooks.v2` Discovery document `notebooks.projects.locations.instances.setIamPolicy` returns `Policy`.
- Caution: the gcloud help says "Setting the IAM policy for an Instance replaces existing IAM bindings for that account." For a policy file without an etag, gcloud 593.0.0 asks "The specified policy does not contain an "etag" field identifying a specific version to replace. Changing a policy without an "etag" can overwrite concurrent policy changes." When prompts are disabled, gcloud continues without asking.
- Permissive role in the example: Notebooks Admin (`roles/notebooks.admin`) is described in the source's IAM roles page as "Full access to Notebooks, all resources."
- Access limitations: even full access to an instance doesn't grant the ability to use its JupyterLab interface; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.
- The source also shows Windows PowerShell and cmd.exe variants of the gcloud commands and PowerShell variants of the REST requests.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam (role description, retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/set-iam-policy (gcloud 593.0.0 help)

## Related

- [iam.md](./iam.md)
- [create.md](./create.md)
