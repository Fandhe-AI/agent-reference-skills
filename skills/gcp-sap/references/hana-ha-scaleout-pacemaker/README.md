# hana-ha-scaleout-pacemaker

| Name | Description | Path |
| --- | --- | --- |
| hana-scaleout-ha-overview | SAP HANA scale-out HA cluster on SLES / RHEL: architecture, prerequisites, network and `nodes.txt` | [hana-scaleout-ha-overview.md](./hana-scaleout-ha-overview.md) |
| hana-scaleout-ha-terraform-deployment | `manual_sap_hana_scaleout_ha.tf` arguments, example modules, `terraform init` / `apply` | [hana-scaleout-ha-terraform-deployment.md](./hana-scaleout-ha-terraform-deployment.md) |
| hana-scaleout-ha-verify-agent | Verify the deployment, retry, Agent for SAP and ST06 checks | [hana-scaleout-ha-verify-agent.md](./hana-scaleout-ha-verify-agent.md) |
| hana-scaleout-ha-host-preparation | Passwordless SSH, autostart, SAP HANA Fast Restart, SUSE agent packages, RHEL `/etc/hosts` | [hana-scaleout-ha-host-preparation.md](./hana-scaleout-ha-host-preparation.md) |
| hana-scaleout-ha-system-replication-hooks | Database backup, system replication, HA/DR provider hooks and sudoers | [hana-scaleout-ha-system-replication-hooks.md](./hana-scaleout-ha-system-replication-hooks.md) |
| hana-scaleout-ha-load-balancer | VIP, instance groups, health check, backend service, forwarding rule and tests | [hana-scaleout-ha-load-balancer.md](./hana-scaleout-ha-load-balancer.md) |
| hana-scaleout-ha-pacemaker-cluster | Pacemaker cluster init / create, RHEL packages, corosync `totem` settings | [hana-scaleout-ha-pacemaker-cluster.md](./hana-scaleout-ha-pacemaker-cluster.md) |
| hana-scaleout-ha-pacemaker-fencing | `fence_gce` fencing, Corosync restart delay, RHEL cluster defaults | [hana-scaleout-ha-pacemaker-fencing.md](./hana-scaleout-ha-pacemaker-fencing.md) |
| hana-scaleout-ha-resources-sles | SLES cluster resources: VIP, health check, SAPHanaTopology, SAPHana, SAPHanaFilesystem | [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md) |
| hana-scaleout-ha-resources-rhel | RHEL cluster resources: Topology, Controller, VIP, constraints, HAProxy, health check | [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md) |
| hana-scaleout-ha-failover-test-support | Failover test, Workload Manager, troubleshooting, support, post-deployment | [hana-scaleout-ha-failover-test-support.md](./hana-scaleout-ha-failover-test-support.md) |
