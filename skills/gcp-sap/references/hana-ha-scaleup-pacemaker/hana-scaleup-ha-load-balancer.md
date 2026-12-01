---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Configure Cloud Load Balancing failover support for the SAP HANA VIP

The internal passthrough Network Load Balancer with failover support routes traffic sent to the virtual IP (VIP, also called floating IP) to the VM that currently hosts the active SAP HANA system, based on a health check. Reserve the VIP, create two unmanaged instance groups, a TCP health check with its firewall rule, a backend service and a forwarding rule. Backend instance groups do not register as healthy until the Pacemaker cluster configuration is complete. Applies to SLES and RHEL; only the `socat` install command differs.

## Signature / Usage

### Reserve the VIP address

If you omit `--addresses`, an address in the specified subnet is chosen:

```console
$ gcloud compute addresses create VIP_NAME \
  --region CLUSTER_REGION --subnet CLUSTER_SUBNET \
  --addresses VIP_ADDRESS
```

```console
$ gcloud compute addresses describe VIP_NAME \
  --region CLUSTER_REGION
```

### Create the instance groups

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

### Create the health check

Choose a port in the private range 49152-65535 to avoid clashing with other services. The interval and timeout are slightly longer than the defaults to increase failover tolerance during Compute Engine live migration events; adjust if necessary:

```console
$ gcloud compute health-checks create tcp HEALTH_CHECK_NAME --port=HEALTHCHECK_PORT_NUM \
  --proxy-header=NONE --check-interval=10 --timeout=10 --unhealthy-threshold=2 \
  --healthy-threshold=2
```

```console
$ gcloud compute health-checks describe HEALTH_CHECK_NAME
```

### Firewall rule for the health checks

Allow the health-check source ranges `35.191.0.0/16` and `130.211.0.0/22` to reach the host VMs on the health check port. Add a network tag to the host VMs if they have none:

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

### Backend service, failover group and forwarding rule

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

```console
$ gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --instance-group PRIMARY_IG_NAME \
  --instance-group-zone PRIMARY_ZONE \
  --region CLUSTER_REGION
```

Add the secondary, failover instance group:

```console
$ gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --instance-group SECONDARY_IG_NAME \
  --instance-group-zone SECONDARY_ZONE \
  --failover \
  --region CLUSTER_REGION
```

Create the forwarding rule with the VIP address. Include `--allow-global-access` if you need to access SAP HANA from outside the region:

```console
$ gcloud compute forwarding-rules create RULE_NAME \
  --load-balancing-scheme internal \
  --address VIP_ADDRESS \
  --subnet CLUSTER_SUBNET \
  --region CLUSTER_REGION \
  --backend-service BACKEND_SERVICE_NAME \
  --ports ALL
```

### Test the load balancer with `socat`

On both host VMs install `socat` (needed later for the cluster resources on SLES), then temporarily listen on the health check port for 60 seconds.

#### SLES

```console
# zypper install -y socat
```

```console
# timeout 60s socat - TCP-LISTEN:HLTH_CHK_PORT_NUM,fork
```

#### RHEL

```console
$ sudo yum install -y socat
```

Adapted (not in the official docs): if firewalld is running on the RHEL hosts (`sudo firewall-cmd --state` prints `running`), allow the health check port in firewalld before the test; the VPC firewall rule above does not open the host firewall (the same port is allowed later for HAProxy).

```console
$ sudo firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp
$ sudo firewall-cmd --reload
```

```console
$ sudo timeout 60s socat - TCP-LISTEN:HLTH_CHK_PORT_NUM,fork
```

After a few seconds, in Cloud Shell check that the backend instance groups report `healthState: HEALTHY`:

```console
$ gcloud compute backend-services get-health BACKEND_SERVICE_NAME \
  --region CLUSTER_REGION
```

### Alternative test on port 22

If port 22 is open on the host VMs, edit the health check in the console to use port 22 temporarily, wait a minute or two, run the same `get-health` command, and change the port back to the original number when done.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. In the RHEL guide the load balancer section comes before the HA packages and Pacemaker setup, and the RHEL guide does not say that `socat` is needed again later (RHEL uses HAProxy as the listener); the SLES guide uses `socat` as the cluster listener.
- For cross-region access to the HA system see Internal TCP/UDP Load Balancing, https://docs.cloud.google.com/load-balancing/docs/internal#client-access. The load balancer concepts themselves are covered by `gcp-load-balancing`; the `gcloud compute` commands by `gcp-compute`; firewall rules by `gcp-networking`.
- Adapted from the official docs: on RHEL, `firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp` and `firewall-cmd --reload` before the `socat` test. This builds on the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic" runs only `firewall-cmd --permanent --add-service=high-availability`, which does not open the health check port that the probes reach; the same port is allowed again on the VIP and health check page (harmless if already allowed).
- The source also shows the example output of `describe`, `list` and `get-health`; omitted.
- The `get-health` outputs in the source show port 80 and instance names of an example deployment.

## Related

- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-cluster-resources.md](./hana-scaleup-ha-cluster-resources.md)
- [hana-scaleup-ha-active-active.md](./hana-scaleup-ha-active-active.md)
