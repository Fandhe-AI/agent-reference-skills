---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# SLES: create the Pacemaker cluster resources and activate the cluster (scale-out)

On SLES, create the VIP resource for the load balancer, the helper health-check service, and the `SAPHanaTopology`, `SAPHana` (`SAPHanaController`) and `SAPHanaFilesystem` resources for the scale-out system with a majority maker, then take the cluster out of maintenance mode. The `SAPHanaTopology` and `SAPHana` definitions are written to a temporary file `/tmp/cluster.tmp` on the primary host as root and loaded with `crm configure load update /tmp/cluster.tmp`. SLES only; the RHEL equivalents are on the RHEL resources page. Replace `SID`, `INST_NUM` and `MAJORITY_MAKER_HOSTNAME` in the definitions.

## Signature / Usage

### Create a local cluster IP resource for the VIP address

Configure the VIP in the operating system with a local cluster IP resource for the address reserved earlier:

```console
# crm configure primitive rsc_vip_int-primary IPaddr2 \
     params ip=VIP_ADDRESS cidr_netmask=32 nic="lo" op monitor interval=3600s timeout=60s
```

### Set up the helper health-check service

`HEALTHCHECK_PORT_NUM` is the health check port used on the load balancer page (`HLTH_CHK_PORT_NUM` there). The load balancer uses a listener on the health-check port of each host to determine where the primary instance runs; these steps use `socat`. On both hosts as root install `socat` with `# zypper in -y socat`. On the primary host create the helper resource, then group the VIP and helper resources:

```bash
crm configure primitive rsc_healthcheck-primary anything \
params binfile="/usr/bin/socat" \
cmdline_options="-U TCP-LISTEN:HEALTHCHECK_PORT_NUM,backlog=10,fork,reuseaddr /dev/null" \
op monitor timeout=20s interval=10s \
op_params depth=0
```

```console
# crm configure group g-primary rsc_vip_int-primary rsc_healthcheck-primary meta resource-stickiness="0"
```

### Create the SAPHanaTopology primitive resource

Create `/tmp/cluster.tmp` (`# vi /tmp/cluster.tmp`), paste the definition for your SLES for SAP version, replace the variable text with your SID and instance number, and load it with `crm configure load update /tmp/cluster.tmp`.

#### SLES for SAP 15 SP5 or earlier

```text
primitive rsc_SAPHanaTopology_SID_HDBINST_NUM ocf:suse:SAPHanaTopology \
 operations \$id="rsc_sap2_SID_HDBINST_NUM-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="SID" InstanceNumber="INST_NUM"

clone cln_SAPHanaTopology_SID_HDBINST_NUM rsc_SAPHanaTopology_SID_HDBINST_NUM \
 meta clone-node-max="1" target-role="Started" interleave="true"
 location SAPHanaTop_not_on_majority_maker cln_SAPHanaTopology_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME
```

#### SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (identical blocks)

```text
primitive rsc_SAPHanaTopology_SID_HDBINST_NUM ocf:suse:SAPHanaTopology \
 operations \$id="rsc_sap2_SID_HDBINST_NUM-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="SID" InstanceNumber="INST_NUM"

clone cln_SAPHanaTopology_SID_HDBINST_NUM rsc_SAPHanaTopology_SID_HDBINST_NUM \
 meta clone-node-max="1" interleave="true"
 location SAPHanaTop_not_on_majority_maker cln_SAPHanaTopology_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME
```

```bash
crm configure load update /tmp/cluster.tmp
```

### Create the SAPHana primitive resource

Replace the temporary file (`# rm /tmp/cluster.tmp`, `# vi /tmp/cluster.tmp`), paste the definition, and load it again with `crm configure load update /tmp/cluster.tmp`.

#### SLES for SAP 15 SP5 or earlier

