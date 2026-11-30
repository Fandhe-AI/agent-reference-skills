---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation
---

# Enable Workload Identity Federation on AKS and EKS for Apigee hybrid

How to let Apigee hybrid v1.17 on **AKS** and **EKS** impersonate Google service accounts with Kubernetes projected service account tokens through a workload identity pool and provider, instead of service account key files. This page applies to **Apigee hybrid** v1.17 on AKS and EKS; for GKE use the GKE page, and for platforms without projected service account tokens (or a custom identity provider) the source points to a sidecar-based method ("Use sidecar authentication for Workload Identity Federation for AKS and EKS").

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

### Configure the cluster

```bash
gcloud services list --enabled --project PROJECT_ID | grep sts.googleapis.com
```

```bash
gcloud services enable sts.googleapis.com --project PROJECT_ID
```

Find the cluster issuer URL (AKS, EKS, or any other Kubernetes):

```bash
az aks show -n NAME -g RESOURCE_GROUP --query "oidcIssuerProfile.issuerUrl" -otsv
```

```bash
aws eks describe-cluster --name NAME --query "cluster.identity.oidc.issuer" --output text
```

```bash
kubectl get --raw /.well-known/openid-configuration | jq -r .issuer
```

Optional, only if the OIDC issuer is not publicly accessible: download the JSON Web Key Set (JWKS).

```bash
kubectl get --raw /openid/v1/jwks > cluster-jwks.json
```

Create the workload identity pool and the OIDC provider:

Adapted (not in the official docs): adds `--project=PROJECT_ID`, as in the `gcloud services` commands above, so the pool and provider are created in the project whose number (`PROJECT_NUMBER`) appears in the pool path below.

```bash
gcloud iam workload-identity-pools create POOL_ID \
  --project=PROJECT_ID \
  --location="global" \
  --description="DESCRIPTION" \
  --display-name="DISPLAY_NAME"
```

Adapted (not in the official docs): adds `--project=PROJECT_ID`, as in the `gcloud services` commands above, so the pool and provider are created in the project whose number (`PROJECT_NUMBER`) appears in the pool path below.

```bash
gcloud iam workload-identity-pools providers create-oidc WORKLOAD_PROVIDER_ID \
  --project=PROJECT_ID \
  --location="global" \
  --workload-identity-pool="POOL_ID" \
  --issuer-uri="ISSUER" \
  --attribute-mapping="google.subject=assertion.sub"
```

For an issuer that is not publicly accessible, add the JWKS file (the source writes the flag as `--jwks-file`):

Adapted (not in the official docs): `--jwks-file` is not a flag of `gcloud iam workload-identity-pools providers create-oidc` in gcloud 593.0.0; the help names it `--jwk-json-path`. Also adds `--project=PROJECT_ID`, as in the `gcloud services` commands above.

```bash
gcloud iam workload-identity-pools providers create-oidc WORKLOAD_PROVIDER_ID \
  --project=PROJECT_ID \
  --location="global" \
  --workload-identity-pool="POOL_ID" \
  --issuer-uri="ISSUER" \
  --jwk-json-path="cluster-jwks.json" \
  --attribute-mapping="google.subject=assertion.sub"
```

### Create credential configuration files

Create one per IAM service account (list them with `gcloud iam service-accounts list --project PROJECT_ID`):

```bash
gcloud iam workload-identity-pools create-cred-config \
  projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/WORKLOAD_PROVIDER_ID \
  --service-account=SERVICE_ACCOUNT_EMAIL \
  --credential-source-file=/var/run/service-account/token \
  --credential-source-type=text \
  --output-file=SERVICE_ACCOUNT_NAME-credential-configuration.json
```

```bash
gcloud projects describe PROJECT_ID --format="value(projectNumber)"
```

### Grant the Kubernetes service accounts access

Grant the bindings before you change the hybrid configuration below and apply the charts, so that each component can impersonate its IAM service account as soon as it switches to the credential configuration. The Kubernetes service accounts already exist from the installation; map each one to its IAM service account with the table under Options / Props, and create one binding per row:

```bash
kubectl get sa -n APIGEE_NAMESPACE
```

