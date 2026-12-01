---
source: https://docs.cloud.google.com/sap/docs/sap-hana-os-support
---

# Operating systems for SAP HANA on Google Cloud

When choosing an OS for SAP HANA on Google Cloud, confirm that the OS version is certified by SAP and that SAP, the OS vendor and Google Cloud all still support it. Both Red Hat Enterprise Linux (RHEL) and SUSE Linux Enterprise Server (SLES) are certified. This page covers the OS support quick-reference table, the SAP-certified OS versions per machine type with minimum kernel versions, custom OS images, and the required OS clocksource.

## Signature / Usage

### OS clocksource on Compute Engine instances

For SAP HANA on Compute Engine, the required OS clocksource is `TSC`, the default for SLES and RHEL images (SAP note 2753418 - Potential Performance Degradation Due to Timer Fallback, `https://me.sap.com/notes/2753418`). To confirm that `TSC` is active, run:

Adapted (not in the official docs): the file is in the `clocksource0` directory; the source's path omits it.

```sh
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
```

The file prints the clocksource name in lowercase (`tsc`). If the output is not `tsc`, connect by SSH and change the clocksource to `TSC`:

```sh
echo "tsc" | sudo tee /sys/devices/system/clocksource/*/current_clocksource
sudo cp /etc/default/grub /etc/default/grub.backup
sudo sed -i '/GRUB_CMDLINE_LINUX/ s|"| clocksource=tsc"|2' /etc/default/grub
sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```

### Custom operating system images

Use a custom image if the SAP-certified OS version you need is not available as a Google public image. Summary of the procedure (detailed in "Importing Boot Disk Images to Compute Engine"):

1. Prepare your boot disk so it can boot in Compute Engine and so you can access it after it boots.
2. Create and compress the boot disk image file.
3. Upload the image file to Cloud Storage and import it to Compute Engine as a new custom image.
4. Use the imported image to create a VM instance and make sure it boots properly.
5. Optimize the image and install the Linux Guest Environment so the OS can communicate with the metadata server and use additional Compute Engine features.

When moving a RHEL OS from on-premises to Google Cloud, add Red Hat Cloud Access to your Red Hat subscription.

### Choosing an OS

Besides SAP certification, consider: whether the OS version is available from Google Cloud (Compute Engine OS images are configured to work with Google Cloud; otherwise bring your own image (BYOI) and license as a custom image); the licensing options (on-demand or BYOS); the committed use discount option for SLES for SAP images; and whether the version includes integrated high-availability capabilities for Google Cloud.

## Options / Props

### Quick reference: OS support (os-support page)

The table is for quick reference only and does not replace SAP information. OS versions not in the table are not certified by SAP for SAP HANA on Google Cloud. Columns: SAP certified / OS vendor supported / Runs on Google Cloud / Images provided by Google Cloud.

| Operating system | SAP certified | OS vendor supported | Runs on Google Cloud | Images provided by Google Cloud |
| --- | --- | --- | --- | --- |
| RHEL 10.0 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 9.6, 9.4, 9.2, 9.0 for SAP (see RHEL 9.x note) | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 8.10, 8.8, 8.6, 8.4, 8.2, 8.1 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| RHEL 7.9 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA, RHEL ELS Add-On |
| RHEL 7.7, 7.6, 7.4, 7.3 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 16 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 SP7, SP6, SP5, SP4, SP3, SP2, SP1 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 15 for SAP | Yes | Yes | Yes | None |
| SLES 12 SP5 for SAP | Yes | Yes | Yes | On demand, BYOS, GC-HA |
| SLES 12 SP4 for SAP | Yes | Yes | Yes | None |
| SLES 12 SP3, SP2, SP1 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |
| SLES 11 SP4 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |

### Table notes

| Term | Meaning |
| --- | --- |
| BYOS | You can apply your existing subscription or license from the OS vendor to the Google-provided image. The Google image contains enhancements that might not be included if you bring your own OS image. |
| GC-HA | The OS includes integrated high-availability capabilities that are enabled for Google Cloud. |
| None | The OS is not currently available from Google Cloud. You might be able to import it as a custom image if you bring your own subscription (BYOS) or license. |
| On demand | The OS is available from Google Cloud with an on-demand license. |
| RHEL ELS Add-On | Only supported with Extended Lifecycle Support (ELS). See "Append RHEL ELS licenses" for appending the ELS Add-On to RHEL VMs that have on-demand licenses and have reached end of maintenance. |

### SAP-certified OS versions per machine type and minimum kernel (planning guide)

Except where noted, each OS is supported on all certified Compute Engine machine types. The table excludes certified OS versions that are no longer in mainstream support and OS versions that are not specific to SAP. For SLES 15 SP5 and earlier, SAP HANA table load performance can be slower because of a Linux kernel limitation that is optimized in SLES 15 SP6 and later (SUSE knowledge base article "High system CPU during HANA table load in SUSE Linux Enterprise 15 SP5 and earlier").

