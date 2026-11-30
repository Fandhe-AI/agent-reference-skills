---
source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-quickstart
---

# Discover, collect and assess VMware VMs with the mcdc CLI

Download the Migration Center discovery client CLI (`mcdc`) and use it to remotely discover, collect and assess VM instances running on VMware for migration and containerization, then generate offline assessment reports in HTML. A second tutorial batches large VMware estates (smaller groups of fewer than 1,000 VMs) using CSV files and helper scripts from the Migrate to Containers GitHub repository; its guest collection script, which passes passwords as command-line arguments, is replaced here by prompt-based runs.

## Signature / Usage

### Download the mcdc CLI

```bash
ssh MACHINE_IP
```

Adapted (not in the official docs): added `-f` to the outer `curl -O` so an HTTP error does not save an error page as the executable.

```bash
curl -fO "https://mc-release.storage.googleapis.com/mcdc/$(curl -s https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc"
chmod +x mcdc
```

The batch tutorial also adds the CLI to the shell path:

Adapted (not in the official docs): the assignment is double-quoted and the backquoted `pwd` is written `$(pwd)`, so a working directory with spaces still works.

```bash
PATH="$PATH:$(pwd)"
```

### Inventory discovery

```bash
./mcdc discover vsphere -u USERNAME --url https://VSPHERE_URL
```

Output of the `discover` command:

```text
[+] Found 13 VMs
Collecting data...
13 / 13 [---] 100.00% 5 p/s
[✓] Collection completed.
```

### Guest discovery on all discovered VMs

When prompted, enter the password for `VCENTER_USER` and `VM_USER`.

```bash
./mcdc discover vsphere guest all --url https://VSPHERE_URL \
  -u VCENTER_USER --vm-user VM_USER
```

### Generate reports

```bash
./mcdc report --format html > Summary_Report.html
```

```bash
./mcdc report --format html --full > Detailed_Report.html
```

### Clean up

There are no charges for running the `mcdc` CLI. `DATABASE_NAME` is the path to the database where collected data is stored, typically in the directory where you downloaded the CLI. `-db` (one dash) is how the source writes the flag on every page that shows this command; it is not confirmed against the CLI's own help.

```bash
./mcdc discover purge-db -db DATABASE_NAME
```

### Batch collection (tutorial)

Objectives: download the CLI, run a VMware inventory discovery, generate a CSV file with all discovered VMs, split it into several CSV files, run guest discovery on each CSV file, generate an offline assessment report. The tutorial uses on-premises resources and incurs no Google Cloud costs.

Adapted (not in the official docs): added `-f` to `curl -O` so an HTTP error does not save an error page as the script, and added `less` to inspect the script before making it executable and running it (download → inspect → run), because it is fetched from the moving `main` branch.

```bash
curl -fO https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_discovery_export_guest_tools.sh
less ./mcdc_discovery_export_guest_tools.sh
chmod +x mcdc_discovery_export_guest_tools.sh
```

```bash
./mcdc_discovery_export_guest_tools.sh > VMS_CSV_FILE
```

Adapted (not in the official docs): added `-f` to `curl -O` so an HTTP error does not save an error page as the script, and added `less` to inspect the script before making it executable and running it (download → inspect → run), because it is fetched from the moving `main` branch.

```bash
curl -fO https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/csv_splitter.sh
less ./csv_splitter.sh
chmod +x csv_splitter.sh
```

Adapted (not in the official docs): the repeated `VMS_CSV_FILE CSV_FILES_PREFIX` at the end of the command is removed.

```bash
./csv_splitter.sh VMS_CSV_FILE CSV_FILES_PREFIX LINES_PER_FILE
```

```bash
ls -lrt CSV_FILES_PREFIX*
```

The source then saves a guest collection script (`mcdc_collect_vms_guest_tools.sh`) that reads one CSV file and runs `mcdc discover vsphere guest` for each VM in it, and starts it in the background with an input file that holds the CSV file name, the vSphere URL, the user names and the passwords (`nohup ./mcdc_collect_vms_guest_tools.sh <INPUT_FILE > /tmp/mcdc.out 2>&1 &`). The script passes the vSphere password and the VM password to `mcdc` as the `-p` and `--vm-password` arguments, where other local users and monitoring tools can read them in the process list while each `mcdc` command runs, and the input file keeps both passwords in plain text. The script, the input file and the background run are therefore not reproduced here; the source shows them at https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-batch-collection-tutorial.

Run guest discovery without the password flags instead, so that `mcdc` prompts for the passwords:

