---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid environment and environment-group charts with WIF on other platforms

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) on platforms other than GKE. For the environment chart the order is: dry run, install, verify, then grant the environment-scoped Kubernetes service accounts (KSAs) access to impersonate the associated IAM service accounts. The environment-group (`virtualhosts`) step has no grants. Install one environment at a time.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-env/` are relative to it.

### 9. Install the environment

You must install one environment at a time. Specify the environment with `--set env=ENV_NAME`. The following commands pass `$ENV_NAME`, so set it to the environment name first (with an empty value they pass `--set env=""`):

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke

```bash
export ENV_NAME=MY_ENV_NAME
```

Dry run:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env="${ENV_NAME}" \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env="${ENV_NAME}" \
  -f overrides.yaml
```

Verify it is up and running by checking the state of the respective env:

```bash
kubectl -n APIGEE_NAMESPACE get apigeeenv
```

```text
NAME                       STATE     AGE   GATEWAYTYPE
apigee-my-project-my-env   running   3m1s
```

### Grant the environment-scoped KSAs access to the IAM service accounts

List the email address of the IAM service accounts used by the `apigee-runtime`, `apigee-synchronizer`, and `apigee-udca` components. Production:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-runtime\|apigee-synchronizer\|apigee-udca"
```

The output should look similar to the following:

```text
apigee-runtime         apigee-runtime@my-project.iam.gserviceaccount.com         False
apigee-synchronizer    apigee-synchronizer@my-project.iam.gserviceaccount.com      False
apigee-udca            apigee-udca@my-project.iam.gserviceaccount.com         False
```

Non-prod:

```bash
gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-non-prod"
```

The output should look similar to the following:

```text
apigee-non-prod     apigee-non-prod@my-project.iam.gserviceaccount.com         False
```

List the environment-scoped Kubernetes service accounts:

```bash
kubectl get serviceaccount -n APIGEE_NAMESPACE | grep "apigee-runtime\|apigee-synchronizer\|apigee-udca"
```

The output should look similar to the following:

```text
apigee-runtime-my-project--my-env-cdef123          0   19m
apigee-synchronizer-my-project-my-env-cdef123      0   17m
apigee-udca-my-project-123abcd                     0   1h29m
apigee-udca-my-project-my-env-cdef123              0   22m
```

You may see both org-scoped and environment-scoped `apigee-udca` Kubernetes service accounts. In this step, grant access to the environment-scoped `apigee-udca` service account.

Use the following commands to grant the environment-scoped Kubernetes service accounts access to impersonate the associated IAM service accounts.

Production. Runtime KSA `apigee-runtime-ORG_NAME-ENV_NAME-ENV_HASH_ID` to the `apigee-runtime` Google IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  RUNTIME_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-runtime@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-runtime-my-project-my-env-cdef123" \
    --role=roles/iam.workloadIdentityUser
```

Synchronizer KSA `apigee-synchronizer-ORG_NAME-ENV_NAME-ENV_HASH_ID` to the `apigee-synchronizer` Google IAM service account, code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  SYNCHRONIZER_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-synchronizer@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-synchronizer-my-project-my-env-cdef123" \
    --role=roles/iam.workloadIdentityUser
```

UDCA KSA `apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` (label as written in the source; the name pattern is not confirmed, and the sample output shows `apigee-udca-my-project-my-env-cdef123`) to the `apigee-udca` Google IAM service account. The UDCA account is not confirmed for v1.17: the `create-service-account` tool, the service accounts page and the overrides template create or configure no `apigee-udca` IAM service account. Run the UDCA binding only if the `gcloud iam service-accounts list` output above shows an `apigee-udca` account in your project and `kubectl get serviceaccount` lists the UDCA Kubernetes service account. Code:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  UDCA_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

Example:

```bash
gcloud iam service-accounts add-iam-policy-binding \
  apigee-udca@my-project.iam.gserviceaccount.com \
    --member="principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool/subject/system:serviceaccount:apigee:apigee-udca-my-project-my-env-cdef123" \
    --role=roles/iam.workloadIdentityUser
