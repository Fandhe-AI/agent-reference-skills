---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/ts-message-processor
---

# Message processor troubleshooting guide (Apigee hybrid)

Steps to troubleshoot and fix problems with the message processor, part of the `apigee-runtime` component. Applicable to Apigee hybrid users only (Apigee Edge is documented separately).

## Signature / Usage

### Readiness probe fails with HTTP status code 500

Symptom: one or more `apigee-runtime` pods are not in the Ready state. When you describe a failed pod you see `Readiness probe failed: HTTP probe failed with statuscode: 500`:

```text
kubectl describe pod -n hybrid \
apigee-runtime-apigee-gcp-prod1-test-blue-67db4f457b-9c7c7

...
apigee-runtime-apigee-gcp-prod1-test-blue-67db4f457b-9c7c7  Readiness probe failed: HTTP probe
failed with statuscode: 500
...
```

The error means no active contract is available for the message processor to serve traffic, so it cannot call itself ready.

Diagnosis, synchronizer to management plane connection problem:

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `namespace`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `namespace`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl exec -it -n APIGEE_NAMESPACE synchronizer-pod-name -- bash
```

```bash
cd /application/opt/apigee/var/log/apigee-synchronizer
ls -l

  total 12
  drwxr-xr-x 2 apigee apigee 4096 2026-02-17 03:16 29
  drwxr-xr-x 3 apigee apigee 4096 2026-02-17 01:45 api-security-contract
  -rw-r--r-- 1 apigee apigee   75 2026-02-17 03:16 versions.properties
```

Check the active version in `versions.properties`; the value of `active.version` must match the contract folder number (in the source example the folder is `29` while `active.version=28`, so they do not match):

```bash
cat versions.properties

  #active repository version
  #Sat Dec 14 19:45:00 GMT 2019
  active.version=28
```

Resolution: if `versions.properties` is missing or the versions mismatch, check the synchronizer logs to see why the most current contracts are not downloaded; if the synchronizer is down, restart it using Helm (include `--atomic` so the action rolls back on failure). Run the Helm command from your `APIGEE_HELM_CHARTS_HOME` directory: the chart path `apigee-env/` is relative to it (see install-helm-charts.md in the `apigee-hybrid-install-helm-charts` category):

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `namespace`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl logs -f -n APIGEE_NAMESPACE synchronizer-pod-name
```

Adapted (not in the official docs): The Helm release name of the `apigee-env` chart is written `ENV_RELEASE_NAME`, separate from the environment name passed to `--set env`, as on the Helm chart installation page.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
--namespace APIGEE_NAMESPACE \
--set env=ENV_NAME \
--atomic \
-f OVERRIDES_FILE
```

Diagnosis, message processor to synchronizer connection problem (a new MP from autoscaling or a pod restart may fail to load its contract when the synchronizer is down). Check the runtime logs:

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `namespace`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl logs -f -n APIGEE_NAMESPACE pod-name
```

```text
2019-09-13 16:59:24,331 podName:N/A ipAddress:N/A dpColor:N/A
HttpClient@331886186-301 DEBUG o.e.j.c.AbstractConnectionPool - AbstractConnectionPool$1.failed() :
Connection 1/64 creation failed
java.net.UnknownHostException: apigee-synchronizer-apigee-gcp-prod1-test.hybrid.svc.cluster.local
at java.net.InetAddress.getAllByName0(InetAddress.java:1281)
at java.net.InetAddress.getAllByName(InetAddress.java:1193)
```

Resolution: try restarting the synchronizer with the same `helm upgrade ENV_RELEASE_NAME apigee-env/ ...` command shown above.

### Readiness probe fails for an invalid encryption key

Symptom: `apigee-runtime` pods are not Ready, with `Readiness probe failed: Probe hybrid-encryption-key-validation-probe failed`:

```text
kubectl describe pod -n namespace apigee-runtime-pod-name

...
Readiness probe failed: Probe hybrid-encryption-key-validation-probe failed due to
com.apigee.probe.model.ProbeFailedException{ code = hybrid.encryption.key.InvalidEncryptionKey,
message = Invalid encryption key. Please check the length of the encryption key, associated
contexts = []}
...
```

