---
source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
---

# SAP MaxDB RHEL HA cluster: Cloud Load Balancing failover support

The internal passthrough Network Load Balancer with failover support routes traffic to the active host in an SAP MaxDB cluster based on a health check. The virtual IP (VIP, also called a floating IP) follows the active SAP MaxDB system; the load balancer routes traffic sent to the VIP to the VM hosting the active system.

## Signature / Usage

### Reserve an IP address for the VIP

If you omit `--addresses`, an IP address in the specified subnet is chosen for you:

```console
$ gcloud compute addresses create VIP_NAME \
  --region CLUSTER_REGION --subnet CLUSTER_SUBNET \
  --addresses VIP_ADDRESS
```

Confirm the reservation:

```console
$ gcloud compute addresses describe VIP_NAME \
  --region CLUSTER_REGION
```

### Create instance groups for the host VMs

Create two unmanaged instance groups and assign the primary host VM to one and the secondary host VM to the other:

```console
$ gcloud compute instance-groups unmanaged create PRIMARY_IG_NAME \
  --zone=PRIMARY_ZONE
$ gcloud compute instance-groups unmanaged add-instances PRIMARY_IG_NAME \
  --zone=PRIMARY_ZONE \
  --instances=PRIMARY_HOST_NAME
$ gcloud compute instance-groups unmanaged create SECONDARY_IG_NAME \
  --zone=SECONDARY_ZONE
$ gcloud compute instance-groups unmanaged add-instances SECONDARY_IG_NAME \
  --zone=SECONDARY_ZONE \
  --instances=SECONDARY_HOST_NAME
```

```console
$ gcloud compute instance-groups unmanaged list
```

### Create a Compute Engine health check

Choose a port in the private range 49152-65535 to avoid clashing with other services. The check-interval and timeout values are slightly longer than the defaults to increase failover tolerance during Compute Engine live migration events; adjust them if necessary.

```console
$ gcloud compute health-checks create tcp HEALTH_CHECK_NAME --port=HEALTHCHECK_PORT_NUM \
  --proxy-header=NONE --check-interval=10 --timeout=10 --unhealthy-threshold=2 \
  --healthy-threshold=2
```

```console
$ gcloud compute health-checks describe HEALTH_CHECK_NAME
```

### Firewall rule for the health checks

Allow access to your host VMs from the IP ranges used by Compute Engine health checks, `35.191.0.0/16` and `130.211.0.0/22`. Add a network tag to both host VMs if you do not already have one:

```console
$ gcloud compute instances add-tags PRIMARY_HOST_NAME \
  --tags NETWORK_TAGS \
  --zone PRIMARY_ZONE
$ gcloud compute instances add-tags SECONDARY_HOST_NAME \
  --tags NETWORK_TAGS \
  --zone SECONDARY_ZONE
```

```console
$ gcloud compute firewall-rules create RULE_NAME \
  --network NETWORK_NAME \
  --action ALLOW \
  --direction INGRESS \
  --source-ranges 35.191.0.0/16,130.211.0.0/22 \
  --target-tags NETWORK_TAGS \
  --rules tcp:HLTH_CHK_PORT_NUM
```

Example from the source:

```bash
gcloud compute firewall-rules create  fw-allow-health-checks \
--network example-network \
--action ALLOW \
--direction INGRESS \
--source-ranges 35.191.0.0/16,130.211.0.0/22 \
--target-tags cluster-ntwk-tag \
--rules tcp:60000
```

### Configure the load balancer and failover group

Create the backend service:

```console
$ gcloud compute backend-services create BACKEND_SERVICE_NAME \
  --load-balancing-scheme internal \
  --health-checks HEALTH_CHECK_NAME \
  --no-connection-drain-on-failover \
  --drop-traffic-if-unhealthy \
  --failover-ratio 1.0 \
  --region CLUSTER_REGION \
  --global-health-checks
```

Add the primary instance group, then the secondary (failover) instance group:

```console
$ gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --instance-group PRIMARY_IG_NAME \
  --instance-group-zone PRIMARY_ZONE \
  --region CLUSTER_REGION
```