- For all discovered VMs that share one set of credentials, use `mcdc discover vsphere guest all` (see "Guest discovery on all discovered VMs" above). All the VMs must have the same username and password; if your Windows and Linux VMs have separate credentials, select an operating system with the `--os-family` flag.
- For the VMs listed in one CSV file, run the command below once per VM. Set `VM_ID` to the `Platform VM ID` column of the CSV file; when the value is prefixed by the vSphere IP, use the part after the last `/` (the source's script does the same). When prompted, enter the password for `VCENTER_USER` and `VM_USER`.

```bash
./mcdc discover vsphere guest --url https://VSPHERE_URL -u VCENTER_USER --vm-user VM_USER VM_ID
```

This keeps neither the unattended background run nor the per-VM `USERNAME` / `PASSWORD` columns of the CSV file. Not confirmed: whether `mcdc` accepts the passwords from an environment variable, a file or standard input; the pages show only the `-p` / `--vm-password` flags and the prompt.

```bash
./mcdc report --format html --full > REPORT_NAME.html
```

## Options / Props

### Requirements for the Linux machine that runs mcdc

| Requirement | Value |
|---|---|
| glibc | version 2.25 or later |
| Memory / disk | 4 GB RAM and 10 GB disk space |
| Network | connectivity to vCenter and ESX hosts |

### Required vSphere user permissions

| Permission |
|---|
| Read privileges to VMs |
| Read privileges to all the ESX hosts |
| Guest operation modifications |
| Guest operation program execution |
| Guest operation queries |

### Placeholders

| Placeholder | Meaning |
|---|---|
| `USERNAME` / `VCENTER_USER` | your vCenter username / the vCenter server user |
| `VSPHERE_URL` | the URL for your vCenter Server instance or the vSphere Client |
| `VM_USER` | the VM user |
| `VM_ID` | the name of the VM or MOREF |
| `VMS_CSV_FILE` | CSV file name (output of the export script; input of the splitter) |
| `CSV_FILES_PREFIX` | prefix for the generated CSV files |
| `LINES_PER_FILE` | number of lines per generated CSV file; the default value is `10` |

## Notes

- Limit: the `mcdc` CLI can discover, collect and assess up to 10,000 VMs in a single deployment. The batch tutorial recommends batching into groups of fewer than 1,000 because large batches are hard to monitor and troubleshoot.
- You also need a user with administrator or root rights to all the target guest VMs. The reports are generated as `Summary_Report.html` and `Detailed_Report.html`; open them in a browser.
- Adapted from the official docs: `curl -O "https://mc-release.storage.googleapis.com/mcdc/$(curl -s .../latest)/mcdc"` was changed to `curl -fO ...`, and `curl -O https://raw.githubusercontent.com/.../mcdc_discovery_export_guest_tools.sh` and `curl -O https://raw.githubusercontent.com/.../csv_splitter.sh` were changed to `curl -fO ...`.
- Corrected from the official docs: `curl -O https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_discovery_export_guest_tools.sh` / `chmod +x mcdc_discovery_export_guest_tools.sh` and the same pair for `csv_splitter.sh` run the scripts straight after download; the examples add a `less ./<script>.sh` step so you read each script before running it. The scripts come from the `main` branch, which can change; the source names no tag or commit.
- Adapted from the official docs: `` PATH=$PATH:`pwd` `` is written `PATH="$PATH:$(pwd)"`.
- Adapted from the official docs: the batch tutorial's guest collection step (the `mcdc_collect_vms_guest_tools.sh` script body, the input file written with `cat <<EOF >> INPUT_FILE` and `nohup ./mcdc_collect_vms_guest_tools.sh <INPUT_FILE > /tmp/mcdc.out 2>&1 &`) is not reproduced, because the script runs `mcdc discover vsphere guest --url $VSPHERE_URL -u $VSPHERE_USER -p $VSPHERE_PASSWORD --vm-user $username --vm-password $password $mod_vm_id`, which puts both passwords on the command line, and the input file stores them in plain text. The page uses the prompt-based per-VM command of the guest discovery page instead ("When prompted, enter the password for the VCENTER_USER and the VM_USER.") and its statement for `guest all`: "All the VMs you want to collect from must have the same username and password. If you have separate credentials for your Windows or Linux VMs, then you can select an operating system using the `--os-family` flag." — https://docs.cloud.google.com/migration-center/docs/run-guest-discovery.
- Corrected from the official docs: the source runs `./csv_splitter.sh VMS_CSV_FILE CSV_FILES_PREFIX LINES_PER_FILE VMS_CSV_FILE CSV_FILES_PREFIX` but describes three placeholders (the input CSV file, the prefix, and the lines per file), and the splitter body it shows reads only `$1` (input file), `$2` (prefix) and `$num_of_lines` (`tail -n +2 $1 | split -d -l $num_of_lines - $2`); the trailing repeat is removed.
- The source also shows the bodies of the export and splitter scripts (they use `mcdc report --format csv` and `split`); they are omitted here because the page downloads them from https://github.com/GoogleCloudPlatform/migrate-to-containers/tree/main/scripts/mcdc.
- The batch tutorial's inventory-discovery step is identical to the one above (its sample output reads `Found 528 VMs`). A guest-collection tutorial for EC2 instances (`mcdc-aws-collection-tutorial`) is a separate page outside this category.
- Source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-batch-collection-tutorial (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/run-guest-discovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [planning-best-practices.md](./planning-best-practices.md)
- [windows-assessment-tool.md](./windows-assessment-tool.md)