```

Non-prod. The same command is used for the Runtime, Synchronizer and UDCA KSAs, each mapped to the `apigee-non-prod` Google IAM service account (only `MAPPED_SUBJECT` changes):

```bash
gcloud iam service-accounts add-iam-policy-binding \
  NON_PROD_IAM_SA_EMAIL \
    --member="principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/MAPPED_SUBJECT" \
    --role=roles/iam.workloadIdentityUser
```

After you grant the bindings, check the environment state again. The chart was installed before the bindings existed, so components that call Google APIs could not authenticate until now; if the state is not `running`, check the pods of the environment components.

```bash
kubectl -n APIGEE_NAMESPACE get apigeeenv
```

### 10. Install the environment groups (`virtualhosts`)

You must install one environment group (virtualhost) at a time. Specify the environment group with `--set envgroup=ENV_GROUP`. The following commands pass `$ENV_GROUP`, so set it to the environment group name first (Step 6, Create TLS certificates, sets it too). Repeat the following commands for each env group mentioned in your `overrides.yaml` file, setting `ENV_GROUP` each time:

Adapted (not in the official docs): the source uses `$ENV_GROUP` without a step that sets it; replace `MY_ENV_GROUP` with the environment group name.

```bash
export ENV_GROUP=MY_ENV_GROUP
```

Dry run:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set envgroup="${ENV_GROUP}" \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set envgroup="${ENV_GROUP}" \
  -f overrides.yaml
```

Check the state of the ApigeeRoute (AR). Installing the `virtualhosts` creates ApigeeRouteConfig (ARC), which internally creates ApigeeRoute (AR) once the Apigee watcher pulls env group related details from the control plane. Therefore, check that the corresponding AR's state is running:

```bash
kubectl -n APIGEE_NAMESPACE get arc
```

```text
NAME                                STATE   AGE
apigee-org1-dev-egroup                       2m
```

```bash
kubectl -n APIGEE_NAMESPACE get ar
```

```text
NAME                                                        STATE     AGE
apigee-ingressgateway-internal-chaining-my-project-123abcd   running   19m
my-project-myenvgroup-000-321dcba                            running   2m30s
```

## Options / Props

### Environment-scoped service account mapping

| Kubernetes service account | Production IAM service account | Non-prod IAM service account |
| --- | --- | --- |
| `apigee-runtime-ORG_NAME-ENV_NAME-ENV_HASH_ID` | `apigee-runtime` | `apigee-non-prod` |
| `apigee-synchronizer-ORG_NAME-ENV_NAME-ENV_HASH_ID` | `apigee-synchronizer` | `apigee-non-prod` |
| `apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` (source label; name pattern not confirmed) | `apigee-udca` (not confirmed, see Notes) | `apigee-non-prod` |

### Release-name placeholders

