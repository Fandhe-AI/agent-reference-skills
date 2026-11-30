---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/decommission-region
---

# Decommission a region in a multi-region Apigee hybrid deployment

This page applies to Apigee hybrid v1.17. It explains how to decommission a region in a multi-region environment. Warning from the source: "Please ensure there is no live traffic going to the region you plan to delete."

## Signature / Usage

### Select the region to decommission

```bash
kubectl config get-contexts
```

```bash
kubectl config use-context CONTEXT_NAME
```

### Validate the region before deleting

Validate all the pods in the region are in a running or completed state:

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

```bash
helm -n APIGEE_NAMESPACE list
```

```bash
kubectl get pods -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

### Delete the Apigee instance (one component at a time)

```bash
helm -n APIGEE_NAMESPACE delete datastore
```

```bash
helm -n APIGEE_NAMESPACE delete telemetry
```

```bash
helm -n APIGEE_NAMESPACE delete ingress-manager
```

```bash
helm -n APIGEE_NAMESPACE delete redis
```

If the validation listing above shows a `valkey` release (hybrid 1.17.4 and later install the `apigee-valkey` chart under that name), delete it too:

Adapted (not in the official docs): a separate step for the `valkey` release; the source does not list it.

```bash
helm -n APIGEE_NAMESPACE delete valkey
```

```bash
helm -n APIGEE_NAMESPACE delete ORG_NAME
```

Repeat for every environment:

```bash
helm -n APIGEE_NAMESPACE delete ENV_RELEASE_NAME
```

Repeat for every environment group:

```bash
helm -n APIGEE_NAMESPACE delete ENV_GROUP_RELEASE_NAME
```

```bash
helm -n APIGEE_NAMESPACE delete operator
```

The release names for the commands above are the ones shown by `helm -n APIGEE_NAMESPACE list` in the validation step. Check that the deleted releases no longer appear:

```bash
helm list -n APIGEE_NAMESPACE
```

### Verify the region is gone

```bash
kubectl get pods -n APIGEE_NAMESPACE
```

Set the context to a cluster in one of the other existing regions:

Adapted (not in the official docs): the source says "Set the context to other existing regions" in prose only; the command is the same `use-context` as in the first step, with another context.

```bash
kubectl config use-context OTHER_REGION_CONTEXT_NAME
```

There, make sure the Cassandra datacenter is removed from the ring; the output should not show the removed data center details:

```bash
kubectl exec apigee-cassandra-default-0 -n APIGEE_NAMESPACE  -- nodetool -u JMX_USER -pw JMX_PASSWORD status
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `CONTEXT_NAME` | The context name for the cluster and region to decommission. |
| `OTHER_REGION_CONTEXT_NAME` | The context name of a cluster in one of the remaining regions, from `kubectl config get-contexts`. |
| `APIGEE_NAMESPACE` | You can use any namespace; `apigee` is the default. |
| `ENV_RELEASE_NAME` | Name used to keep track of installs and upgrades of the `apigee-env` chart; Helm release names must be unique within your installation. Can be the same as `ENV_NAME` if the environment name is unique. |
| `ENV_GROUP_RELEASE_NAME` | Name used for the `apigee-virtualhost` chart; if an environment and an environment group are both named `dev`, use something like `dev-env-release` and `dev-envgroup-release`. |
| `JMX_USER`, `JMX_PASSWORD` | Cassandra JMX credentials for `nodetool`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/decommission-region (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Destructive: `helm delete` of `datastore` removes the Cassandra datacenter of the region. Try the procedure in a disposable project first; the source gives no backup step.
- The names in the `helm delete` commands are the release names given when the components were installed (for example `helm install datastore apigee-datastore` gives the release name `datastore`); if you used other release names, use them (for example `helm -n APIGEE_NAMESPACE delete my-datastore-region-1`).
- The source's `helm list` and `kubectl get pods` sample outputs show chart versions `1.12.0` and nine Cassandra pods (`apigee-cassandra-default-0` to `-8`) as examples only, not version 1.17 values.
- Adapted from the official docs: the source's `helm delete` commands list `redis` and do not list a `valkey` release, although hybrid 1.17.4 and later install the `apigee-valkey` chart with the release name `valkey` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade); a conditional `helm delete valkey` step is added after `redis`. The source gives no position for it.
- Adapted from the official docs: the `kubectl config use-context OTHER_REGION_CONTEXT_NAME` step before the ring check is added from the source's prose ("Set the context to other existing regions"); the source's `helm list` after the deletes ("You can see a list of release names with the `helm list` command") is shown here as a check that the releases are gone.
- Pass the JMX password to `nodetool` as the source writes it (`-pw JMX_PASSWORD`); the source does not describe how to protect it.
- If the deleted datacenter still appears in the Cassandra `nodetool` output, see "Stale references to deleted secondary region pods in Cassandra cluster" (https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/cassandra/cassandra-pods-not-starting-secondary-region#stale-ref-deleted-region).

## Related

- [decommission-org.md](./decommission-org.md)
- [uninstall.md](./uninstall.md)
