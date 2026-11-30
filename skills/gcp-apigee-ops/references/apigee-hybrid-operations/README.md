# Apigee hybrid operations

| Name | Description | Path |
|------|-------------|------|
| Upgrade to 1.17.5: preparation | Prerequisites, Valkey move, charts, CRDs, cert-manager, supported platforms | [upgrade.md](./upgrade.md) |
| Upgrade to 1.17.5: install runtime | Helm upgrade order of the hybrid charts and runtime checks | [upgrade-install-runtime.md](./upgrade-install-runtime.md) |
| Roll back a 1.17 upgrade | Rollback to 1.16 and from 1.17.4 to 1.17.3 | [upgrade-rollback.md](./upgrade-rollback.md) |
| Scale and autoscale | HPA, environment-based and metrics-based scaling | [scale-and-autoscale.md](./scale-and-autoscale.md) |
| Configure dedicated nodes | nodeSelector, node pool names, node labels | [configure-dedicated-nodes.md](./configure-dedicated-nodes.md) |
| Uninstall | Remove the hybrid runtime, operator, CRDs, apigee-ca | [uninstall.md](./uninstall.md) |
| Decommission an org | Delete an org and its Cassandra data | [decommission-org.md](./decommission-org.md) |
| Decommission a region | Remove a region from a multi-region deployment | [decommission-region.md](./decommission-region.md) |
| Expand persistent volumes | Grow Cassandra volumes and the statefulset | [expand-persistent-volumes.md](./expand-persistent-volumes.md) |
| Security patching | Vulnerability management and patch responsibilities | [security-patching.md](./security-patching.md) |