```console
$ gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --instance-group SECONDARY_IG_NAME \
  --instance-group-zone SECONDARY_ZONE \
  --failover \
  --region CLUSTER_REGION
```

Create a forwarding rule with the IP address reserved for the VIP. To access SAP MaxDB from outside the specified region, include the flag `--allow-global-access` in the definition:

```console
$ gcloud compute forwarding-rules create RULE_NAME \
  --load-balancing-scheme internal \
  --address VIP_ADDRESS \
  --subnet CLUSTER_SUBNET \
  --region CLUSTER_REGION \
  --backend-service BACKEND_SERVICE_NAME \
  --ports ALL
```

### Test the load balancer configuration

Backend instance groups do not register as healthy until the Pacemaker cluster configuration is complete, but you can test by setting up a listener that answers the health checks. With `socat`, on both host VMs:

```console
$ sudo yum install -y socat
```

Adapted (not in the official docs): the Pacemaker page keeps firewalld active with only the `high-availability` service; if firewalld is running (`sudo firewall-cmd --state` prints `running`), allow the health check port on each host before the test, because the VPC firewall rule above does not open the host firewall.

```console
$ sudo firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp
$ sudo firewall-cmd --reload
```

Start a `socat` process that listens for 60 seconds on the health check port:

```console
$ sudo timeout 60s socat - TCP-LISTEN:HLTH_CHK_PORT_NUM,fork
```

In Cloud Shell, after waiting a few seconds, check the health of the backend instance groups (both should report `healthState: HEALTHY`):

```console
$ gcloud compute backend-services get-health BACKEND_SERVICE_NAME \
  --region CLUSTER_REGION
```

Alternatively, if port 22 is open for SSH on the host VMs, temporarily change the health check port to 22 (Console: health check **Edit**, **Port**, **Save**, wait a minute or two), run the same `get-health` command, and change the port back to the original number when done.

## Options / Props

### Health check and failover settings in the source

| Setting | Value |
| --- | --- |
| Health check port range | 49152-65535 (private range) |
| `--check-interval` / `--timeout` | `10` / `10` |
| `--unhealthy-threshold` / `--healthy-threshold` | `2` / `2` |
| `--failover-ratio` | `1.0` |
| Health check source ranges | `35.191.0.0/16`, `130.211.0.0/22` |
| Forwarding rule ports | `ALL` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: `firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp` and `firewall-cmd --reload` are added before the `socat` test. The source says "In the RHEL images provided by Google Cloud, the OS firewall service is active by default" and opens only `# firewall-cmd --permanent --add-service=high-availability` (https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel), while the health check probes reach each host on the health check port (the HAProxy listener later uses the same port).
- Source inconsistency: the source writes the health check port as `HEALTHCHECK_PORT_NUM` (health check), `HLTH_CHK_PORT_NUM` (firewall rule and `socat`) and `healthcheck-port-num` (the HAProxy `bind` line on the health check page); all stand for the same single port that you choose for the health check.
- `$` at the start of a line is the source's prompt, not part of the command. The source's example output blocks (address, instance group, health check and backend health) are omitted.
- Your backend instance groups will not register as healthy until you complete the Pacemaker cluster configuration. For cross-region access, see "Internal TCP/UDP Load Balancing" client access in the load balancing docs.
- Include `--allow-global-access` in the forwarding rule only if you need to access the SAP MaxDB system from outside the region of the rule.
- Cloud Load Balancing is covered by the `gcp-load-balancing` skill; `gcloud compute` commands by `gcp-compute`.
- The source also shows the Console steps for editing the health check port; they are omitted.

## Related

- [sap-maxdb-ha-config-rhel-infrastructure.md](./sap-maxdb-ha-config-rhel-infrastructure.md)
- [sap-maxdb-ha-config-rhel-pacemaker.md](./sap-maxdb-ha-config-rhel-pacemaker.md)
- [sap-maxdb-ha-config-rhel-health-check.md](./sap-maxdb-ha-config-rhel-health-check.md)
- [sap-maxdb-ha-config-rhel-cluster-resources.md](./sap-maxdb-ha-config-rhel-cluster-resources.md)
