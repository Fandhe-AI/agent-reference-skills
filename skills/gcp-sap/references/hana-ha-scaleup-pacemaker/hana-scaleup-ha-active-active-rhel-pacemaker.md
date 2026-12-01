---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel
---

# Configure Pacemaker for HANA Active/Active (Read Enabled) on RHEL

RHEL-only continuation of the Active/Active (Read Enabled) procedure. After the secondary VIP load balancer exists and the secondary is re-registered with `logreplay_readaccess`, set up one HAProxy instance per system with a systemd template (`haproxy@primary`, `haproxy@secondary`), then replace the primary health check resource and add the secondary VIP resource group. Run it as root with the cluster in maintenance mode.

## Signature / Usage

Copy `haproxy.service` into a template for multiple HAProxy instances and edit the `[Unit]` and `[Service]` sections to include the `%i` instance parameter:

```console
# cp /usr/lib/systemd/system/haproxy.service \
     /etc/systemd/system/haproxy@.service
```

RHEL 7:

```text
[Unit]
Description=HAProxy Load Balancer %i
After=network-online.target

[Service]
EnvironmentFile=/etc/sysconfig/haproxy
ExecStart=/usr/sbin/haproxy-systemd-wrapper -f /etc/haproxy/haproxy-%i.cfg -p /run/haproxy-%i.pid $OPTIONS
...
```

RHEL 8:

```text
[Unit]
Description=HAProxy Load Balancer %i
After=network-online.target
Wants=network-online.target

[Service]
Environment="CONFIG=/etc/haproxy/haproxy-%i.cfg" "PIDFILE=/run/haproxy-%i.pid"
...
```

Create `/etc/haproxy/haproxy-primary.cfg` for the SAP HANA primary system, replacing `healthcheck-port-num` with the port of the primary system's Compute Engine health check. `/etc/haproxy/haproxy-secondary.cfg` for the secondary system has the same content with `bind *:secondary-healthcheck-port-num`:

```text
global
  chroot      /var/lib/haproxy
  pidfile     /var/run/haproxy-%i.pid
  user        haproxy
  group       haproxy
  daemon
defaults
  mode                    tcp
  log                     global
  option                  dontlognull
  option                  redispatch
  retries                 3
  timeout queue           1m
  timeout connect         10s
  timeout client          1m
  timeout server          1m
  timeout check           10s
  maxconn                 3000

# Listener for SAP healthcheck
listen healthcheck
  bind *:healthcheck-port-num
```

Remove the existing listener section from `/etc/haproxy/haproxy.cfg`:

```text
#---
# Health check listener port for SAP HANA HA cluster
#---
listen healthcheck
  bind *:healthcheck-port-num
```

Adapted (not in the official docs): allow both health check ports in firewalld on each host, because the RHEL cluster page allows only the `high-availability` service (`healthcheck-port-num` is the primary port from the health check page, `secondary-healthcheck-port-num` the secondary port).

```console
# firewall-cmd --permanent --add-port=healthcheck-port-num/tcp
# firewall-cmd --permanent --add-port=secondary-healthcheck-port-num/tcp
# firewall-cmd --reload
```

Reload systemd, start and check both services (both must be `active (running)`), check backend health in Cloud Shell for the primary and secondary backend services (the VM you are working on shows `healthState: HEALTHY`), stop both services so Pacemaker manages them, and repeat on each host:

Adapted (not in the official docs): on the host where Pacemaker runs the existing `haproxy.service` listener (the current primary), stop it first; the cluster is in maintenance mode, so Pacemaker does not restart it, and the running process otherwise keeps the health check port that `haproxy@primary` binds. On the other host the command has no effect.

```console
# systemctl stop haproxy.service
```

```console
# systemctl daemon-reload
```

```console
# systemctl start haproxy@primary
# systemctl start haproxy@secondary

# systemctl status haproxy@primary
# systemctl status haproxy@secondary
```

