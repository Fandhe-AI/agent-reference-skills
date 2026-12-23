---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid environment and environment-group charts with WIF for GKE

This page applies to **Apigee hybrid v1.17** installations that use Workload Identity Federation (WIF) for GKE. It continues after the organization chart. For the environment chart the order is: dry run, set up the bindings printed in the **NOTES** section, install, verify. The environment-group (`virtualhosts`) step has no bindings. Install one environment at a time.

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

Set up the service account bindings for env-scoped components for Workload Identity Federation for GKE: Runtime, Synchronizer, and UDCA. The output from the `helm upgrade` command should have contained commands in the **NOTES** section. Follow those commands. The source says there should be four commands. The KSA names include a unique hash id for your environment, for example, `apigee-mart-my-project--myenv-abc1234-sa`.

Runtime KSA: `apigee-runtime-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding RUNTIME_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-runtime-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-runtime-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

Synchronizer KSA: `apigee-synchronizer-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa`. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding SYNCHRONIZER_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-synchronizer-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-synchronizer-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

UDCA KSA: `apigee-udca-PROJECT_ID-ORG_HASH_ID-ENV_NAME-ENV_HASH_ID-sa` (label as written in the source). The UDCA account is not confirmed for v1.17: the `create-service-account` tool, the service accounts page and the overrides template create or configure no `apigee-udca` Google service account and no `udca.gsa` property. Run the UDCA binding only if the dry-run NOTES print it and `kubectl get serviceaccount -n APIGEE_NAMESPACE` lists the UDCA Kubernetes service account; use the Google service account that the NOTES name. Production:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding UDCA_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

Non-prod:

Adapted (not in the official docs): `[apigee/...]` in `--member` is written `[APIGEE_NAMESPACE/...]`, as on the Workload Identity Federation for GKE page, so the binding matches a non-default namespace.

```bash
gcloud iam service-accounts add-iam-policy-binding NON_PROD_SERVICE_ACCOUNT_EMAIL \
  --role roles/iam.workloadIdentityUser \
  --member "serviceAccount:PROJECT_ID.svc.id.goog[APIGEE_NAMESPACE/apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa]" \
  --project PROJECT_ID
```

For example:

```text
NOTES:
For Apigee Environment GKE Workload Identity, my-env, please make sure to add the following membership to the IAM policy binding using the respective kubernetes SA (KSA).


  Runtime KSA: apigee-runtime-my-project-my-env-b2c3d4e-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-runtime@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-runtime-my-project-my-env-b2c3d4e-sa]" \
        --project my-project


  Synchronizer KSA: apigee-synchronizer-my-project-my-env-b2c3d4e-sa
  gcloud iam service-accounts add-iam-policy-binding apigee-synchronizer@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-synchronizer-my-project-my-env-b2c3d4e-sa]" \
        --project my-project


  UDCA KSA: apigee-udca-my-project-my-env-b2c3d4e-sa:
  gcloud iam service-accounts add-iam-policy-binding apigee-udca@my-project.iam.gserviceaccount.com \
        --role roles/iam.workloadIdentityUser \
        --member "serviceAccount:my-project.svc.id.goog[apigee/apigee-udca-my-project-my-env-b2c3d4e-sa]" \
        --project my-project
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

### 11. (Optional) Check the service accounts in the console

