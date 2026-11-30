---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/autoscaling
---

# Autoscaling Kf apps (Kf 2.11)

Kf Apps can be automatically scaled based on CPU usage. You configure autoscaling limits for an App and the target CPU usage for each App instance, and Kf scales the App up and down in response to demand. By default autoscaling is disabled. This page merges the how-to with the autoscaling concepts page.

## Signature / Usage

### View Apps

If autoscaling is enabled for an App, `Instances` in `kf apps` includes the autoscaling status. In this output autoscaling is enabled for `app1` with `min-instances` 4 and `max-instances` 5, and disabled for `app2`.

```text
$ kf apps

Name   Instances              Memory  Disk  CPU
app1   4 (autoscaled 4 to 5)  256Mi   1Gi   100m
app2   1                      256Mi   1Gi   100m
```

### Update autoscaling limits

```bash
kf update-autoscaling-limits app-name min-instances max-instances
```

### Create an autoscaling rule

```bash
kf create-autoscaling-rule app-name CPU min-threshold max-threshold
```

### Delete autoscaling rules

Deletes all autoscaling rules. Kf only supports one autoscaling rule.

```bash
kf delete-autoscaling-rules app-name
```

### Enable and disable autoscaling

When autoscaling is disabled, the configuration (limits and rules) is preserved.

```bash
kf enable-autoscaling app-name
kf disable-autoscaling app-name
```

## Options / Props

| Concept | Behavior |
|---|---|
| Implementation | Kf uses the Kubernetes Horizontal Pod Autoscaler (HPA). When autoscaling is enabled, the Kf controller creates an HPA object from the limits and rules on the App and binds it to the App object. |
| Replica control | The number of Pods is controlled by the underlying Deployment's `replica` field; the target is set through the App's `replicas` field. |
| Metrics | Kf uses HPA v1, which only supports CPU as the target metric. |
| HPA lifetime | The HPA object is deleted if autoscaling is disabled or the App is deleted. |
| Decision loop | The HPA controller periodically queries utilization from the resource metrics API for each Pod, computes it as a percentage of the equivalent resource request, and calculates desired replicas from the ratio of current to desired percentage. |

## Notes

- Manual scaling with `kf scale` is disabled while autoscaling is enabled, to avoid conflicting targets.
- Kf supports only one autoscaling rule per App.
- The concepts page links the [Kubernetes documentation](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/#algorithm-details) for the HPA algorithm details.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/autoscaling (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/autoscaling (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). This twin has no code and is merged here.

## Related

- [manifest.md](./manifest.md)
- [run-task.md](./run-task.md)
