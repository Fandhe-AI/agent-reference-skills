---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid charts with WIF for GKE: datastore and telemetry

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) for GKE. It covers the charts whose steps differ from the Kubernetes Secrets / JSON / Vault variant: datastore (Cassandra backup bindings) and telemetry (logger and metrics bindings). For a fresh install, step 1 first binds the guardrails Google service account (GSA) to its Kubernetes service account (KSA), before the operator install. In the datastore and telemetry charts the order is: dry run, set up the service account bindings printed in the **NOTES** section of the dry-run output, install the chart, (datastore only) annotate the Kubernetes service account that the chart created, verify. Run the commands from `APIGEE_HELM_CHARTS_HOME`.

## Signature / Usage

### 1. Install Apigee Operator/Controller

Fresh installs only: before the operator install, bind the guardrails GSA to the KSA `apigee-operator-guardrails-sa`. Get the email address of the guardrails GSA and use it for `GSA_EMAIL`; the `guardrails` stanza of `overrides.yaml` must hold the same address (`guardrails.gsa`, see install-create-overrides.md in the `apigee-hybrid-install-overrides` category).

Adapted (not in the official docs): the install page has no guardrails binding step; this list command is taken from the Workload Identity Federation for GKE page, and the shell variable expansion is double-quoted.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee"
```

Adapted (not in the official docs): the install page has no guardrails binding step; this binding is added unchanged from the Workload Identity Federation for GKE page, which runs it before the operator `helm upgrade`.

```bash
gcloud iam service-accounts add-iam-policy-binding GSA_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-operator-guardrails-sa]" \
  --project PROJECT_ID
```

Then run the same four commands (dry run, install, `helm ls -n APIGEE_NAMESPACE`, `kubectl -n APIGEE_NAMESPACE get deploy apigee-controller-manager`) as in step 1 of the Kubernetes Secrets page. This step requires elevated cluster permissions.

### 2. Install Apigee datastore

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Set up the service account bindings for Cassandra for Workload Identity Federation for GKE. The output from the `helm upgrade` command should have contained commands in the **NOTES** section. Follow those commands to set up the service account bindings. There should be two commands: a `gcloud iam service-accounts add-iam-policy-binding` command in the form of the following, and a `kubectl annotate` command that this page runs after the install.

Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding CASSANDRA_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-cassandra-default]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-cassandra-default]" \
  --project PROJECT_ID
```

The second command in the NOTES, `kubectl annotate serviceaccount apigee-cassandra-default`, needs the Kubernetes service account to exist. The `apigee-datastore` chart creates it, so on a first installation run the annotation after the chart is installed (see below); if the service account already exists (for example when you repeat this step), you can run it now.

For example (Production NOTES output):

```text
NOTES:
For Cassandra backup GKE Workload Identity, please make sure to add the following membership to the IAM policy binding using the respective kubernetes SA (KSA).
  gcloud iam service-accounts add-iam-policy-binding apigee-cassandra@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-cassandra-default]" \
        --project my-project

  kubectl annotate serviceaccount apigee-cassandra-default \
        iam.gke.io/gcp-service-account=apigee-cassandra@my-project.iam.gserviceaccount.com \
        --namespace apigee
```

**Optional:** If you do not want to set up Cassandra backup at this time, edit your overrides file to remove or comment out the `cassandra.backup` stanza before running the `helm upgrade` command without the `--dry-run` flag. The overrides template marks `cassandra.backup.enabled: true` as "Required to create the Cassandra Kubernetes service accounts for Workload Identity Federation for GKE", so without the stanza skip the `apigee-cassandra-default` binding above and the annotation after the install. See [Cassandra backup and restore](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-backup-overview) for more information about configuring Cassandra backup.

Install the chart:

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Annotate the Cassandra Kubernetes service account with the Google service account (the second command in the NOTES). Production:

```bash
kubectl annotate serviceaccount apigee-cassandra-default \
  iam.gke.io/gcp-service-account=CASSANDRA_SERVICE_ACCOUNT_EMAIL \
  --namespace APIGEE_NAMESPACE
```

Non-prod:

```bash
kubectl annotate serviceaccount apigee-cassandra-default \
  iam.gke.io/gcp-service-account=NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --namespace APIGEE_NAMESPACE
```

Verify `apigeedatastore` is up and running by checking its state before proceeding to the next step:

```bash
kubectl -n APIGEE_NAMESPACE get apigeedatastore default
```

```text
NAME      STATE       AGE
default   running    51s
```

### 3. Install Apigee telemetry

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade telemetry apigee-telemetry/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Set up the service account bindings for Logger and Metrics for Workload Identity Federation for GKE. The output from the `helm upgrade` command should have contained commands in the **NOTES** section. Follow those commands to set up the service account bindings. There should be two commands in the form of the following.

Logger KSA: `apigee-logger-apigee-telemetry`. The service accounts page says the `apigee-logger` account is "Only required for non-GKE cluster installations"; run this binding only if `logger.enabled` is `true` in your overrides file (the overrides template sets it to `true` by default) and the dry-run NOTES print it.

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding LOGGER_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-logger-apigee-telemetry]" \
  --project PROJECT_ID
```

Metrics KSA: `apigee-metrics-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding METRICS_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-metrics-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-metrics-sa]" \
  --project PROJECT_ID
```

For example (Production NOTES output):

```text
NOTES:
For GKE Workload Identity, please make sure to add the following membership to the IAM policy binding using the respective kubernetes SA (KSA).
  Logger KSA: apigee-logger-apigee-telemetry
  gcloud iam service-accounts add-iam-policy-binding apigee-logger@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-logger-apigee-telemetry]" \
        --project my-project

  Metrics KSA: apigee-metrics-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-metrics@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-metrics-sa]" \
        --project my-project
