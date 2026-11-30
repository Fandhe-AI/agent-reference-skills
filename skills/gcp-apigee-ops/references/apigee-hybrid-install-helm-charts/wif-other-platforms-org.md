---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid organization chart with WIF on other platforms

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) on platforms other than GKE. For the organization chart the order is: dry run, install, verify, then grant the org-scoped Kubernetes service accounts (KSAs) access to impersonate the associated IAM service accounts. It follows the Apigee ingress manager step and precedes the environment chart.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-org/` are relative to it.

### 7. Install Apigee organization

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

### Grant the org-scoped KSAs access to the IAM service accounts

List the email addresses of the IAM service accounts used by the `apigee-mart`, `apigee-udca`, and `apigee-watcher` components. Production:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-mart\|apigee-udca\|apigee-watcher"
```

The output should look similar to the following:

```text
apigee-mart      apigee-mart@my-project.iam.gserviceaccount.com      False
apigee-udca      apigee-udca@my-project.iam.gserviceaccount.com      False
apigee-watcher   apigee-watcher@my-project.iam.gserviceaccount.com   False
```

If you are using [Monetization for Apigee hybrid](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/monetization-for-hybrid), also get the email address of the `apigee-mint-task-scheduler` service account.

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-mint-task-scheduler"
```

The output should look similar to the following:

```text
apigee-mint-task-scheduler   apigee-mint-task-scheduler@my-project.iam.gserviceaccount.com   False
```

Non-prod:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-non-prod"
```

The output should look similar to the following:

```text
apigee-non-prod     apigee-non-prod@my-project.iam.gserviceaccount.com         False
```

List the org-scoped Kubernetes service accounts:

Adapted (not in the official docs): added `\|apigee-mint-task-scheduler` to the `grep` pattern, so the command also lists the `apigee-mint-task-scheduler-...` service account that the sample output shows.

```bash
kubectl get serviceaccount -n APIGEE_NAMESPACE | grep "apigee-connect-agent\|apigee-mart\|apigee-mint-task-scheduler\|apigee-udca\|apigee-watcher"
```

The output should look similar to the following:

```text
apigee-connect-agent-my-project-123abcd         0   1h4m
apigee-mart-my-project-123abcd                  0   1h4m
apigee-mint-task-scheduler-my-project-123abcd   0   1h3m
apigee-udca-my-project-123abcd                  0   1h2m
apigee-watcher-my-project-123abcd               0   1h1m
```

Use the following commands to grant the org-scoped Kubernetes service accounts access to impersonate the associated IAM service accounts.

Production. Connect agent KSA `apigee-connect-agent-ORG_NAME-ORG_HASH_ID` to the `apigee-mart` IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  APIGEE_MART_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-mart@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-connect-agent-my-org-123abcd" \
    --role=roles/iam.workloadIdentityUser
```

MART KSA `apigee-mart-ORG_NAME-ORG_HASH_ID` to the `apigee-mart` IAM service account (MART and Connect agent use the same IAM service account), code (same as above); example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-mart@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-mart-my-org-123abcd" \
    --role=roles/iam.workloadIdentityUser
```

Mint task scheduler KSA `apigee-mint-task-scheduler-ORG_NAME-ORG_HASH_ID` (if using [Monetization for Apigee hybrid](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/monetization-for-hybrid)) to the `apigee-mint-task-scheduler` IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  APIGEE_MINT_TASK_SCHEDULER_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-mint-task-scheduler@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-mint-task-scheduler-my-org-123abcd" \
    --role=roles/iam.workloadIdentityUser
```

Org-scoped UDCA KSA `apigee-udca-ORG_NAME-ORG_HASH_ID` to the `apigee-udca` IAM service account. The UDCA account is not confirmed for v1.17: the `create-service-account` tool, the service accounts page and the overrides template create or configure no `apigee-udca` IAM service account. Run the UDCA binding only if the `gcloud iam service-accounts list` output above shows an `apigee-udca` account in your project and `kubectl get serviceaccount` lists the UDCA Kubernetes service account. Code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  APIGEE_UDCA_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Watcher KSA `apigee-watcher-ORG_NAME-ORG_HASH_ID` to the `apigee-watcher` IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  APIGEE_WATCHER_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-watcher@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-watcher-my-org-123abcd" \
    --role=roles/iam.workloadIdentityUser
```

Non-prod. The same command is used for the Connect agent, MART, Mint task scheduler, org-scoped UDCA and Watcher KSAs, each mapped to the `apigee-non-prod` IAM service account (only `MAPPED_SUBJECT` changes):

