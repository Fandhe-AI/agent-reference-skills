---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Configure the Cloud Load Balancing failover support for the SAP HANA VIP

`HEALTHCHECK_PORT_NUM`, `HLTH_CHK_PORT_NUM` and the RHEL resources page's `healthcheck-port-num` are the same health check port (the SLES resources page uses `HEALTHCHECK_PORT_NUM`). The Terraform page's arguments (`sap_vip`, instance groups, `loadbalancer_name`) overlap these manual steps; the source does not say when each applies. The internal passthrough Network Load Balancer with failover support routes traffic to the active host of the SAP HANA cluster based on a health check service. The virtual IP (VIP), also called floating IP, follows the active SAP HANA system. Reserve the VIP address, create unmanaged instance groups for the primary and secondary master host VMs, a TCP health check with a firewall rule, the backend service and the forwarding rule, then test with a temporary listener. Applies to SLES and RHEL; only the `socat` install and listener commands differ.

## Signature / Usage

Reserve the VIP address that applications use to access SAP HANA (if you omit `--addresses`, an address in the subnet is chosen) and confirm the reservation:

```console
$ gcloud compute addresses create VIP_NAME \
  --region CLUSTER_REGION --subnet CLUSTER_SUBNET \
  --addresses VIP_ADDRESS
```

```console
$ gcloud compute addresses describe VIP_NAME \
  --region CLUSTER_REGION
```

Create two unmanaged instance groups and assign the primary master host VM to one and the secondary master host VM to the other:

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

Create the health check. Choose a port in the private range 49152-65535 to avoid clashing with other services; the check-interval and timeout are slightly longer than the defaults to increase failover tolerance during Compute Engine live migration events (adjust if necessary):

```console
$ gcloud compute health-checks create tcp HEALTH_CHECK_NAME --port=HEALTHCHECK_PORT_NUM \
  --proxy-header=NONE --check-interval=10 --timeout=10 --unhealthy-threshold=2 \
  --healthy-threshold=2
```

```console
$ gcloud compute health-checks describe HEALTH_CHECK_NAME
```

Allow the Compute Engine health check ranges `35.191.0.0/16` and `130.211.0.0/22` to reach the host VMs on the health check port (add a network tag to the host VMs first if they have none, then create the rule if you don't already have one):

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

For example:

```bash
gcloud compute firewall-rules create  fw-allow-health-checks \
--network example-network \
--action ALLOW \
--direction INGRESS \
--source-ranges 35.191.0.0/16,130.211.0.0/22 \
--target-tags cluster-ntwk-tag \
--rules tcp:60000
```

Create the load balancer backend service, add the primary instance group, add the secondary instance group as the failover group, and create the forwarding rule with the VIP address (add `--allow-global-access` to the forwarding rule if you need to reach SAP HANA from outside the specified region):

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

```console
$ gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --instance-group SECONDARY_IG_NAME \
  --instance-group-zone SECONDARY_ZONE \
  --failover \
  --region CLUSTER_REGION
```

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

The backend instance groups don't register as healthy until the Pacemaker configuration is complete, but you can test the load balancer with a listener. Temporarily listen on the health check port with `socat` on both primary and secondary master host VMs for 60 seconds, wait a few seconds for the health check, and check the backend health in Cloud Shell:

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

Adapted (not in the official docs): if firewalld is running on the RHEL hosts (`sudo firewall-cmd --state` prints `running`), allow the health check port in firewalld before the test; the VPC firewall rule above does not open the host firewall (the permanent rule also covers the HAProxy listener that answers the health check later).

```console
$ sudo firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp
$ sudo firewall-cmd --reload
```

```console
$ sudo timeout 60s socat - TCP-LISTEN:HLTH_CHK_PORT_NUM,fork
```

#### Both SLES and RHEL

```console
$ gcloud compute backend-services get-health BACKEND_SERVICE_NAME \
  --region CLUSTER_REGION
```

Alternatively, if port 22 is open for SSH on the host VMs, temporarily change the health check port to 22 in the console (**Edit**, **Port**, **Save**, wait a minute or two), run the same `get-health` command, and change the port back to the original number when done. A healthy result lists `healthState: HEALTHY` for both instance groups.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Cross-region access to the HA system: https://docs.cloud.google.com/load-balancing/docs/internal#client-access. Reserving a static IP: https://docs.cloud.google.com/vpc/docs/reserve-static-internal-ip-address. Health check firewall rules: https://docs.cloud.google.com/load-balancing/docs/health-checks#fw-rule.
- These commands change a production VPC and load balancer configuration; try them in a non-production project first. The firewall rule opens the health check port only to the Google health check ranges, as the source writes it.
- The source also shows the console steps for the port 22 test and the example outputs of `addresses describe`, `instance-groups unmanaged list`, `health-checks describe` and `get-health`; not repeated here.
- The SLES guide installs `socat` as root (`# zypper install -y socat`) and notes it is needed later for the cluster resources; the RHEL guide uses `yum` and installs HAProxy as the listener later (see the RHEL resources page).
- Adapted from the official docs: on RHEL, `firewall-cmd --permanent --add-port=HLTH_CHK_PORT_NUM/tcp` and `firewall-cmd --reload` before the `socat` test. The step builds on the RHEL guide's Pacemaker step "In the RHEL-for-SAP images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic", which runs only `firewall-cmd --permanent --add-service=high-availability`, so the health check probes to the host's health check port would otherwise be blocked. The same step is on the scale-up load balancer page (`hana-scaleup-ha-load-balancer.md` in the `hana-ha-scaleup-pacemaker` category).
- Boundary: gcloud `compute` commands, instance groups, backend services and forwarding rules are covered by `gcp-compute`; Cloud Load Balancing concepts by `gcp-load-balancing`; VPC firewall rules by `gcp-networking`.

## Related

- [hana-scaleout-ha-system-replication-hooks.md](./hana-scaleout-ha-system-replication-hooks.md)
- [hana-scaleout-ha-pacemaker-cluster.md](./hana-scaleout-ha-pacemaker-cluster.md)
- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
