---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke
---

# Enable Workload Identity Federation for GKE for Apigee hybrid

How to enable Workload Identity Federation for GKE for Apigee hybrid v1.17 so hybrid components authenticate through Kubernetes service accounts (KSA) bound to Google service accounts (GSA) instead of downloaded service account key files. This page applies to **Apigee hybrid** v1.17 on **GKE** only; AKS and EKS use a different page (see Related).

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

The commands on this page expand the shell variables `PROJECT_ID`, `ORG_NAME`, `ENV_NAME`, `NAMESPACE`, `CLUSTER_NAME` and `CLUSTER_LOCATION` (see the table in Options / Props), so export them before you run the commands.

### Prepare: overrides, gcloud project and cluster

Required `overrides.yaml` setting for all installations (production installations also need `connectAgent.gsa`, `envs[].gsa.runtime`, `envs[].gsa.synchronizer`, `guardrails.gsa`, `logger.gsa`, `mart.gsa`, `metrics.gsa`, `watcher.gsa`, and `mintTaskScheduler.gsa` when using Monetization on v1.15.1 and later; non-production installations set `gcp.workloadIdentity.gsa`):

```yaml
gcp:
  workloadIdentity:
    enabled: true
```

```bash
gcloud config get project
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud config set project "${PROJECT_ID}"
```

Verify the cluster (regional cluster shown; zonal clusters use `--zone`). Expected output is `workloadPool: PROJECT_ID.svc.id.goog`; `null` means it is not enabled:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters describe "${CLUSTER_NAME}" \
  --region "${CLUSTER_LOCATION}" \
  --project "${PROJECT_ID}" \
  --flatten 'workloadIdentityConfig'
```

If it is `null`, enable it:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters update "${CLUSTER_NAME}" \
  --workload-pool="${PROJECT_ID}.svc.id.goog" \
  --project "${PROJECT_ID}" \
  --region "${CLUSTER_LOCATION}"
```

Enable it on each node pool (up to 30 minutes for each node; the default pools are usually `apigee-data` and `apigee-runtime`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container node-pools update NODE_POOL_NAME \
  --cluster="${CLUSTER_NAME}" \
  --region "${CLUSTER_LOCATION}" \
  --project "${PROJECT_ID}" \
  --workload-metadata=GKE_METADATA
```

### Get the binding commands from a Helm dry run

For `apigee-datastore`, `apigee-telemetry`, `apigee-org` and `apigee-env`, a `helm upgrade` with `--dry-run` (or `--dry-run=server`) prints the `gcloud iam service-accounts add-iam-policy-binding` and `kubectl annotate serviceaccount` commands under `NOTES:`. Run those commands.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace "${NAMESPACE}" \
  -f OVERRIDES_FILE \
  --dry-run=server \
  --hide-secret
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the Helm release name of the `apigee-env` chart is written `ENV_RELEASE_NAME`, separate from the environment name passed to `--set env`, as on the Helm chart installation page. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --namespace "${NAMESPACE}" \
  --set env="${ENV_NAME}" \
  -f OVERRIDES_FILE \
  --dry-run \
  --hide-secret
```

Run the `--dry-run` commands for all four charts (`apigee-datastore`, `apigee-telemetry`, `apigee-org` and `apigee-env` for each environment), then run the printed commands. Sample of the printed commands (Cassandra):

```text
gcloud iam service-accounts add-iam-policy-binding apigee-cassandra@PROJECT_ID.iam.gserviceaccount.com \
      --role roles/iam.workloadIdentityUser \
      --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-cassandra-default]" \
      --project PROJECT_ID

kubectl annotate serviceaccount apigee-cassandra-default \
      iam.gke.io/gcp-service-account=apigee-cassandra@PROJECT_ID.iam.gserviceaccount.com \
      --namespace APIGEE_NAMESPACE
```

Then apply the overrides to the charts, in this order, without `--dry-run`. `guardrails.gsa` is read by the `apigee-operator` chart; for fresh installs, see "Guardrails (fresh installs only)" below:

Adapted (not in the official docs): the source shows these `helm upgrade` commands only with `--dry-run`, which applies nothing; they are shown here without it and with `--atomic`, as the Helm chart installation page applies each chart after its dry run (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30), so that `gcp.workloadIdentity` and the `*.gsa` settings take effect before the key secrets are removed. The `apigee-env` release is written `ENV_RELEASE_NAME`, as on that page. Also, shell variable expansions are double-quoted to prevent word splitting and globbing. The `apigee-operator` command is added first (from the same page), because that chart reads `gcp.workloadIdentity.enabled` and `guardrails.gsa`; the source upgrades only datastore, telemetry, org and env.

```bash
helm upgrade operator apigee-operator/ \
  --namespace "${NAMESPACE}" \
  --atomic \
  -f OVERRIDES_FILE

helm upgrade datastore apigee-datastore/ \
  --namespace "${NAMESPACE}" \
  --atomic \
  -f OVERRIDES_FILE

helm upgrade telemetry apigee-telemetry/ \
  --namespace "${NAMESPACE}" \
  --atomic \
  -f OVERRIDES_FILE

helm upgrade "${ORG_NAME}" apigee-org/ \
  --namespace "${NAMESPACE}" \
  --atomic \
  -f OVERRIDES_FILE

helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --namespace "${NAMESPACE}" \
  --atomic \
  --set env="${ENV_NAME}" \
  -f OVERRIDES_FILE
```

Check that each component reports the `running` state:

Adapted (not in the official docs): the state checks are taken from the Helm chart installation page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts), with the namespace as `"${NAMESPACE}"`.

