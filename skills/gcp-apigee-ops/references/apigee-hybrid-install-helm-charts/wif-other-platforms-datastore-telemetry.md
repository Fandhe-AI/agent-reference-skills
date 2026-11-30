---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid charts with WIF on other platforms: datastore and telemetry

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) on platforms other than GKE. Unlike the WIF for GKE variant, the order is: dry run, install the chart, then grant the Kubernetes service accounts (KSAs) access to impersonate the IAM service accounts. For the datastore the grant is needed only if you have enabled Cassandra backup or restore, and it comes before the datastore verification. For telemetry the grant comes after the verification. Run the commands from `APIGEE_HELM_CHARTS_HOME`.

## Signature / Usage

### 1. Install Apigee Operator/Controller

Unchanged: the same four commands (dry run, install, `helm ls -n APIGEE_NAMESPACE`, `kubectl -n APIGEE_NAMESPACE get deploy apigee-controller-manager`) as in step 1 of the Kubernetes Secrets page. This step requires elevated cluster permissions.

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

Install the chart:

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

If you have enabled Cassandra backup or Cassandra restore, grant the Cassandra Kubernetes service accounts access to impersonate the associated `apigee-cassandra` IAM service account.

List the email addresses of the IAM service account for Cassandra. Production:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-cassandra"
```

Non-prod:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-non-prod"
```

The output should look similar to the following. Production:

```text
apigee-cassandra      apigee-cassandra@my-project.iam.gserviceaccount.com      False
```

Non-prod:

```text
apigee-non-prod       apigee-non-prod@my-project.iam.gserviceaccount.com      False
```

List the Cassandra Kubernetes service accounts:

```bash
kubectl get serviceaccount -n APIGEE_NAMESPACE | grep "apigee-cassandra"
```

The output should look similar to the following:

```text
apigee-cassandra-backup-sa                       0   7m37s
apigee-cassandra-default                         0   7m12s
apigee-cassandra-guardrails-sa                   0   6m43s
apigee-cassandra-restore-sa                      0   7m37s
apigee-cassandra-schema-setup-my-project-1a2b2c4 0   7m30s
apigee-cassandra-schema-val-my-project-1a2b2c4   0   7m29s
apigee-cassandra-user-setup-my-project-1a2b2c4   0   7m22s
```

If you have created the `apigee-cassandra-backup-sa` or `apigee-cassandra-restore-sa` Kubernetes service accounts, grant each of them access to impersonate the `apigee-cassandra` IAM service account with the following command. Production, template:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  CASSANDRA_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Production, example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-cassandra@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-cassandra-backup-sa" \
    --role=roles/iam.workloadIdentityUser
```

Non-prod, template:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  NON_PROD_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

You must use the project number in the member identifier; using the project ID is not supported. You can find the project number with the following command:

```bash
gcloud projects describe PROJECT_ID --format="value(projectNumber)"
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

Grant the telemetry Kubernetes service accounts access to impersonate the associated `apigee-metrics` IAM service account. List the email address of the IAM service account for metrics. Production:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-metrics"
```

The output should look similar to the following:

```text
apigee-metrics   apigee-metrics@my-project.iam.gserviceaccount.com   False
```

Non-prod:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-non-prod"
```

The output should look similar to the following:

```text
apigee-non-prod   apigee-non-prod@my-project.iam.gserviceaccount.com   False
```

List the telemetry Kubernetes service accounts:

```bash
kubectl get serviceaccount -n APIGEE_NAMESPACE | grep "telemetry"
```

The output should look similar to the following:

```text
apigee-metrics-apigee-telemetry                    0   42m
apigee-open-telemetry-collector-apigee-telemetry   0   37m
```

Grant each of the telemetry Kubernetes service accounts access to impersonate the `apigee-metrics` IAM service account. Production, Apigee Metrics KSA `apigee-metrics-apigee-telemetry` to the `apigee-metrics` Google IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  METRICS_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-metrics@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-metrics-apigee-telemetry" \
    --role=roles/iam.workloadIdentityUser
```

Production, Apigee OpenTelemetry Collector KSA `apigee-open-telemetry-collector-apigee-telemetry` to the `apigee-metrics` Google IAM service account (same code as above); example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-metrics@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-open-telemetry-collector-apigee-telemetry" \
    --role=roles/iam.workloadIdentityUser
```

Non-prod, both KSAs to the `apigee-non-prod` Google IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  NON_PROD_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

After you grant the bindings, check the telemetry state again. The chart was installed before the bindings existed, so components that call Google APIs could not authenticate until now; if the state is not `running`, check the pods of the telemetry components.

```bash
kubectl -n APIGEE_NAMESPACE get apigeetelemetry apigee-telemetry
```

### 4. Redis and ingress manager