Resolution: supported encryption key lengths are 16, 24 or 32 bytes and the key value must be base64 encoded (see Data encryption: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/key-encryption).

### Call an API proxy from the runtime pod

To isolate a problem, call a proxy directly from the `apigee-runtime` pod, bypassing the ingress gateway:

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `namespace`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl port-forward -n APIGEE_NAMESPACE apigee-runtime-pod-name 8443:8443
```

```bash
curl -k -v https://0:8443//ilove-apis
```

### Check the management API

Port-forward to the pod and call `classification/tree`:

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `apigee`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl port-forward -n APIGEE_NAMESPACE \
    apigee-runtime-my-organization-test-blue-57965b7789-6j4bp 8843:8843
```

```bash
curl -k https://0:8843/v1/classification/tree
```

Example response, listing the deployed proxies in the `test` environment:

```json
[ {
  "condition" : "(always matches)",
  "virtualHost" : {
    "env" : "test",
    "name" : "default",
    "org" : "my-organization",
    "tree" : {
      "elements" : [ {
        "application" : "myproxy",
        "basePath" : "/myproxy",
        "name" : "default",
        "revision" : "1"
      } ],
      "name" : "IdentificationTree"
    }
  }
} ]
```

### Using DEBUG mode

Port-forward to one `apigee-runtime` pod, enable debug, read logs, then reset to INFO (the default) and confirm with `kubectl logs`:

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `hybrid`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl port-forward -n APIGEE_NAMESPACE apigee-runtime-hybrid-prod-blue-fcpdd 8843
```

```bash
curl "https://0:8843/v1/logsessions?sessions=debug" -X POST -v -k
```

Adapted (not in the official docs): the namespace is written `APIGEE_NAMESPACE` instead of the source's `hybrid`, so every command of the procedure uses the same namespace as the Helm command.

```bash
kubectl logs -f -n APIGEE_NAMESPACE apigee-runtime-hybrid-prod-blue-fcpdd
```

```bash
curl "https://0:8843/v1/logsessions?sessions=info" -X POST -v -k
```

## Options / Props

| Cause | Description |
|---|---|
| Synchronizer to management plane connection problem | The synchronizer cannot connect to the management plane; usually when you override the `contractProvider` URL and associate the wrong service account with it (for example a staging service account with a `contractProvider` URL pointing to the production server). |
| Message processor to synchronizer connection problem | A new MP from an autoscale or pod restart cannot load its contract, generally because the synchronizer is down. |

| Item | Value |
|---|---|
| Supported encryption key lengths | 16, 24 or 32 bytes, base64 encoded |
| Runtime pod management API port | `8843` (port-forward `8843:8843`); proxy calls use `8443` |

## Notes

- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/ts-message-processor (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `curl -k` is used in the source against the local port-forward (`https://0:...`), which disables TLS verification; it is for pod-local debugging only.
- Omitted: the longer `UnknownHostException` stack trace, the sample HTTP response headers of the `ilove-apis` call, and repeated `kubectl get pods` outputs. The log level commands change `apigee-runtime` pod logging; reset to INFO when finished.
- Corrected from the official docs: the source's prose names `version.properties`, while its file listing and its `cat` command use `versions.properties`; the prose uses `versions.properties`.
- Adapted from the official docs: the source's `kubectl` commands use three namespaces, `namespace`, `apigee` and `hybrid`, while its Helm command uses `--namespace APIGEE_NAMESPACE`; every `kubectl` command uses `-n APIGEE_NAMESPACE`. The `kubectl describe` lines inside the `text` output blocks are kept as the source writes them.
- The `kubectl` commands use `pod-name` and similar lowercase names as written in the source; replace with real values (a pasted `<x>` form is not used).
- Adapted from the official docs: the chart path in the Helm command is relative; the Helm chart installation page says "navigate into your `APIGEE_HELM_CHARTS_HOME` directory. Run the following commands from that directory." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts), so the page says where to run it.
- See also Runtime logs (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/runtime-logs), Synchronizer logs (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sync-logs) and Runtime service configuration overview (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/service-config).

## Related

- [troubleshooting-apigee-hybrid.md](./troubleshooting-apigee-hybrid.md)
- [no-active-runtime-pods-warning.md](./no-active-runtime-pods-warning.md)
