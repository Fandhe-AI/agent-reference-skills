---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/troubleshooting-apigee-hybrid
---

# Troubleshooting Apigee hybrid stuck in creating or releasing state

How to identify why Apigee hybrid components are stuck in a `creating` or `releasing` state and how to reset them. Applicable to Apigee hybrid users only (Apigee Edge is documented separately).

## Signature / Usage

`NAMESPACE` in the `kubectl` commands and `APIGEE_NAMESPACE` in the `helm` commands on this page are the same value: the namespace where you installed Apigee hybrid.

### List components and check state

```bash
kubectl get crd | grep apigee
```

```text
apigeeorganization (apigeeorganizations.apigee.cloud.google.com)
apigeeenvironment (apigeeenvironments.apigee.cloud.google.com)
apigeedatastore (apigeedatastores.apigee.cloud.google.com)
apigeetelemetries (apigeetelemetries.apigee.cloud.google.com)
apigeeredis (apigeeredis.apigee.cloud.google.com)
```

```bash
kubectl get apigeedatastore -n NAMESPACE
```

When fully functional, each component is in a `running` state. A stuck component looks like this:

```text
NAME      STATE     AGE
default   creating   5d6h
```

### Identify the problem

Each `ApigeeOrganization` custom resource is represented by this hierarchy:

```text
ApigeeOrganization/HASHED_VALUE
├─ApigeeDeployment/apigee-connect-agent-HASHED_VALUE
│ ├─HorizontalPodAutoscaler/apigee-connect-agent-HASHED_VALUE-VER-xxxx
│ ├─PodDisruptionBudget/apigee-connect-agent-HASHED_VALUE
│ ├─ReplicaSet/apigee-connect-agent-HASHED_VALUE-VER-xxxx
│ │ └─Pod/apigee-connect-agent-HASHED_VALUE-VER-xxxx
├─ApigeeDeployment/apigee-mart-HASHED_VALUE
│ ├─HorizontalPodAutoscaler/apigee-mart-HASHED_VALUE-VER-xxxx
│ ├─PodDisruptionBudget/apigee-mart-HASHED_VALUE
│ ├─ReplicaSet/apigee-mart-HASHED_VALUE-VER-xxxx
│ │ └─Pod/apigee-mart-HASHED_VALUE-VER-xxxx
├─ApigeeDeployment/apigee-watcher-HASHED_VALUE
│ ├─HorizontalPodAutoscaler/apigee-watcher-HASHED_VALUE-VER-xxxx
│ ├─PodDisruptionBudget/apigee-watcher-HASHED_VALUE
│ ├─ReplicaSet/apigee-watcher-HASHED_VALUE-VER-xxxx
│ │ └─Pod/apigee-watcher-HASHED_VALUE-VER-xxxx
```

Each `ApigeeEnvironment` custom resource has `apigee-runtime`, `apigee-synchronizer` and `apigee-udca` `ApigeeDeployment` children, each with the same HPA / PodDisruptionBudget / ReplicaSet / Pod structure.

Begin by describing the root component:

```bash
kubectl describe apigeeorganization -n NAMESPACE COMPONENT_NAME
```

Check whether the `State` is `running`:

```text
      Replicas:
        Available:  1
        Ready:      1
        Total:      1
        Updated:    1
      State: running
State: running
Events:             <none>
```

If there are no events at this level, repeat with `apigeedeployments` followed by `ReplicaSet`:

Adapted (not in the official docs): removed the stray `>` after `AD_NAME`, which the shell would read as an output redirection.

```bash
kubectl get apigeedeployment -n NAMESPACE AD_NAME
```

If `apigeedeployments` and `ReplicaSet` show no errors, focus on pods that are not ready, then read their logs:

```bash
kubectl get pods -n NAMESPACE
```

```text
NAME                                                              READY   STATUS
apigee-cassandra-default-0                                        1/1     Running
apigee-connect-agent-apigee-b56a362-150rc2-42gax-dbrrn            1/1     Running
apigee-logger-apigee-telemetry-s48kb                              1/1     Running
apigee-mart-apigee-b56a362-150rc2-bcizm-7jv6w                     0/2     Running
apigee-runtime-apigee-test-0d59273-150rc2-a5mov-dfb29             0/1     Running
```