Adapted (not in the official docs): this step is moved ahead of the configuration changes and the `helm upgrade` commands; the source runs it after them.

```bash
gcloud iam service-accounts add-iam-policy-binding \
  IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

`MAPPED_SUBJECT` is the Kubernetes service account from the ID token claim that you mapped to `google.subject`; for example, with `google.subject=assertion.sub` and a token that contains `"sub": "system:serviceaccount:default:my-kubernetes-serviceaccount"`, it is `system:serviceaccount:default:my-kubernetes-serviceaccount`. Use the project number in the member identifier; the project ID is not supported. If a Kubernetes service account in the table is not listed yet, bind it after the upgrade that creates it and check that component again.

### Configure Apigee hybrid

Global overrides (`workloadIdentity.enabled` must be `false` to use Workload Identity Federation):

```yaml
gcp:
  workloadIdentity:
    enabled: false # must be set to false to use Workload Identity Federation
  federatedWorkloadIdentity:
    enabled: true
    audience: "AUDIENCE"
    credentialSourceFile: "/var/run/service-account/token"
```

Credential configuration files as cert files (path relative to the chart directory):

```yaml
envs:
- name: ENVIRONMENT_NAME
  serviceAccountPaths:
    synchronizer: apigee-synchronizer-credential-configuration.json
    runtime: apigee-runtime-credential-configuration.json

guardrails:
  serviceAccountPath: apigee-guardrails-credential-configuration.json

mart:
  serviceAccountPath: apigee-mart-credential-configuration.json

connectAgent:
  serviceAccountPath: apigee-mart-credential-configuration.json

metrics:
  serviceAccountPath: apigee-metrics-credential-configuration.json

mintTaskScheduler: # Required if using Monetization for Apigee hybrid
  serviceAccountPath: apigee-mint-task-scheduler-credential-configuration.json

watcher:
  serviceAccountPath: apigee-watcher-credential-configuration.json
```

Or as Kubernetes secrets:

```bash
kubectl create secret -n APIGEE_NAMESPACE generic SECRET_NAME --from-file="client_secret.json=CREDENTIAL_CONFIGURATION_FILE"
```

Adapted (not in the official docs): `serviceAccountRefs` replaced by `serviceAccountSecretRefs`, the environment property named in the configuration property reference.

```yaml
envs:
- name: ENVIRONMENT_NAME
  serviceAccountSecretRefs:
    runtime: runtime-workload-identity-secret
    synchronizer: synchronizer-workload-identity-secret
```

Or in Vault (update the Vault SA key for each service account; then update the `apigee-operator` chart). The command reads the file from the current directory, so run it where the file is (for `apigee-synchronizer` in production, `apigee-env/` if you copied the files into the chart directories listed under Options / Props) or give its path:

Adapted (not in the official docs): the file name is `apigee-synchronizer-credential-configuration.json` (without the leading dot), the name the credential configuration files are created with, and `;` is replaced by `&&` so Vault is updated only when the file was read.

```bash
SAKEY="$(cat apigee-synchronizer-credential-configuration.json)" && kubectl -n APIGEE_NAMESPACE exec vault-0 -- vault kv patch secret/apigee/orgsakeys synchronizer="$SAKEY"
```

### Apply the changes

Apply the changes in this order: `apigee-operator` (if Vault keys changed, or if you changed the `guardrails` settings, which that chart reads), `apigee-datastore`, `apigee-telemetry`, `apigee-org`, then `apigee-env` per environment. Before running the commands, set `ORG_NAME` to your organization name (the release name of the `apigee-org` chart) and, for each environment, `ENV_NAME` to the environment name and `ENV_RELEASE_NAME` to the Helm release name of its `apigee-env` chart; these are the full names, not the 15-character prefixes used in the Kubernetes service account names below:

```bash
helm upgrade operator apigee-operator/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

```bash
helm upgrade telemetry apigee-telemetry/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade "${ORG_NAME}" apigee-org/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade "${ENV_RELEASE_NAME}" apigee-env/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env="${ENV_NAME}" \
  -f overrides.yaml
```

Check that each component reports the `running` state and that the Synchronizer logs show no authentication errors:

