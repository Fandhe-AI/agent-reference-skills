---
source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf
---

# SAP NetWeaver HA cluster: configure the ASCS and ERS cluster resources

Creates the `SAPInstance` cluster resources for the ASCS and ERS instances (ENSA1 or ENSA2) while the cluster is in maintenance mode. SLES uses `crm configure`; RHEL uses `pcs resource create`. On SLES, a Simple Mount setup also needs `sapstartsrv` cluster resources first.

## Signature / Usage

### Put the cluster in maintenance mode

As root from either server.

SLES:

```console
# crm configure property maintenance-mode="true"
```

RHEL:

```console
# pcs property set maintenance-mode="true"
```

Confirm with `crm status` (SLES) or `pcs status` (RHEL). On SLES, in maintenance mode the status includes `*** Resource management is DISABLED ***` and "The cluster will not attempt to start, stop or recover services".

### SLES: create the `sapstartsrv` resources (Simple Mount only)

If you are not using a Simple Mount setup, skip this. For ASCS, create a configuration file named `sapstartsrv_scs.txt`:

```text
primitive rsc_SAPStartSrv_SID_ASCSINSTANCENUMBER ocf:suse:SAPStartSrv \
params InstanceName=SID_ASCSINSTANCE_NUMBER_ASCS_VIRTUAL_HOSTNAME
```

Load it:

```console
# crm configure load update sapstartsrv_scs.txt
```

For ERS, create `sapstartsrv_ers.txt`:

```text
primitive rsc_SAPStartSrv_SID_ERSINSTANCENUMBER ocf:suse:SAPStartSrv \
params InstanceName=SID_ERSINSTANCE_NUMBER_ERS_VIRTUAL_HOSTNAME
```

Load it:

```console
# crm configure load update sapstartsrv_ers.txt
```

### SLES, ENSA1: create the SAPInstance resources

The `InstanceName` value is the name of the instance profile that SWPM generated when you installed ASCS. ASCS resource:

```console
# crm configure primitive ASCS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ASCS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
     START_PROFILE="/PATH_TO_PROFILE/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false \
  meta resource-stickiness=5000 failure-timeout=60 \
     migration-threshold=1 priority=10
```

Simple Mount setup, run this instead:

```console
# crm configure primitive ASCS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ASCS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
     START_PROFILE="/PATH_TO_PROFILE/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false MINIMAL_PROBE=true \
  meta resource-stickiness=5000 failure-timeout=60 \
     migration-threshold=1 priority=10
```

ERS resource (the parameter `IS_ERS=true` tells Pacemaker to set the `runsersSID` flag to `1` on the node where ERS is active):

```console
# crm configure primitive ERS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ERS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME  \
     START_PROFILE="/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false IS_ERS=true \
  meta priority=1000
```

Simple Mount setup, run this instead:

```console
# crm configure primitive ERS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ERS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME  \
     START_PROFILE="/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false MINIMAL_PROBE=true IS_ERS=true \
  meta priority=1000
```

Confirm the configuration of both ENSA1 and ENSA2 resources with `crm configure show ASCS_INSTANCE_RESOURCE ERS_INSTANCE_RESOURCE`.

### SLES, ENSA2: create the SAPInstance resources

ASCS resource:

```console
# crm configure primitive ASCS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ASCS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
     START_PROFILE="/PATH_TO_PROFILE/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false \
  meta resource-stickiness=5000 failure-timeout=60
```

Simple Mount setup, run this instead:

```console
# crm configure primitive ASCS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ASCS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
     START_PROFILE="/PATH_TO_PROFILE/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false MINIMAL_PROBE=true \
  meta resource-stickiness=5000 failure-timeout=60
```

ERS resource:

```console
# crm configure primitive ERS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ERS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME  \
     START_PROFILE="/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false IS_ERS=true
```

Simple Mount setup, run this instead:

```console
# crm configure primitive ERS_INSTANCE_RESOURCE SAPInstance \
  operations \$id=ERS_INSTANCE_RSC_OPERATIONS_NAME \
  op monitor interval=11 timeout=60 on-fail=restart \
  params InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME  \
     START_PROFILE="/PATH_TO_PROFILE/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME" \
     AUTOMATIC_RECOVER=false IS_ERS=true MINIMAL_PROBE=true \
     meta priority=1000
```

### RHEL, ENSA1: create the SAPInstance resources