| OS | Version | Supported SAP-certified machine types | Minimum kernel version |
| --- | --- | --- | --- |
| RHEL for SAP | 10.0 | All | `6.12.0-55.73.1.el10_0.x86_64` for all SAP-certified machine types |
| RHEL for SAP | 9.6 (RHEL 9.x note) | All except X5 | `5.14.0-570.16.1.el9_6`, for X4, C3-metal, and C4-metal |
| RHEL for SAP | 9.4 (RHEL 9.x note) | All except X5 | `5.14.0-427.70.1.el9_4`, for X4, C3-metal, and C4-metal |
| RHEL for SAP | 9.2 (RHEL 9.x note) | All except X4, X5, C3-metal, C4-metal | N/A |
| RHEL for SAP | 9.0 (RHEL 9.x note) | All except X4, X5, C3-metal, C4-metal | N/A |
| RHEL for SAP | 8.10 | All except X5 | `4.18.0-553.58.1.el8_10`, for X4, C3-metal, and C4-metal |
| RHEL for SAP | 8.8 | All except X4, X5, C3-metal, C4-metal | N/A |
| RHEL for SAP | 8.6 | All except X4, X5, C3-metal, C4-metal | N/A |
| RHEL for SAP | 8.4 | All except X4, X5, C3-metal, M4, C4-metal | N/A |
| RHEL for SAP | 8.2 | All except X4, X5, C3-metal, M4, C4-metal | N/A |
| RHEL for SAP | 8.1 | All except X4, X5, C3, M3, M4, C4-metal | N/A |
| RHEL for SAP | 7.9 | All except C4, X4, X5, C3-metal, M4 | N/A |
| SLES for SAP | 16 | All | `6.12.0-16000.35.1`, for X4, X5, C3-metal, and C4-metal |
| SLES for SAP | 15 SP7 | All | `6.4.0-150700.53.3`, for X4, X5, C3-metal, and C4-metal |
| SLES for SAP | 15 SP6 | All except X5 | `6.4.0-150600.23.38.1`, for X4, C3-metal, and C4-metal |
| SLES for SAP | 15 SP5 | All except X5 | `5.14.21-150500.55.94.1`, for X4, C3-metal, and C4-metal |
| SLES for SAP | 15 SP4 | All except X5 | `5.14.21-150400.24.161.1`, for X4, C3-metal, and C4-metal |
| SLES for SAP | 15 SP3 | All except X4, X5, C3-metal, C4-metal | N/A |
| SLES for SAP | 15 SP2 | All except X4, X5, C3-metal, M4, C4-metal | N/A |
| SLES for SAP | 12 SP5 | All except X4, X5, C3-metal, C4-metal | N/A |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-os-support (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0) for the per-machine-type table, custom images and clocksource.
- RHEL 9.x note: before you install any SAP software on RHEL for SAP 9.x, additional packages must be installed on your host machines, especially `chkconfig` and `compat-openssl11`. If you use an image provided by Compute Engine, these packages are installed automatically. See SAP note 3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration (`https://me.sap.com/notes/3108316`).
- To determine which OS version is supported by a specific SAP HANA version or revision, see SAP note 2235581 - SAP HANA: Supported Operating Systems (`https://me.sap.com/notes/2235581`) and the Certified and supported SAP HANA hardware directory (`https://www.sap.com/dmc/exp/2014-09-02-hana-hardware/enEN/#/solutions?filters=iaas;ve:29`). The information in the quick-reference table is subject to change by SAP, the OS providers or Google Cloud.
- OS vendor information: RHEL for SAP Offerings on Certified Cloud Providers (`https://access.redhat.com/articles/3751271`), SUSE Product Support Lifecycle (`https://www.suse.com/lifecycle/`). Compute Engine OS lifecycle and support policy: `https://docs.cloud.google.com/compute/docs/images#operating_system_lifecycle_and_support_policy`.
- The quick-reference table cells link "On demand", "BYOS", "GC-HA" and "None" to the table-notes terms; the source lists the RHEL 9.x and 8.x rows one per version with identical values, merged here.
- The clocksource commands edit `/etc/default/grub` and regenerate the GRUB configuration as root-level changes on a production SAP system: take the backup the source makes and test in a non-production VM first.
- Importing OS images into Compute Engine is covered by the `gcp-compute` skill.
- Corrected from the official docs: the source checks `cat /sys/devices/system/clocksource/current_clocksource` and compares the output with `TSC`; in Linux sysfs the file is `/sys/devices/system/clocksource/clocksource0/current_clocksource` (the source's own change command writes to `/sys/devices/system/clocksource/*/current_clocksource`) and the name is printed in lowercase, `tsc`.

## Related

- [hana-planning-overview.md](./hana-planning-overview.md)
- [hana-fast-restart-planning.md](./hana-fast-restart-planning.md)
