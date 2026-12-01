---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel
---

# RHEL: create the Pacemaker cluster resources, constraints and health check (scale-out)

On RHEL, create the `SAPHanaTopology` and `SAPHanaController` resources, the VIP resource, the constraints that keep the majority maker passive and start Topology before Controller, install HAProxy as the load balancer's TCP listener, create the health check resource and group, then take the cluster out of maintenance mode. RHEL only; the SLES equivalents are on the SLES resources page. Commands run as root on either host unless stated; `SID`, `inst_num` / `InstNr`, `vip-address`, `majority-maker-name`, `rsc-group-name` are placeholders.

## Signature / Usage

### Create the SAPHanaTopology resource

`SAPHanaTopology` gets the status and configuration of HANA System Replication on the nodes and checks the SAP host agent. Check the result with `pcs resource config rsc_SAPHanaTopology_SID_HDBinstNr-clone` (RHEL 8.0 and later) or `pcs resource show rsc_SAPHanaTopology_SID_HDBinstNr-clone` (RHEL 7.6 and later); the clone's attributes can also be checked with `crm_mon -A1`.

#### RHEL 8.0 and later

```console
# pcs resource create rsc_SAPHanaTopology_SID_HDBinstNr SAPHanaTopology SID=SID \
InstanceNumber=inst_num \
op methods interval=0s timeout=5 \
op monitor interval=10 timeout=600 \
clone meta clone-node-max=1 interleave=true
```

#### RHEL 7.6 and later

```console
# pcs resource create rsc_SAPHanaTopology_SID_HDBinstNr SAPHanaTopologyScaleOut SID=SID \
InstanceNumber=inst_num \
op start timeout=600 \
op stop timeout=300 \
op monitor interval=10 timeout=600
```

```console
# pcs resource clone  rsc_SAPHanaTopology_SID_HDBinstNr meta clone-node-max=1 interleave=true
```

### Create the SAPHanaController resource

`SAPHanaController` manages the databases configured for SAP HANA system replication.

