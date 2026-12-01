---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster: resource groups, constraints and cluster connector

Groups the ASCS and ERS resources (SLES; on RHEL the groups were created with the resources), creates the colocation, location and ordering constraints for ENSA1 or ENSA2, disables cluster maintenance mode, and on RHEL configures the Red Hat cluster connector for SAP so `sapstartsrv` communicates with Pacemaker through the HA interface.

## Signature / Usage

### SLES: group the resources

Group the ASCS and ERS resources. Display the names of all defined resources with `crm resource status`. ASCS group:

```console
# crm configure group ASCS_RESOURCE_GROUP ASCS_FILE_SYSTEM_RESOURCE \
  ASCS_HEALTH_CHECK_RESOURCE ASCS_VIP_RESOURCE \
  ASCS_INSTANCE_RESOURCE \
  meta resource-stickiness=3000
```

Simple Mount setup, run this instead:

```console
# crm configure group ASCS_RESOURCE_GROUP ASCS_SAPSTARTSRV_RESOURCE \
  ASCS_HEALTH_CHECK_RESOURCE ASCS_VIP_RESOURCE \
  ASCS_INSTANCE_RESOURCE \
  meta resource-stickiness=3000
```

ERS group:

```console
# crm configure group ERS_RESOURCE_GROUP ERS_FILE_SYSTEM_RESOURCE \
  ERS_HEALTH_CHECK_RESOURCE ERS_VIP_RESOURCE \
  ERS_INSTANCE_RESOURCE
```

Simple Mount setup, run this instead:

```console
# crm configure group ERS_RESOURCE_GROUP ERS_SAPSTARTSRV_RESOURCE \
  ERS_HEALTH_CHECK_RESOURCE ERS_VIP_RESOURCE \
  ERS_INSTANCE_RESOURCE
```

Confirm with `crm configure show type:group`.

### SLES, ENSA1: constraints

Prevent the ASCS resources from running on the same server as the ERS resources:

```console
# crm configure colocation PREVENT_SCS_ERS_COLOC -5000: ERS_RESOURCE_GROUP ASCS_RESOURCE_GROUP
```

Configure ASCS to fail over to the server where ERS is running, as determined by the flag `runsersSID` being equal to `1`:

```console
# crm configure location LOC_SCS_SID_FAILOVER_TO_ERS ASCS_INSTANCE_RESOURCE \
rule 2000: runs_ers_SID eq 1
```

Configure ASCS to start before ERS moves to the other server after a failover:

```console
# crm configure order ORD_SAP_SID_FIRST_START_ASCS \
 Optional: ASCS_INSTANCE_RESOURCE:start \
 ERS_INSTANCE_RESOURCE:stop symmetrical=false
```

Confirm with `crm configure show type:colocation type:location type:order`.

### SLES, ENSA2: constraints

Prevent the ASCS resources from running on the same server as the ERS resources:

```console
# crm configure colocation PREVENT_SCS_ERS_COLOC -5000: ERS_RESOURCE_GROUP ASCS_RESOURCE_GROUP
```

Configure ASCS to start before ERS moves to the other server after a failover:

```console
# crm configure order ORD_SAP_SID_FIRST_START_ASCS \
 Optional: ASCS_INSTANCE_RESOURCE:start \
 ERS_INSTANCE_RESOURCE:stop symmetrical=false
```

Confirm with `crm configure show type:colocation type:order`.

### SLES: disable maintenance mode

After the constraints (ENSA1 or ENSA2) are in place, disable maintenance mode:

```console
# crm configure property maintenance-mode="false"
```

### RHEL, ENSA1: constraints

Constraints define which services start first and which run together on the same host (for example, the IP address must be on the same host as the primary SAP Central Services instance). Prevent ASCS and ERS resources from running on the same server:

```console
# pcs constraint colocation add ERS_RESOURCE_GROUP with \
    ASCS_RESOURCE_GROUP -5000
```

Configure ASCS to fail over to the server where ERS is running, as determined by the flag `runsersSID` being equal to `1`:

Adapted (not in the official docs): the resource name `ASCS_INSTANCE` is changed to `ASCS_INSTANCE_RESOURCE`, the name the resource was created with.

```console
# pcs constraint location ASCS_INSTANCE_RESOURCE \
    rule score=2000 runs_ers_SID eq 1
```

Configure ASCS to start before ERS moves to the other server after a failover:

```console
# pcs constraint order start ASCS_RESOURCE_GROUP then \
    stop ERS_RESOURCE_GROUP symmetrical=false kind=Optional
```

### RHEL, ENSA2: constraints

```console
# pcs constraint colocation add ERS_RESOURCE_GROUP  with \
    ASCS_RESOURCE_GROUP -5000
```

```console
# pcs constraint order start ASCS_RESOURCE_GROUP then \
    stop ERS_RESOURCE_GROUP symmetrical=false kind=Optional
```

### RHEL: check the constraints and disable maintenance mode

```console
# pcs constraint
```

As root from either server, disable cluster maintenance mode:

```console
# pcs property set maintenance-mode="false"
```

