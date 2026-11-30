---
source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-quickstart
---

# Discover, collect and assess VMware VMs with the mcdc CLI

Download the Migration Center discovery client CLI (`mcdc`) and use it to remotely discover, collect and assess VM instances running on VMware for migration and containerization, then generate offline assessment reports in HTML. A second tutorial batches large VMware estates (smaller groups of fewer than 1,000 VMs) using CSV files and helper scripts from the Migrate to Containers GitHub repository.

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

Save the guest collection script below as `mcdc_collect_vms_guest_tools.sh`, the name the run command uses (the source shows the script body but no download command for it). It calls `mcdc` by name, so run it in the shell where you added the CLI to `PATH`:

```bash
url_regex='^https?://[-A-Za-z0-9\+&@#/%?=~_|!:,.;]*[-A-Za-z0-9\+&@#/%=~_|]\.[-A-Za-z0-9\+&@#/%?=~_|!:,.;]*[-A-Za-z0-9\+&@#/%=~_|]$'

read -r -p "CSV file name: " CSV_FILE
if [[ ! -r "$CSV_FILE" ]]; then
    echo "The file $CSV_FILE does not exist or can not be accessed."
    exit 1
fi

read -r -p "vSphere URL: " VSPHERE_URL
if ! [[ $VSPHERE_URL =~ $url_regex ]]; then
    echo "vSphere URL $VSPHERE_URL IS not a valid URL"
    exit 1
fi
read -r -p "vSphere username: " VSPHERE_USER
read -r -s -p "vSphere password: " VSPHERE_PASSWORD
echo ""
read -r -p "Default username: " DEFAULT_USER
read -r -s -p "Default password: " DEFAULT_PASSWORD

echo ""

# CSV fields
#NAME;PLATFORM VM ID;OS;IP;USERNAME;PASSWORD
while IFS=";" read -r vm_name vm_id os ip username password
do
   if [ -z "$username" ]
    then
      username=$DEFAULT_USER
    fi
    if [ -z "$password" ]
    then
          password=$DEFAULT_PASSWORD
    fi

    if [ ! -z "$vm_id" ]
    then
      # Note that the below only works for VMWare VMs
      # vm_id after the last slash if prefixed by vSphere IP
      mod_vm_id=$(echo "$vm_id" | sed 's/.*\///')
      mcdc discover vsphere guest --url $VSPHERE_URL -u $VSPHERE_USER -p $VSPHERE_PASSWORD --vm-user $username --vm-password $password $mod_vm_id
    else
      echo "Skipping VM: $vm_name because it has no VM ID"
    fi
 done < <(tail -n +1 $CSV_FILE)
```

Create one input text file per CSV file (use a different `INPUT_FILE` name for each CSV file; the script reads the first lines of its input in order), then run the script in the background and direct its output to a log file. Each run writes `/tmp/mcdc.out`; give each run its own log file name if you run several at the same time. If you type the heredoc in an interactive shell, the passwords are saved in your shell history; you can instead run the script in the foreground and type the values at its prompts (it reads the passwords with `read -s`).

Adapted (not in the official docs): the file is written with `>` instead of `>>` (appending a second CSV file's values to the same file makes the script read the first CSV file's values again), the delimiter is quoted (`'EOF'`) so a `$` or backquote in a password is not expanded, and the file is created under `umask 077` in a subshell so that only you can read it.

```bash
(
umask 077
cat <<'EOF' > INPUT_FILE
CSV_FILES_PREFIXCSV_FILE_SUFFIX
VSPHERE_URL
VSPHERE_USER
VSPHERE_PASSWORD
VM_USER
VM_PASSWORD
EOF
)
```

Adapted (not in the official docs): the script is run with `bash`: the script body has no `#!` line and uses `[[ ]]`, `=~` and `< <(...)`, which `/bin/sh` does not support on systems where it is not bash.