```bash
gcloud iam service-accounts add-iam-policy-binding \
  NON_PROD_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

After you grant the bindings, check the organization state again. The chart was installed before the bindings existed, so components that call Google APIs could not authenticate until now; if the state is not `running`, check the pods of the organization components.

```bash
kubectl -n APIGEE_NAMESPACE get apigeeorg
```

## Options / Props

### Org-scoped service account mapping

| Kubernetes service account | Production IAM service account | Non-prod IAM service account |
| --- | --- | --- |
| `apigee-connect-agent-ORG_NAME-ORG_HASH_ID` | `apigee-mart` | `apigee-non-prod` |
| `apigee-mart-ORG_NAME-ORG_HASH_ID` | `apigee-mart` | `apigee-non-prod` |
| `apigee-mint-task-scheduler-ORG_NAME-ORG_HASH_ID` (Monetization for Apigee hybrid only) | `apigee-mint-task-scheduler` | `apigee-non-prod` |
| `apigee-udca-ORG_NAME-ORG_HASH_ID` | `apigee-udca` (not confirmed, see Notes) | `apigee-non-prod` |
| `apigee-watcher-ORG_NAME-ORG_HASH_ID` | `apigee-watcher` | `apigee-non-prod` |

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `PROJECT_NUMBER` | Project number of the project where you created the workload identity pool (project ID is not supported) |
| `POOL_ID` | Workload identity pool ID |
| `MAPPED_SUBJECT` | Kubernetes ServiceAccount from the claim in your ID token; usually `system:serviceaccount:APIGEE_NAMESPACE:K8S_SA_NAME` |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "If you have set the `$ORG_NAME` environment variable in your shell, you can use that in the following commands.", but the commands expand this variable, so an unset variable gives an empty Helm release name. The page sets it first: `export ORG_NAME=MY_ORG_NAME` as on https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30).
- Source inconsistency: the source's Production UDCA example binds `apigee-udca-task-scheduler@my-project.iam.gserviceaccount.com`, while its own list output and prose name the IAM service account `apigee-udca`. That example block is left out; use the template with `APIGEE_UDCA_SA_EMAIL`.
- Source inconsistency: the Non-prod Mint task scheduler label in the source reads `apigee-mint-task-scheduler-ORG_NAME-UUIORG_HASH_IDD`, a typo of `apigee-mint-task-scheduler-ORG_NAME-ORG_HASH_ID`; the table uses the Production pattern.
- Source inconsistency: the `kubectl get serviceaccount` sample output shows names such as `apigee-connect-agent-my-project-123abcd`, while the labels use the pattern `apigee-connect-agent-ORG_NAME-ORG_HASH_ID` and the examples bind `apigee-connect-agent-my-org-123abcd`. Use the names your cluster lists.
- Order: the source runs `helm upgrade --install` before the `roles/iam.workloadIdentityUser` bindings, because the charts create the Kubernetes service accounts (whose names include hash IDs that you read from `kubectl get serviceaccount`) during that step; the Workload Identity Federation page says "The Apigee hybrid charts created the necessary Kubernetes service accounts for each component when you ran the `helm upgrade` commands" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation, retrieved 2026-11-30). This page keeps that order (the hashed names are known only after the install) and adds a state check after the grants, because the source verifies the state before the bindings exist and components that call Google APIs cannot authenticate until then.
- Not confirmed: the source binds UDCA Kubernetes service accounts to an `apigee-udca` IAM service account, but none of the v1.17 pages checked creates that account: the `create-service-account` tool lists no `apigee-udca` account (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account) and the service accounts page has no UDCA row (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about; both retrieved 2026-11-30). The UDCA fences are kept; the body says to run them only when the account and the Kubernetes service account exist.
- Adapted from the official docs: the org-scoped Kubernetes service account listing used `grep "apigee-connect-agent\|apigee-mart\|apigee-udca\|apigee-watcher"`, which cannot print the `apigee-mint-task-scheduler-my-project-123abcd` row of the source's own sample output; `\|apigee-mint-task-scheduler` is added.
- Omitted blocks: the Non-prod "Example" blocks (same shape as the Production ones with `apigee-non-prod@my-project.iam.gserviceaccount.com`) and four Non-prod template blocks that are identical to the one shown; the Production Connect agent and MART templates are identical and shown once.
- Binding `roles/iam.workloadIdentityUser` lets the mapped Kubernetes service account impersonate the IAM service account. Try this in a disposable project and cluster first. Distance line: Workload Identity Federation in general belongs to `gcp-foundation`.

## Related

- [wif-other-platforms-datastore-telemetry.md](./wif-other-platforms-datastore-telemetry.md)
- [wif-other-platforms-env-virtualhost.md](./wif-other-platforms-env-virtualhost.md)
- [install-helm-charts.md](./install-helm-charts.md)
