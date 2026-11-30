---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/deployment/no-active-runtime-pods-warning
---

# API proxy deployments fail with "No active runtime pods" warning

Playbook for the **No active runtime pods** warning in the Apigee hybrid UI. Applicable to Apigee hybrid users only; on Apigee, contact Google Cloud Customer Care. The page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

Symptom: deployments of API proxies fail with the **No active runtime pods** warning in the **Details** dialog next to **Deployment issues on ENVIRONMENT: REVISION_NUMBER** on the API proxy page. The issue may also appear as **Datastore Error** on the **API Products** and **Apps** pages, **Internal Server Error** on the **Developers** page, and `apigee-mart`, `apigee-runtime` and `apigee-synchronizer` pods in `CrashLoopBackOff` in `kubectl get pods`.

Component log errors in Apigee hybrid releases >= 1.4.0. `apigee-runtime` and `apigee-mart` liveness probe failure (one entry shown):

```text
{"timestamp":"1621575431454","level":"ERROR","thread":"qtp365724939-205","mdc":{"targetpath":"/v1/pr
obes/live"},"logger":"REST","message":"Returning error response : ErrorResponse{errorCode =
probe.ProbeRunError, errorMessage = probe failed Probe cps-datastore-connectivity-liveliness-probe
failed due to com.apigee.probe.model.ProbeFailedException{ code =
cps.common.datastoreConnectionNotHealthy, message = Datastore connection not healthy, associated
contexts = []}}","context":"apigee-service-
logs","severity":"ERROR","class":"com.apigee.rest.framework.container.ExceptionMapper","method":"toR
esponse"}
```

`apigee-synchronizer` logs show `Cannot build a cluster without contact points` (`ServiceDeployer.deploy() : Got a life cycle exception while starting service [SyncService, Cannot build a cluster without contact points]`, `java.lang.IllegalArgumentException`).

Background: Apigee hybrid 1.4.0 added liveness probes to `apigee-runtime` and `apigee-mart` pods to check the Cassandra pods. If all Cassandra pods are unavailable, the probes fail and the pods go into `CrashLoopBackOff`, so deployments fail with `No active runtime pods`; `apigee-synchronizer` also goes to `CrashLoopBackOff`.

### Cause: Cassandra pods are down

During deployment `apigee-runtime` pods connect to Cassandra to fetch resources such as KVMs and caches defined in the proxy; without Cassandra pods the deployment fails. Diagnosis: all Cassandra pods should be `Running`.

Adapted (not in the official docs): the hard-coded namespace `apigee` is replaced by `APIGEE_NAMESPACE`, the namespace the page's Helm commands use.

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-cassandra
```

```text
NAME                         READY   STATUS    RESTARTS   AGE
apigee-cassandra-default-0   0/1     Pending   0          9m23s
```

```text
NAME                 READY   STATUS            RESTARTS   AGE
apigee-cassandra-0   0/1     CrashLoopBackoff  0          10m
```

Resolution: for `Pending` pods see "Cassandra pods are stuck in the Pending state", and for `CrashLoopBackoff` see "Cassandra pods are stuck in the CrashLoopBackoff state" in the Cassandra troubleshooting guide (https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/cassandra/ts-cassandra). Once Cassandra is healthy, `apigee-runtime`, `apigee-mart` and `apigee-synchronizer` pods recover to `Running`:

Adapted (not in the official docs): the hard-coded namespace `apigee` is replaced by `APIGEE_NAMESPACE`, the namespace the page's Helm commands use.

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-runtime
```

Adapted (not in the official docs): the hard-coded namespace `apigee` is replaced by `APIGEE_NAMESPACE`, the namespace the page's Helm commands use.

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-mart
```

Adapted (not in the official docs): the hard-coded namespace `apigee` is replaced by `APIGEE_NAMESPACE`, the namespace the page's Helm commands use.

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-synchronizer
```

### Cause: Cassandra replica configured with only one pod

A single Cassandra pod is a single point of failure. Diagnosis: check the replica count of the stateful set (`READY 1/1` means a count of 1).

Adapted (not in the official docs): the hard-coded namespace `apigee` is replaced by `APIGEE_NAMESPACE`, the namespace the page's Helm commands use.

