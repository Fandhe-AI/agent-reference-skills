---
source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
---

# SAP MaxDB RHEL HA cluster: HAProxy health check listener and cluster defaults

To configure the health check resource of the SAP MaxDB RHEL HA cluster, you first install a TCP listener (HAProxy) on both hosts, create the health check resource in Pacemaker, and then set the cluster defaults (resource stickiness, migration threshold, operation timeout, STONITH properties).

## Signature / Usage

`#` at the start of a line is the root prompt in the source.

### Install a listener

The load balancer uses a listener on the health-check port of each host to determine where the MaxDB instance runs. As root on both hosts install HAProxy as the TCP listener and open its configuration file:

```console
# yum install haproxy
```

```console
# vi /etc/haproxy/haproxy.cfg
```

In the **defaults** section set `mode tcp` and `option tcplog`, as in the source's resulting example below (the source's text says to change the `mode` to `tcplog`, but `tcplog` is an `option`, not a `mode` value; see Notes), and after the **defaults** section add a new section (the bind port is the same port that you used when you created the health check):

```text
#---
# Health check listener port for SAP MaxDB HA cluster
#---
listen healthcheck
  bind *:healthcheck-port-num
```

The source's resulting example:

```text
#---
# common defaults that all the 'listen' and 'backend' sections will
# use if not designated in their block
#---
defaults
  mode                    tcp
  log                     global
  option                  tcplog
  option                  dontlognull
  option http-server-close
  # option forwardfor       except 127.0.0.0/8
  option                  redispatch
  retries                 3
  timeout http-request    10s
  timeout queue           1m
  timeout connect         10s
  timeout client          1m
  timeout server          1m
  timeout http-keep-alive 10s
  timeout check           10s
  maxconn                 3000

#---
# Set up health check listener for SAP MaxDB HA cluster
#---
listen healthcheck
 bind *:60000
```

Adapted (not in the official docs): if the health check port is not yet allowed in firewalld on the hosts (the Pacemaker page allows only the `high-availability` service), allow it on each host as root before starting HAProxy.

```console
# firewall-cmd --permanent --add-port=healthcheck-port-num/tcp
# firewall-cmd --reload
```

On each host as root, start the service to confirm it is correctly configured. On the Load balancer page in the Google Cloud console, if the HAProxy service is active on both hosts, the **Backend** section shows `1/1` in the **Healthy** column of each instance group entry.

```console
# systemctl start haproxy.service
```

Then stop the HAProxy service on each host (the **Healthy** column shows `0/1` afterwards). Later, when the health check is configured, the cluster restarts the listener on the active node.

```console
# systemctl stop haproxy.service
```

### Create the health check resource

On either host as root, create a health check resource for the HAProxy service:

Adapted (not in the official docs): the group option is written `--group` (the source shows `—-group` with an em dash).

```console
# pcs resource create healthcheck_resource_name service:haproxy op monitor interval=10s timeout=20s --group SAPMaxDB_Group
```

Confirm that the health check service is active on the same host as your SAP MaxDB instance:

```console
# pcs status
```

If the health check resource is not on the same host where MaxDB is, move it. `pcs resource clear` leaves the resource at its new location but removes the unwanted location constraint that `pcs resource move` created.

```console
# pcs resource move healthcheck_resource_name target_host_name
# pcs resource clear healthcheck_resource_name
```

The resources section of the status then shows `STONITH-maxdb-ha-vm-1` and `STONITH-maxdb-ha-vm-2` (`stonith:fence_gce`) and, in `SAPMaxDB_Group`, `rsc_healthcheck_MDB` (`service:haproxy`).

### Set the cluster defaults

Set migration thresholds and stickiness to determine the number of failovers to attempt before failure and to make the system try restarting on the current host first. This only needs to be set on one node to apply to the cluster. As root on either host:

```console
# pcs resource defaults resource-stickiness=1000
# pcs resource defaults migration-threshold=5000
```

```console
# pcs resource op defaults timeout=600s
```

```console
# pcs property set stonith-enabled="true"
# pcs property set stonith-timeout="300s"
```

Check the settings with `pcs resource defaults`, `pcs resource op defaults` and `pcs property list`.

## Options / Props

| Setting | Value | Meaning |
| --- | --- | --- |
| `resource-stickiness` | `1000` | Controls how likely a service is to stay running where it is; higher values make it more sticky, `1000` means very sticky |
| `migration-threshold` | `5000` | Number of failures that must occur before a service fails over to another host; high enough to prevent failover for shorter-lived error situations |
| Resource op default `timeout` | `600s` | Default operation timeout |
| `stonith-enabled` | `"true"` | STONITH fencing enabled |
| `stonith-timeout` | `"300s"` | STONITH timeout |
| Health check resource monitor | `interval=10s timeout=20s` | `service:haproxy` resource in `SAPMaxDB_Group` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the health check resource command is shown as `... timeout=20s —-group SAPMaxDB_Group` with an em dash before `-group`.
- Corrected from the official docs: the source's text says to change the `mode` of the HAProxy **defaults** section to `tcplog`, while its resulting example shows `mode tcp` with `option tcplog`; `tcplog` is not a valid `mode` value, so the step follows the example (`mode tcp`, `option tcplog`).
- Adapted from the official docs: `firewall-cmd --permanent --add-port=healthcheck-port-num/tcp` and `firewall-cmd --reload` are added. The source opens only `# firewall-cmd --permanent --add-service=high-availability` (https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel), while the HAProxy listener answers the Compute Engine health check on its own TCP port (harmless if the port was already allowed for the `socat` test on the load balancer page).
- These commands run as root on a cluster that protects a production SAP system (`pcs resource move`, `pcs property set stonith-enabled`, `systemctl stop haproxy`); test them in a non-production cluster first.
- Cloud Load Balancing is covered by the `gcp-load-balancing` skill.
- The source also shows the Console view of the load balancer **Backend** section; it is omitted.
- Pacemaker troubleshooting: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha. If you need help with HA clusters on RHEL, gather the required diagnostic information and contact Cloud Customer Care.

## Related

- [sap-maxdb-ha-config-rhel-pacemaker.md](./sap-maxdb-ha-config-rhel-pacemaker.md)
- [sap-maxdb-ha-config-rhel-load-balancer.md](./sap-maxdb-ha-config-rhel-load-balancer.md)
- [sap-maxdb-ha-config-rhel-cluster-resources.md](./sap-maxdb-ha-config-rhel-cluster-resources.md)
