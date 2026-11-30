---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/scale-and-autoscale
---

# Scale and autoscale Apigee hybrid services

This page applies to Apigee hybrid v1.17. You can scale most services running in Kubernetes from the command line or in a configuration override. Scaling parameters for hybrid runtime services are set in the `overrides.yaml` file.

## Signature / Usage

### Scale one environment component with a patch

Create environment variables for the command:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export ENV_NAME=my-environment-name
export ENV_RELEASE_NAME="${ENV_NAME}" # the Helm release name for the environment
export APIGEE_NAMESPACE=apigee  #the namespace where Apigee is deployed
export COMPONENT=runtime #can be udca or synchronizer
export MAX_REPLICAS=2
export MIN_REPLICAS=1
```

Apply the patch (assumes `kubectl` is in your `PATH`):

Adapted (not in the official docs): the selector used `$ENV`, which the previous step never defines; it now uses `$ENV_NAME`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl patch apigeeenvironment -n "${APIGEE_NAMESPACE}" \
  "$(kubectl get apigeeenvironments -n "${APIGEE_NAMESPACE}" -o jsonpath='{.items[?(@.spec.name == "'"${ENV_NAME}"'" )]..metadata.name}')" \
  --patch "$(echo -e "spec:\n  components:\n    $COMPONENT:\n      autoScaler:\n        maxReplicas: $MAX_REPLICAS\n        minReplicas: $MIN_REPLICAS")" \
  --type merge
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl get hpa -n "${APIGEE_NAMESPACE}"
```

### Environment-based scaling in `overrides.yaml`

Adapted (not in the official docs): the environment name placeholder had a stray `>` (`ENV_NAME>`); it is now `ENV_NAME`.

```yaml
envs:
  # Apigee environment name
  - name: ENV_NAME
    components:
    # Environment-specific scaling override
    # Otherwise, uses scaling defined at the respective root component
     runtime:
      replicaCountMin: 2
      replicaCountMax: 20
```

### Metrics-based scaling for `apigee-runtime`

```yaml
runtime:
  # the following parameters configure metrics-based scaling
  hpaMetrics:
    serverMainTaskWaitTime: 400M # (range: 300M to 450M)
    serverNioTaskWaitTime: 400M # (range: 300M to 450M)
    targetCPUUtilizationPercentage: 75
  hpaBehavior:
    scaleDown:
      percent:
        periodSeconds: 60 # (range: 30 - 180)
        value: 20 # (range: 5 - 50)
      pods:
        periodSeconds: 60 # (range: 30 - 180)
        value: 2 # (range: 1 - 15)
      selectPolicy: Min
      stabilizationWindowSeconds: 120 # (range: 60 - 300)
    scaleUp:
      percent:
        periodSeconds: 60 # (range: 30 - 120)
        value: 20 # (range: 5 - 100)
      pods:
        periodSeconds: 60 # (range: 30 - 120)
        value: 4 # (range: 2 - 15)
      selectPolicy: Max
      stabilizationWindowSeconds: 30 # (range:  30 - 120)
```

Apply these settings by updating the chart for each environment. Run the `helm` commands on this page from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart paths are relative:

Adapted (not in the official docs): the chart directory was `apigee-runtime/`, which is not among the hybrid 1.17 charts pulled in the upgrade procedure; the environment chart is `apigee-env/`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing, and the namespace is `"${APIGEE_NAMESPACE}"`, the variable exported in the first step, instead of the placeholder `APIGEE_NAMESPACE`.

```bash
helm upgrade "${ENV_RELEASE_NAME}" apigee-env/ \
  --namespace "${APIGEE_NAMESPACE}" \
  --atomic \
  --set env="${ENV_NAME}" \
  -f overrides.yaml
```

### Enable or disable metrics-based scaling

Adapted (not in the official docs): the namespace is `"${APIGEE_NAMESPACE}"`, the variable exported in the first step, instead of the placeholder `APIGEE_NAMESPACE`.

```bash
helm upgrade telemetry apigee-telemetry/ \
  --namespace "${APIGEE_NAMESPACE}" \
  --atomic \
  -f overrides.yaml
```

### Troubleshoot an HPA that shows `unknown`

Adapted (not in the official docs): `-n "${APIGEE_NAMESPACE}"` is added; the HPAs are in the Apigee namespace (`kubectl get hpa -n "${APIGEE_NAMESPACE}"` above).

```bash
kubectl describe hpa HPA_NAME -n "${APIGEE_NAMESPACE}"
```

## Options / Props

### Scaling by service

