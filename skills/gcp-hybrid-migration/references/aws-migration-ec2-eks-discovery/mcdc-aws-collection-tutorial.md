---
source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial
---

# Tutorial: collect AWS EC2 data with the mcdc CLI

Tutorial for discovering EC2 VM instances and collecting guest-level data for an offline technical assessment with the Migration Center discovery client CLI (`mcdc`). Steps: download `mcdc`, run an AWS EC2 inventory discovery, collect guest data over AWS Session Manager or SSH, generate an offline HTML report. This tutorial incurs no Google Cloud costs and is unlikely to affect AWS costs.

## Signature / Usage

### Download the mcdc CLI

Connect to a Linux machine (`ssh MACHINE_IP`), then download the latest version.

Adapted (not in the official docs): added `-f` to `curl` so an HTTP error does not save an error page as the binary.

```bash
curl -fO "https://mc-release.storage.googleapis.com/mcdc/$(curl -fs https://mc-release.storage.googleapis.com/mcdc/latest)/mcdc"
chmod +x mcdc
```

Add it to the shell path.

Adapted (not in the official docs): quoted the expansion so a path with spaces still works.

```bash
PATH="$PATH:$(pwd)"
```

### AWS inventory discovery

```bash
./mcdc discover aws -r REGION
```

The CLI prompts for the access key ID and secret access key. Output ends with `Collected 166 VMs` and `[✓] Collection completed.`

### Guest discovery with Session Manager

Uses AWS Systems Manager Session Manager on VMs with the SSM agent (installed by default on most Amazon-provided AMIs). All VMs need an IAM role that allows Session Manager and must be turned on.

Adapted (not in the official docs): added `-f` to `curl`, and added `less` to inspect the script before making it executable and running it (download → inspect → run); the URL tracks the `main` branch.

```bash
curl -fO https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_collect_aws_guest_ssm.sh
less ./mcdc_collect_aws_guest_ssm.sh
chmod +x mcdc_collect_aws_guest_ssm.sh
```

```bash
./mcdc_collect_aws_guest_ssm.sh --region REGION
```

Flags are passed to `aws ssm describe-instance-information`. For one VM:

```bash
./mcdc_collect_aws_guest_ssm.sh --region REGION --filters "Key=InstanceIds,Values=VM_ID"
```

### Guest discovery with SSH

Connects to each Linux VM's public IP and authenticates with EC2 Instance Connect (Amazon Linux and Ubuntu only; may need installation). Adjust the security group inbound rules if needed, and revert them afterwards.

Adapted (not in the official docs): added `-f` to `curl`, and added `less` to inspect the script before making it executable and running it (download → inspect → run); the URL tracks the `main` branch.

```bash
curl -fO https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_collect_aws_guest_ssh.sh
less ./mcdc_collect_aws_guest_ssh.sh
chmod +x mcdc_collect_aws_guest_ssh.sh
```

```bash
./mcdc_collect_aws_guest_ssh.sh --region REGION
```

Flags named `-a` or `--ssh-arg` are passed to SSH (see the proxy example below).

For one VM.

Adapted (not in the official docs): the source calls `mcdc_collect_aws_guest_ssm.sh` here, but `--instance-ids` belongs to `describe-instances` and this section uses the SSH script.

```bash
./mcdc_collect_aws_guest_ssh.sh --region REGION --instance-ids VM_ID
```

Use an existing socks5 proxy on port `PROXY_PORT`:

```bash
./mcdc_collect_aws_guest_ssh.sh --region REGION -a '-o ProxyCommand=nc -X 5 -x 127.0.0.1:PROXY_PORT %h %p'
```

### Offline assessment report

```bash
./mcdc report --format html --full > REPORT_NAME.html
```

### Advanced: orchestrate at scale

Identify all VMs, upload the guest collection script to each (Linux and Windows need different scripts), run it, download the artifact, import it into `mcdc`. If you cannot upload or download files, include the collect script in the sent commands and write base64-encoded artifacts to stdout (the SSM script shows how). You can modify the SSH script, for example to use private IP addresses.

## Options / Props

### Prerequisites

| Method | Requirements |
|--------|--------------|
| Session Manager | Linux machine (kernel 2.6.23 or later, 4 GB RAM, 10 GB disk, AWS CLI); the AWS CLI can call `aws ssm describe-instance-information` and `aws ssm start-session` |
| SSH | Same machine requirements plus network connectivity to the EC2 instances (possibly through a proxy); the AWS CLI can call `aws ec2 describe-instances` and has Instance Connect permissions |

## Notes

- Source inconsistency: the source says "Any flag named `-a` or `--ssh-arg` is passed directly to SSH" and "All other flags are passed directly to `aws ssh describe-instances`"; the AWS CLI command for instances is `aws ec2 describe-instances` (linked from the same page).
- Adapted from the official docs: the source also shows `./mcdc_collect_aws_guest_ssh.sh --region REGION -a '-o StrictHostKeyChecking=no'` to disable strict host key checking. It is not reproduced as a command because it accepts unverified host keys, which opens the SSH connection to man-in-the-middle attacks; keep host key checking on and add the instances' host keys to `known_hosts` through a channel you trust. Opening inbound rules in security groups widens access; revert them.
- Secrets: `mcdc` prompts for the access key ID and secret access key; do not paste them into scripts.
- Corrected from the official docs: the SSH section calls `./mcdc_collect_aws_guest_ssm.sh --region REGION --instance-ids VM_ID` (the Session Manager script).
- Adapted from the official docs: `curl -O "…"` (no `-f`) and `` PATH=$PATH:`pwd` `` are written `curl -fO "…"` and `PATH="$PATH:$(pwd)"`.
- Adapted from the official docs: `curl -O https://raw.githubusercontent.com/GoogleCloudPlatform/migrate-to-containers/main/scripts/mcdc/mcdc_collect_aws_guest_ssm.sh` / `chmod +x mcdc_collect_aws_guest_ssm.sh` and the same pair for `mcdc_collect_aws_guest_ssh.sh` run the scripts straight after download; the examples add a `less ./<script>.sh` step so you read each script before running it. The scripts come from the `main` branch, which can change; the source names no tag or commit.
- The source also shows the `ssh MACHINE_IP` connection step.
- Distance line: `gcp-compute` holds Compute Engine; the guest collection scripts live in the Migrate to Containers repository.
- Source: https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [discover-aws-assets.md](./discover-aws-assets.md)
- [aws-import-data.md](./aws-import-data.md)