```text
primitive rsc_SAPHana_SID_HDBINST_NUM ocf:suse:SAPHanaController \
 operations \$id="rsc_sap_SID_HDBINST_NUM-operations" \
 op start interval="0" timeout="3600" \
 op stop interval="0" timeout="3600" \
 op promote interval="0" timeout="3600" \
 op demote interval="0" timeout="3600" \
 op monitor interval="60" role="Master" timeout="700" \
 op monitor interval="61" role="Slave" timeout="700" \
 params SID="SID" InstanceNumber="INST_NUM" PREFER_SITE_TAKEOVER="true" \
 DUPLICATE_PRIMARY_TIMEOUT="7200" AUTOMATED_REGISTER="true"

ms msl_SAPHana_SID_HDBINST_NUM rsc_SAPHana_SID_HDBINST_NUM \
 meta master-node-max="1" master-max="1" clone-node-max="1" \
 target-role="Started" interleave="true"

colocation col_saphana_ip_SID_HDBINST_NUM 4000: g-primary:Started \
 msl_SAPHana_SID_HDBINST_NUM:Master
order ord_SAPHana_SID_HDBINST_NUM Optional: cln_SAPHanaTopology_SID_HDBINST_NUM \
 msl_SAPHana_SID_HDBINST_NUM
 location SAPHanaCon_not_on_majority_maker  msl_SAPHana_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME
```

#### SLES for SAP 15 SP6 or SP7, and SLES for SAP 16 or later (identical blocks)

```text
primitive rsc_SAPHana_SID_HDBINST_NUM ocf:suse:SAPHanaController \
 operations \$id="rsc_sap_SID_HDBINST_NUM-operations" \
 op start interval="0" timeout="3600" \
 op stop interval="0" timeout="3600" \
 op promote interval="0" timeout="3600" \
 op demote interval="0" timeout="3600" \
 op monitor interval="60" role="Promoted" timeout="700" \
 op monitor interval="61" role="Unpromoted" timeout="700" \
 params SID="SID" InstanceNumber="INST_NUM" PREFER_SITE_TAKEOVER="true" \
 DUPLICATE_PRIMARY_TIMEOUT="7200" AUTOMATED_REGISTER="true" \
 HANA_CALL_TIMEOUT="120" ON_FAIL_ACTION="fence"

clone mst_SAPHana_SID_HDBINST_NUM rsc_SAPHana_SID_HDBINST_NUM \
 meta clone-node-max="1" \
 target-role="Started" interleave="true" promotable="true"

colocation col_saphana_ip_SID_HDBINST_NUM 4000: g-primary:Started \
 mst_SAPHana_SID_HDBINST_NUM:Promoted

order ord_SAPHana_SID_HDBINST_NUM Optional: cln_SAPHanaTopology_SID_HDBINST_NUM \
 mst_SAPHana_SID_HDBINST_NUM
 location SAPHanaCon_not_on_majority_maker  mst_SAPHana_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME
```

### Create the SAPHanaFilesystem primitive resource

Applicable only when you use the `SAPHanaSR-angi` hook (SLES for SAP 15 SP6 or later); otherwise skip. Replace the temporary file (`rm /tmp/cluster.tmp`, `vi /tmp/cluster.tmp`) and paste the definition, then load it as root on the primary node with `crm configure load update /tmp/cluster.tmp`.

Adapted (not in the official docs): the clone's `meta` line is missing the closing quote after `clone-node-max="1`, and the `location` constraint names `cln_SAPHanaFil_SID_HDBINST_NUM`, which does not match the clone `cln_SAPHanaFileSystem_SID_HDBINST_NUM` defined above it; both are corrected from the twin's own resource names.

```text
primitive rsc_SAPHanaFileSystem_SID_HDBINST_NUM ocf:suse:SAPHanaFilesystem \
 operations \$id="rsc_sap3_SID_HDBINST_NUM-operations" \
 op monitor interval="10" timeout="600" \
 op start interval="0" timeout="600" \
 op stop interval="0" timeout="300" \
 params SID="SID" InstanceNumber="INST_NUM"

clone cln_SAPHanaFileSystem_SID_HDBINST_NUM rsc_SAPHanaFileSystem_SID_HDBINST_NUM \
 meta clone-node-max="1" interleave="true"
 location SAPHanaFil_not_on_majority_maker cln_SAPHanaFileSystem_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME
```

### Confirm replication and activate the cluster

On the primary host as `SID_LCadm` check that replication is active, then as root take the cluster out of maintenance mode (if prompted to remove "maintenance", enter `y`), wait 15 seconds and check the cluster status:

Adapted (not in the official docs): `$DIR_INSTANCE` is quoted (`"${DIR_INSTANCE}"`).

