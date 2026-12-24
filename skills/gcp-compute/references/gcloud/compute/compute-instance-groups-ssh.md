---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/instance-groups/ssh
---

# gcloud compute instance-groups ssh

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute instance-groups ssh

Adapted (not in the official docs): in this help text, the `ssh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute instance-groups ssh - SSH into instances of a Compute
        Engine instance group

SYNOPSIS
    gcloud alpha compute instance-groups ssh NAME --command=COMMAND
        [--batch-size=BATCH_SIZE; default="all"] [--container=CONTAINER]
        [--dry-run] [--endpoint-mode=ENDPOINT_MODE]
        [--force-key-file-overwrite] [--output-directory=OUTPUT_DIRECTORY]
        [--plain] [--ssh-flag=SSH_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--user=USER]
        [--internal-ip | --tunnel-through-iap] [--region=REGION | --zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run an SSH command concurrently on all instances in Instance Group
    NAME_ID in zone us-central1-a, run:

        $ gcloud alpha compute instance-groups ssh NAME_ID \
            --zone=us-central1-a --command="hostname" \
            --project=PROJECT_ID

    To run an SSH command with a custom batch size on a regional Managed
    Instance Group NAME_ID in region us-central1, run:

        $ gcloud alpha compute instance-groups ssh NAME_ID \
            --region=us-central1 --command="uptime" --batch-size=4 \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute instance-groups ssh` | `NAME` | POSITIONAL ARGUMENTS | Name of the instance group to operate on. |
| `gcloud alpha compute instance-groups ssh` | `--command=COMMAND` | REQUIRED FLAGS | Command to run concurrently on all instances in the specified Instance Group (unless --batch-size is specified). |
| `gcloud alpha compute instance-groups ssh` | `--batch-size=BATCH_SIZE` | OPTIONAL FLAGS | Batch size for simultaneous command execution on the client's side. Default: "all". |
| `gcloud alpha compute instance-groups ssh` | `--container=CONTAINER` | OPTIONAL FLAGS | The name or ID of a container inside of the virtual machine instance to connect to. |
| `gcloud alpha compute instance-groups ssh` | `--dry-run` | OPTIONAL FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud alpha compute instance-groups ssh` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha compute instance-groups ssh` | `--force-key-file-overwrite` | OPTIONAL FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud alpha compute instance-groups ssh` | `--output-directory=OUTPUT_DIRECTORY` | OPTIONAL FLAGS | Path to the directory to output the logs of the commands. |
| `gcloud alpha compute instance-groups ssh` | `--plain` | OPTIONAL FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud alpha compute instance-groups ssh` | `--ssh-flag=SSH_FLAG` | OPTIONAL FLAGS | Additional flags to be passed to ssh(1). |
| `gcloud alpha compute instance-groups ssh` | `--ssh-key-file=SSH_KEY_FILE` | OPTIONAL FLAGS | The path to the SSH key file. |
| `gcloud alpha compute instance-groups ssh` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | OPTIONAL FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud alpha compute instance-groups ssh` | `--user=USER` | OPTIONAL FLAGS | Username with which to SSH into the instances. |
| `gcloud alpha compute instance-groups ssh` | `--internal-ip` | OPTIONAL FLAGS | Connect to instances using their internal IP addresses rather than their external IP addresses. |
| `gcloud alpha compute instance-groups ssh` | `--tunnel-through-iap` | OPTIONAL FLAGS | Tunnel the ssh connection through Cloud Identity-Aware Proxy for TCP forwarding. |
| `gcloud alpha compute instance-groups ssh` | `--region=REGION` | OPTIONAL FLAGS | Region of the instance group to operate on. |
| `gcloud alpha compute instance-groups ssh` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance group to operate on. |
| `gcloud alpha compute instance-groups ssh` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | OPTIONAL FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud alpha compute instance-groups ssh` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | OPTIONAL FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ssh` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- The flag descriptions on this page are the `gcloud help` text of 596.0.1, whose wording differs in many places from the previous release, including what it says about required and mutually exclusive flags; example values in them such as `my-project` are the help's own, so replace them with yours.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/instance-groups/ssh (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
