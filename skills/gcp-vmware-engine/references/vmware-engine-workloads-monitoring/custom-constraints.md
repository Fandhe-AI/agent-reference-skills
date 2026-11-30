---
source: https://docs.cloud.google.com/vmware-engine/docs/custom-constraints
---

# Use custom organization policies

Use Organization Policy custom constraints to restrict specific operations on VMware Engine resources. A custom constraint is a YAML file of resources, methods, CEL conditions and actions; you set it up, then enforce it with an organization policy at organization, folder or project level (inherited by descendants by default).

## Signature / Usage

### Define a custom constraint

Adapted (not in the official docs): `resourceTypes: RESOURCE_NAME` is written as a one-element list (`resourceTypes` is an array in the Organization Policy v2 API).

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/CONSTRAINT_NAME
resourceTypes:
- RESOURCE_NAME
methodTypes:
  - CREATE
  - UPDATE 
condition: "CONDITION"
actionType: ACTION
displayName: DISPLAY_NAME
description: DESCRIPTION
```

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```

### Enforce it

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true

dryRunSpec:
  rules:
  - enforce: true
```

Dry-run first, then set the live policy (each takes up to 15 minutes to take effect):

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```

### Example: restrict the management CIDR of new private clouds

Save as `constraint-mgmt-cidr.yaml`:

Adapted (not in the official docs): the condition reads `resource.networkConfig.managementCidr` instead of `resource.managementCidr`.

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/custom.privateCloudManagementCidr
resourceTypes:
- vmwareengine.googleapis.com/PrivateCloud
methodTypes:
- CREATE
condition: "!resource.networkConfig.managementCidr.startsWith('192.168.0.0')"
actionType: DENY
displayName: Restrict private cloud management CIDR
description: Private clouds must have a management CIDR range starting with 192.168.0.0.
```

```bash
gcloud org-policies set-custom-constraint constraint-mgmt-cidr.yaml
```

A CIDR that violates the policy (fails with a custom organization policy violation):

Adapted (not in the official docs): `--location=us-west1-b` and `type=standard-128` are replaced with `--location=us-central1-a` and `type=standard-72` (see Notes).

```bash
gcloud vmware private-clouds create testpc \
    --location=us-central1-a \
    --cluster=mycluster \
    --node-type-config=type=standard-72,count=3 \
    --management-range="10.0.0.0/24" \
    --vmware-engine-network=default \
    --project=PROJECT_ID
```

A conforming CIDR (succeeds):

Adapted (not in the official docs): `--location=us-west1-b` and `type=standard-128` are replaced with `--location=us-central1-a` and `type=standard-72` (see Notes).

```bash
gcloud vmware private-clouds create testpc \
    --location=us-central1-a \
    --cluster=mycluster \
    --node-type-config=type=standard-72,count=3 \
    --management-range="192.168.0.0/24" \
    --vmware-engine-network=default \
    --project=PROJECT_ID
