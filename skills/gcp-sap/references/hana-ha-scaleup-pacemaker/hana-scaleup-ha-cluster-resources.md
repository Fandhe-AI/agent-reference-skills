---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Create the SAPHanaTopology, SAPHana and SAPHanaFilesystem cluster resources

Create the SAP HANA cluster resources: `SAPHanaTopology` (status and configuration of HANA System Replication on the nodes, also checks the SAP host agent), the primary/secondary resource (`SAPHana`, or `SAPHanaController` on SLES for SAP 15 SP6 or later) and, on SLES with `SAPHanaSR-angi`, `SAPHanaFilesystem`. SLES loads definitions from a temporary file with `crm configure load update`; RHEL uses `pcs resource create`. The VIP, health check, constraints and activation are on the VIP page.

## Signature / Usage

### SLES: SAPHanaTopology

On SLES, first complete "SLES: VIP and health-check service" on the VIP and health check page (hana-scaleup-ha-vip-healthcheck.md): it creates the group `g-primary` that the `SAPHana` / `SAPHanaController` colocation below references. Then return to that page for "SLES: confirm replication and activate the cluster".

On the primary compute instance as root, write the definition into a temporary file, replace the variable text (`SID`, `inst_num`), and load it:

```console
# vi /tmp/cluster.tmp
```

SLES for SAP 15 SP5 or earlier:

```text
primitive rsc_SAPHanaTopology_SID_HDBinst_num ocf:suse:SAPHanaTopology \
 operations \$id="rsc_sap2_SID_HDBinst_num-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="SID" InstanceNumber="inst_num"

clone cln_SAPHanaTopology_SID_HDBinst_num rsc_SAPHanaTopology_SID_HDBinst_num \
 meta clone-node-max="1" target-role="Started" interleave="true"
```

SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (identical in the source):

```text
primitive rsc_SAPHanaTopology_SID_HDBinst_num ocf:suse:SAPHanaTopology \
 operations \$id="rsc_sap2_SID_HDBinst_num-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="SID" InstanceNumber="inst_num"

clone cln_SAPHanaTopology_SID_HDBinst_num rsc_SAPHanaTopology_SID_HDBinst_num \
 meta clone-node-max="1" interleave="true"
```

```bash
crm configure load update /tmp/cluster.tmp
```

### SLES: SAPHana or SAPHanaController

Replace the temporary file (`rm /tmp/cluster.tmp`, `vi /tmp/cluster.tmp`), paste the definition and load it with the same `crm configure load update /tmp/cluster.tmp`.

SLES for SAP 15 SP5 or earlier (`SAPHana`).

Adapted (not in the official docs): the official block has no `\` after `PREFER_SITE_TAKEOVER="true"`, so `DUPLICATE_PRIMARY_TIMEOUT` would start a new statement; the continuation was added, as in the SP6 and later variants.

```text
primitive rsc_SAPHana_SID_HDBinst_num ocf:suse:SAPHana \
 operations \$id="rsc_sap_SID_HDBinst_num-operations" \
 op start interval="0" timeout="3600" \
 op stop interval="0" timeout="3600" \
 op promote interval="0" timeout="3600" \
 op demote interval="0" timeout="3600" \
 op monitor interval="60" role="Master" timeout="700" \
 op monitor interval="61" role="Slave" timeout="700" \
 params SID="SID" InstanceNumber="inst_num" PREFER_SITE_TAKEOVER="true" \
 DUPLICATE_PRIMARY_TIMEOUT="7200" AUTOMATED_REGISTER="true"

ms msl_SAPHana_SID_HDBinst_num rsc_SAPHana_SID_HDBinst_num \
 meta notify="true" clone-max="2" clone-node-max="1" \
 target-role="Started" interleave="true"

colocation col_saphana_ip_SID_HDBinst_num 4000: g-primary:Started \
 msl_SAPHana_SID_HDBinst_num:Master
order ord_SAPHana_SID_HDBinst_num Optional: cln_SAPHanaTopology_SID_HDBinst_num \
 msl_SAPHana_SID_HDBinst_num
```

SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (`SAPHanaController`; identical in the source):

```text
primitive rsc_SAPHana_SID_HDBinst_num ocf:suse:SAPHanaController \
 operations \$id="rsc_sap_SID_HDBinst_num-operations" \
 op start interval="0" timeout="3600" \
 op stop interval="0" timeout="3600" \
 op promote interval="0" timeout="3600" \
 op demote interval="0" timeout="3600" \
 op monitor interval="60" role="Promoted" timeout="700" \
 op monitor interval="61" role="Unpromoted" timeout="700" \
 params SID="SID" InstanceNumber="inst_num" PREFER_SITE_TAKEOVER="true" \
 DUPLICATE_PRIMARY_TIMEOUT="7200" AUTOMATED_REGISTER="true" ON_FAIL_ACTION="fence"

clone mst_SAPHana_SID_HDBinst_num rsc_SAPHana_SID_HDBinst_num \
 meta clone-node-max="1" interleave="true" promotable="true"

colocation col_saphana_ip_SID_HDBinst_num 4000: g-primary:Started \
 mst_SAPHana_SID_HDBinst_num:Promoted
order ord_SAPHana_SID_HDBinst_num Optional: cln_SAPHanaTopology_SID_HDBinst_num \
 mst_SAPHana_SID_HDBinst_num