| Service | Implemented as | Scaling |
|---------|----------------|---------|
| Cassandra | ApigeeDatastore (CRD) | See Scaling Cassandra in the v1.17 docs. |
| Ingress/LoadBalancer | Deployment | Cloud Service Mesh uses Horizontal Pod Autoscaling (HPAs). |
| Logger | DaemonSet | DaemonSets run a pod replica on all nodes, so they scale when you scale the pods themselves. |
| MART, Apigee Connect, Watcher | ApigeeOrganization (CRD) | Increase `replicaCountMin` (with `replicaCountMax`) for the `mart`, `watcher` and/or `connectAgent` stanzas; an HPA scales them up to `replicaCountMax` when `targetCPUUtilizationPercentage` is exceeded. |
| Runtime, Synchronizer, UDCA | ApigeeEnvironment (CRD) | Increase `replicaCountMin` (with `replicaCountMax`) for the `udca`, `synchronizer` and/or `runtime` stanzas; applies to ALL environments in the overrides file unless you use the advanced options. An HPA scales them up to `replicaCountMax` when `targetCPUUtilizationPercentage` is exceeded. |

### Metrics for metrics-based scaling

| Metric | Measure | Considerations |
|--------|---------|----------------|
| `serverMainTaskWaitTime` | Average wait time (in ms) of the processing queue in runtime instances for proxy requests to process policies. | Measures the impact of complexity in the policies attached to the proxy request flow. |
| `serverNioTaskWaitTime` | Average wait time (in ms) of the processing queue in runtime instances for proxy requests at the http layer. | Measures the impact of the number and payload size of proxy requests and responses. |

### Permitted ranges for `hpaBehavior` and `hpaMetrics`

| Property | Range |
|----------|-------|
| `hpaMetrics.serverMainTaskWaitTime` | 300M to 450M |
| `hpaMetrics.serverNioTaskWaitTime` | 300M to 450M |
| `scaleDown.percent.periodSeconds` / `scaleDown.pods.periodSeconds` | 30 - 180 |
| `scaleDown.percent.value` | 5 - 50 |
| `scaleDown.pods.value` | 1 - 15 |
| `scaleDown.stabilizationWindowSeconds` | 60 - 300 |
| `scaleUp.percent.periodSeconds` / `scaleUp.pods.periodSeconds` | 30 - 120 |
| `scaleUp.percent.value` | 5 - 100 |
| `scaleUp.pods.value` | 2 - 15 |
| `scaleUp.stabilizationWindowSeconds` | 30 - 120 |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/scale-and-autoscale (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the patch selector read `"'$ENV'"` (`$ENV`) although the step before it defines `ENV_NAME`; the helm command read `apigee-runtime/` although the 1.17 charts are `apigee-env/` (and others); the `envs` example read `- name: ENV_NAME>`.
- Metrics-based scaling is enabled by default and is available only for `apigee-runtime` pods (not for other components). Enable or disable it with the `customAutoscaling.enabled` property (`true` or `false`) and apply the change by updating the `apigee-telemetry` chart, as shown above.
- An internal connection between Prometheus and the Prometheus-Adapter on port 6443 must be open to receive metrics data and enable scaling (see Internal connections in the ports page of the v1.17 docs).
- The `hpaBehavior` fields come from Kubernetes scaling policies and are not unique to Apigee hybrid. The value of `periodSeconds` should not go below 30. Increasing the `percent` and `pods` values of a policy makes it more aggressive; decreasing them makes it less aggressive. The source shows one example of each.
- Source inconsistency: the "more aggressive" example text says `scaleDown.pods.value` is increased to 5, but the example YAML sets it to 4; the "less aggressive" text says `scaleUp.stablizationWindowSeconds` is increased to 180, but the example YAML sets `scaleDown.stabilizationWindowSeconds: 180`.
- Advanced scaling: set different options per environment (for example env1 `minReplica` 5 and env2 `minReplica` 2) or per component within an environment (for example `udca` `maxReplica` 5 and `synchronizer` `maxReplica` 2). The patch changes the `autoScaler` of one component of one environment; verify with `kubectl get hpa`.
- Adapted from the official docs: the two `helm upgrade` commands used the placeholder `--namespace APIGEE_NAMESPACE` and `kubectl describe hpa HPA_NAME` had no namespace, although the first step exports `APIGEE_NAMESPACE`; they now use `"${APIGEE_NAMESPACE}"`.
- If the HPA shows `unknown` for metrics values, `kubectl describe hpa HPA_NAME -n "${APIGEE_NAMESPACE}"` shows the CPU target and utilization, which shows that CPU scaling still works without metrics-based scaling.
- Distance: Cassandra scaling and Cloud Service Mesh HPAs have their own pages; Kubernetes HPA semantics are documented by Kubernetes.

## Related

- [configure-dedicated-nodes.md](./configure-dedicated-nodes.md)
- [expand-persistent-volumes.md](./expand-persistent-volumes.md)