In this example `mart` and `runtime` are not ready.

```bash
kubectl logs -n NAMESPACE POD_NAME
```

### Inspect the controller

If there are no obvious errors in the pod but the component has not reached `running`, inspect the `apigee-controller` for error messages. This shows why the controller could not process the request (`create` / `delete` / `update`, etc.).

Adapted (not in the official docs): the logs are read from the `apigee-controller-manager` deployment's `manager` container, as on the hybrid upgrade page, instead of from the first pod listed in the namespace.

```bash
kubectl -n NAMESPACE logs deployment/apigee-controller-manager -c manager | grep -i error
```

### Deleting components

If you made a mistake with a component, delete it and recreate the environment using Helm:

Adapted (not in the official docs): the hard-coded namespace `apigee` replaced by `NAMESPACE`, as in the other commands on this page.

```bash
kubectl delete -n NAMESPACE apigeeenv HASHED_ENV_NAME
```

Recreate the environment after making the corrections (dry run first). Run the Helm commands from your `APIGEE_HELM_CHARTS_HOME` directory: the chart path `apigee-env/` is relative to it (see install-helm-charts.md in the `apigee-hybrid-install-helm-charts` category):

Adapted (not in the official docs): The Helm release name of the `apigee-env` chart is written `ENV_RELEASE_NAME`, separate from the environment name passed to `--set env`, as on the Helm chart installation page. Also, `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
--install \
--namespace APIGEE_NAMESPACE \
--set env=ENV_NAME \
--atomic \
-f OVERRIDES_FILE \
--dry-run=server \
--hide-secret
```

Include all settings shown, including `--atomic`, so the action rolls back on failure. Then install the chart:

Adapted (not in the official docs): The Helm release name of the `apigee-env` chart is written `ENV_RELEASE_NAME`, separate from the environment name passed to `--set env`, as on the Helm chart installation page.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --set env=ENV_NAME \
  --atomic \
  -f OVERRIDES_FILE
```

### Apigee datastore (Cassandra) reset

Apache Cassandra is implemented as a `StatefulSet`. Each Cassandra instance contains:

```text
ApigeeDatastore/default
├─Certificate/apigee-cassandra-default
│ └─CertificateRequest/apigee-cassandra-default-wnd7s
├─Secret/config-cassandra-default
├─Service/apigee-cassandra-default
│ ├─EndpointSlice/apigee-cassandra-default-7m9kx
│ └─EndpointSlice/apigee-cassandra-default-gzqpr
└─StatefulSet/apigee-cassandra-default
  ├─ControllerRevision/apigee-cassandra-default-6976b77bd
  ├─ControllerRevision/apigee-cassandra-default-7fc76588cb
  └─Pod/apigee-cassandra-default-0
