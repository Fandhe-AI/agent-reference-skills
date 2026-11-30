---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/guardrails
---

# Apigee hybrid Guardrails (v1.17)

Applies to Apigee hybrid v1.17. Guardrails alerts you to a potential issue before it can affect a hybrid instance: it stops a Helm command that risks the stability of the instance (an incorrect configuration or an insufficient resource) until the risk is removed. No additional commands are needed: run the same Helm install or upgrade commands from the installation instructions. Before Helm applies the configuration, it creates a temporary Guardrails pod with your applied configuration; if the pod is healthy it tests your instance against the configuration, and if testing passes the pod is terminated and the configuration is applied. If testing fails, the Guardrails pod is left in an unhealthy state for diagnosis and the Helm command shows an error.

## Signature / Usage

`apigee` in the commands on this page is the default Apigee namespace; replace it if you installed Apigee hybrid in another namespace.

### Install a component with Guardrails (control plane connectivity test)

The commands on this page use `apigee`, the default Apigee namespace (see install-create-namespace.md); if you installed Apigee hybrid in another namespace, use it in place of `apigee`. Run the `helm` commands from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart paths are relative.

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace apigee \
  --atomic \
  -f overrides.yaml
```

Example error when the Guardrails checks fail:

```text
helm upgrade datastore apigee-datastore/ \
 --install \
 --namespace apigee \
 -f my-overrides.yaml

 . . .
   Error: UPGRADE FAILED: pre-upgrade hooks failed: 1 error occurred:
     * pod apigee-hybrid-helm-guardrail-datastore failed
```

Check the Guardrails pod logs to see which check failed:

```bash
kubectl logs -n apigee apigee-hybrid-helm-guardrail-datastore
```

The actual test failure message in the example output:

```text
{"level":"ERROR","timestamp":"2024-02-01T20:28:55.961Z","msg":"connectivity test failed","check":"controlplane_connectivity","host":"https://apigee.googleapis.com","error":"Get \"https://apigee.googleapis.com\": dial tcp: lookup apigee.googleapis.com on 10.92.0.10:53: no such host"}
```

### Watch the Guardrails pod

Check the pod status quickly after the Helm command. A healthy run (control plane connectivity test passed) ends in `Completed` then `Terminating`; a failed test leaves the pod in `Error`:

```bash
kubectl get pods -n apigee -w
```

### Temporarily disable Guardrails

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace apigee \
  -f overrides.yaml \
  --no-hooks
```

### Configure Guardrails in the overrides file

Starting in Apigee hybrid version 1.12, Guardrails are configured by default in each chart. You can override the image URL, tag and image pull policy:

```yaml
# Apigee Ingressgateway
ingressGateway:
  image:
    pullPolicy: Always

## NOTE: The Guardrails config is below. The ingressgateway config above is for position reference only and is NOT required for Guardrails config.

# Apigee Guardrails
guardrails:
  image:
    url: "gcr.io/ng-hybrid/guardrails/apigee-watcher"
    tag: "1.17.5"
    pullPolicy: Always
```

If no tolerations are defined under the Guardrails `overrides` configuration, Guardrails uses any globally defined tolerations. To add tolerations specifically to Guardrails:

```yaml
  # Apigee Guardrails
  guardrails:
    image:
      url: "gcr.io/ng-hybrid/guardrails/apigee-watcher"
      tag: "1.17.5"
      pullPolicy: Always
    tolerations:
    - key: "say"
      operator: "Equal"
      value: "taunt"
      effect: "NoSchedule"
```

## Options / Props

### Guardrails checks shipped with Apigee hybrid version 1.17 (some)

| Name | Checkpoint | Introduced in | Severity | Description |
|------|------------|---------------|----------|-------------|
| `cassandra_backup_enabled` | `upgrade` | 1.14.0 | `error` | Requires backup to be enabled before the upgrade. Backups are required prior to upgrading to support restoring to the previous version, if necessary. |
| `cassandra_recent_backup_csi` | `upgrade` | 1.14.0 | `error` | Requires a backup within the last 24 hours to be present prior to upgrading if the CSI backup is enabled, to minimize potential data loss if a restore to the previous version is needed. |

## Notes

- `--no-hooks` disables the Guardrails checks; the source describes it as temporary ("Temporarily disabling Guardrails"), so re-enable the checks afterwards. Try it in a disposable cluster first.
- The Guardrails image URL in the source is `gcr.io/ng-hybrid/guardrails/apigee-watcher` with tag `1.17.5`; the source also shows the sample pod-status output of a passing and a failing run, which is not reproduced.
- Cassandra backup options: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-backup-overview; CSI backup and restore: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-csi-backup-restore
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/guardrails (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [automated-issue-surfacing.md](./automated-issue-surfacing.md)
- [logging.md](./logging.md)