```console
# python "${DIR_INSTANCE}"/exe/python_support/systemReplicationStatus.py
```

```console
# crm configure property maintenance-mode="false"
```

```console
# crm status
```

An active, properly configured cluster (example with seven nodes: six SAP HANA hosts plus `sap-majoritymaker`) shows `STONITH-...` fencing resources started on the hosts, `cln_SAPHanaTopology_HA1_HDB22` started on the six SAP HANA hosts and stopped on `sap-majoritymaker`, the `g-primary` group with `rsc_vip_int-primary` and `rsc_healthcheck-primary`, the promotable `msl_SAPHana_HA1_HDB22` (15 SP5 or earlier) or `mst_SAPHana_HA1_HDB22` (15 SP6 or later) with one master, and `cln_SAPHanaFileSystem_HA1_HDB22` (15 SP6 or later).

## Options / Props

### `ON_FAIL_ACTION` values (SLES 15 SP6 or later)

| Resource | Value | Effect |
|---|---|---|
| `SAPHanaController` | `proceed` (default) | Proceed with the failure as usual and initiate the "demote-stop" sequence. |
| `SAPHanaController` | `fence` | Trigger the sequence of actions that follow a failed "stop" action, which includes fencing the concerned node. |
| `SAPHanaFilesystem` | `ignore` | Report the failure information into the logs and take no further action. |
| `SAPHanaFilesystem` | `fence` (default) | Trigger the sequence of actions that follow a failed "stop" action, including fencing the concerned node. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0. RHEL equivalents: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel.
- Corrected from the official docs: the source's `SAPHanaFilesystem` block reads `meta clone-node-max="1  interleave="true"` and `location SAPHanaFil_not_on_majority_maker cln_SAPHanaFil_SID_HDBINST_NUM -inf: MAJORITY_MAKER_HOSTNAME`; the corrected block closes the quote and uses `cln_SAPHanaFileSystem_SID_HDBINST_NUM`, the clone name shown in the source's own `crm status` output.
- These commands run as root against a production SAP system (`crm configure load`, taking the cluster out of maintenance mode starts failover management); test them in a non-production cluster first.
- `PREFER_SITE_TAKEOVER`, `DUPLICATE_PRIMARY_TIMEOUT` and `AUTOMATED_REGISTER` are set as shown. For a multi-tier SAP HANA HA cluster with a version earlier than SAP HANA 2.0 SP03, set `AUTOMATED_REGISTER` to `false` so a recovered instance doesn't try to self-register for replication to a HANA system that already has a replication target; for SAP HANA 2.0 SP03 or later you can set it to `true` with multitier system replication. See https://documentation.suse.com/sbp/all/single-html/SLES4SAP-hana-sr-guide-PerfOpt-15/ and https://blogs.sap.com/2018/10/23/hana-scale-up-ha-with-system-replication-automated-failover-using-suse-hae-on-sles-12-sp-3-part-3/. `ON_FAIL_ACTION` man pages: https://github.com/SUSE/SAPHanaSR/blob/main/man/SAPHanaController-scale-out.7 and https://github.com/SUSE/SAPHanaSR/blob/main/man/ocf_suse_SAPHanaFilesystem.7.
- For the `IPaddr2` resource use the loopback interface (`lo`) instead of a static interface name like `ethX` or `ensX`, so the cluster is future compatible and supports the `systemd` dynamic NIC naming convention.
- The source shows `crm status` output for 15 SP5 or earlier (21 resources) and for 15 SP6 / 16 or later (30 resources); only the summary above is kept. The SAPHana block for 15 SP5 or earlier uses `Master` / `Slave` roles; 15 SP6 or later uses `Promoted` / `Unpromoted`.
- Boundary: the VIP and load balancer are Google Cloud resources covered by `gcp-compute` / `gcp-load-balancing`; SUSE tooling documentation is the vendor's.
- Adapted from the official docs: shell variables in the commands (`$DIR_INSTANCE` and others) are quoted.

## Related

- [hana-scaleout-ha-pacemaker-fencing.md](./hana-scaleout-ha-pacemaker-fencing.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
- [hana-scaleout-ha-failover-test-support.md](./hana-scaleout-ha-failover-test-support.md)