```

If the Cassandra state is `creating` or `releasing`, the state MUST be reset. Certain problems (such as Cassandra password changes) and non-networking problems may require deleting components, and you may be unable to delete the instance (`kubectl delete apigeedatastore -n NAMESPACE default`); `--force` or `--grace-period=0` also do not help. The objective of `reset` is to change the `apigeedatastore` state from `creating` or `releasing` back to `running`; this typically will not solve the underlying problem, and in most cases the component should be deleted after a reset.

Warning from the source: deleting the `apigeedatastore` also deletes the persistent volumes. All data in Cassandra will be lost. Back up the Cassandra data first.

1. Attempt a delete (it will not complete; stop it with Ctrl+C):

```bash
kubectl delete -n NAMESPACE apigeedatastore default
```

2. Reset the state. In window 1:

```bash
kubectl proxy
```

In window 2:

Adapted (not in the official docs): the hard-coded namespace `apigee` in the URL path replaced by `NAMESPACE`, as in the other commands on this page.

```bash
curl -X PATCH -H "Accept: application/json" -H "Content-Type: application/json-patch+json" --data '[{"op": "replace", "path": "/status/nestedState", "value": ""},{"op": "replace", "path": "/status/state", "value": "running"}]' 'http://127.0.0.1:8001/apis/apigee.cloud.google.com/v1alpha1/namespaces/NAMESPACE/apigeedatastores/default/status'
```

3. Remove the finalizer (window 2) and delete the following two lines:

```bash
kubectl edit -n NAMESPACE apigeedatastore default
```

```text
finalizers:
- apigeedatastore.apigee.cloud.google.com
```

## Options / Props

### Common error scenarios

| Scenario | Diagnosis order | Common causes |
|---|---|---|
| Proxy configuration not available with runtime (`runtime` not `ready`, or has not received the latest API version) | 1. `synchronizer` pod logs; 2. `runtime` pod logs (show why the runtime did not load the configuration) | No network connectivity to `*.googleapis.com`; incorrect IAM access (service account not available or not provided by the Synchronizer Manager permission); the `setSyncAuthorization` API was not invoked |
| "No runtime pods" in the control plane | 1. `synchronizer`; 2. `runtime`; 3. `watcher` (configures ingress routing and reports proxy and ingress deployment status) | Same synchronizer causes (the configuration may never have reached the data plane); a mismatch between `overrides.yaml` and the control plane for environment name and/or environment group name |
| Debug session is not appearing in the control plane | 1. `synchronizer`; 2. `runtime` (why it is not sending debug logs to UDCA); 3. UDCA pods (why UDCA is not sending debug session information to the control plane) | Same synchronizer causes |
| Cassandra returning large cache responses | Warning message, can be safely ignored | Cassandra receives read or write requests with a larger payload; the warning threshold is set to a lower value |

The Cassandra large-batch warning looks like this:

```text
Batch for [cache_ahg_gap_prod_hybrid.cache_map_keys_descriptor, cache_ahg_gap_prod_hybrid.cache_map_entry] is of size 79.465KiB, exceeding specified threshold of 50.000KiB by 29.465KiB
```

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/troubleshooting-apigee-hybrid (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `kubectl get apigeedeployment -n NAMESPACE AD_NAME>` had a trailing `>`.
- Destructive: `kubectl delete` of `apigeeenv` / `apigeedatastore` and the finalizer removal are irreversible; deleting `apigeedatastore` deletes persistent volumes and all Cassandra data. Try in a disposable project first.
- The reset `curl` goes through `kubectl proxy` on `127.0.0.1` (local only).
- Corrected from the official docs: the controller logs command was `kubectl logs -n NAMESPACE $(k get pods -n NAMESPACE | sed -n '2p' | awk '{print $1}') | grep -i error`, which reads the first pod listed in the namespace, not necessarily the controller, and uses the undefined alias `k`. The hybrid upgrade page reads the controller logs with `kubectl -n APIGEE_NAMESPACE logs deployment/apigee-controller-manager -c manager` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade, retrieved 2026-11-30); that form is used.
- Corrected from the official docs: `kubectl delete -n apigee apigeeenv HASHED_ENV_NAME` and the reset `curl` path `/namespaces/apigee/apigeedatastores/default/status` hard-coded the `apigee` namespace, while the other commands use `NAMESPACE` or `APIGEE_NAMESPACE`; both use `NAMESPACE` (the namespace where Apigee hybrid is installed).
- Corrected from the official docs: the source's causes table says "Lack of network connectivity (to `*.googleapi.com`)"; Google API hosts end in `googleapis.com` (for example `apigee.googleapis.com`), which the table uses.
- Adapted from the official docs: the chart paths in the Helm commands are relative; the Helm chart installation page says "navigate into your `APIGEE_HELM_CHARTS_HOME` directory. Run the following commands from that directory." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts), so the page says where to run them.
- Links in the source: setSyncAuthorization (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations/setSyncAuthorization), Helm reference (the source links the `latest` version; the v1.17 page is https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/helm-reference).

## Related

- [no-active-runtime-pods-warning.md](./no-active-runtime-pods-warning.md)
- [ts-message-processor.md](./ts-message-processor.md)
- [playbooks-introduction.md](./playbooks-introduction.md)
