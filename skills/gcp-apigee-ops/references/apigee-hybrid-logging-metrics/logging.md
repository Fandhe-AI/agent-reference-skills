---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/logging-view
---

# Apigee hybrid logging and viewing logs (v1.17)

Applies to Apigee hybrid v1.17 (latest). All Apigee hybrid services that run in your Kubernetes cluster output operational log information, useful for troubleshooting; Apigee support may request it. Each runtime plane service writes log data to stdout/stderr and Kubernetes writes it to the host filesystem. A logs collector (a DaemonSet, replicated once and only once per node) collects the written log data and exports it to Cloud Logging for your Google Cloud account. View logs in the Logs Explorer or with `kubectl logs`.

## Signature / Usage

### View log files directly

```bash
kubectl logs pod_name -n namespace
```

```bash
kubectl logs apigee-mp-hybrid-docs-test-blue-6fb96f5b9-2k8hp -n my-namespace
```

### View logs in the Logs Explorer

On GKE on Google Cloud or on-premises as part of Google Distributed Cloud, logs are automatically sent to Cloud Logging. In the Logs Explorer, select **Resource type** **Kubernetes Container**, the name of your cluster and your namespace ID. The source shows these Console steps; they are not reproduced here.

## Options / Props

| Platform | Logging behavior (v1.17) |
|----------|--------------------------|
| GKE and GKE on-prem | Logging is provided by default. Be sure that you have disabled logging in your overrides file by setting `logger.enabled` to `false`. |
| AKS | You must explicitly enable logging by setting `logger.enabled` to `true` in your overrides file. |

## Notes

- Ingress logs are managed through Cloud Service Mesh. To view access logs, refer to "Accessing logs in Cloud Logging" in the Cloud Service Mesh documentation (Cloud Service Mesh is covered by `gcp-gke`; Cloud Logging itself by `gcp-observability`).
- The architecture diagram of the log data collection process is not reproduced.
- Merged pages: `logging` (overview) and `logging-view`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/logging-view (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/logging (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [runtime-logs.md](./runtime-logs.md)
- [mart-logs.md](./mart-logs.md)
- [sync-logs.md](./sync-logs.md)
- [data-collection.md](./data-collection.md)
