---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide
---

# SAP HANA scale-out with host auto-failover: perform a failover test

After the system is deployed (Terraform guide, or the manual SLES guide), test the failover function by stopping SAP HANA on a worker host so that a standby host takes over. The procedure is the same in both guides.

## Signature / Usage

`HDB stop` initiates a graceful shutdown of SAP HANA and detaches the disks from the host, which enables a relatively quick failover. To simulate a failure of the entire VM instead, the source gives `sudo ip link set eth0 down`, which shuts down the network interface of the VM; failover then takes longer because the system performs additional processing to confirm that the host is down and to move the disks.

1. Connect to the VM of a worker host by SSH (VM instances page or your preferred method).
2. Switch to the SAP HANA operating system user; replace `SID_LC` with the lowercase value of `sap_hana_sid` from the Terraform configuration (`HS4` in the example):

```bash
su - SID_LCadm
```

3. Simulate a failure by stopping SAP HANA. This triggers a failover: the disks are detached from the failed host and reattached to the standby host; the failed host is restarted and becomes a standby host.

```bash
HDB stop
```

4. After allowing time for the takeover to complete, connect by SSH to the host that took over for the failed host and switch to root:

```bash
sudo su -
```

5. Display the disk file system information. The `/hana/data` and `/hana/log` directories from the failed host are now mounted to the host that took over (excerpt of the source's sample output from `hana-scaleout-w-failoverw4`):

```bash
df -h
```

```text
/dev/mapper/vg_hana_data-data      414G  8.1G  406G   2% /hana/data/HS4/mnt00002
/dev/mapper/vg_hana_log-log        104G  5.1G   99G   5% /hana/log/HS4/mnt00002
```

6. In SAP HANA Studio, open the **Landscape** view of the SAP HANA system and confirm that the failover was successful: the status of the hosts involved is `INFO`, and the **Index Server Role (Actual)** column shows the failed host as the new standby host.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Terraform guide words step 6 "should show / should be"; the manual SLES guide words it "must be / must show". The meaning is the same.
- `HDB stop` and `ip link set eth0 down` stop SAP HANA or the network of a real host and move its disks; run the test on a non-production system first, never on a production host.
- SAP HANA Studio belongs to SAP's documentation; Compute Engine disk attach / detach behavior belongs to the gcp-compute skill.

## Related

- [hana-scaleout-standby-overview.md](./hana-scaleout-standby-overview.md)
- [hana-scaleout-standby-terraform-deploy-verify.md](./hana-scaleout-standby-terraform-deploy-verify.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