Before you run the RHEL commands below, set the two group placeholders (`pcs status` lists the groups). `ASCS_RESOURCE_GROUP` and `ERS_RESOURCE_GROUP` must be the names of the existing groups that already hold the VIP, health check and file system resources of the ASCS and of the ERS (the source's example status shows groups `nw8_ascs00_group` and `nw8_ers10_group`). A new group name would put the instance resource in a separate group. The source does not define them earlier in the RHEL guide.

ASCS resource, then set the group's stickiness:

```console
# pcs resource create ASCS_INSTANCE_RESOURCE SAPInstance \
    InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
    START_PROFILE=/sapmnt/SID/profile/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
    AUTOMATIC_RECOVER=false meta resource-stickiness=5000 migration-threshold=1 \
    failure-timeout=60  --group ASCS_RESOURCE_GROUP \
    op monitor interval=20 on-fail=restart timeout=60 \
    op start interval=0 timeout=600 \
    op stop interval=0 timeout=600
```

```console
# pcs resource meta ASCS_RESOURCE_GROUP resource-stickiness=3000
```

ERS resource (`IS_ERS=true` tells Pacemaker to set the `runsersSID` flag to `1` on the node where ERS is active):

```console
# pcs resource create ERS_INSTANCE_RESOURCE SAPInstance \
    InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME \
    START_PROFILE=/sapmnt/SID/profile/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME \
    AUTOMATIC_RECOVER=false IS_ERS=true --group ERS_RESOURCE_GROUP \
    op monitor interval=20 on-fail=restart timeout=60 \
    op start interval=0 timeout=600 \
    op stop interval=0 timeout=600
```

### RHEL, ENSA2: create the SAPInstance resources

ASCS resource, then set the group's stickiness:

```console
# pcs resource create ASCS_INSTANCE_RESOURCE SAPInstance \
    InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
    START_PROFILE=/sapmnt/SID/profile/SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME \
    AUTOMATIC_RECOVER=false meta resource-stickiness=5000 \
    --group ASCS_RESOURCE_GROUP \
    op monitor interval=20 on-fail=restart timeout=60 \
    op start interval=0 timeout=600 \
    op stop interval=0 timeout=600
```

```console
# pcs resource meta ASCS_RESOURCE_GROUP resource-stickiness=3000
```

ERS resource:

```console
# pcs resource create ERS_INSTANCE_RESOURCE SAPInstance \
    InstanceName=SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME \
    START_PROFILE=/sapmnt/SID/profile/SID_ERSERS_INSTANCE_NUMBER_ERS_VIRTUAL_HOST_NAME \
    AUTOMATIC_RECOVER=false IS_ERS=true --group ERS_RESOURCE_GROUP \
    op monitor interval=20 on-fail=restart timeout=60 \
    op start interval=0 timeout=600 \
    op stop interval=0 timeout=600
```

## Notes

- SLES only: if you use a Google Cloud NetApp Volumes volume for shared NFS storage, adjust the Pacemaker `interval` and `timeout` monitor settings of the `SAPInstance` resources to accommodate potential I/O pauses during NetApp Volumes maintenance events: the monitor interval must align with the filesystem resource monitor interval, and the timeout must be larger than the filesystem timeout. See NetApp Volumes maintenance events (https://docs.cloud.google.com/netapp/volumes/docs/plan-and-prepare/application-resilience#maintenance_event-related_application_disruptions) and Recommended timeout and interval values (https://docs.cloud.google.com/netapp/volumes/docs/plan-and-prepare/application-resilience#use_cluster_software_applications_to_automate_failovers).
- Maintenance mode and `crm configure` / `pcs resource` changes alter a running cluster. They run against a production SAP system if one exists; test them in a non-production cluster first.
- The SLES ENSA2 Simple Mount ERS command is kept verbatim, including its indented `meta priority=1000` continuation line. The ENSA2 variants differ: the ENSA2 ERS command without Simple Mount has no `meta priority=1000`, while the Simple Mount one has it (the ENSA1 ERS commands both have it).
- Source inconsistency (SLES Simple Mount `sapstartsrv`): the source writes `InstanceName=SID_ASCSINSTANCE_NUMBER_ASCS_VIRTUAL_HOSTNAME` there and `InstanceName=SID_ASCSASCS_INSTANCE_NUMBER_ASCS_VIRTUAL_HOST_NAME` in the `SAPInstance` commands. Both are the same instance profile name, SID + `ASCS` + instance number + virtual host name (ERS likewise). The `ASCS_SAPSTARTSRV_RESOURCE` / `ERS_SAPSTARTSRV_RESOURCE` placeholders on the constraints page are the `rsc_SAPStartSrv_...` primitives created above.
- `PATH_TO_PROFILE` is not defined in the source's SLES commands; the profile files are in the directory used on the SAP services page (`/sapmnt/SID/profile` or `/usr/sap/SID/SYS/profile`), and the RHEL commands use `/sapmnt/SID/profile`.
- RHEL: the source's twin status examples name the groups differently from the commands (`nw8_ascs00_group` versus `ASCS_RESOURCE_GROUP`); use the actual group names from `pcs status`.
- The source's example `crm configure show` outputs are omitted: the source's SLES ENSA2 sample outputs differ from the commands above (for example a sample ERS primitive ends with `IS_ERS=true \` and no `meta` line, and the Simple Mount ENSA2 ASCS sample includes `migration-threshold=1 priority=10`).
- The `# ` prefixes are the source's root shell prompts.
- Resource group commands and constraints continue on the next page.
- Not collected: the Deployment Manager based guides https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles and https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel; the shared-storage (NFS / Filestore) setup steps are only there.
- Google Cloud NetApp Volumes itself is covered by the `gcp-storage` skill.
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-sles-tf (SLES, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/netweaver-ha-config-rhel-tf (RHEL, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [netweaver-ha-config-tf-sap-services.md](./netweaver-ha-config-tf-sap-services.md)
- [netweaver-ha-config-tf-cluster-constraints.md](./netweaver-ha-config-tf-cluster-constraints.md)
