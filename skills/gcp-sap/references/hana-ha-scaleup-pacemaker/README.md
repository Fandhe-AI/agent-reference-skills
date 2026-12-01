# hana-ha-scaleup-pacemaker

| Name | Description | Path |
| --- | --- | --- |
| hana-scaleup-ha-overview | Scale-up HA cluster on SLES / RHEL: system, prerequisites, network, order of procedures | [hana-scaleup-ha-overview.md](./hana-scaleup-ha-overview.md) |
| hana-scaleup-ha-terraform-deployment | `manual_sap_hana_scaleup_ha.tf` arguments, apply, verify the deployed VMs | [hana-scaleup-ha-terraform-deployment.md](./hana-scaleup-ha-terraform-deployment.md) |
| hana-scaleup-ha-hana-setup | Verify SAP HANA and the Agent for SAP, disable autostart, SSH keys, backups | [hana-scaleup-ha-hana-setup.md](./hana-scaleup-ha-hana-setup.md) |
| hana-scaleup-ha-fast-restart | SAP HANA Fast Restart: tmpfs manual steps and the automation script | [hana-scaleup-ha-fast-restart.md](./hana-scaleup-ha-fast-restart.md) |
| hana-scaleup-ha-system-replication | Enable and register SAP HANA system replication, validate status | [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md) |
| hana-scaleup-ha-hadr-hooks | SAP HANA HA/DR provider hooks, `global.ini` and sudoers per OS version | [hana-scaleup-ha-hadr-hooks.md](./hana-scaleup-ha-hadr-hooks.md) |
| hana-scaleup-ha-load-balancer | VIP, instance groups, health check and internal load balancer failover | [hana-scaleup-ha-load-balancer.md](./hana-scaleup-ha-load-balancer.md) |
| hana-scaleup-ha-pacemaker-cluster | SLES: SAPHanaSR packages, Corosync configuration, `crm cluster init` / `join` | [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md) |
| hana-scaleup-ha-pacemaker-cluster-rhel | RHEL: `pcs` packages, `pcsd`, cluster setup, `corosync.conf` | [hana-scaleup-ha-pacemaker-cluster-rhel.md](./hana-scaleup-ha-pacemaker-cluster-rhel.md) |
| hana-scaleup-ha-sbd | SBD LUN and iSCSI targets for SBD-based fencing | [hana-scaleup-ha-sbd.md](./hana-scaleup-ha-sbd.md) |
| hana-scaleup-ha-fencing | `fence_gce` and SBD fence devices, cluster properties, Corosync restart delay | [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md) |
| hana-scaleup-ha-cluster-resources | SAPHanaTopology, SAPHana / SAPHanaController, SAPHanaFilesystem resources | [hana-scaleup-ha-cluster-resources.md](./hana-scaleup-ha-cluster-resources.md) |
| hana-scaleup-ha-vip-healthcheck | VIP and health-check resources, constraints, cluster activation | [hana-scaleup-ha-vip-healthcheck.md](./hana-scaleup-ha-vip-healthcheck.md) |
| hana-scaleup-ha-failover-test | Simulate a primary failure with iptables and confirm the takeover | [hana-scaleup-ha-failover-test.md](./hana-scaleup-ha-failover-test.md) |
| hana-scaleup-ha-active-active | HANA Active/Active (Read Enabled): secondary VIP, load balancer, SLES Pacemaker | [hana-scaleup-ha-active-active.md](./hana-scaleup-ha-active-active.md) |
| hana-scaleup-ha-active-active-rhel-pacemaker | RHEL Pacemaker for Active/Active: HAProxy instances, secondary VIP group | [hana-scaleup-ha-active-active-rhel-pacemaker.md](./hana-scaleup-ha-active-active-rhel-pacemaker.md) |
| hana-scaleup-ha-support-operations | Troubleshooting, support requirements, post-deployment tasks, next steps | [hana-scaleup-ha-support-operations.md](./hana-scaleup-ha-support-operations.md) |