```

### SLES: SAPHanaFilesystem (SAPHanaSR-angi only)

Applies only when you use the `SAPHanaSR-angi` hook; skip it with the `SAPHanaSR` hook. Replace the temporary file, paste, then load it with the same `crm configure load update /tmp/cluster.tmp`:

```text
primitive rsc_SAPHanaFileSystem_SID_HDBinst_num ocf:suse:SAPHanaFilesystem \
  operations \$id="rsc_sap3_SID_HDBinst_num-operations" \
  op monitor interval="10" timeout="600" \
  op start interval="0" timeout="600" \
  op stop interval="0" timeout="300" \
  params SID="SID" InstanceNumber="inst_num"

clone cln_SAPHanaFileSystem_SID_HDBinst_num rsc_SAPHanaFileSystem_SID_HDBinst_num \
  meta clone-node-max="1"  interleave="true"
```

### RHEL: SAPHanaTopology and SAPHana

As root on either host:

```console
# pcs resource create topology_resource_name SAPHanaTopology SID=SID \
   InstanceNumber=inst_num \
   op start timeout=600 \
   op stop timeout=300 \
   op monitor interval=10 timeout=600 \
   clone clone-max=2 clone-node-max=1 interleave=true
```

Check the configuration (append `-clone` to include the clone set): RHEL 8 and later:

```console
# pcs resource config topology_resource_name-clone
```

RHEL 7:

```console
# pcs resource show topology_resource_name-clone
```

SAPHana, RHEL 8 and later:

```console
# pcs resource create sap_hana_resource_name SAPHana SID=SID \
InstanceNumber=inst_num \
PREFER_SITE_TAKEOVER=true DUPLICATE_PRIMARY_TIMEOUT=7200 AUTOMATED_REGISTER=true \
op start timeout=3600 \
op stop timeout=3600 \
op monitor interval=61 role="Slave" timeout=700 \
op monitor interval=59 role="Master" timeout=700 \
op promote timeout=3600 \
op demote timeout=3600 \
promotable meta notify=true clone-max=2 clone-node-max=1 interleave=true
```

RHEL 7:

```console
# pcs resource create sap_hana_resource_name SAPHana SID=SID \
InstanceNumber=inst_num \
PREFER_SITE_TAKEOVER=true DUPLICATE_PRIMARY_TIMEOUT=7200 AUTOMATED_REGISTER=true \
op start timeout=3600 \
op stop timeout=3600 \
op monitor interval=61 role="Slave" timeout=700 \
op monitor interval=59 role="Master" timeout=700 \
op promote timeout=3600 \
op demote timeout=3600 \
master meta notify=true clone-max=2 clone-node-max=1 interleave=true
```

Check the resulting attributes (`pcs resource config sap_hana_resource_name` on RHEL 8 and later, `pcs resource show sap_hana_resource_name` on RHEL 7) and, after the resource starts, the node attributes:

```console
# crm_mon -A1
```

## Options / Props

| Parameter | Value in the guide | Meaning |
| --- | --- | --- |
| `AUTOMATED_REGISTER` | `true` | Automatically registers the former primary as secondary when `DUPLICATE_PRIMARY_TIMEOUT` expires after a takeover (RHEL source: default `false`). Multi-tier SAP HANA HA cluster: with SAP HANA earlier than 2.0 SP03 set `false` (prevents a recovered instance from self-registering to a system that already has a replication target); with SAP HANA 2.0 SP03 or later `true` is possible |
| `DUPLICATE_PRIMARY_TIMEOUT` | `7200` | Time difference in seconds between two primary timestamps in a dual-primary situation; default `7200` |
| `PREFER_SITE_TAKEOVER` | `true` | Whether local restarts are tried before failover is initiated (RHEL source: default `false`) |
| `ON_FAIL_ACTION` (`SAPHanaController`, optional) | `proceed` or `fence` | `proceed` (default): proceed with the failure as usual and start the "demote-stop" sequence. `fence`: trigger the actions that follow a failed "stop" action, including fencing the node. The SLES for SAP 15 SP6 or SP7 and 16 examples set `fence` |
| `ON_FAIL_ACTION` (`SAPHanaFilesystem`, optional) | `ignore` or `fence` | `ignore`: report to the logs, no further action. `fence` (default): trigger the actions that follow a failed "stop" action, including fencing the node |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. On SLES the VIP and health check are created first (cluster in maintenance mode), then these resources; on RHEL the order is topology, SAPHana, VIP, constraints, listener and health check.
- Corrected from the official docs: the SLES for SAP 15 SP5 or earlier `SAPHana` block ended `PREFER_SITE_TAKEOVER="true"` with no `\` before `DUPLICATE_PRIMARY_TIMEOUT="7200" AUTOMATED_REGISTER="true"`; the `\` was added.
- Reference for the `SAPHanaController` parameters: https://github.com/SUSE/SAPHanaSR/blob/main/man/SAPHanaController-scale-up.7; for `SAPHanaFilesystem`: https://github.com/SUSE/SAPHanaSR/blob/main/man/ocf_suse_SAPHanaFilesystem.7. See also SAP HANA System Replication Scale-Up (https://documentation.suse.com/sbp/all/single-html/SLES4SAP-hana-sr-guide-PerfOpt-15/) and the SAP blog HANA Scale-Up HA with System Replication & Automated Failover. Red Hat: https://access.redhat.com/articles/3479821 (a Red Hat subscription is required).
- Creating cluster resources and `crm configure load` change a production SAP system; test them in a non-production cluster first.
- The source also shows example `crm status`, `crm_mon -A1` and `pcs resource config` outputs; omitted.

## Related

- [hana-scaleup-ha-vip-healthcheck.md](./hana-scaleup-ha-vip-healthcheck.md)
- [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md)
- [hana-scaleup-ha-failover-test.md](./hana-scaleup-ha-failover-test.md)
