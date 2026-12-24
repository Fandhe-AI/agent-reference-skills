---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Create the VIP and health-check cluster resources and activate the cluster

Create the cluster resource for the virtual IP (VIP) address, which is local to the primary operating system and not routable by other hosts (the load balancer routes traffic sent to the VIP to the backend host based on the health check), and the helper health-check listener that the load balancer probes. SLES uses `crm` with `socat` as the listener; RHEL uses `pcs` with HAProxy. Then constraints and, on SLES, activation of the cluster.

## Signature / Usage

### SLES: VIP and health-check service

As root create the local cluster IP resource for the reserved VIP address, using the loopback interface `lo`:

```console
# crm configure primitive rsc_vip_int-primary IPaddr2 \
params ip=VIP_ADDRESS cidr_netmask=32 nic="lo" op monitor interval=3600s timeout=60s
```

On both compute instances install `socat`; on the primary create the helper health-check resource and group it with the VIP:

```console
# zypper in -y socat
```

```console
# crm configure primitive rsc_healthcheck-primary anything \
  params binfile="/usr/bin/socat" \
  cmdline_options="-U TCP-LISTEN:healthcheck-port-num,backlog=10,fork,reuseaddr /dev/null" \
  op monitor timeout=20s interval=10s \
  op_params depth=0
```

```console
# crm configure group g-primary rsc_vip_int-primary rsc_healthcheck-primary meta resource-stickiness=0
```

### SLES: confirm replication and activate the cluster

After the SAP HANA resources exist, on the primary host as `SID_LCadm` check that `REPLICATION_STATUS` is `"ACTIVE"` (alternatively run `systemReplicationStatus.py`):

```console
> hdbsql -u system -p "system-password" -i inst_num
```

```bash
=> select distinct REPLICATION_STATUS from SYS.M_SERVICE_REPLICATION
```

Adapted (not in the official docs): `$DIR_INSTANCE` is quoted (`"${DIR_INSTANCE}"`).

```console
# python "${DIR_INSTANCE}"/exe/python_support/systemReplicationStatus.py
```

As root, take the cluster out of maintenance mode (enter `y` if prompted to remove "maintenance"), wait 15 seconds, and check the status:

```console
# crm configure property maintenance-mode="false"
```

```console
# crm status
```

### RHEL: VIP resource

As root on either host (`vip-address` is the address you reserved and used in the forwarding rule; change the network interface as appropriate for your configuration):

```console
# pcs resource create resource_name \
  IPaddr2 ip="vip-address" nic=lo cidr_netmask=32 \
  op monitor interval=3600s timeout=60s
```

### RHEL: start order constraint

`symmetrical=false` applies the constraint to startup only; because `interleave=true` is set, SAPHana can start on any node as soon as SAPHanaTopology is running there. RHEL 8 and later:

```console
# pcs constraint order topology_resource_name-clone \
then sap_hana_resource_name-clone symmetrical=false
```

RHEL 7:

```console
# pcs constraint order topology_resource_name-clone \
then sap_hana_resource_name-master symmetrical=false
```

```console
# pcs constraint
```

### RHEL: HAProxy listener

As root on the master instance on the primary and secondary systems install HAProxy and edit its configuration: in the `defaults` section set `mode` to `tcp`, then after it add the section below with the health check port that you used when you created the health check:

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

Adapted (not in the official docs): the RHEL cluster page keeps firewalld active and allows only the `high-availability` service, so the load balancer's health check probes to HAProxy are blocked on the host; allow the health check port in firewalld on each host as well (`healthcheck-port-num` is the port of the Compute Engine health check).

```console
# firewall-cmd --permanent --add-port=healthcheck-port-num/tcp
# firewall-cmd --reload
```

Start the service on each host to confirm the configuration (in the console the backend instance groups then show `1/1` in the **Healthy** column), then stop it again (they show `0/1`); the cluster restarts the listener on the master node once the health check resource exists:

```console
# systemctl start haproxy.service
```

```console
# systemctl stop haproxy.service
```

### RHEL: health check resource, group and colocation

```console
# pcs resource create healthcheck_resource_name service:haproxy op monitor interval=10s timeout=20s
```

Confirm with `pcs status` that the health check runs on the same host as the master SAP HANA instance and the VIP; if not, move it (`pcs resource clear` leaves the resource where it is and removes the location constraint that `pcs resource move` created):

```console
# pcs status
```

```console
# pcs resource move healthcheck_resource_name target_host_name
# pcs resource clear healthcheck_resource_name
```

Group the VIP and health check resources:

```console
# pcs resource group add rsc-group-name healthcheck_resource_name vip_resource_name
```

Colocate the group with the master SAP HANA instance. RHEL 8 and later:

```console
# pcs constraint colocation add rsc-group-name with master sap_hana_resource_name-clone 4000
```

RHEL 7:

```console
# pcs constraint colocation add rsc-group-name with master sap_hana_resource_name-master 4000
```

## Options / Props

| Setting | Value | Meaning |
| --- | --- | --- |
| VIP resource | `cidr_netmask=32`, `nic=lo`, monitor `interval=3600s timeout=60s` | Local VIP on the loopback interface |
| Health check resource | monitor `interval=10s timeout=20s` (SLES `anything`/`socat`, RHEL `service:haproxy`) | Listener on the health check port |
| `resource-stickiness` (SLES group `g-primary`) | `0` | `meta` setting of the group |
| Colocation score | `4000` | VIP / health check group with the primary (`Master` / `Promoted`) instance |

## Notes

- RHEL: the VIP resource is created as `resource_name` in the "RHEL: VIP resource" step, while the group command lists it as `vip_resource_name`. Use the same resource name in both commands (the source uses different placeholders); the fences are kept verbatim.
- The `hdbsql -u system -p "system-password"` command puts the plain-text password on the command line, so it is recorded in shell history and visible in the process list while it runs; change the password afterwards if that is not acceptable. `system-password` is the source's placeholder (the other pages write `SYSTEM_PASSWORD`).

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. To keep the SAP HANA cluster compatible with `systemd` dynamic NIC naming, use the loopback interface (`lo`) with `IPaddr2` instead of a static name like `ethX` or `ensX`.
- On SLES the colocation and order constraints are part of the `SAPHana` / `SAPHanaController` definition; on RHEL they are separate `pcs constraint` commands: the start order constraint is created before the listener is installed, and the colocation constraint after the health check resource and the resource group.
- Adding resources, moving them and taking the cluster out of maintenance mode change a production SAP system; test them in a non-production cluster first. The RHEL HAProxy and the SLES `socat` listener are the health-check endpoints of the internal load balancer (see `gcp-load-balancing`).
- The source also shows example `pcs status`, `pcs constraint`, `crm status` outputs and console screenshots; omitted.
- Adapted from the official docs: `firewall-cmd --permanent --add-port=.../tcp` and `firewall-cmd --reload` for the health check port(s). This builds on the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic" runs only `firewall-cmd --permanent --add-service=high-availability`, while the HAProxy listener answers the Compute Engine health check on its own TCP port (`bind *:healthcheck-port-num`).
- Adapted from the official docs: shell variables in the commands (`$DIR_INSTANCE` and others) are quoted.

## Related

- [hana-scaleup-ha-cluster-resources.md](./hana-scaleup-ha-cluster-resources.md)
- [hana-scaleup-ha-load-balancer.md](./hana-scaleup-ha-load-balancer.md)
- [hana-scaleup-ha-failover-test.md](./hana-scaleup-ha-failover-test.md)
