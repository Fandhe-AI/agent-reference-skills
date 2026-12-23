# System Recovery

Procedures to restore the DGX Spark operating system and firmware to factory defaults. Recovery addresses system corruption, configuration errors, and other issues preventing normal operation.

Applies only to DGX Spark Founders Edition. OEM variants have different recovery procedures available from their respective manufacturers.

## Prerequisites

- USB flash drive (minimum 16GB capacity)
- Keyboard and display connected to the device
- Recovery media downloaded from developer.nvidia.com

## Signature / Usage

Recovery process overview:

```text
1. Download recovery media (tar.gz) from the
   "DGX Spark System Recovery Image" page on the NVIDIA driver portal.
2. Extract the archive and create a bootable USB drive:
   - Windows: CreateUSBKey.cmd
   - Linux:   CreateUSBKey.sh
   - macOS:   CreateUSBKeyMacOS.sh
3. Disconnect external storage, insert the USB drive, power on while
   holding Esc or Del to enter UEFI settings.
4. Restore UEFI defaults: Save & Exit > Restore Defaults > confirm > save and reset.
5. Enable Secure Boot: Security > confirm Secure Boot enabled >
   Restore Factory Keys > save and reset.
6. Re-enter UEFI, Boot Override > select the USB drive, follow on-screen
   instructions to reflash firmware and reinstall the OS.
7. On the welcome screen press Enter (Esc to cancel), select
   [START RECOVERY] on the warning screen, monitor SSD reflash progress,
   then review completion status and restart the device.
```

### Reset a Locked NVMe SSD

If the NVMe SSD is locked with a TCG Storage password that you no longer have, reset the drive with its Physical Security ID (PSID) before you re-image the system.

Warning: a PSID revert permanently erases all data on the SSD and resets its security settings. It does not recover the password or your files. Continue only if you accept losing all data on the drive.

1. Locate the PSID. Power off the DGX Spark and disconnect the power supply before opening the enclosure. Remove the magnetically attached rubber base pad and the four corner screws, then carefully lift the cover (wires are attached near the vented side). Locate the NVMe SSD without disturbing its thermal pads. Scan the Data Matrix code marked PSID (on the DGX Spark SSD, the lower-left of the three codes; identify it by the PSID label). Record the PSID, then reassemble before reconnecting power.
2. Boot the Ubuntu live environment from a bootable USB (select Try Ubuntu) and open a terminal. Skip the drive-mounting and chroot steps in System Repair. The target SSD partitions must remain unmounted.
3. Download the source ZIP from the Drive Trust Alliance sedutil repository (Code → Download ZIP). In the directory containing `sedutil-master.zip`, build it on the DGX Spark so the executable matches ARM64:

```
sudo apt update
sudo apt install build-essential autoconf automake libtool unzip

unzip sedutil-master.zip
cd sedutil-master/

autoreconf -i
./configure --enable-silent-rules
make
```

Scan for supported drives and list the block devices, then confirm the target SSD's model, serial number, and device path:

```
sudo ./sedutil-cli --scan
```

```
lsblk -o NAME,MODEL,SERIAL,SIZE,TYPE,MOUNTPOINTS
```

The following commands use `/dev/nvme0` as an example; replace it with the device path reported by `sedutil-cli --scan`. Query the drive's security status:

```
sudo ./sedutil-cli --query /dev/nvme0
```

Before continuing, confirm that no partitions on the target SSD are mounted, and unmount any that are. If the drive is not detected or sedutil reports that it is unsupported, stop and resolve that issue before attempting a reset.

Warning: this command permanently erases the selected SSD. Verify the device path and PSID before running it. Replace `<PSID>` with the PSID from the SSD label, using uppercase letters and no spaces or dashes:

Adapted (not in the official docs): the placeholder is quoted, because the shell reads a bare `<PSID> /dev/nvme0` as redirections.

```
sudo ./sedutil-cli --yesIreallywanttoERASEALLmydatausingthePSID "<PSID>" /dev/nvme0
```

Wait for `INFO: revertTper completed successfully`. `NOT_AUTHORIZED` means the PSID was entered incorrectly: verify it on the label and run the command again. For any other error, stop and investigate. After the reset succeeds, shut down the live environment, download the latest recovery media for your device, create a recovery USB, and re-image the system. Founders Edition follows the recovery process on this page; other manufacturers' systems use that manufacturer's media and instructions.

## Notes

- Creating the bootable USB drive completely erases its existing contents; back up data beforehand.
- Use wired USB keyboards for UEFI navigation; some Bluetooth keyboards do not function during this phase.
- Applies only to Founders Edition hardware.
- Adapted from the official docs: the `"<PSID>"` placeholder in the `sedutil-cli` command was quoted.
- Source: https://docs.nvidia.com/dgx/dgx-spark/system-recovery.html (retrieved 2026-12-23)
- Recovery restores factory state and erases the internal SSD. To repair the installed system or back up files without erasing the SSD, see [System Repair](./boot-repair.md).

## Related

- [System Repair](./boot-repair.md)
- [OS and Component Update](./os-and-component-update.md)
