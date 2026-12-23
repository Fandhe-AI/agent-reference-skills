---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid organization chart with WIF for GKE (then environment and environment groups)

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) for GKE. It covers the organization chart (step 8), which follows datastore, telemetry, Redis, Valkey (1.17.4 and later) and ingress manager. For the organization chart the order is: dry run, set up the bindings printed in the **NOTES** section of the dry-run output, install, verify. The environment (step 9) and environment-group (step 10) charts continue on [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md).

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-org/` are relative to it.

### 8. Install Apigee organization

The following commands expand the `$ORG_NAME` environment variable, so set it to your organization name first (they do not work with an empty value):

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke

```bash
export ORG_NAME=MY_ORG_NAME
```

Dry run:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade "${ORG_NAME}" apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Set up the service account bindings for org-scoped components for Workload Identity Federation for GKE: MART, Apigee Connect, UDCA, and Watcher. The output from the `helm upgrade` command should have contained commands in the **NOTES** section. Follow those commands. The source says there should be four commands. The KSA names include a unique hash id for your organization, for example, `apigee-mart-my-project-*123abcd*-sa`.

MART KSA: `apigee-mart-PROJECT_ID-ORG_HASH_ID-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding MART_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-mart-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-mart-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Connect Agent KSA: `apigee-connect-agent-PROJECT_ID-ORG_HASH_ID-sa`. Apigee Connect uses the MART Google service account. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding MART_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-connect-agent-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-connect-agent-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Mint Task Scheduler KSA (if you are using [Monetization for Apigee hybrid](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/monetization-for-hybrid)): `apigee-mint-task-scheduler-PROJECT_ID-ORG_HASH_ID-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding MINT_TASK_SCHEDULER_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-mint-task-scheduler-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-mint-task-scheduler-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

UDCA KSA: `apigee-udca-PROJECT_ID-ORG_HASH_ID-sa`. The UDCA account is not confirmed for v1.17: the `create-service-account` tool, the service accounts page and the overrides template create or configure no `apigee-udca` Google service account and no `udca.gsa` property. Run the UDCA binding only if the dry-run NOTES print it and `kubectl get serviceaccount -n APIGEE_NAMESPACE` lists the UDCA Kubernetes service account; use the Google service account that the NOTES name. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding UDCA_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-udca-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-udca-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Watcher KSA: `apigee-watcher-PROJECT_ID-ORG_HASH_ID-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding WATCHER_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-watcher-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-watcher-PROJECT_ID-ORG_HASH_ID-sa]" \
  --project PROJECT_ID
```

For example (Production NOTES output):

```text
NOTES:
For Apigee Organization GKE Workload Identity, my-project, please make sure to add the following membership to the IAM policy binding using the respective kubernetes SA (KSA).


  MART KSA: apigee-mart-my-project-1a2b3c4-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-mart@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-mart-my-project-1a2b3c4-sa]" \
        --project my-project


  Connect Agent KSA: apigee-connect-agent-my-project-1a2b3c4-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-mart@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-connect-agent-my-project-1a2b3c4-sa]" \
        --project my-project


  Mint task scheduler KSA: apigee-mint-task-scheduler-my-project-1a2b3c4-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-mint-task-scheduler@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-mint-task-scheduler-my-project-1a2b3c4-sa]" \
        --project my-project


  UDCA KSA: apigee-udca-my-project-1a2b3c4-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-udca@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-udca-my-project-1a2b3c4-sa]" \
        --project my-project


  Watcher KSA: apigee-watcher-my-project-1a2b3c4-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-watcher@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-watcher-my-project-1a2b3c4-sa]" \
        --project my-project
```

Install the chart:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade "${ORG_NAME}" apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Verify it is up and running by checking the state of the respective org:

```bash
kubectl -n APIGEE_NAMESPACE get apigeeorg
```

```text
NAME                      STATE     AGE
my-project-123abcd        running   4m18s
```

## Options / Props

### Org-scoped service account mapping

| KSA name pattern | Production Google service account placeholder | Non-prod placeholder |
| --- | --- | --- |
| `apigee-mart-PROJECT_ID-ORG_HASH_ID-sa` | `MART_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-connect-agent-PROJECT_ID-ORG_HASH_ID-sa` | `MART_SERVICE_ACCOUNT_EMAIL` (Apigee Connect uses the MART Google service account) | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-mint-task-scheduler-PROJECT_ID-ORG_HASH_ID-sa` (Monetization for Apigee hybrid only) | `MINT_TASK_SCHEDULER_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-udca-PROJECT_ID-ORG_HASH_ID-sa` | `UDCA_SERVICE_ACCOUNT_EMAIL` (not confirmed, see Notes) | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-watcher-PROJECT_ID-ORG_HASH_ID-sa` | `WATCHER_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "If you have set the `$ORG_NAME` environment variable in your shell, you can use that in the following commands.", but the commands expand this variable, so an unset variable gives an empty Helm release name. The page sets it first: `export ORG_NAME=MY_ORG_NAME` as on https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30).
- Source inconsistency: the source says "There should be four commands" for the organization bindings but lists five KSAs (MART, Connect Agent, Mint Task Scheduler, UDCA, Watcher; Mint Task Scheduler only with Monetization for Apigee hybrid).
- Adapted from the official docs: the command templates wrote the namespace literally as `apigee` in `[apigee/...]` while the Helm commands use `APIGEE_NAMESPACE`; the templates use `[APIGEE_NAMESPACE/...]` as the Workload Identity Federation for GKE page does (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke, retrieved 2026-11-30). The `NOTES:` sample outputs keep `apigee`, as printed for the default namespace.
- Not confirmed: the source prints a UDCA binding to `UDCA_SERVICE_ACCOUNT_EMAIL`, but none of the v1.17 pages checked creates that account: the `create-service-account` tool lists no `apigee-udca` account (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account), the service accounts page has no UDCA row (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about), and the overrides template has no `udca.gsa` property (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides; all retrieved 2026-11-30). The UDCA fences are kept; the body says to run them only when the NOTES and the cluster show the UDCA Kubernetes service account.
- The Production NOTES example's non-prod counterpart (same shape with `apigee-non-prod@my-project.iam.gserviceaccount.com` and no Mint task scheduler entry) is omitted.
- Binding `roles/iam.workloadIdentityUser` lets each KSA impersonate the Google service account. Try it in a disposable project and cluster first. Distance line: IAM and Workload Identity concepts belong to `gcp-foundation`.

## Related

- [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md)
- [wif-gke-datastore-telemetry.md](./wif-gke-datastore-telemetry.md)
- [install-helm-charts.md](./install-helm-charts.md)
