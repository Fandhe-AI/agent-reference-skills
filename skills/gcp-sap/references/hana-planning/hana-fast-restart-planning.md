---
source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide
---

# SAP HANA Fast Restart option: planning and OS settings

For SAP HANA 2.0 SP04 and later, Google Cloud strongly recommends the SAP HANA Fast Restart option. It reduces restart time when SAP HANA terminates but the OS remains running, by using SAP HANA persistent memory functionality to preserve MAIN data fragments of column store tables in DRAM that is mapped to the `tmpfs` file system.

## Signature / Usage

### Enabling

The option is automatically enabled if you deploy SAP HANA with Google Cloud's Terraform module `sap_hana` or `sap_hana_ha`, version `202309280828` or later. To enable it manually, see "Enable the SAP HANA Fast Restart option" (`https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config#enable-hana-fast-restart`), summarized in `hana-fast-restart-config.md` in the `hana-operations` category.

### Required OS settings

SAP HANA Fast Restart needs the OS tuned as SAP requires. If you use Google Cloud's Terraform configuration files, the kernel settings are set for you. Otherwise follow SAP's guidance for RHEL and SLES, paying particular attention to `numa_balancing` and `transparent_hugepage`.

- RHEL: use the `sap-hana` tuned profile, if it is available. See SAP notes 3562919 (RHEL 10), 3108302 (RHEL 9), 2777782 (RHEL 8) and 2292690 (RHEL 7), each titled "SAP HANA DB: Recommended OS Settings for RHEL <n>" (`https://me.sap.com/notes/3562919`, `https://me.sap.com/notes/3108302`, `https://me.sap.com/notes/2777782`, `https://me.sap.com/notes/2292690`).
- SLES: use the `saptune` tool from SUSE to apply all recommended SAP HANA settings, including both kernel parameters:

```text
saptune solution apply HANA
```

SAP notes for SLES: 3577842 (SLES 16 / SLES for SAP Applications 16, `https://me.sap.com/notes/3577842`), 2684254 (SLES 15, `https://me.sap.com/notes/2684254`) and 2205917 (SLES 12, `https://me.sap.com/notes/2205917`), each titled "SAP HANA DB: Recommended OS settings for SLES <n> / SLES for SAP Applications <n>".

### Memory-error recovery with Fast Restart

Enabling Fast Restart on instances of the M2, M3 and M4 memory-optimized machine families (and M4N, as listed below) reduces the time SAP HANA takes to recover from uncorrectable memory errors. Using Intel processor capabilities, these machine types can keep running when uncorrectable errors occur in the memory subsystem. If Fast Restart is enabled when the error occurs, the affected SAP HANA process restarts, but the whole database does not need to be reloaded, only the affected file block.

Operating systems (with the required kernel patches):

- SLES for SAP 12 SP3 or later (included in Compute Engine public images with a build date of v202103* or later). To apply the latest kernel patches to an existing deployment, follow your standard update process, for example `sudo zypper refresh` and `sudo zypper update`.
- RHEL for SAP 8.4 or later.

## Options / Props

### Machine types that support memory-error recovery

| Family | Machine types |
| --- | --- |
| M4N | `m4n-hypermem-16`, `m4n-hypermem-32`, `m4n-hypermem-64`, `m4n-megamem-28`, `m4n-megamem-56`, `m4n-megamem-112`, `m4n-megamem-224`, `m4n-ultramem-56`, `m4n-ultramem-112`, `m4n-ultramem-224` |
| M4 | `m4-hypermem-16`, `m4-hypermem-32`, `m4-hypermem-64`, `m4-megamem-28`, `m4-megamem-56`, `m4-megamem-112`, `m4-megamem-224`, `m4-ultramem-56`, `m4-ultramem-112`, `m4-ultramem-224` |
| M3 | `m3-ultramem-32`, `m3-ultramem-64`, `m3-ultramem-128`, `m3-megamem-64`, `m3-megamem-128` |
| M2 | `m2-ultramem-208`, `m2-ultramem-416`, `m2-megamem-416`, `m2-hypermem-416` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source shows `saptune solution apply HANA` in a fence without a language tag; it is shown here as `text`. It is a root-level tuning change on a production SAP system: test it on a non-production system first.
- The SAP note numbers and links are copied as the source writes them; SAP Notes need an S-user login and were not checked.
- Compute Engine M-series machine types belong to the `gcp-compute` skill.

## Related

- [hana-os-support.md](./hana-os-support.md)
- [hana-disk-storage.md](./hana-disk-storage.md)