Adapted (not in the official docs): the last operation ends `timeout=3600e`; the stray `e` is removed (the source's own `pcs resource config` output for this resource shows `stop interval=0 timeout=3600`).

#### RHEL 8.0 and later

```console
# pcs resource create rsc_SAPHana_SID_HDBinstNr SAPHanaController SID=SID \
InstanceNumber=inst_num \
PREFER_SITE_TAKEOVER=true DUPLICATE_PRIMARY_TIMEOUT=7200 AUTOMATED_REGISTER=true \
op demote interval=0s timeout=320 \
op methods interval=0s timeout=5 \
op monitor interval=59 \
role="Master" timeout=700 \
op monitor interval=61 \
role="Slave" timeout=700 \
op promote interval=0 timeout=3600 \
op start interval=0 timeout=3600 \
op stop interval=0 timeout=3600
```

```console
# pcs resource promotable rsc_SAPHana_SID_HDBinstNr meta master-max="1" clone-node-max=1 interleave=true
```

#### RHEL 7.6 and later

```console
# pcs resource create rsc_SAPHana_SID_HDBinstNr SAPHanaController SID=SID \
InstanceNumber=inst_num \
PREFER_SITE_TAKEOVER=true DUPLICATE_PRIMARY_TIMEOUT=7200 AUTOMATED_REGISTER=true \
op start interval=0 timeout=3600 \
op stop interval=0 timeout=3600 \
op promote interval=0 timeout=3600 \
op monitor interval=60 \
role="Master" timeout=700 \
op monitor interval=61 \
role="Slave" timeout=700
```

```console
# pcs resource master msl_rsc_SAPHana_SID_HDBinstNr rsc_SAPHana_SID_HDBinstNr master-max="1" clone-node-max=1 interleave=true
```

Check the resulting attributes with `# pcs resource config rsc_SAPHana_SID_HDBinstNr-clone` (RHEL 8.0 and later) or `# pcs resource show msl_rsc_SAPHana_SID_HDBinstNr` (RHEL 7.6 and later).

### Create a virtual IP address resource

The VIP resource is localized to the primary operating system and is not routable by other hosts; the load balancer routes traffic sent to the VIP to the backend host based on the health check. `vip-address` is the address reserved earlier and used in the forwarding rule; change the network interface as appropriate:

```console
# pcs resource create rsc_ip_SAPHANA_SID_HDBinstNr \
  IPaddr2 ip="vip-address" nic=lo cidr_netmask=32 \
  op monitor interval=3600s timeout=60s
```

### Create the constraints

Define the start order (start `SAPHanaTopology` first), then keep the majority maker from taking an active role, and check with `# pcs constraint`:

#### RHEL 8.0 and later

```console
# pcs constraint order start rsc_SAPHanaTopology_SID_HDBinstNr-clone then start rsc_SAPHana_SID_HDBinstNr-clone
```

Adapted (not in the official docs): the source writes `majoritymaker` in the SAPHanaTopology constraints (and in the RHEL 7.6 ones below); every constraint here uses the `majority-maker-name` placeholder, the majority maker's host name.

```console
# pcs constraint location rsc_SAPHana_SID_HDBinstNr-clone avoids majority-maker-name

# pcs constraint location rsc_SAPHanaTopology_SID_HDBinstNr-clone avoids majority-maker-name
```

#### RHEL 7.6

Adapted (not in the official docs): the source orders against `rsc_SAPHana_SID_HDBinstNr-master`, a name no command on this page creates; the master/slave resource created above is `msl_rsc_SAPHana_SID_HDBinstNr`.

```console
# pcs constraint order rsc_SAPHanaTopology_SID_HDBinstNr-clone then msl_rsc_SAPHana_SID_HDBinstNr
```

Adapted (not in the official docs): `majoritymaker` replaced with `majority-maker-name`, as above.

```console
# pcs constraint location msl_rsc_SAPHana_SID_HDBinstNr avoids majority-maker-name

# pcs constraint location rsc_SAPHanaTopology_SID_HDBinstNr-clone avoids majority-maker-name
```

### Install a listener (HAProxy)

On the master instance of the primary and secondary systems as root install HAProxy as the TCP listener and edit its configuration: in the **defaults** section set `mode` to `tcp`, and after it add a `listen healthcheck` section whose `bind` port is the port used for the health check (the example uses `60000`); `healthcheck-port-num` is the same port as `HEALTHCHECK_PORT_NUM` / `HLTH_CHK_PORT_NUM` on the load balancer page. With firewalld active, the health check probes reach HAProxy only if the port is allowed in firewalld on these hosts (the `firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp` step on the load balancer page).

```console
# yum install haproxy
```

```console
# vi /etc/haproxy/haproxy.cfg
```

```text
#---
# Health check listener port for SAP HANA HA cluster
#---
listen healthcheck
  bind *:healthcheck-port-num
```

On each host as root start the service to confirm it is correctly configured; if HAProxy is active on both hosts, the Google Cloud console Load balancer details page shows `1/1` in the **Healthy** column of each instance group. Then stop it again on each host (`0/1` is shown); the cluster restarts the listener on the master node once the health check resource is configured:

```console
# systemctl start haproxy.service
```

```console
# systemctl stop haproxy.service
```

### Create the health check resource

From any host as root create a health check resource for HAProxy, group the health check and VIP resources, colocate the group with the master SAP HANA instance, and start the group only after HANA is promoted:

```console
# pcs resource create hc_SID_HDBinstNr service:haproxy op monitor interval=10s timeout=20s
```

```console
# pcs resource group add rsc-group-name hc_SID_HDBinstNr rsc_ip_SAPHANA_SID_HDBinstNr
```

#### RHEL 8.0 and later

```console
# pcs constraint colocation add rsc-group-name with master rsc_SAPHana_SID_HDBinstNr-clone
```

#### RHEL 7.6 and later

```console
# pcs constraint colocation add rsc-group-name with master msl_rsc_SAPHana_SID_HDBinstNr
```

#### Start order after promotion (RHEL 8.0 and later)

The source gives this one command for both versions, written with the RHEL 8.0 and later resource name `rsc_SAPHana_SID_HDBinstNr-clone`. On RHEL 7.6 that resource is `msl_rsc_SAPHana_SID_HDBinstNr` (as in the colocation above); the source gives no separate 7.6 form of this command, so check the name against `pcs resource show` before running it.

```console
# pcs constraint order promote rsc_SAPHana_SID_HDBinstNr-clone then start rsc-group-name
```

### Finalize setup

Bring the cluster out of maintenance mode, check the node attributes (the current state of the SAP HANA databases on the nodes), and clean up failed resources if there are any:

```bash
pcs property set maintenance-mode=false
```

```console
# crm_mon -A1
```

```bash
pcs resource cleanup
```

## Options / Props

### `SAPHanaController` optional parameters

| Parameter | Description |
|---|---|
| `AUTOMATED_REGISTER` | When `true`, automatically registers the former primary as secondary after `DUPLICATE_PRIMARY_TIMEOUT` expires after a takeover. Default `false`. For a multi-tier SAP HANA HA cluster with SAP HANA earlier than 2.0 SP03, set `false` so a recovered instance doesn't self-register against a system that already has a replication target; for SAP HANA 2.0 SP03 or later you can set `true` for configurations with multitier system replication. |
| `DUPLICATE_PRIMARY_TIMEOUT` | Time difference in seconds between two primary timestamps if a dual-primary situation occurs. Default `7200`. |
| `PREFER_SITE_TAKEOVER` | Whether local restarts are tried before failover is initiated. Default `false`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0. SLES equivalents: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles. Parameter details: https://access.redhat.com/articles/3479821 (a Red Hat subscription is required).
- Corrected from the official docs: the RHEL 8.0 and later `SAPHanaController` command ends `op stop interval=0 timeout=3600e`; the `e` was removed.
- These commands run as root against a production SAP system (`pcs resource create`, `pcs constraint`, `systemctl stop haproxy.service`, taking the cluster out of maintenance mode); test them in a non-production cluster first. Stopping HAProxy on both hosts makes the instance groups unhealthy until the health check resource is configured.
- Adapted from the official docs: the source's location constraints use `majority-maker-name` for the RHEL 8.0 and later SAPHana clone but the literal `majoritymaker` elsewhere; all four now use the placeholder. The source's RHEL 7.6 order constraint ends `rsc_SAPHana_SID_HDBinstNr-master` while the master/slave resource is `msl_rsc_SAPHana_SID_HDBinstNr`; the constraint uses the created name. Suspected source inconsistency kept verbatim: the SAPHanaTopology / SAPHanaController resources use `HDBinstNr` while the example outputs show `HDB00` / `00`. The source's constraint output example shows the constraints `Disabled on: majority-maker (score:-INFINITY)`.
- For the `IPaddr2` resource use the loopback interface (`lo`) instead of a static interface name like `ethX` or `ensX`, so the cluster is future compatible and supports the `systemd` dynamic NIC naming convention.
- The source also shows example outputs of `pcs resource config` / `show`, `pcs constraint`, `crm_mon -A1` (RHEL 8.0 and later and RHEL 7.6 and later) and the console screenshots for the load balancer health; not repeated here.
- Adapted from the official docs: the pointer to the firewalld rule for the health check port in the HAProxy step. It builds on the RHEL guide's Pacemaker step "In the RHEL-for-SAP images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic", which runs only `firewall-cmd --permanent --add-service=high-availability`; the health check port is allowed on the load balancer page.
- Boundary: the load balancer health status in the console is `gcp-load-balancing`; HAProxy and Pacemaker documentation belong to their vendors.

## Related

- [hana-scaleout-ha-pacemaker-cluster.md](./hana-scaleout-ha-pacemaker-cluster.md)
- [hana-scaleout-ha-pacemaker-fencing.md](./hana-scaleout-ha-pacemaker-fencing.md)
- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-failover-test-support.md](./hana-scaleout-ha-failover-test-support.md)