```

## Options / Props

### Constraint fields and limits

| Field | Rule |
|-------|------|
| `ORGANIZATION_ID` | Your organization ID, such as `123456789` |
| `CONSTRAINT_NAME` | Letters (upper and lower case) or numbers, for example `custom.privateCloudManagementCidr`; up to 70 characters not counting the `custom.` prefix |
| `RESOURCE_NAME` | Fully qualified resource, for example `vmwareengine.googleapis.com/PrivateCloud`; most resource types support up to 20 custom constraints, further creation fails |
| `methodTypes` | `CREATE`, or both `CREATE` and `UPDATE`; an `UPDATE` constraint blocks changes to a violating resource unless the change resolves the violation |
| `condition` | CEL condition, up to 1,500 characters |
| `actionType` | `ALLOW` (permit only when the condition is true, everything else blocked) or `DENY` (block when the condition is true) |
| `displayName` | Up to 200 characters |
| `description` | Up to 2000 characters; used as the error message on violation |

### Supported VMware Engine resources and fields

| Resource | Field |
|---|---|
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].consumedMemoryThresholds.scaleIn` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].consumedMemoryThresholds.scaleOut` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].cpuThresholds.scaleIn` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].cpuThresholds.scaleOut` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].grantedMemoryThresholds.scaleIn` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].grantedMemoryThresholds.scaleOut` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].maxNodeCount` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].minNodeCount` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].nodeTypeId` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].scaleOutSize` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].storageThresholds.scaleIn` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.autoscalingPolicies[*].storageThresholds.scaleOut` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.coolDownPeriod` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.maxClusterNodeCount` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.minClusterNodeCount` |
| vmwareengine.googleapis.com/Cluster | `resource.autoscalingSettings.scheduleId` |
| vmwareengine.googleapis.com/Cluster | `resource.disableNodeAdditionDuringUpgrade` |
| vmwareengine.googleapis.com/Cluster | `resource.nodeTypeConfigs[*].customCoreCount` |
| vmwareengine.googleapis.com/Cluster | `resource.nodeTypeConfigs[*].nodeCount` |
| vmwareengine.googleapis.com/Cluster | `resource.placementGroup` |
| vmwareengine.googleapis.com/Cluster | `resource.stretchedClusterConfig.preferredLocation` |
| vmwareengine.googleapis.com/Cluster | `resource.stretchedClusterConfig.preferredLocationPlacementGroup` |
| vmwareengine.googleapis.com/Cluster | `resource.stretchedClusterConfig.secondaryLocation` |
| vmwareengine.googleapis.com/Cluster | `resource.stretchedClusterConfig.secondaryLocationPlacementGroup` |
| vmwareengine.googleapis.com/Cluster | `resource.vsanType` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.action` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.description` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.destinationIpRanges.externalAddress` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.destinationIpRanges.ipAddress` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.destinationIpRanges.ipAddressRange` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.destinationPorts` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.ipProtocol` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.priority` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.sourceIpRanges.externalAddress` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.sourceIpRanges.ipAddress` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.sourceIpRanges.ipAddressRange` |
| vmwareengine.googleapis.com/ExternalAccessRule | `resource.sourcePorts` |
| vmwareengine.googleapis.com/ExternalAddress | `resource.description` |
| vmwareengine.googleapis.com/ExternalAddress | `resource.internalIp` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.description` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.exchangeSubnetRoutes` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.exportCustomRoutes` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.exportCustomRoutesWithPublicIp` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.importCustomRoutes` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.importCustomRoutesWithPublicIp` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.peerMtu` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.peerNetwork` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.peerNetworkType` |
| vmwareengine.googleapis.com/NetworkPeering | `resource.vmwareEngineNetwork` |
| vmwareengine.googleapis.com/NetworkPolicy | `resource.description` |
| vmwareengine.googleapis.com/NetworkPolicy | `resource.edgeServicesCidr` |
| vmwareengine.googleapis.com/NetworkPolicy | `resource.externalIp.enabled` |
| vmwareengine.googleapis.com/NetworkPolicy | `resource.internetAccess.enabled` |
| vmwareengine.googleapis.com/NetworkPolicy | `resource.vmwareEngineNetwork` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.description` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.dnsProfile` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.encryptionConfig.cryptoKeyName` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.encryptionConfig.type` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].consumedMemoryThresholds.scaleIn` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].consumedMemoryThresholds.scaleOut` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].cpuThresholds.scaleIn` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].cpuThresholds.scaleOut` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].grantedMemoryThresholds.scaleIn` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].grantedMemoryThresholds.scaleOut` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].maxNodeCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].minNodeCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].nodeTypeId` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].scaleOutSize` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].storageThresholds.scaleIn` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.autoscalingPolicies[*].storageThresholds.scaleOut` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.coolDownPeriod` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.maxClusterNodeCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.minClusterNodeCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.autoscalingSettings.scheduleId` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.clusterId` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.nodeTypeConfigs[*].customCoreCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.nodeTypeConfigs[*].nodeCount` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.placementGroup` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.stretchedClusterConfig.preferredLocation` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.stretchedClusterConfig.preferredLocationPlacementGroup` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.stretchedClusterConfig.secondaryLocation` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.stretchedClusterConfig.secondaryLocationPlacementGroup` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.managementCluster.vsanType` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.managementCidr` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.nsxEdgeConfig.count` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.nsxEdgeConfig.haMode` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.nsxEdgeConfig.size` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.description` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.dhcpAddressRanges.firstAddress` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.dhcpAddressRanges.lastAddress` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.gatewayId` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.gatewayIp` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.serviceSubnets.ipCidrRange` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.networkConfig.vmwareEngineNetwork` |
| vmwareengine.googleapis.com/PrivateCloud | `resource.type` |
| vmwareengine.googleapis.com/PrivateConnection | `resource.description` |
| vmwareengine.googleapis.com/PrivateConnection | `resource.routingMode` |
| vmwareengine.googleapis.com/PrivateConnection | `resource.serviceNetwork` |
| vmwareengine.googleapis.com/PrivateConnection | `resource.type` |
| vmwareengine.googleapis.com/PrivateConnection | `resource.vmwareEngineNetwork` |
| vmwareengine.googleapis.com/VmwareEngineNetwork | `resource.description` |
| vmwareengine.googleapis.com/VmwareEngineNetwork | `resource.type` |

## Notes

- Required role: Organization Policy Administrator (`roles/orgpolicy.policyAdmin`) on the organization resource. It is an administrator role; grant it narrowly.
- Do not put PII or sensitive data in the display name, constraint ID or description: they can be exposed in error messages.
- The ALLOW action blocks every case except the one explicitly listed in the condition.
- The example test creates a private cloud, which is billed while it runs; try it in a disposable project first. The twin's second command (conforming CIDR) creates a real private cloud and the first is expected to fail.
- The source's policy YAML (`dryRunSpec` and `spec` in one file) is shown as written; the twin says dry-run mode is applied with `--update-mask=dryRunSpec` and the live policy with `--update-mask=spec`.
- The source also shows the Console steps for creating and enforcing the constraint, policy simulation and tag-conditional rules.
- Not verified: some fields in the supported-fields table are not in the VMware Engine v1 Discovery document (revision 20261012): `Cluster` has no `disableNodeAdditionDuringUpgrade` or `vsanType`; `AutoscalingSettings` has no `scheduleId`; `AutoscalingPolicy` has no `minNodeCount` or `maxNodeCount`; `ManagementCluster` has no `autoscalingSettings` or `vsanType`; `PrivateCloud` has no `dnsProfile`; and `NetworkConfig` has no `nsxEdgeConfig` or `serviceSubnets`. The table is kept as the source writes it; check that a field exists on the resource before you write a condition on it.
- Adapted from the official docs: the constraint template wrote `resourceTypes: RESOURCE_NAME` (a string); `GoogleCloudOrgpolicyV2CustomConstraint.resourceTypes` is an array in the Organization Policy v2 Discovery document, and the source's own example writes it as a list.
- Corrected from the official docs: the example condition was `"!resource.managementCidr.startsWith('192.168.0.0')"`. `PrivateCloud` has no `managementCidr` field in the Discovery document (`vmwareengine` v1); the management CIDR is `PrivateCloud.networkConfig.managementCidr` (`NetworkConfig.managementCidr`: "Management CIDR used by VMware management appliances."), and the supported-fields table above lists `resource.networkConfig.managementCidr`.
- Adapted from the official docs: the test commands used `--location=us-west1-b` and `--node-type-config=type=standard-128,count=3`. `us-west1` is not in the region table of the node types page (`node-types.md` in the vmware-engine-overview-concepts category), and `standard-128` is not a node type ID given there or in the Discovery document (`NodeType.nodeTypeId`: "For example: standard-72"; `NodeType.displayName`: "For example: ve1-standard-72"). The examples use the zone `us-central1-a` (ve1 and ve2 node types) and `standard-72`, the ID used by the gcloud 593.0.0 help examples. Check the node types available in your zone with `gcloud vmware node-types list --location=ZONE`.
- Organization policy in general and IAM are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/custom-constraints (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-compute.md](./best-practices-compute.md)
