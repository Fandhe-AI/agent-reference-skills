---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/copy-file-system
---

# Copy the source machine's file system

Modernization of an application component requires a copy of the source machine's file system on the local machine. The Migrate to Containers CLI reaches Linux source machines by direct SSH or by `gcloud`, applies filters to reduce the size of the copy, and for Windows source machines needs disk images in VHD or VHDX format that you export yourself.

## Signature / Usage

### Linux: direct SSH

Brackets mark the optional `USERNAME@` part of the host argument.

```text
./m2c copy ssh [USERNAME@]HOSTNAME \
  -i PATH_TO_PRIVATE_KEY \
  -o OUTPUT_FILESYSTEM_DIR
```

### Linux: gcloud (source machine with a public IP)

```bash
./m2c copy gcloud \
  -p PROJECT_ID \
  -z ZONE \
  -n VM_NAME \
  -o OUTPUT_FILESYSTEM_DIR
```

### Reduce the size of the copied file system

Get a list of the default filters, then edit `filters.txt` to remove irrelevant directories (`rsync` filter rule format):

```bash
./m2c copy default-filters > filters.txt
```

Pass the filter file with `--filters`. Direct SSH:

```text
./m2c copy ssh [USERNAME@]HOSTNAME \
  -i PATH_TO_PRIVATE_KEY \
  -o OUTPUT_FILESYSTEM_DIR \
  --filters filters.txt
```

gcloud:

```bash
./m2c copy gcloud \
  -p PROJECT_ID \
  -z ZONE \
  -n VM_NAME \
  -o OUTPUT_FILESYSTEM_DIR \
  --filters filters.txt
```

### Windows: export an image from Compute Engine and download it

Export the image to Cloud Storage (`DESTINATION_URI` is the Cloud Storage URI destination for the exported image file, `IMAGE_NAME` the disk image to export):

```bash
gcloud compute images export \
  --export-format vhdx \
  --destination-uri DESTINATION_URI \
  --image IMAGE_NAME
```

Download the image on the local machine (`LOCAL_PATH` is the local folder):

```bash
gcloud storage cp DESTINATION_URI LOCAL_PATH
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
|---|---|
| `USERNAME` / `HOSTNAME` | your username / the hostname |
| `PATH_TO_PRIVATE_KEY` | the path to the private key |
| `OUTPUT_FILESYSTEM_DIR` | the path of the output directory on the local machine where the source file system is copied |
| `PROJECT_ID` / `ZONE` / `VM_NAME` | project ID / zone of the VM / name of the source VM |

### Flags for a source machine without a public IP

| Flag | When to use |
|---|---|
| `--internal-ip` | The CLI runs from a machine in the same internal network |
| `--tunnel-through-iap` | The CLI runs on a different network |

### Windows disk image export by platform

| Source platform | Source guidance |
|---|---|
| Compute Engine VM disk | First create an image from the disk, then export the image to the local machine (commands above) |
| Amazon EC2 | See "Exporting an instance as a VM using VM Import/Export"; when you create the JSON file for exporting an image, omit the `ContainerFormat` field and set `DiskImageFormat` to `"VHD"` |
| Azure Cloud Compute | See "Download a Windows VHD from Azure" |
| VMware | Export an image to a VMDK file, then convert the VMDK file to a VHD file with a third-party tool such as qemu-img |

## Notes

- The user that accesses the source machine must be a sudoer to read all files and directories relevant to modernization. If sudo is disabled for all users including root, use the root user and the flag `--remote-sudo=false`.
- Source inconsistency: the copy page (https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/copy-file-system) says "If sudo is disabled for all users including root, use the root user and use the flag `--remote-sudo=false`", which implies that sudo is used by default, while the CLI reference (https://docs.cloud.google.com/migrate/containers/docs/m2c-cli-reference-linux) describes `--remote-sudo` as "Use sudo on the remote side of rsync. Use this option if the credentials you pass are not for the root user.", which implies that it is off unless you pass it. The default is not confirmed; check the flag description with `./m2c help copy` before you copy.
- Flags `--internal-ip` and `--tunnel-through-iap` are described in the `gcloud compute ssh` reference (https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssh).
- A larger copy takes longer for each operation and the copy fails if there is not enough space. When you run `copy` again with modified filters, the output directory contents are updated to match the filter file.
- Windows: the CLI does not support exporting disk images from your source platform to your local machine. The `gcloud compute images export` command is documented in the gcloud reference and the export guide at https://docs.cloud.google.com/compute/docs/images/export-image (see `gcp-compute`); `gcloud storage cp` is in `gcp-storage`.
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/copy-file-system (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-prepare-and-compatibility.md](./m2c-cli-prepare-and-compatibility.md)
- [m2c-cli-create-migration-plan.md](./m2c-cli-create-migration-plan.md)
- [troubleshooting.md](./troubleshooting.md)
