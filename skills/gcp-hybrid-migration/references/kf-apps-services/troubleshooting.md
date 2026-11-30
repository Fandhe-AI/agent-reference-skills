---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/support/troubleshooting
---

# Troubleshooting Kf (Kf 2.11)

Steps to troubleshoot issues when running Kf: an install-time config error and problems with Kf Kubernetes objects that do not reconcile or do not delete.

## Signature / Usage

### Error from server (Bad Request): Invalid character

If you see this error when setting config defaults, the value of the `${DOMAIN}` env var used in the command likely includes an escaped `$`. Use single quotes to define a domain with a space name or other substitution:

```text
Error from server (BadRequest): invalid character '$' in string escape code
```

### Errors with Kf Kubernetes objects

Find the Kubernetes resource type by listing all Kf resources:

```bash
kubectl api-resources --api-group=kf.dev
```

```text
NAME                      SHORTNAMES   APIGROUP   NAMESPACED   KIND
apps                                   kf.dev     true         App
builds                                 kf.dev     true         Build
clusterservicebrokers                  kf.dev     false        ClusterServiceBroker
routes                                 kf.dev     true         Route
servicebrokers                         kf.dev     true         ServiceBroker
serviceinstancebindings                kf.dev     true         ServiceInstanceBinding
serviceinstances                       kf.dev     true         ServiceInstance
spaces                                 kf.dev     false        Space
```

Get the instance of the resource (omit `-n` if the object isn't in a namespace):

```bash
kubectl get api-resource-name.kf.dev object-name -n space-name -o yaml
```

For example:

```text
kubectl get apps.kf.dev my-app -n my-space -o yaml
```

### Object isn't reconciling

1. Check `metadata.generation`, incremented on each update. An extremely high number likely means two Kubernetes controllers are fighting over the object; check whether policies in your cluster change it from the desired state.
2. Check whether the namespace the object belongs to is deleting; if so the object may not be reconciled.
3. Check that `status.observedGeneration` exists. If not, the controller might not have run against the object yet; validate the cluster and controllers with `kf doctor`.
4. Check that `metadata.generation` matches `status.observedGeneration`; if not, validate with `kf doctor`.
5. Check `status.conditions` for the error reasons below.

### Object isn't deleting

1. Check that `metadata.deletionTimestamp` was set; if not, the requested deletion didn't work.
2. Check that `metadata.deletionTimestamp` is in the past; if it is in the future the object may not delete.
3. Check for a `metadata.finalizers` list. Finalizers must be removed before deletion; to force deletion without waiting, edit the object to remove them.
4. Child objects may prevent deletion; have an administrator check all objects in the namespace and cluster for one that must be deleted first.

## Options / Props

### Common `status.conditions` error reasons

| Reason | Meaning |
|---|---|
| `NotOwned` | Another resource in the cluster or namespace exists with the name this object tries to create. Read the message for the duplicate name and rename the conflicting resource or the Kf object. |
| `TemplateError` | Misconfiguration in the Kf resource spec or Kf configuration causes the child resource to be reconciled incorrectly. Validate the settings of the Kf object and the Kf space. |
| `CacheOutdated` | The Kf controller isn't receiving updates from Kubernetes fast enough. Check the health of the Kubernetes cluster. |
| `ReconciliationError` | The Kf controller can't create the necessary child resource. Check that the cluster is healthy, Kf is running, and no policy prevents Kf from creating the object named in the message. |

## Notes

- Removing finalizers to force deletion bypasses the cleanup the finalizers perform; try it in a disposable cluster first.
- Related install steps are in the `kf-overview-install` category of this skill.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/support/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring-logging.md](./monitoring-logging.md)
- [../kf-overview-install/install-kf-and-dependencies.md](../kf-overview-install/install-kf-and-dependencies.md)