| Placeholder | Meaning in the source |
| --- | --- |
| `ENV_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-env` chart. Must be unique from the other Helm release names. Usually the same as `ENV_NAME`; if the environment has the same name as the environment group, use different names, for example `dev-env-release` and `dev-envgroup-release`. |
| `ENV_GROUP` | The name of the environment group, passed to `--set envgroup`: the same name as the environment group in the management plane and in `virtualhosts[].name` in the overrides file. Keep the real name (for example `prod`) even when an environment has the same name; make the Helm release names differ with `ENV_GROUP_RELEASE_NAME` and `ENV_RELEASE_NAME` instead (see Notes). |
| `ENV_GROUP_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-virtualhosts` chart. Must be unique from the other Helm release names. Usually the same as `ENV_GROUP`; use different names when it matches an environment name, for example `dev-envgroup-release` and `dev-env-release`. |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "If you have set the `$ENV_NAME` environment variable in your shell, you can use that in the following commands." (and the same for `$ENV_GROUP`), but the commands expand these variables, so an unset variable gives `--set env=""` / `--set envgroup=""`. The page sets them first: `export ENV_NAME=MY_ENV_NAME` as on https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30), and `export ENV_GROUP=MY_ENV_GROUP` with a placeholder (no v1.17 page exports `ENV_GROUP`).
- Source inconsistency: in the Non-prod listing the source also shows a second command, `gcloud iam service-accounts list --project PROJECT_ID | grep "apigee-mart\|apigee-udca\|apigee-watcher"`, which lists the org-scoped accounts rather than the environment-scoped ones; it is left out here.
- Corrected from the official docs: the KSA labels use the pattern `apigee-runtime-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` (with a trailing `-sa`), while the source's own `kubectl get serviceaccount` output and the example `MAPPED_SUBJECT` values have no `-sa` suffix (for example `apigee-runtime-my-project-my-env-cdef123`; the listing also shows `apigee-runtime-my-project--my-env-cdef123` with a double hyphen). The Workload Identity Federation page names them `apigee-runtime-ORG_NAME-ENV_NAME-ENV_HASH_ID` and `apigee-synchronizer-ORG_NAME-ENV_NAME-ENV_HASH_ID` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation, retrieved 2026-11-30), and the labels and table use those patterns. No page states the pattern for the environment-scoped UDCA account, so its label is kept as the source writes it; the sample output shows `apigee-udca-my-project-my-env-cdef123`. Use the names your cluster lists.
- Not confirmed: the source binds UDCA Kubernetes service accounts to an `apigee-udca` IAM service account, but none of the v1.17 pages checked creates that account: the `create-service-account` tool lists no `apigee-udca` account (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account) and the service accounts page has no UDCA row (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about; both retrieved 2026-11-30). The UDCA fences are kept; the body says to run them only when the account and the Kubernetes service account exist.
- Source inconsistency: the source's note says "`ENV_GROUP` must be unique within the `apigee` namespace. For example, if you have a `prod` env and envgroup, you should set this name to `prod-envgroup`. The later env group name should still be `prod`." The commands pass `ENV_GROUP` to `--set envgroup`, which selects the environment group by name, so `prod-envgroup` would select a group that does not exist. The same page says that the name that must be unique is the Helm release name: "if your environment group has the same name as an environment in your installation, you must use different release names for the environment group and environment, for example `dev-envgroup-release` and `dev-env-release`" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). This page keeps `ENV_GROUP` as the environment group name and changes `ENV_GROUP_RELEASE_NAME`.
- Order: the source runs `helm upgrade --install` before the `roles/iam.workloadIdentityUser` bindings, because the charts create the Kubernetes service accounts (whose names include hash IDs that you read from `kubectl get serviceaccount`) during that step; the Workload Identity Federation page says "The Apigee hybrid charts created the necessary Kubernetes service accounts for each component when you ran the `helm upgrade` commands" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation, retrieved 2026-11-30). This page keeps that order (the hashed names are known only after the install) and adds a state check after the grants, because the source verifies the state before the bindings exist and components that call Google APIs cannot authenticate until then.
- Omitted blocks: the Non-prod "Example" blocks and the Non-prod templates for Synchronizer and UDCA, which are identical to the one shown. The source ends the step with "You've successfully installed and configured the Apigee hybrid runtime plane." and continues with "Step 1: Expose Apigee ingress": https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress.
- Binding `roles/iam.workloadIdentityUser` lets the mapped Kubernetes service account impersonate the IAM service account. Try this in a disposable project and cluster first. Distance line: Workload Identity Federation in general belongs to `gcp-foundation`.

## Related

- [wif-other-platforms-org.md](./wif-other-platforms-org.md)
- [wif-other-platforms-datastore-telemetry.md](./wif-other-platforms-datastore-telemetry.md)
- [install-helm-charts.md](./install-helm-charts.md)
