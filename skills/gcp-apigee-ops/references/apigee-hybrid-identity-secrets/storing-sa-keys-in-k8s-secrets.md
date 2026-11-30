---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-sa-keys-in-k8s-secrets
---

# Storing service account keys in Kubernetes secrets

How to store Apigee hybrid v1.17 Google service account keys in Kubernetes secrets instead of on the file system, then reference the secrets from `overrides.yaml`. This page applies to **Apigee hybrid** v1.17.

## Signature / Usage

### Before you begin

The commands below expand `$APIGEE_HELM_CHARTS_HOME` and `$PROJECT_ID`, so set both first (the source calls them optional): `APIGEE_HELM_CHARTS_HOME` is the Helm charts directory (set in the Download the Helm charts step; see the `apigee-hybrid-install-config` category) and `PROJECT_ID` is your Google Cloud project ID.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
mkdir -p "${APIGEE_HELM_CHARTS_HOME}/service-accounts"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
--help
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
chmod +x "${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account"
```

### Create service account keys

Key files are named `$PROJECT_ID-apigee-SERVICE_ACCOUNT_NAME.json`.

Adapted (not in the official docs): `--env prod` replaced by `--prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod \
  --dir "${APIGEE_HELM_CHARTS_HOME}/service-accounts"
```

For non-production use `--non-prod`.

### Create Kubernetes secrets

```bash
kubectl create secret generic SECRET_NAME \
  --from-file="client_secret.json=PATH_TO_SERVICE_ACCOUNT_KEY" \
  -n APIGEE_NAMESPACE
```

Example for `apigee-synchronizer` (repeat for each account; non-prod uses `apigee-non-prod-svc-account`):

```bash
kubectl create secret generic apigee-synchronizer-svc-account \
  --from-file="client_secret.json=$APIGEE_HELM_CHARTS_HOME/service-accounts/$PROJECT_ID-apigee-synchronizer.json" \
  -n APIGEE_NAMESPACE
```

### Reference the secrets in `overrides.yaml` (production)

```yaml
envs:
- name: test
  serviceAccountSecretRefs:
    synchronizer: apigee-synchronizer-svc-account
    runtime: apigee-runtime-svc-account

guardrails:
  serviceAccountRef: apigee-guardrails-svc-account

mart:
  serviceAccountRef: apigee-mart-svc-account
  # Use the same service account for mart.serviceAccountRef and connectAgent.serviceAccountRef

connectAgent:
  serviceAccountRef: apigee-mart-svc-account
  # Use the same service account for mart.serviceAccountRef and connectAgent.serviceAccountRef

logger:
  serviceAccountRef: apigee-logger-svc-account

metrics:
  serviceAccountRef: apigee-metrics-svc-account

watcher:
  serviceAccountRef: apigee-watcher-svc-account

# If Scheduling backups in Cloud Storage
cassandra:
  backup:
    serviceAccountRef: apigee-cassandra-svc-account

# If using Monetization for Apigee hybrid
mintTaskScheduler:
  serviceAccountRef: apigee-mint-task-scheduler-svc-account
```

### Apply

Apply the charts in this order. `guardrails.serviceAccountRef` is read by the `apigee-operator` chart and `cassandra.backup.serviceAccountRef` by the `apigee-datastore` chart (configuration property reference), so upgrade `apigee-datastore` too if you set the Cassandra backup reference:

Adapted (not in the official docs): the `apigee-operator` and `apigee-datastore` commands are taken from the Helm chart installation page (with this page's `OVERRIDES_FILE`); the source applies only `apigee-telemetry`, `apigee-org` and `apigee-env`.

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE

helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE
```

```bash
helm upgrade telemetry apigee-telemetry/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade ORG_NAME apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE
```

Repeat the last command for each environment. Delete the local key files only after all of these upgrades have completed.

## Options / Props

### Service accounts and secret names

| Service account | Secret name | Overrides property |
|---|---|---|
| `apigee-cassandra` (required for Cassandra backup and restore in Cloud Storage) | `apigee-cassandra-svc-account` | `cassandra.backup.serviceAccountRef` |
| `apigee-guardrails` | `apigee-guardrails-svc-account` | `guardrails.serviceAccountRef` |
| `apigee-logger` | `apigee-logger-svc-account` | `logger.serviceAccountRef` |
| `apigee-mart` | `apigee-mart-svc-account` | `mart.serviceAccountRef`, `connectAgent.serviceAccountRef` |
| `apigee-metrics` | `apigee-metrics-svc-account` | `metrics.serviceAccountRef` |
| `apigee-mint-task-scheduler` (Monetization for Apigee hybrid) | `apigee-mint-task-scheduler-svc-account` | `mintTaskScheduler.serviceAccountRef` |
| `apigee-runtime` | `apigee-runtime-svc-account` | `envs[].serviceAccountSecretRefs.runtime` |
| `apigee-synchronizer` | `apigee-synchronizer-svc-account` | `envs[].serviceAccountSecretRefs.synchronizer` |
| `apigee-watcher` | `apigee-watcher-svc-account` | `watcher.serviceAccountRef` |
| `apigee-non-prod` (non-production) | `apigee-non-prod-svc-account` | all of the above |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. Storing keys in Kubernetes secrets means you do not need to store them on the file system.
- Credential handling: the service account key JSON files are private keys; the source does not say how to protect the downloaded files beyond moving them into secrets. Delete the local key files only after every chart that referenced them has been upgraded to the secret references, and restrict access to the secrets; the source says Workload Identity (see the GKE and AKS/EKS pages) avoids keys altogether.
- Corrected from the official docs: the source wrote `--env prod` for the production command and `--env non-prod` for the non-production command; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- `ENV_RELEASE_NAME` in the `apigee-env` command is the source's own placeholder (not an edit): the Helm release name you installed the environment chart with, usually the same as `ENV_NAME` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` takes the environment name.
- The source's `serviceAccountPath` properties are replaced by `serviceAccountRef` / `serviceAccountSecretRefs`.
- Adapted from the official docs: the source's apply step upgrades `apigee-telemetry`, `apigee-org` and `apigee-env`, while its lead-in names `apigee-operator` too and gives no command for it, and the overrides it changes include `guardrails.serviceAccountRef` (chart `apigee-operator`) and `cassandra.backup.serviceAccountRef` (chart `apigee-datastore`) according to the configuration property reference (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30). The `apigee-operator` and `apigee-datastore` commands from the Helm chart installation page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30) were added before the others.
- Try the procedure in a disposable project first; `helm upgrade --install` changes the running components.
- The source also shows the `kubectl create secret` commands for each remaining account and the non-production `overrides.yaml` block.
- Distance: `gcp-security` covers Secret Manager; `gcp-foundation` covers service accounts and keys in general.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-sa-keys-in-k8s-secrets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-workload-identity-gke.md](./enable-workload-identity-gke.md)
- [enable-workload-identity-federation.md](./enable-workload-identity-federation.md)
- [mart-service-account.md](./mart-service-account.md)
