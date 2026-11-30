---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/automated-issue-surfacing
---

# Apigee hybrid automated issue surfacing (v1.17)

Applies to Apigee hybrid v1.17. Automated issue surfacing (AIS) gives quick information about ongoing issues detected in your hybrid cluster, with links to troubleshooting documentation. It only looks for known, common, system detectable issues and cannot detect all the issues within a cluster. Starting with Apigee hybrid v1.10, the Apigee runtime watcher component scans the control plane and Kubernetes API server state for configuration issues; by default the scan runs every 60 seconds. When AIS detects an issue it creates an `ApigeeIssue` instance in the Kubernetes API server; resolved issues are deleted automatically when scanning no longer finds them.

## Signature / Usage

### List issues

```bash
kubectl -n APIGEE_NAMESPACE get apigeeissues
```

Example output:

```text
NAME                                 SEVERITY    AGE URL
vhost-missing-eg-nonprod             Error       1hr https://cloud.google.com/apigee/docs/hybrid/MISSING_ENV_GROUP
control-plane-connectivity-failure   Error       1d  https://cloud.google.com/apigee/docs/hybrid/OLD_TLS_VERSION
```

### Describe an issue

Use `kubectl describe` with the issue name preceded by `apigeeissues`:

```bash
kubectl -n APIGEE_NAMESPACE describe apigeeissues vhost-missing-eg-nonprod
```

Example output:

```text
Name:         vhost-missing-eg-nonprod
Namespace:    apigee
Labels:
Annotations:
API Version:  apigee.cloud.google.com/v1alpha1
Kind:         ApigeeIssue
Metadata:
  Creation Timestamp:  2022-08-25T20:41:56Z
  Managed Fields:
    API Version:  apigee.cloud.google.com/v3
  Resource Version:  12345678
  UID:               aaaaaaaa-bbbb-cccc-dddd-eeeeffffgggg
Spec:
  Severity: Error
  Reason: MISSING_ENV_GROUP
  Details: Expected envgroup "nonprod" for ApigeeRouteConfig "my-org-nonprod"
  Documentation: https://cloud.google.com/apigee/docs/hybrid/MISSING_ENV_GROUP
  Ignore: false
  IgnoreReason:
Events:
```

### Change the scan interval

Specify the new interval in seconds with `watcher.args.issueScanInterval` in your overrides file:

```yaml
watcher:
  args:
    issueScanInterval: 120
```

### Disable automated issue surfacing

Set `watcher.args.enableIssueScanning` to `false` in your overrides file:

```yaml
watcher:
  args:
    enableIssueScanning: false
```

### Apply the configuration

`ORG_NAME` is the Helm release name of the `apigee-org` chart, your organization name. Run the `helm` commands from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart paths are relative.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
helm upgrade "${ORG_NAME}" apigee-org/ \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

## Options / Props

| Property | Default | Description |
|----------|---------|-------------|
| `watcher.args.issueScanInterval` | 60 (seconds) | Scan interval of the watcher for issues. |
| `watcher.args.enableIssueScanning` | scanning enabled | Set to `false` to disable automated issue surfacing. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source inconsistency: the source says "Upgrade the `apigee-env` chart for each Apigee environment" after both overrides changes, but the command it shows upgrades the `apigee-org/` chart with `$ORG_NAME`; it is kept as the source writes it. Configuration property reference: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref#watcher-args-issuescaninterval and https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref#watcher-args-enableissuescanning
- Troubleshooting guides linked from AIS: no network connectivity between runtime plane and control plane, virtual host missing environment group, ingress cert mismatch (https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/introduction).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/automated-issue-surfacing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [guardrails.md](./guardrails.md)
- [cluster-monitoring-guidelines.md](./cluster-monitoring-guidelines.md)
- [kubernetes-resources.md](./kubernetes-resources.md)