```bash
kubectl -n APIGEE_NAMESPACE get statefulsets -l app=apigee-cassandra
```

```text
NAME                               READY           AGE
apigee-cassandra-default           1/1             21m
```

Resolution: non-production deployments may use replica count 1; if Cassandra high availability matters there, increase it to 3. Update `overrides.yaml`:

```yaml
cassandra:
  replicaCount: 3
```

Apply with Helm (dry run, then install). Run the Helm commands from your `APIGEE_HELM_CHARTS_HOME` directory: the chart paths (`apigee-datastore/`) are relative to it (see install-helm-charts.md in the `apigee-hybrid-install-helm-charts` category).

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade datastore apigee-datastore/ \
--install \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE \
--dry-run \
--hide-secret
```

```bash
helm upgrade datastore apigee-datastore/ \
--install \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE
```

Verify (expect `3/3` and three `Running` pods; wait for new pods to be created and activated).

Adapted (not in the official docs): added the missing namespace value `APIGEE_NAMESPACE` after `-n` (the source has `kubectl -n get ...`, which treats `get` as the namespace).

```bash
kubectl -n APIGEE_NAMESPACE get statefulsets -l app=apigee-cassandra
```

```text
NAME                              READY         AGE
apigee-cassandra-default          3/3           27m
```

Adapted (not in the official docs): added the missing namespace value `APIGEE_NAMESPACE` after `-n`.

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-cassandra
```

```text
NAME                         READY   STATUS    RESTARTS   AGE
apigee-cassandra-default-0   1/1     Running   0          29m
apigee-cassandra-default-1   1/1     Running   0          21m
apigee-cassandra-default-2   1/1     Running   0          19m
```

## Options / Props

| Cause | Description |
|---|---|
| Cassandra pods are down | `apigee-runtime` pods cannot communicate with the Cassandra database. |
| Cassandra replica configured with only one pod | Having only one Cassandra pod could become a single point of failure. |

### Must gather diagnostic information

| # | Item |
|---|---|
| 1 | Google Cloud Project ID |
| 2 | Apigee hybrid / Apigee organization |
| 3 | For Apigee hybrid: `overrides.yaml`, masking any sensitive information |
| 4 | Kubernetes pod status in all namespaces |
| 5 | Kubernetes cluster-info dump |

```bash
kubectl get pods -A > kubectl-pod-status`date +%Y.%m.%d_%H.%M.%S`.txt
```

```bash
# generate kubernetes cluster-info dump
kubectl cluster-info dump -A --output-directory=/tmp/kubectl-cluster-info-dump
# zip kubernetes cluster-info dump
zip -r kubectl-cluster-info-dump`date +%Y.%m.%d_%H.%M.%S`.zip /tmp/kubectl-cluster-info-dump/*
```

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/deployment/no-active-runtime-pods-warning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `kubectl -n get statefulsets -l app=apigee-cassandra` and `kubectl -n get pods -l app=apigee-cassandra` (namespace missing after `-n`).
- Adapted from the official docs: the source's other `kubectl` commands hard-code `-n apigee`, while its Helm commands use `--namespace APIGEE_NAMESPACE`; every `kubectl` command uses `-n APIGEE_NAMESPACE`, the namespace Apigee hybrid is installed in.
- Adapted from the official docs: the chart paths in the Helm commands are relative; the Helm chart installation page says "navigate into your `APIGEE_HELM_CHARTS_HOME` directory. Run the following commands from that directory." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts), so the page says where to run them.
- Only one of each liveness-probe log entry and the `Cannot build a cluster without contact points` stack trace are summarized; the full wrapped log blocks, screenshots and the sample outputs for `apigee-runtime` / `apigee-mart` / `apigee-synchronizer` are omitted from the pages.
- Scaling Cassandra horizontally: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-scaling#scaling-cassandra-horizontally. Cassandra configuration: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref#cassandra.
- Cluster-info dumps and `overrides.yaml` may contain sensitive data; mask before sharing with Google Cloud Customer Care (https://cloud.google.com/support-hub/).

## Related

- [troubleshooting-apigee-hybrid.md](./troubleshooting-apigee-hybrid.md)
- [ts-message-processor.md](./ts-message-processor.md)