```console
$ gcloud compute backend-services get-health backend-service-name \
  --region cluster-region
```

```console
$ gcloud compute backend-services get-health secondary-backend-service-name \
  --region cluster-region
```

```console
# systemctl stop haproxy@primary
# systemctl stop haproxy@secondary
```

Create the secondary VIP resource:

```console
# pcs resource create secondary_vip_resource_name \
  IPaddr2 ip="secondary-vip-address" nic=lo cidr_netmask=32 \
  op monitor interval=3600s timeout=60s
```

Replace the primary health check resource by `haproxy@` based resources and group them:

```console
# pcs resource delete healthcheck_resource_name --force
```

```console
# pcs resource create primary_healthcheck_resource_name \
 service:haproxy@primary op monitor interval=10s timeout=20s
```

```console
# pcs resource create secondary_healthcheck_resource_name \
 service:haproxy@secondary op monitor interval=10s timeout=20s
```

```console
# pcs resource group add rsc-group-name primary_healthcheck_resource_name \
 --before vip_resource_name
```

```console
# pcs resource group add secondary-rsc-group-name \
 secondary_healthcheck_resource_name secondary_vip_resource_name
```

Create two location constraints so that the secondary VIP resource group is placed on the correct cluster node:

```console
# pcs constraint location secondary-rsc-group-name rule score=INFINITY \
  hana_sid_sync_state eq SOK and hana_sid_roles eq 4:S:master1:master:worker:master
```

```console
# pcs constraint location secondary-rsc-group-name rule score=2000 \
  hana_sid_sync_state eq PRIM and hana_sid_roles eq 4:P:master1:master:worker:master
```

Exit cluster maintenance mode and check the status (an additional resource group, for example `g-secondary`, holds the secondary system's VIP resources):

```console
# pcs property set maintenance-mode=false
```

```console
# pcs status
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- RHEL only; on SLES the Active/Active Pacemaker configuration uses `crm` and `socat` (see the Active/Active page).
- In the `pcs constraint location ... rule` lines `hana_sid_sync_state` and `hana_sid_roles` carry the SID in their names (the source writes `sid`).
- The RHEL 7 and RHEL 8 `haproxy@.service` snippets show only the changed lines and `...` for the rest of the section, as the source does. Red Hat: Working with instantiated units, https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/managing-systemd_configuring-basic-system-settings#con_working-with-instantiated-units_assembly_working-with-systemd-unit-files.
- `pcs resource delete ... --force` is the source's form; deleting the health check resource and the constraints change a production SAP cluster, so test in a non-production cluster first. `gcloud compute backend-services get-health` is covered by `gcp-compute`.
- The source also shows an example `haproxy@primary.service` status, `get-health` and `pcs status` output; omitted.
- Adapted from the official docs: `systemctl stop haproxy.service` before the template services are started. It builds on the source step "Confirm that the two haproxy services are set up correctly" (`systemctl start haproxy@primary`, `systemctl start haproxy@secondary`). The VIP and health check page has Pacemaker run `haproxy.service` on the primary; maintenance mode leaves it running, and removing the listener from `haproxy.cfg` and `systemctl daemon-reload` do not release its port, so `haproxy@primary` could not bind the same port. The old health check resource is deleted afterwards as described below.
- Adapted from the official docs: `firewall-cmd --permanent --add-port=.../tcp` and `firewall-cmd --reload` for the health check port(s). This builds on the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic" runs only `firewall-cmd --permanent --add-service=high-availability`, while the HAProxy listeners answer the Compute Engine health checks on their own TCP ports (`bind *:healthcheck-port-num` and `bind *:secondary-healthcheck-port-num`).

## Related

- [hana-scaleup-ha-active-active.md](./hana-scaleup-ha-active-active.md)
- [hana-scaleup-ha-vip-healthcheck.md](./hana-scaleup-ha-vip-healthcheck.md)
