---
source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha
---

# Troubleshoot HA: unintentional node affinity that favors a particular node

When you manually move resources in an HA cluster with cluster commands, an automatic affinity or client preference can be set to favor a particular node. In a Linux Pacemaker HA cluster for SAP HANA or SAP NetWeaver, resources such as the SAP HANA system or SAP NetWeaver central services then run only on one node and do not fail over as expected.

## Signature / Usage

### Issue

- When you trigger an SAP NetWeaver ASCS failover with a Pacemaker command to `move` a resource to a node, the resource does not start and shows the status `stopped`.
- When you issue the `standby` command to one node to force all resources to the other node, the resources do not start.

### Diagnosis

As root on either cluster node (for example after `sudo -i`; the commands on this page are shown without `sudo`), check the Pacemaker logs for a message that a resource cannot run anywhere:

```text
2021-05-24 21:39:58 node_1 pacemaker-schedulerd (native_color) info:
 Resource NW1-ASCS01 cannot run anywhere
```

Display the location constraints:

```bash
cibadmin --query --scope constraints | grep rsc_location
```

Verify them:

- Explicit location constraint: constraints with score `INFINITY` (prefer the node) or `-INFINITY` (avoid the node). There must not be any location constraint with score `INFINITY` or `-INFINITY` other than the fence agents. In all HA clusters, fence agents are defined in a location constraint with score `-INFINITY`, to prevent them from running on the node that is the fencing target.

  ```text
  <rsc_location id="loc-constraint" rsc="NW1-ASCS01" score="INFINITY" node="nw-ha-1"/>
  ```
- Implicit location constraint: when you issue a Pacemaker command to move a resource to a node or ban it from a node, a constraint id with the prefix `cli-ban` or `cli-prefer` is added.

  ```text
  <rsc_location id="cli-prefer-NW1-ASCS01" rsc="NW1-ASCS01" role="Started" node="nw-ha-2" score="INFINITY"/>
  ```

### Solution

Make sure the location constraints are specified as in the deployment guides (SAP HANA scale-up on RHEL: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel#create_the_constraints ; on SLES: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles#configure_pacemaker ; SAP NetWeaver manual configuration on RHEL: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel#configure_the_location_and_ordering_constraints ; on SLES: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles#configure_the_resource_groups_and_location_constraints).

To fix an explicit location constraint, delete it. Replace `RESOURCE_LOCATION_ID` with the location constraint id.

RHEL:

```bash
pcs constraint remove RESOURCE_LOCATION_ID
```

SLES:

```bash
crm configure delete RESOURCE_LOCATION_ID
```

To fix an implicit location constraint, remove all constraints defined on the resource. After each command that moves or bans a resource, run the following. Replace `RESOURCE_NAME` with the name of the resource you are moving.

RHEL:

```bash
pcs resource clear RESOURCE_NAME
```

SLES:

```bash
crm resource clear RESOURCE_NAME
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- These `pcs` / `crm` commands change the constraint configuration of a production SAP HA cluster; test them in a non-production cluster first. The `rsc_location` XML fragments are tagged `text` because they are fragments.
- The Cloud Monitoring policy **Pacemaker: Location constraint detected** points to this section.
- The four linked deployment guides are excluded pages (not collected in this skill); their official URLs are given above. Deployment Manager is covered by the `gcp-iac` skill.

## Related

- [alerting-policies.md](./alerting-policies.md)
- [troubleshoot-ha-node-restart.md](./troubleshoot-ha-node-restart.md)
- [troubleshoot-ha-fence-agent.md](./troubleshoot-ha-fence-agent.md)