```bash
nohup bash ./mcdc_collect_vms_guest_tools.sh <INPUT_FILE > /tmp/mcdc.out 2>&1 &
```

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
| `VMS_CSV_FILE` | CSV file name (output of the export script; input of the splitter) |
| `CSV_FILES_PREFIX` | prefix for the generated CSV files |
| `LINES_PER_FILE` | number of lines per generated CSV file; the default value is `10` |

## Notes

- Limit: the `mcdc` CLI can discover, collect and assess up to 10,000 VMs in a single deployment. The batch tutorial recommends batching into groups of fewer than 1,000 because large batches are hard to monitor and troubleshoot.
- You also need a user with administrator or root rights to all the target guest VMs. The reports are generated as `Summary_Report.html` and `Detailed_Report.html`; open them in a browser.
- Adapted from the official docs: `curl -O "https://mc-release.storage.googleapis.com/mcdc/$(curl -s .../latest)/mcdc"` was changed to `curl -fO ...`, and `curl -O https://raw.githubusercontent.com/.../mcdc_discovery_export_guest_tools.sh` and `curl -O https://raw.githubusercontent.com/.../csv_splitter.sh` were changed to `curl -fO ...`.
- Corrected from the official docs: `curl -O https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_discovery_export_guest_tools.sh` / `chmod +x mcdc_discovery_export_guest_tools.sh` and the same pair for `csv_splitter.sh` run the scripts straight after download; the examples add a `less ./<script>.sh` step so you read each script before running it. The scripts come from the `main` branch, which can change; the source names no tag or commit.
- Adapted from the official docs: `` PATH=$PATH:`pwd` `` is written `PATH="$PATH:$(pwd)"`.
- Credentials: the input file holds the vSphere and VM passwords in plain text. Protect or delete it after use. The collection script passes them to `mcdc discover vsphere guest` as `-p` and `--vm-password` arguments, where other local users can see them in the process list while it runs. Try the tutorial in a non-production environment first.
- Corrected from the official docs: the source creates the input file with `cat <<EOF >> INPUT_FILE` and repeats the step "for each CSV file". With `>>` and the same file name, the second run reads the first CSV file's values again, because the script reads only the first lines of its input (`read -r -p "CSV file name: " CSV_FILE` and the following `read` calls). The example writes the file with `>`, quotes the delimiter and sets `umask 077`, and the text asks for one input file per CSV file.
- Adapted from the official docs: the source runs `nohup ./mcdc_collect_vms_guest_tools.sh <INPUT_FILE > /tmp/mcdc.out 2>&1 &`; the example runs it with `bash` because the script body has no `#!` line. The source names the script only in this run command and shows its body; it gives no download command for it. Not confirmed: whether a file of that name exists in the GitHub repository next to the other two scripts.
- Corrected from the official docs: the source runs `./csv_splitter.sh VMS_CSV_FILE CSV_FILES_PREFIX LINES_PER_FILE VMS_CSV_FILE CSV_FILES_PREFIX` but describes three placeholders (the input CSV file, the prefix, and the lines per file), and the splitter body it shows reads only `$1` (input file), `$2` (prefix) and `$num_of_lines` (`tail -n +2 $1 | split -d -l $num_of_lines - $2`); the trailing repeat is removed.
- The source also shows the bodies of the export and splitter scripts (they use `mcdc report --format csv` and `split`); they are omitted here because the page downloads them from https://github.com/GoogleCloudPlatform/migrate-to-containers/tree/main/scripts/mcdc. The collection script body is shown above as the source writes it (https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-batch-collection-tutorial).
- The batch tutorial's inventory-discovery step is identical to the one above (its sample output reads `Found 528 VMs`). A guest-collection tutorial for EC2 instances (`mcdc-aws-collection-tutorial`) is a separate page outside this category.
- Source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-vmware-batch-collection-tutorial (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [planning-best-practices.md](./planning-best-practices.md)
- [windows-assessment-tool.md](./windows-assessment-tool.md)