You can see the status of your Kubernetes service accounts in the **Kubernetes: Workloads Overview** page in the Google Cloud console (https://console.cloud.google.com/kubernetes/workload/overview). You may see an error status for the `apigee-cassandra-backup` service account. This is because you are not currently running backup or restore, and these processes have not been fully configured yet. See [Cassandra backup overview](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-backup-overview).

## Options / Props

### Environment-scoped service account mapping

| KSA name pattern | Production Google service account placeholder | Non-prod placeholder |
| --- | --- | --- |
| `apigee-runtime-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` | `RUNTIME_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-synchronizer-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` | `SYNCHRONIZER_SERVICE_ACCOUNT_EMAIL` | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |
| `apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa` | `UDCA_SERVICE_ACCOUNT_EMAIL` (not confirmed, see Notes) | `NON_PROD_SERVICE_ACCOUNT_EMAIL` |

### Release-name placeholders

| Placeholder | Meaning in the source |
| --- | --- |
| `ENV_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-env` chart. Must be unique from the other Helm release names. Usually the same as `ENV_NAME`; if the environment has the same name as the environment group, use different names, for example `dev-env-release` and `dev-envgroup-release`. |
| `ENV_GROUP_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-virtualhosts` chart. Must be unique from the other Helm release names. Usually the same as `ENV_GROUP`; use different names when it matches an environment name, for example `dev-envgroup-release` and `dev-env-release`. |
| `ENV_GROUP` | The name of the environment group, passed to `--set envgroup`: the same name as the environment group in the management plane and in `virtualhosts[].name` in the overrides file. Keep the real name (for example `prod`) even when an environment has the same name; make the Helm release names differ with `ENV_GROUP_RELEASE_NAME` and `ENV_RELEASE_NAME` instead (see Notes). |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "If you have set the `$ENV_NAME` environment variable in your shell, you can use that in the following commands." (and the same for `$ENV_GROUP`), but the commands expand these variables, so an unset variable gives `--set env=""` / `--set envgroup=""`. The page sets them first: `export ENV_NAME=MY_ENV_NAME` as on https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30), and `export ENV_GROUP=MY_ENV_GROUP` with a placeholder (no v1.17 page exports `ENV_GROUP`).
- Source inconsistency: the source says "four commands" for the environment bindings but lists three (Runtime, Synchronizer, UDCA).
- Source inconsistency: the env UDCA KSA label is `apigee-udca-PROJECT_ID-ORG_HASH_ID-ENV_NAME-ENV_HASH_ID-sa`, while its `--member` value uses `apigee-udca-PROJECT_ID-ENV_NAME-ENV_HASH_ID-sa`; the `NOTES:` example shows `apigee-udca-my-project-my-env-b2c3d4e-sa`. Check the actual names in the dry-run NOTES output.
- Source inconsistency: the note's example `apigee-mart-my-project--myenv-abc1234-sa` names a MART KSA although the step covers env-scoped accounts; copied as written.
- Adapted from the official docs: the command templates wrote the namespace literally as `apigee` in `[apigee/...]` while the Helm commands use `APIGEE_NAMESPACE`; the templates use `[APIGEE_NAMESPACE/...]` as the Workload Identity Federation for GKE page does (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke, retrieved 2026-11-30). The `NOTES:` sample outputs keep `apigee`, as printed for the default namespace.
- Not confirmed: the source prints a UDCA binding to `UDCA_SERVICE_ACCOUNT_EMAIL`, but none of the v1.17 pages checked creates that account: the `create-service-account` tool lists no `apigee-udca` account (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account), the service accounts page has no UDCA row (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about), and the overrides template has no `udca.gsa` property (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides; all retrieved 2026-11-30). The UDCA fences are kept; the body says to run them only when the NOTES and the cluster show the UDCA Kubernetes service account.
- Binding `roles/iam.workloadIdentityUser` lets each KSA impersonate the Google service account. Try it in a disposable project and cluster first. Distance line: IAM and Workload Identity concepts belong to `gcp-foundation`.
- The source ends the step with "You've successfully installed and configured the Apigee hybrid runtime plane." and continues with "Step 1: Expose Apigee ingress": https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress.
- Source inconsistency: the source's note says "`ENV_GROUP` must be unique within the `apigee` namespace. For example, if you have a `prod` env and envgroup, you should set this name to `prod-envgroup`. The later env group name should still be `prod`." The commands pass `ENV_GROUP` to `--set envgroup`, which selects the environment group by name, so `prod-envgroup` would select a group that does not exist. The same page says that the name that must be unique is the Helm release name: "if your environment group has the same name as an environment in your installation, you must use different release names for the environment group and environment, for example `dev-envgroup-release` and `dev-env-release`" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). This page keeps `ENV_GROUP` as the environment group name and changes `ENV_GROUP_RELEASE_NAME`.

## Related

- [wif-gke-org.md](./wif-gke-org.md)
- [wif-gke-datastore-telemetry.md](./wif-gke-datastore-telemetry.md)
- [install-helm-charts.md](./install-helm-charts.md)
