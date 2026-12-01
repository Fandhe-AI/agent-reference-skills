---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Configure HANA Active/Active (Read Enabled) in the Pacemaker cluster

Optional. Starting with SAP HANA 2.0 SPS1 you can configure HANA Active/Active (Read Enabled) in a Pacemaker cluster (see the SAP HANA high-availability planning guide, https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide#sap_hana_activeactive_read_enabled). It adds a second VIP, load balancer and health check for the secondary system, re-registers the secondary with operation mode `logreplay_readaccess`, and adds a second resource group to the cluster. The RHEL Pacemaker part (HAProxy instances) is on its own page.

## Signature / Usage

### Load balancing for the secondary host (SLES and RHEL)

Reserve a VIP for the secondary system (omit `--addresses` to get an address from the subnet), create a health check on a different port from the primary's (private range 49152-65535), and create an additional backend service that uses the same instance groups as the primary system's backend:

```console
$ gcloud compute addresses create secondary-vip-name \
  --region cluster-region --subnet cluster-subnet \
  --addresses secondary-vip-address
```

```console
$ gcloud compute health-checks create tcp secondary-health-check-name \
  --port=secondary-healthcheck-port-num \
  --proxy-header=NONE --check-interval=10 --timeout=10 --unhealthy-threshold=2 \
  --healthy-threshold=2
```

```console
$ gcloud compute backend-services create secondary-backend-service-name \
  --load-balancing-scheme internal \
  --health-checks secondary-health-check-name \
  --no-connection-drain-on-failover \
  --drop-traffic-if-unhealthy \
  --failover-ratio 1.0 \
  --region cluster-region \
  --global-health-checks
```

```console
$ gcloud compute backend-services add-backend secondary-backend-service-name \
  --instance-group primary-ig-name \
  --instance-group-zone primary-zone \
  --region cluster-region
```

```console
$ gcloud compute backend-services add-backend secondary-backend-service-name \
  --instance-group secondary-ig-name \
  --instance-group-zone secondary-zone \
  --failover \
  --region cluster-region
```

Adapted (not in the official docs): the firewall rule of the load balancer page allows only the primary health check port; this rule, the load balancer page's command with the secondary port, lets the health check probes reach `secondary-healthcheck-port-num`, which the secondary backend service needs because it drops traffic to unhealthy backends. `SECONDARY_RULE_NAME` must differ from the primary rule's name.

```console
$ gcloud compute firewall-rules create SECONDARY_RULE_NAME \
  --network NETWORK_NAME \
  --action ALLOW \
  --direction INGRESS \
  --source-ranges 35.191.0.0/16,130.211.0.0/22 \
  --target-tags NETWORK_TAGS \
  --rules tcp:secondary-healthcheck-port-num
```

Create the forwarding rule with the secondary VIP address (add `--allow-global-access` to reach the HANA secondary from outside the region):

```console
$ gcloud compute forwarding-rules create secondary-rule-name \
  --load-balancing-scheme internal \
  --address secondary-vip-name \
  --subnet cluster-subnet \
  --region cluster-region \
  --backend-service secondary-backend-service-name \
  --ports ALL
```

### Enable Active/Active (Read Enabled) on the secondary host

As root put the cluster in maintenance mode. SLES:

```console
# crm configure property maintenance-mode="true"
```

RHEL:

```console
$ pcs property set maintenance-mode=true
```

As `SID_LCadm` stop SAP HANA, re-register the secondary with the operation mode `logreplay_readaccess`, start it and confirm the synchronization status is `ACTIVE` (expected output `overall_replication_status=ACTIVE`):

```console
> HDB stop
```

```console
> hdbnsutil -sr_register --remoteHost=primary-host-name --remoteInstance=inst_num \
 --replicationMode=syncmem --operationMode=logreplay_readaccess --name=secondary-host-name
```

```console
> HDB start
```

```console
> cdpy; python systemReplicationStatus.py --sapcontrol=1 | grep overall_replication_status
```

### Configure Pacemaker: SLES

As root create the local IP resource for the secondary VIP, the helper health-check resource (`socat` listener) and a group, then the colocation constraint:

```console
# crm configure primitive rsc_vip_int-secondary IPaddr2 \
  params ip=secondary-vip-address cidr_netmask=32 nic="lo" \
  op monitor interval=3600s timeout=60s
```

```console
# crm configure primitive rsc_healthcheck-secondary anything \
 params binfile="/usr/bin/socat" \
 cmdline_options="-U TCP-LISTEN:secondary-healthcheck-port-num,backlog=10,fork,reuseaddr /dev/null" \
 op monitor timeout=20s interval=10s \
 op_params depth=0
```

```console
# crm configure group g-secondary rsc_vip_int-secondary rsc_healthcheck-secondary meta resource-stickiness=0
```

SLES for SAP 15 SP5 or earlier:

```console
# crm configure colocation col_saphana_secondary 4000: g-secondary:Started \
 msl_SAPHana_SID_HDBinst_num:Slave
```

SLES for SAP 15 SP6 or later:

```console
# crm configure colocation col_saphana_secondary 4000: g-secondary:Started \
 mst_SAPHana_SID_HDBinst_num:Unpromoted
```

Exit maintenance mode and check the status; a `g-secondary` resource group appears for the secondary VIP resources:

```console
# crm configure property maintenance-mode="false"
```

```console
# crm status
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. The gcloud and SAP HANA steps are the same on both OSs; Pacemaker is configured with `crm` + `socat` on SLES (above) and `pcs` + HAProxy `haproxy@` instances on RHEL (separate page).
- For cross-region access to the HA system see Internal TCP/UDP Load Balancing, https://docs.cloud.google.com/load-balancing/docs/internal#client-access. The load balancer concepts are covered by `gcp-load-balancing`; the `gcloud compute` commands by `gcp-compute`.
- Maintenance mode, `hdbnsutil -sr_register` and `HDB stop` run against a production SAP system; test in a non-production cluster first.
- The source also shows example `crm status` / `pcs status` output with the `g-secondary` group; omitted.
- Adapted from the official docs: the source step "Create a Compute Engine health check" (`gcloud compute health-checks create tcp secondary-health-check-name --port=secondary-healthcheck-port-num ...`) says "The port should be different from the one configured for the health check used for the HANA primary system access" but creates no firewall rule for it; the rule above reuses the load balancer page's `gcloud compute firewall-rules create` command (health check ranges `35.191.0.0/16` and `130.211.0.0/22`) with `secondary-healthcheck-port-num`.

## Related

- [hana-scaleup-ha-active-active-rhel-pacemaker.md](./hana-scaleup-ha-active-active-rhel-pacemaker.md)
- [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md)
- [hana-scaleup-ha-load-balancer.md](./hana-scaleup-ha-load-balancer.md)
