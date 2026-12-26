---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid charts: Kubernetes Secrets, JSON files and Vault

This page applies to **Apigee hybrid v1.17**. It gives the Helm install steps for hybrid installations whose service account authentication type is Kubernetes Secrets, JSON files or Vault. The source shows three tabs (Kubernetes Secrets, JSON files, Vault) with identical steps, so they are written once here. Run the commands from your `APIGEE_HELM_CHARTS_HOME` directory. For every chart, run the dry run first, then the install, then the verification.

## Signature / Usage

### 1. Install Apigee Operator/Controller

This step requires elevated cluster permissions. Run `helm -h` or `helm install -h` for details.

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Verify Apigee Operator installation:

```bash
helm ls -n APIGEE_NAMESPACE
```

```text
NAME       NAMESPACE       REVISION   UPDATED                                STATUS     CHART                                       APP VERSION
operator   apigee   3          2025-06-26 00:42:44.492009 -0800 PST   deployed   apigee-operator-1.17.9   1.17.9
```

Verify it is up and running by checking its availability:

```bash
kubectl -n APIGEE_NAMESPACE get deploy apigee-controller-manager
```

```text
NAME                        READY   UP-TO-DATE   AVAILABLE   AGE
apigee-controller-manager   1/1     1            1           34s
```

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

### 4. Install Apigee Redis

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade redis apigee-redis/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

```bash
helm upgrade redis apigee-redis/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Verify it is up and running by checking its state:

```bash
kubectl -n APIGEE_NAMESPACE get apigeeredis default
```

```text
NAME      STATE     AGE
default   running   79s
```

### 5. Install Apigee Valkey

In version 1.17.4, the runtime moves from `ApigeeRedis` to `ApigeeValkey`. Install the `apigee-valkey` chart if you install version 1.17.4 or a later 1.17 patch release, and keep the `apigee-redis` chart installed. For an earlier 1.17 version, skip this step. Before you install the chart, set the `valkey` block in `overrides.yaml` and check the node pool capacity (see Notes).

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade valkey apigee-valkey/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

```bash
helm upgrade valkey apigee-valkey/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Wait until the `ApigeeValkey` resource is running:

```bash
kubectl -n APIGEE_NAMESPACE wait apigeevalkey/default \
  --for=jsonpath='{.status.state}'=running \
  --timeout=10m
```

Verify its state, and do not go to the next step until it is `running`:

```bash
kubectl -n APIGEE_NAMESPACE get apigeevalkey default
```

```text
NAME      STATE     AGE
default   running   79s
```

### 6. Install Apigee ingress manager

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ingress-manager apigee-ingress-manager/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

Install the chart:

```bash
helm upgrade ingress-manager apigee-ingress-manager/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

Verify it is up and running by checking its availability:

```bash
kubectl -n APIGEE_NAMESPACE get deployment apigee-ingressgateway-manager
```

```text
NAME                            READY   UP-TO-DATE   AVAILABLE   AGE
apigee-ingressgateway-manager   2/2     2            2           16s
```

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

### 8. Install the environment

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

### 9. Install the environment groups (`virtualhosts`)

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

| Placeholder | Meaning in the source |
| --- | --- |
| `ENV_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-env` chart. Must be unique from the other Helm release names in your installation. Usually the same as `ENV_NAME`. If your environment has the same name as your environment group, use different release names, for example `dev-env-release` and `dev-envgroup-release`. |
| `ENV_GROUP_RELEASE_NAME` | Name used to keep track of installation and upgrades of the `apigee-virtualhosts` chart. Must be unique from the other Helm release names. Usually the same as `ENV_GROUP`. If your environment group has the same name as an environment, use different release names, for example `dev-envgroup-release` and `dev-env-release`. |
| `ENV_GROUP` | The name of the environment group, passed to `--set envgroup`: the same name as the environment group in the management plane and in `virtualhosts[].name` in the overrides file. Keep the real name (for example `prod`) even when an environment has the same name; make the Helm release names differ with `ENV_GROUP_RELEASE_NAME` and `ENV_RELEASE_NAME` instead (see Notes). |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "If you have set the `$ORG_NAME` environment variable in your shell, you can use that in the following commands." (and the same for `$ENV_NAME` and `$ENV_GROUP`), but the commands expand these variables, so an unset variable gives an empty Helm release name or `--set env=""` / `--set envgroup=""`. The page sets them first: `export ORG_NAME=MY_ORG_NAME` and `export ENV_NAME=MY_ENV_NAME` as on https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30), and `export ENV_GROUP=MY_ENV_GROUP` with a placeholder (no v1.17 page exports `ENV_GROUP`).
- The source's Kubernetes Secrets, JSON files and Vault tabs contain the same commands in the same order; the service account authentication type does not change the Helm steps for these three types. WIF for GKE and WIF on other platforms differ and are on separate pages.
- Install order matters: operator, datastore, telemetry, Redis, Valkey (1.17.4 and later), ingress manager, organization, environment, environment groups. Wait for each verification to show a running state (for the datastore, before proceeding to the next step).
- Valkey password: if you do not set one, the `apigee-valkey` chart uses the default value of `valkey.auth.password`, which is public. Set your own password in `valkey.auth.password`, or a Kubernetes secret in `valkey.auth.secret`. If the overrides file has a `redis` block, add a `valkey` block with the same properties and values, without the `redis.image` properties.
- Valkey capacity: by default the chart adds 2 pods (`valkey.replicaCount`) that run beside the 2 `ApigeeRedis` pods, on the `apigee-runtime` node pool, each requesting 500m CPU and 6Gi of memory (1 CPU and 12Gi in total). If the node pool has no room, a Valkey pod stays `Pending`, the `ApigeeValkey` resource stays `releasing`, and Helm reports no error. `valkey.resources.requests.memory` lowers the memory request (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref).
- For the env group release, the source's Helm release-name guidance links to https://helm.sh/docs/intro/using_helm/#three-big-concepts.
- Source inconsistency: the source names the `apigee-virtualhost/` chart in the commands and "the `apigee-virtualhosts` chart" in the release-name explanation.
- Try this in a disposable cluster first; the commands install cluster-wide operator components (elevated cluster permissions).
- Output samples are examples from the source; `my-project`, `my-env` and the ages are illustrative.
- Source inconsistency: the source's note says "`ENV_GROUP` must be unique within the `apigee` namespace. For example, if you have a `prod` env and envgroup, you should set this name to `prod-envgroup`. The later env group name should still be `prod`." The commands pass `ENV_GROUP` to `--set envgroup`, which selects the environment group by name, so `prod-envgroup` would select a group that does not exist. The same page says that the name that must be unique is the Helm release name: "if your environment group has the same name as an environment in your installation, you must use different release names for the environment group and environment, for example `dev-envgroup-release` and `dev-env-release`" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). This page keeps `ENV_GROUP` as the environment group name and changes `ENV_GROUP_RELEASE_NAME`.

## Related

- [install-helm-charts.md](./install-helm-charts.md)
- [wif-gke-datastore-telemetry.md](./wif-gke-datastore-telemetry.md)
- [wif-other-platforms-datastore-telemetry.md](./wif-other-platforms-datastore-telemetry.md)