### RHEL: configure the Red Hat cluster connector for SAP

On each host in the cluster, configure `sapstartsrv` to communicate with the Pacemaker cluster software through the HA interface.

1. Add the SAP administrative user to the `haclient` group:

   ```bash
   usermod -a -G haclient SID_LCadm
   ```

2. Add these lines to the end of each SAP instance profile (the source says the profiles are in the `/sapmnt/SID/profiles` directory):

   ```text
   service/halib = $(DIR_CT_RUN)/saphascriptco.so
   service/halib_cluster_connector = /usr/bin/sap_cluster_connector
   ```

3. If the ASCS and ERS instance resources are currently running in the cluster, disable them:

   ```bash
   pcs resource disable ERS_INSTANCE_RESOURCE
   pcs resource disable ASCS_INSTANCE_RESOURCE
   ```

4. Stop the services on the ASCS host:

   Adapted (not in the official docs): the source runs `sapcontrol` directly in the root shell used for `pcs`; it is run here as the `SID_LCadm` user with `su`, as the other pages of this guide do.

   ```bash
   su - SID_LCadm -c "sapcontrol -nr ASCS_INSTANCE_NUMBER -function StopService"
   ```

5. Stop the services on the ERS host:

   Adapted (not in the official docs): as in step 4, run as `SID_LCadm`.

   ```bash
   su - SID_LCadm -c "sapcontrol -nr ERS_INSTANCE_NUMBER -function StopService"
   ```

6. Enable the resources:

   ```bash
   pcs resource enable ERS_INSTANCE_RESOURCE
   pcs resource enable ASCS_INSTANCE_RESOURCE
   ```

7. Repeat the preceding steps on each host in the cluster.

## Options / Props

| Placeholder | Meaning in the source |
| --- | --- |
| `ASCS_RESOURCE_GROUP` | Unique group name for the ASCS resources, for example `nw1_ASCS00_group` (convention such as `SID_LC_ASCSINSTANCE_NUMBER_group`). On RHEL it must be the existing group that holds the ASCS VIP, health check and file system (see `pcs status`). |
| `ERS_RESOURCE_GROUP` | Unique group name for the ERS resources, for example `nw1_ERS10_group`. On RHEL, likewise the existing ERS group. |
| `*_FILE_SYSTEM_RESOURCE` | Resource defined earlier for the ASCS / ERS file system. Not applicable with Simple Mount. |
| `*_SAPSTARTSRV_RESOURCE` | Resource defined earlier for the ASCS / ERS `sapstartsrv`. Only with Simple Mount. |
| `*_HEALTH_CHECK_RESOURCE`, `*_VIP_RESOURCE`, `*_INSTANCE_RESOURCE` | Resources defined earlier for the health check, VIP and instance. |

## Notes

- Corrected from the official docs (RHEL ENSA1): the source's location constraint command names the resource `ASCS_INSTANCE`, while the resource was created as `ASCS_INSTANCE_RESOURCE`; the block uses the created name.
- Adapted from the official docs: steps 4 and 5 of the resource-disable procedure run `sapcontrol` without a user in the source; they now use `su - SID_LCadm -c "sapcontrol ..."` like `netweaver-ha-config-tf-sap-services.md` and `netweaver-ha-config-tf-install-ascs-ers.md`, so the call runs as the SAP administration user and not as root.
- Source inconsistency: the cluster connector step names the profile directory `/sapmnt/SID/profiles`, while other steps of the same guide use `/sapmnt/SID/profile`.
- In prose the source writes the flag as `runsersSID` and in the commands as `runs_ers_SID`; use the command form.
- The source's example `pcs constraint` output uses group and resource names (`ascs-group`, `ers-group`, `ascs-aha-instance`) from a different example cluster and is omitted.
- For more information from Red Hat, see How to configure SAP `halib` for `SAPInstance` resources on RHEL 7 and 8 (https://access.redhat.com/solutions/3606101). The sapstartsrv, group and constraint commands change a running cluster and SAP instances: they run against a production SAP system if one exists; test them in a non-production cluster first.
- RHEL guide: the database and application servers are installed on hosts outside the cluster (recommended for lower complexity, lower multi-server failure risk and per-server machine sizing); that installation is not covered. Database guides: SAP HANA, SAP ASE, SAP MaxDB and IBM Db2 for SAP on Google Cloud (https://docs.cloud.google.com/sap/docs/sap-hana-guides, https://docs.cloud.google.com/sap/docs/sap-ase-guides, https://docs.cloud.google.com/sap/docs/sap-maxdb-guides, https://docs.cloud.google.com/sap/docs/sap-ibm-db2-guides).
- SLES creates groups with `crm configure group` and uses `sap-suse-cluster-connector` (SAP services page); RHEL creates groups with `pcs resource create ... --group` and uses the Red Hat cluster connector (this page).
- The `# ` prefixes are the source's root shell prompts.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-cluster-resources.md](./netweaver-ha-config-tf-cluster-resources.md)
- [netweaver-ha-config-tf-validate-test.md](./netweaver-ha-config-tf-validate-test.md)