Adapted (not in the official docs): the state checks are taken from the Helm chart installation page, the Synchronizer label selector from the Apigee troubleshooting playbook "No active runtime pods" and the `kubectl logs` form from the hybrid Synchronizer logs page.

```bash
kubectl -n APIGEE_NAMESPACE get apigeedatastore default
kubectl -n APIGEE_NAMESPACE get apigeetelemetry apigee-telemetry
kubectl -n APIGEE_NAMESPACE get apigeeorg
kubectl -n APIGEE_NAMESPACE get apigeeenv
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-synchronizer
kubectl logs -n APIGEE_NAMESPACE SYNCHRONIZER_POD_NAME
```

## Options / Props

### Required roles to create the pool and provider

| Role | ID |
|---|---|
| Workload Identity Pool Admin | `roles/iam.workloadIdentityPoolAdmin` |
| Service Account Admin | `roles/iam.serviceAccountAdmin` |

### Service account to Helm chart directory for credential configuration files (production)

| Service account | Apigee Helm chart directory |
|---|---|
| `apigee-cassandra` | `apigee-datastore/` |
| `apigee-guardrails` | `apigee-operator/` |
| `apigee-mart` | `apigee-org/` |
| `apigee-metrics` | `apigee-telemetry/` |
| `apigee-mint-task-scheduler` (if using Monetization for Apigee hybrid) | `apigee-org/` |
| `apigee-runtime` | `apigee-env/` |
| `apigee-synchronizer` | `apigee-env/` |
| `apigee-watcher` | `apigee-org/` |

Non-production: `apigee-non-prod` goes into `apigee-operator/`, `apigee-datastore/`, `apigee-telemetry/`, `apigee-org/` and `apigee-env/`.

### Kubernetes service account to IAM service account

| Kubernetes service account | IAM service account |
|---|---|
| `apigee-connect-agent-ORG_NAME-ORG_HASH_ID` | `apigee-mart` |
| `apigee-operator-guardrails-sa` | `apigee-guardrails` |
| `apigee-mart-ORG_NAME-ORG_HASH_ID` | `apigee-mart` |
| `apigee-metrics-apigee-telemetry` | `apigee-metrics` |
| `apigee-open-telemetry-collector-apigee-telemetry` | `apigee-metrics` |
| `apigee-mint-task-scheduler-ORG_NAME-ORG_HASH_ID` (Monetization) | `apigee-mint-task-scheduler` |
| `apigee-watcher-ORG_NAME-ORG_HASH_ID` | `apigee-watcher` |
| `apigee-runtime-ORG_NAME-ENV_NAME-ENV_HASH_ID` | `apigee-runtime` |
| `apigee-synchronizer-ORG_NAME-ENV_NAME-ENV_HASH_ID` | `apigee-synchronizer` |
| `apigee-cassandra-backup-sa` (if enabled) | `apigee-cassandra` |
| `apigee-cassandra-restore-sa` (if enabled) | `apigee-cassandra` |

The source's table has no UDCA row; the Helm install pages of this skill bind an org-scoped UDCA Kubernetes service account to the `apigee-udca` IAM service account (see the `apigee-hybrid-install-helm-charts` category). If UDCA uses Workload Identity Federation, find its Kubernetes service accounts in the `kubectl get sa` output above and bind them the same way.

In this table, `ORG_NAME` and `ENV_NAME` are the first 15 characters of the names; `ORG_HASH_ID` is a unique hash of the full organization name; `ENV_HASH_ID` is a unique hash of the organization and environment names. Repeat the grant for each environment.

### Overrides properties

| Property | Value |
|---|---|
| `gcp.workloadIdentity.enabled` | `false` |
| `gcp.federatedWorkloadIdentity.enabled` | `true` |
| `gcp.federatedWorkloadIdentity.audience` | The pool provider audience; the same in every credential configuration file |
| `gcp.federatedWorkloadIdentity.credentialSourceFile` | `/var/run/service-account/token` |

## Notes

