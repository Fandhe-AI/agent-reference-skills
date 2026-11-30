---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environment-create
---

# Create Environments in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. Creating an environment has two parts: create it in the management plane (Apigee UI or the Create environments API) and attach it to an environment group, then add it to your overrides file and install its runtime components with the `apigee-env` Helm chart. The steps below add a `prod` environment to an installation that already has a `test` environment.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see [install-download-charts.md](./install-download-charts.md)), because the chart paths such as `apigee-env/` are relative to it.

### 1. Create the environment in the management plane

Use the Apigee UI or the Create environments API; for the first environment see "Step 3: Add an environment".

### 2. Attach the environment to an environment group

Apigee routes API traffic to an environment only through an environment group. Get credentials (Linux / macOS):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
TOKEN="$(gcloud auth print-access-token)"
```

Attach the environment (no data residency):

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"environment": "prod"}' \
  "https://apigee.googleapis.com/v1/organizations/ORG_NAME/envgroups/ENV_GROUP/attachments"
```

Attach the environment (data residency):

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"environment": "prod"}' \
  "https://CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/ORG_NAME/envgroups/ENV_GROUP/attachments"
```

The output is similar to:

```json
{
  "name": "organizations/ORG_NAME/operations/d4ce8118-6355-451e-bbe9-460e58d9d268",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.apigee.v1.OperationMetadata",
    "operationType": "INSERT",
    "targetResourceName": "organizations/ORG_NAME/envgroups/ENV_GROUP/attachments/ca81c6ec-e49a-49cd-8f97-63b402deee76",
    "state": "FINISHED"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.apigee.v1.EnvironmentGroupAttachment",
    "name": "ca81c6ec-e49a-49cd-8f97-63b402deee76",
    "environment": "prod"
  }
}
```

### 3. Add the environment to the overrides file

`envs[]` is an array; give the new environment the same name as in the management plane. `your_keypath/` is the source's placeholder: the key file paths are relative to the `apigee-env` chart directory, so for keys stored in that directory give only the file name (for example `PROJECT_ID-apigee-synchronizer.json`), or `service-accounts/FILE_NAME.json` for a subdirectory of it (see install-create-overrides.md in the `apigee-hybrid-install-overrides` category):

```text
namespace: my-namespace
org: my-organization
...
envs:
  - name: test
    serviceAccountPaths:
      synchronizer: "your_keypath/PROJECT_ID-apigee-synchronizer.json"
      runtime: "your_keypath/PROJECT_ID-apigee-runtime.json"

  - name: prod
    serviceAccountPaths:
      synchronizer: "your_keypath/PROJECT_ID-apigee-synchronizer.json"
      runtime: "your_keypath/PROJECT_ID-apigee-runtime.json"
...
```

### 4. Install the `apigee-env` chart (one environment at a time)

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE \
  --dry-run=server \
  --hide-secret
```

Install the chart:

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE
```

Verify that the environment is running:

```bash
kubectl -n APIGEE_NAMESPACE get apigeeenv
```

```text
NAME                          STATE     AGE   GATEWAYTYPE
apigee-my-org-prod-e8d4a16    running   3m
apigee-my-org-test-f86941d    running   22d
```

## Options / Props

| Placeholder | Description |
|---|---|
| `ORG_NAME` | Name of your Apigee organization. |
| `ENV_GROUP` | Name of the environment group. |
| `CONTROL_PLANE_LOCATION` | Control plane location of your organization if you use data residency. |
| `ENV_RELEASE_NAME` | Name used to track installs and upgrades of the `apigee-env` chart. Helm release names must be unique within your installation. If the environment and environment group have the same name (for example `dev`), use different release names such as `dev-env-release` and `dev-envgroup-release`. |
| `APIGEE_NAMESPACE` | Namespace where Apigee hybrid is installed, `apigee` by default. |
| `ENV_NAME` | Name of the new environment. If it does not match an entry in `envs[]` the command fails with an error similar to `Environment 'prod' not found in the provided environments`. |
| `OVERRIDES_FILE` | Path to your overrides file. |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- The chart-relative rule for `serviceAccountPaths` comes from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30): "Provide the names with the path relative to the chart directory."
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Do not omit `--install`: without it the command fails for a new environment with `Error: UPGRADE FAILED: "ENV_RELEASE_NAME" has no deployed releases`.
- If you attach the environment to a new environment group, also add the group to `virtualhosts` in your overrides file and install the `apigee-virtualhost` chart for it.
- If you use Workload Identity, grant the new environment's Kubernetes service accounts access to the IAM service accounts. The environment-scoped Kubernetes service account names include a hash of the environment name, so bindings for other environments do not apply. For Workload Identity on GKE, run the commands in the NOTES section of the `helm upgrade` output.
- The source also shows the Windows command for the token and an example `helm upgrade prod apigee-env/ --install --namespace apigee --atomic --set env=prod -f overrides.yaml` output; those blocks are omitted. The source's overrides example contains `...` elisions, so it is shown as `text`.
- Try environment changes in a disposable project first; to remove an environment follow "Delete environments" in the source.
- Distance line: organization and environment administration in the management plane (REST `organizations.environments`) is covered by `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environment-create (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-environments.md](./manage-environments.md)
- [environments-about.md](./environments-about.md)
- [base-path-routing.md](./base-path-routing.md)