Redis (`apigee-redis/`) and ingress manager (`apigee-ingress-manager/`) are unchanged from the Kubernetes Secrets page (steps 4 and 5). Continue with [wif-other-platforms-org.md](./wif-other-platforms-org.md).

## Options / Props

### Placeholders in the binding commands

| Placeholder | Meaning in the source |
| --- | --- |
| `CASSANDRA_IAM_SA_EMAIL` | Email address of the Cassandra IAM service account |
| `PROJECT_NUMBER` | The project number of the project where you created the workload identity pool (not the project ID) |
| `POOL_ID` | The workload identity pool ID |
| `MAPPED_SUBJECT` | The Kubernetes ServiceAccount from the claim in your ID token. In most hybrid installations the format is `system:serviceaccount:APIGEE_NAMESPACE:K8S_SA_NAME` |

### Kubernetes service accounts to grant

| Chart | Kubernetes service account | Typical `MAPPED_SUBJECT` | IAM service account |
| --- | --- | --- | --- |
| datastore | `apigee-cassandra-backup-sa` | `system:serviceaccount:apigee:apigee-cassandra-backup-sa` | `apigee-cassandra` (Production) or `apigee-non-prod` |
| datastore | `apigee-cassandra-restore-sa` | `system:serviceaccount:apigee:apigee-cassandra-restore-sa` | `apigee-cassandra` (Production) or `apigee-non-prod` |
| telemetry | `apigee-metrics-apigee-telemetry` | `system:serviceaccount:apigee:apigee-metrics-apigee-telemetry` | `apigee-metrics` (Production) or `apigee-non-prod` |
| telemetry | `apigee-open-telemetry-collector-apigee-telemetry` | `system:serviceaccount:apigee:apigee-open-telemetry-collector-apigee-telemetry` | `apigee-metrics` (Production) or `apigee-non-prod` |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source's tip: in the step "Add the cluster as a workload identity pool provider" of "Step 5: Set up service account authentication" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-sa-authentication#add-pool-provider) you mapped `google.subject=assertion.sub` (corrected from the official docs: the tip writes `assertions.sub`, while the pool provider commands in https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation (retrieved 2026-11-30) map `google.subject=assertion.sub`), so the value of `MAPPED_SUBJECT` is the value of the `sub` claim in the ID token. Read it from the decoded token payload: an ID token is a JWT whose payload (the second `.`-separated part) is base64url-encoded, so the claim name and the service account name do not appear in the raw token.
- Corrected from the official docs: the tip suggests "piping the ID token through `grep -E 'sub.**apigee-cassandra-backup-sa*'`". Run on the raw token this cannot match, because the payload is base64url-encoded, and BSD grep (macOS) rejects `.**` ("repetition-operator operand invalid", exit status 2).
- Order: the source runs `helm upgrade --install` before the `roles/iam.workloadIdentityUser` bindings, because the charts create the Kubernetes service accounts (whose names include hash IDs that you read from `kubectl get serviceaccount`) during that step; the Workload Identity Federation page says "The Apigee hybrid charts created the necessary Kubernetes service accounts for each component when you ran the `helm upgrade` commands" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation, retrieved 2026-11-30). This page keeps that order (the hashed names are known only after the install) and adds a state check after the grants, because the source verifies the state before the bindings exist and components that call Google APIs cannot authenticate until then.
- The source's note says to use the project number, not the project ID, in the member identifier.
- Omitted blocks: the Non-prod "Example" blocks (same shape as the Production examples with `apigee-non-prod@my-project.iam.gserviceaccount.com`); the Non-prod template is shown once per step because it is the same for every KSA. The operator, Redis and ingress-manager commands are unchanged and are not repeated.
- The source's install order has no `apigee-valkey` step after Redis, although the hybrid v1.17 upgrade page says that for 1.17.4 "`ao.args.valkeyBackend` is `true` by default; the `apigee-valkey` chart is installed during the upgrade." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade; see upgrade.md in the `apigee-hybrid-operations` category); the source does not say whether a fresh installation installs `apigee-valkey`.
- The datastore grant applies only if Cassandra backup or restore is enabled; the `apigee-cassandra-backup-sa` and `apigee-cassandra-restore-sa` accounts must exist before you grant them.
- Binding `roles/iam.workloadIdentityUser` to an external principal lets that Kubernetes service account impersonate the IAM service account. Try this in a disposable project first. Distance line: Workload Identity Federation in general belongs to `gcp-foundation`.

## Related

- [wif-other-platforms-org.md](./wif-other-platforms-org.md)
- [wif-other-platforms-env-virtualhost.md](./wif-other-platforms-env-virtualhost.md)
- [install-helm-charts.md](./install-helm-charts.md)