- Adapted from the official docs: the source grants `roles/iam.workloadIdentityUser` to the Kubernetes service accounts after the `helm upgrade` step, which leaves the switched components unable to impersonate their IAM service accounts until the bindings exist; the grant section is moved before the configuration changes and the upgrades, and a check of the component states (from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts) and of the Synchronizer logs (selector from https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/deployment/no-active-runtime-pods-warning, `kubectl logs` form from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sync-logs; all retrieved 2026-11-30) is added after them. `SYNCHRONIZER_POD_NAME` is a name from the `get pods` output.
- Adapted from the official docs: `gcloud iam workload-identity-pools create` and both `providers create-oidc` commands pass no `--project` in the source; `--project=PROJECT_ID` is added so they do not depend on the gcloud default project.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17 on AKS and EKS. On AKS, enable the OpenID Connect (OIDC) issuer first. If the cluster is deleted for any reason, the IAM provider must be recreated.
- The `apigee-logger` component does not support Workload Identity Federation (known issue `hybrid-apigee-logger-wif`): do not create a credential configuration file for the `apigee-logger` service account.
- `credential-source-type` must be `text`. `PROJECT_NUMBER` in the pool path and in the `principal://` member must be the project number, not the project ID.
- Credential handling: unlike a service account key, a credential configuration file contains no private key and does not need to be kept confidential. When using a JWKS file, upload a new JWKS on each signing key rotation; the command does not validate the JWKS, and a malformed or expired one can fail with `Error connecting to the given credential's issuer`.
- Roles: `roles/owner` also includes the permissions but the source says not to grant basic roles in production.
- Apigee hybrid requires IAM service account impersonation (`--service-account`), although direct `principal://` role grants are the recommended practice for Workload Identity Federation in general.
- Any or all components can use Workload Identity Federation (for example UDCA with it and Synchronizer with Google service accounts, or the reverse).
- Source inconsistency: the source's embedded sample credential configuration JSON contains broken fragments (`"type": "external_account:,"`, a dangling `"service` line), so it is left out; take `audience` from a real generated file.
- The source upgrades `apigee-operator` only "If you updated the Vault service account keys"; the configuration property reference lists `apigee-operator` as the chart for `guardrails.serviceAccountPath` and `guardrails.serviceAccountRef` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30), so upgrade it too when you change the `guardrails` credential.
- The role table lists only the roles for creating the pool and provider. `gcloud services enable sts.googleapis.com` also needs `serviceusage.services.enable`, for example through Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`, https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage, retrieved 2026-11-14).
- Corrected from the official docs: the Vault example reads `.apigee-synchronizer-credential-configuration.json` (leading dot) while the files are created as `apigee-synchronizer-credential-configuration.json`, and joins the commands with `;`, so a failed `cat` would still run `vault kv patch` and overwrite `synchronizer` with an empty value. The example reads the created file name and uses `&&`.
- Corrected from the official docs: the source's Kubernetes secrets example uses `envs[].serviceAccountRefs`; the configuration property reference defines only `envs[].serviceAccountSecretRefs.runtime` and `envs[].serviceAccountSecretRefs.synchronizer` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30), the overrides page links those entries (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides), and [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md) uses `serviceAccountSecretRefs`.
- Source inconsistency: the Kubernetes service account table above has no UDCA row, while the Helm install page's Workload Identity Federation steps map the org-scoped UDCA Kubernetes service account `apigee-udca-ORG_NAME-ORG_HASH_ID` to the `apigee-udca` IAM service account (see the `wif-other-platforms-org.md` page of the `apigee-hybrid-install-helm-charts` category).
- The source also shows the Console steps for enabling the Security Token Service API, a Non-prod service account listing, and a command to check roles of custom-named service accounts.
- Corrected from the official docs: the source passes `--jwks-file="cluster-jwks.json"` to `gcloud iam workload-identity-pools providers create-oidc`; gcloud 593.0.0 rejects it ("unrecognized arguments: --jwks-file") and its help defines `--jwk-json-path=PATH_TO_FILE` ("Optional file containing jwk public keys"), so the example uses `--jwk-json-path`.
- Distance: `gcp-foundation` covers Workload Identity Federation and service accounts in general.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-workload-identity-gke.md](./enable-workload-identity-gke.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
- [mart-service-account.md](./mart-service-account.md)