```

Install the chart:

```bash
helm upgrade telemetry apigee-telemetry/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Verify it is up and running by checking its state:

```bash
kubectl -n APIGEE_NAMESPACE get apigeetelemetry apigee-telemetry
```

```text
NAME               STATE     AGE
apigee-telemetry   running   55s
```

### 4. Redis, ingress manager, organization, environment, environment groups

Redis (`apigee-redis/`) and ingress manager (`apigee-ingress-manager/`) are unchanged from the Kubernetes Secrets page (steps 4 and 5). The organization step, which adds more bindings, is on [wif-gke-org.md](./wif-gke-org.md); the environment and environment-group steps are on [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md).

## Options / Props

### Service account bindings in this part

| Chart | Kubernetes service account (KSA) | Google service account placeholder (Production) | Google service account placeholder (Non-prod) |
| --- | --- | --- | --- |
| operator (fresh installs) | `apigee-operator-guardrails-sa` | `GSA_EMAIL` (for example `apigee-guardrails@myproject.iam.gserviceaccount.com`) | `GSA_EMAIL` (the source shows no Non-prod variant) |
| datastore | `apigee-cassandra-default` | `CASSANDRA_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| telemetry | `apigee-logger-apigee-telemetry` | `LOGGER_SERVICE_ACCOUNT_EMAIL` | `apigee-non-prod@my-project.iam.gserviceaccount.com` in the source's Non-prod `NOTES:` example (no template shown) |
| telemetry | `apigee-metrics-sa` | `METRICS_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's WIF for GKE tab installs the `apigee-operator` chart without a guardrails binding. The Workload Identity Federation for GKE page says "Guardrails are intended for fresh installs of Apigee hybrid.", "To configure your installation with Workload Identity Federation for GKE to use guardrails during installation, you need to manually set up the binding before running the `helm upgrade` command." and "When you run the `helm upgrade` command for the `apigee-operator` chart, the chart will create a guardrails pod to test if the required APIs are enabled for your project. If any required APIs are not enabled, the pod will fail and the installation will stop." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke, retrieved 2026-11-30), so step 1 adds that page's list command and binding (and the `guardrails.gsa` requirement of its `guardrails` stanza) before the operator install. The list command's `${PROJECT_ID}` is double-quoted.
- The source says "There should be two commands" for the datastore (one `gcloud ... add-iam-policy-binding` and one `kubectl annotate`) and "two commands" for telemetry (the Logger and Metrics bindings).
- Adapted from the official docs: the command templates wrote the namespace literally as `apigee` in `[apigee/...]` while the Helm commands use `APIGEE_NAMESPACE`; the templates use `[APIGEE_NAMESPACE/...]` as the Workload Identity Federation for GKE page does ("`serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-cassandra-default]`", https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke, retrieved 2026-11-30). The `NOTES:` sample outputs keep `apigee`, as printed for the default namespace.
- Adapted from the official docs: the source lists the `kubectl annotate serviceaccount apigee-cassandra-default` commands before `helm upgrade datastore ... --install`. The Workload Identity Federation for GKE page says "`apigee-cassandra-default` is the name of the Kubernetes service account for the Cassandra pods created by the `apigee-datastore` chart" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke), and `kubectl annotate` fails when the object does not exist, so the page runs the annotation after the install. Whether the Cassandra backup job must be restarted to pick up the annotation is not stated by the source.
- Source inconsistency: the logger binding is printed for GKE, while the service accounts page says `apigee-logger` is "Only required for non-GKE cluster installations" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about, retrieved 2026-11-30) and the overrides template enables `logger` by default. The body says to bind the logger only when it is enabled.
- The source heading says "Loggeer" for the telemetry bindings step; written as "Logger" here.
- For telemetry the source shows the Logger command template once (without a Production / Non-prod split) and splits only the Metrics command template into Production and Non-prod; its Non-prod `NOTES:` example uses `apigee-non-prod@...` for both KSAs.
- Omitted blocks: the Non-prod "For example" `NOTES:` outputs for the datastore and telemetry steps (same shape as the Production ones, with `apigee-non-prod@my-project.iam.gserviceaccount.com`); the Redis, ingress manager and operator commands, which are unchanged.
- The source's install order has no `apigee-valkey` step after Redis, although the hybrid v1.17 upgrade page says that for 1.17.4 "`ao.args.valkeyBackend` is `true` by default; the `apigee-valkey` chart is installed during the upgrade." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade; see upgrade.md in the `apigee-hybrid-operations` category); the source does not say whether a fresh installation installs `apigee-valkey`.
- If you do not configure Cassandra backup, remove or comment out the `cassandra.backup` stanza in your overrides file before the install without `--dry-run`; the overrides template says `backup.enabled: true` is "Required to create the Cassandra Kubernetes service accounts for Workload Identity Federation for GKE" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides, retrieved 2026-11-30), so the Cassandra binding and annotation are then not needed.
- The role `roles/iam.workloadIdentityUser` is granted to the named KSA only. Try this in a disposable project and cluster first. Distance line: IAM and Workload Identity concepts belong to `gcp-foundation`; GKE to `gcp-gke`.

## Related

- [install-helm-charts.md](./install-helm-charts.md)
- [wif-gke-org.md](./wif-gke-org.md)
- [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md)
- [install-steps-secrets-json-vault.md](./install-steps-secrets-json-vault.md)
