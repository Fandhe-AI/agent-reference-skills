---
source: https://docs.cloud.google.com/sap/docs/netweaver-os-support
---

# Operating system support for SAP NetWeaver on Google Cloud

Quick-reference table of the OS versions certified or pending certification by SAP for SAP NetWeaver on Google Cloud, with vendor support, Google Cloud support and the images Google Cloud provides.

When choosing an OS for SAP NetWeaver on Google Cloud, in addition to confirming that the OS version is certified by SAP, confirm that all three companies (SAP, the OS vendor, and Google Cloud) still support it. Also consider whether the OS version is available from Google Cloud (if not, bring your own OS image (BYOI) and license; BYOI images are Compute Engine custom images), the licensing options (on-demand or bring-your-own-subscription, BYOS), whether the integrated high-availability capabilities are enabled for Google Cloud, and the committed use discount option for SLES for SAP images.

Certified operating systems: Red Hat Enterprise Linux (RHEL), SUSE Linux Enterprise Server (SLES), Microsoft Windows Server, and Oracle Linux.

## Signature / Usage

To see the Compute Engine OS images, list the images in your project.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/list (gcloud 593.0.0 help)

```bash
gcloud compute images list
```

## Options / Props

The table is for quick reference only and does not replace or supersede SAP information regarding which operating systems SAP supports for SAP NetWeaver on Google Cloud; it is subject to change by SAP, the OS providers, or Google Cloud. The OS versions are certified or are pending certification by SAP.

In the "Images" column: On demand, BYOS, GC-HA and RHEL ELS Add-On are defined in the legend below. "None" means the OS is not currently available from Google Cloud.

| Operating system | SAP certified | OS vendor supported | Runs on Google Cloud | Images provided by Google Cloud |
| --- | --- | --- | --- | --- |
| RHEL 10.0 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 9.6 for SAP (Note) | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 9.4 for SAP (Note) | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 9.2 for SAP (Note) | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 9.0 for SAP (Note) | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.10 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.8 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.6 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.4 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.2 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.1 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 7.9 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA, RHEL ELS Add-On |
| RHEL 7.7 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| RHEL 7.6 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| RHEL 7.5 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| RHEL 7.4 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| RHEL 6 | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 16 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP7 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP6 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP5 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP4 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP3 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP2 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP1 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 for SAP | Yes | Yes | Yes | None |
| SLES 12 SP5 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 12 SP4 for SAP | Yes | Yes | Yes | None |
| SLES 12 SP3 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 12 SP2 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 12 SP1 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 11 SP4 for SAP | Yes | Yes | Deprecated | Discontinued |
| Oracle Linux 9 (with UEK) | Yes | Yes | Yes | On demand, BYOS |
| Oracle Linux 8 (with UEK) | Yes | Yes | Yes | On demand, BYOS |
| Windows Server 2025 | Yes | Yes | Yes | On demand |
| Windows Server 2022 | Yes | Yes | Yes | On demand |
| Windows Server 2019 | Yes | Yes | Yes | On demand |
| Windows Server 2016 | Yes | Yes | Yes | On demand |

### Table legend

| Term | Meaning |
| --- | --- |
| BYOS | You can apply your existing subscription or license from the OS vendor to the Google-provided OS image. The image provided by Google Cloud contains enhancements that might not be included if you bring your own OS image |
| GC-HA | This OS includes integrated high-availability capabilities that are enabled for Google Cloud |
| None | This OS is not currently available from Google Cloud. You might be able to import it as a custom image if you bring your own subscription (BYOS) or license from the OS vendor |
| On demand | This OS is available from Google Cloud with an on-demand license |
| RHEL ELS Add-On | Only supported with Extended Lifecycle Support (ELS). The source links Append RHEL ELS licenses for RHEL VMs with on-demand licenses whose images have reached end of maintenance |
| Note (RHEL 9.x) | Before you install any SAP software on RHEL for SAP 9.x, additional packages must be installed on your host machines, especially `chkconfig` and `compat-openssl11`. If you use an image provided by Compute Engine, these packages are installed automatically |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-os-support (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/list (gcloud 593.0.0 help; Snippet taken from there because the source page has no code block)
- Deprecated: RHEL 7.4 to 7.7 for SAP and RHEL 6 are shown as "Deprecated" / "Discontinued" in the table (the source gives no dates).
- For the RHEL 9.x note, the source refers to SAP Note [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316).
- To confirm SAP support for an operating system for SAP NetWeaver, the source lists: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [2799900 - Central Technical Note for Oracle Database 19c](https://me.sap.com/notes/2799900); the SAP Product Availability Matrix (https://apps.support.sap.com/sap/support/pam).
- OS vendor lifecycle information from the source: RHEL for SAP Offerings on Certified Cloud Providers (https://access.redhat.com/articles/3751271), Red Hat Enterprise Linux Life Cycle (https://access.redhat.com/support/policy/updates/errata/), SUSE Product Support Lifecycle (https://www.suse.com/lifecycle/), Microsoft Lifecycle Policy (https://support.microsoft.com/en-us/lifecycle/search/1163), Oracle Linux Cloud Images (https://yum.oracle.com/oracle-linux-templates.html).
- Compute Engine images and the operating system lifecycle and support policy are covered by the gcp-compute skill; the source links https://docs.cloud.google.com/compute/docs/images#lifecycle_policy and https://docs.cloud.google.com/compute/docs/images#os-details.

## Related

- [netweaver-planning-overview.md](./netweaver-planning-overview.md)
- [netweaver-ha-planning-guide.md](./netweaver-ha-planning-guide.md)