```bash
kubectl -n "${NAMESPACE}" get apigeedatastore default
kubectl -n "${NAMESPACE}" get apigeetelemetry apigee-telemetry
kubectl -n "${NAMESPACE}" get apigeeorg
kubectl -n "${NAMESPACE}" get apigeeenv
```

### Verify

Run the test Pod as the Kubernetes service account you annotated (here `apigee-cassandra-default`, from the sample above). The output should list the bound Google service account (`GSA@PROJECT_ID.iam.gserviceaccount.com`) as the active account. Repeat the check with each other annotated Kubernetes service account you need to confirm:

Adapted (not in the official docs): `--overrides` sets `serviceAccountName` so the test Pod runs as the annotated Kubernetes service account instead of the namespace's `default` service account (the same pattern as the Apigee APIM Operator install page). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl run --rm -it --image google/cloud-sdk:slim \
  --namespace "${NAMESPACE}" workload-identity-test \
  --overrides='{ "apiVersion": "v1", "spec": { "serviceAccountName": "apigee-cassandra-default" } }' \
  -- gcloud auth list
```

`gcloud auth list` only shows the configured account; it does not prove that the Kubernetes service account can impersonate the Google service account. Also confirm that each Kubernetes service account whose key secret you will delete can obtain an access token (the token is discarded and only `OK` is printed). Change `serviceAccountName` and run it once for each of those Kubernetes service accounts:

Adapted (not in the official docs): a token check run as the annotated Kubernetes service account, printing only `OK` on success; the source checks only `gcloud auth list`.

```bash
kubectl run --rm -i --image google/cloud-sdk:slim \
  --namespace "${NAMESPACE}" workload-identity-token-test \
  --overrides='{ "apiVersion": "v1", "spec": { "serviceAccountName": "apigee-cassandra-default" } }' \
  -- sh -c 'gcloud auth print-access-token >/dev/null && echo OK'
```

Then check that the Synchronizer, which calls the Apigee control plane, is running and that its logs show no authentication errors:

Adapted (not in the official docs): the label selector is taken from the Apigee troubleshooting playbook "No active runtime pods" and the `kubectl logs` form from the hybrid Synchronizer logs page, with this page's namespace; the source's own log command has a malformed selector.

```bash
kubectl -n "${NAMESPACE}" get pods -l app=apigee-synchronizer
kubectl logs -n "${NAMESPACE}" SYNCHRONIZER_POD_NAME
```

Only after the upgrades have completed, the state checks above report `running`, and the token check prints `OK` for every Kubernetes service account whose key secret will be removed, and the Synchronizer logs show no authentication errors, if upgrading from a previous install, clean up the secrets that contained service account private keys:

First list the candidate secrets. `grep svc-account` matches the text anywhere in a line, so review the list and keep only the secrets that held the private keys of the service accounts that now use Workload Identity (names such as `apigee-synchronizer-svc-account`, see Notes):

Adapted (not in the official docs): the source passes the output of `k get secrets -n $NAMESPACE | grep svc-account | awk '{print $1}'` straight to `kubectl delete`; here the same filter (with `kubectl`, as `k` is an undefined alias) only lists the candidates. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl get secrets -n "${NAMESPACE}" | grep svc-account
```

Then delete the reviewed secrets by their exact names:

Adapted (not in the official docs): the source's `kubectl delete secrets` with the reviewed names written out (`SECRET_NAME`, one or more) instead of the `grep` substring match.

```bash
kubectl delete secrets -n "${NAMESPACE}" SECRET_NAME
```

### Guardrails (fresh installs only)

Guardrails are intended for fresh installs of Apigee hybrid. Bind the guardrails GSA to the KSA `apigee-operator-guardrails-sa` before running `helm upgrade` for the `apigee-operator` chart:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee"
```

```yaml
guardrails:
  gsa: GSA_EMAIL
```

```bash
gcloud iam service-accounts add-iam-policy-binding GSA_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-operator-guardrails-sa]" \
  --project PROJECT_ID
```

## Options / Props

| Variable | Description |
|---|---|
| `PROJECT_ID` | The ID of your Google Cloud project. |
| `ORG_NAME` | The name of your Apigee organization. |
| `ENV_NAME` | The name of the Apigee environment. |
| `ENV_RELEASE_NAME` | The Helm release name of the `apigee-env` chart for the environment (usually the same as `ENV_NAME`). |
| `NAMESPACE` | Your Apigee namespace (usually `apigee`). |
| `SECRET_NAME` | The exact name of a secret from the reviewed list of the key secrets to remove; write several names separated by spaces. |
| `CLUSTER_LOCATION` | The region or zone of your Kubernetes cluster, for example `us-west1`. |
| `CLUSTER_NAME` | The name of your cluster. |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: the source's apply step upgrades only `apigee-datastore`, `apigee-telemetry`, `apigee-org` and `apigee-env`, although its own Guardrails section binds the GSA "before running `helm upgrade` for the `apigee-operator` chart"; `helm upgrade operator apigee-operator/` (from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30) is added first.
- Source inconsistency: the overrides set `gcp.workloadIdentity.enabled`, which the configuration property reference lists for the `apigee-operator`, `apigee-datastore`, `apigee-telemetry`, `apigee-org` and `apigee-env` charts (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30), while the source's apply step for existing installs upgrades only `apigee-datastore`, `apigee-telemetry`, `apigee-org` and `apigee-env`; kept as the source writes it.
- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17 on GKE only: "Workload Identity Federation for GKE is only available for hybrid installations on GKE."
- Credential handling: with Workload Identity Federation for GKE you do not need to download service account private keys. Key files already downloaded can be deleted after enabling it (in most installations they reside in each component's chart directory); delete them only after the token check and component checks above succeed and `overrides.yaml` no longer references them through `serviceAccountPath` / `serviceAccountPaths`.
- Apigee hybrid requires IAM service account impersonation (the `*.gsa` properties in `overrides.yaml`), even though granting roles directly to a Kubernetes ServiceAccount principal (`principal://`) is the recommended practice for Workload Identity Federation for GKE.
- Destructive: the source's `kubectl delete secrets -n $NAMESPACE $(k get secrets -n $NAMESPACE | grep svc-account | awk '{print $1}')` removes every secret whose `kubectl get secrets` line contains `svc-account` in the namespace; this page lists the candidates first and deletes only the reviewed names. Secret names such as `apigee-synchronizer-svc-account` and `apigee-runtime-svc-account` are examples from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30). Delete the secrets only when upgrading from a previous key-based install, only after the upgrades complete, the components report `running`, and the token check prints `OK` for each annotated Kubernetes service account you rely on (`gcloud auth list` alone does not show that impersonation works), and try it in a disposable project first.
- Corrected from the official docs: the source wrote `$(k get secrets -n $NAMESPACE ...)`.
- Corrected from the official docs: the source lists the properties as `envs.gsa.runtime`, `envs.gsa.synchronizer` and `mintTaskscheduler.gsa`; the configuration property reference names them `envs[].gsa.runtime`, `envs[].gsa.synchronizer` and `mintTaskScheduler.gsa` (capital `S`), and the overrides templates write the block as `mintTaskScheduler:` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30).
- Adapted from the official docs: the source shows the `helm upgrade` commands only with `--dry-run` (to print the binding commands) and never applies the charts; the real upgrades (`--atomic`, without `--dry-run`) and the `running` state checks were added from the Helm chart installation page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30), and the secret cleanup is gated on the Workload Identity check passing.
- Adapted from the official docs: the Synchronizer check uses the selector `app=apigee-synchronizer` from https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/deployment/no-active-runtime-pods-warning and the `kubectl logs -n APIGEE_NAMESPACE <pod>` form from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sync-logs (both retrieved 2026-11-30). `SYNCHRONIZER_POD_NAME` is a name from the `get pods` output.
- Adapted from the official docs: the token check (`gcloud auth print-access-token >/dev/null && echo OK`) was added and made a precondition of the secret cleanup, because `gcloud auth list` lists the configured account without obtaining a token through the Workload Identity binding. The token is not printed.
- Adapted from the official docs: the source's `kubectl run ... -- gcloud auth list` check runs as the namespace's `default` Kubernetes service account, which is not annotated; `--overrides` with `serviceAccountName` (as on https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install, retrieved 2026-11-30) makes it test an annotated account. `kubectl run --help` notes that the override "Requires that the object supply a valid apiVersion field", so `"apiVersion": "v1"` is included.
- The Console page "Kubernetes: Workloads Overview" may show an error status for `apigee-cassandra-backup` and `apigee-cassandra-restore` until Cassandra backup and restore are configured.
- Left out: the source's log check `kubectl logs -n $NAMESPACE -l app=apigee=synchronizer,env=$ENV_NAME,org=$ORG_NAME apigee-synchronizer` has a malformed label selector (`app=apigee=synchronizer`), so it is not reproduced here; check the Synchronizer pod logs with a valid selector.
- The source also shows zonal-cluster variants and node pool verification commands (`gcloud container node-pools describe`).
- Distance: `gcp-gke` covers GKE Workload Identity Federation in general; `gcp-foundation` covers IAM service accounts and Workload Identity Federation in general.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-workload-identity-federation.md](./enable-workload-identity-federation.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
