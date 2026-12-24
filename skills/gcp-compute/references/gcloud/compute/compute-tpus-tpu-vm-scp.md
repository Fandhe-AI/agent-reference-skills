---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/scp
---

# gcloud compute tpus tpu-vm scp

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus tpu-vm scp

Adapted (not in the official docs): in this help text, the `scp` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TPU_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus tpu-vm scp - copy files to and from a Cloud TPU VM via
        SCP

SYNOPSIS
    gcloud compute tpus tpu-vm scp [[USER@]INSTANCE:]SRC
        [[[USER@]INSTANCE:]SRC ...] [[USER@]INSTANCE:]DEST [--compress]
        [--dry-run] [--force-key-file-overwrite] [--internal-ip] [--plain]
        [--recurse] [--scp-flag=SCP_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING]
        [--worker=WORKER; default="0"] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Copy files to and from a Cloud TPU VM via SCP.

EXAMPLES
    To copy a file (for example, a text file in the local home directory) to a
    Cloud TPU VM, run:

        $ gcloud compute tpus tpu-vm scp ~/my-file TPU_ID: \
            --project=PROJECT_ID

    To copy a file into all workers in a Cloud TPU VM, run:

        $ gcloud compute tpus tpu-vm scp ~/my-file TPU_ID: --worker=all \
            --project=PROJECT_ID

    To copy a file from a Cloud TPU VM to the home directory of the local
    computer, run:

        $ gcloud compute tpus tpu-vm scp TPU_ID:~/my-file ~/ \
            --project=PROJECT_ID

    To copy all files in a folder to a Cloud TPU VM, run:

        $ gcloud compute tpus tpu-vm scp ~/my-folder/ TPU_ID: --recurse \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        One or more of either local file paths or remote Cloud TPU VM paths to
        copy to the target destination. Remote paths must be formatted as
        [USER@]INSTANCE:SRC (for example, my-user@my-tpu-vm:~/dataset/).
        Multiple source paths can be specified as a space-separated list.

     [[USER@]INSTANCE:]DEST
        Target file path or directory for the copied source files. Can be a
        local file system path or a remote Cloud TPU VM destination formatted
        as [USER@]INSTANCE:DEST (for example, my-tpu-instance:/home/ml-user/).
        If multiple source files are provided, the destination must be an
        existing directory.

FLAGS
     --compress
        If set, enables SSH/SCP data compression for the file transfer between
        the local machine and the Cloud TPU VM.

     --dry-run
        Print the equivalent scp/ssh command that would be run to stdout,
        instead of executing it.

     --force-key-file-overwrite
        If set, regenerates and overwrites the files associated with a broken
        SSH key without asking for confirmation in both interactive and
        non-interactive environments.

        If disabled using --no-force-key-file-overwrite, the files associated
        with a broken SSH key are not regenerated and the command fails in both
        interactive and non-interactive environments.

     --internal-ip
        Connect to TPU VMs using their internal IP addresses rather than their
        external IP addresses. Use this to connect from a Google Compute Engine
        VM to a TPU VM on the same VPC network, or between two peered VPC
        networks.

     --plain
        Suppress the automatic addition of ssh(1)/scp(1) flags. This flag is
        useful if you want to take care of authentication yourself or use
        specific ssh/scp features.

     --recurse
        If set, transfers directories and all of their nested contents
        recursively between the local file system and the Cloud TPU VM.
        Required when any source path is a directory.

     --scp-flag=SCP_FLAG
        Additional flags to be passed to scp(1). This flag may be repeated.

     --ssh-key-file=SSH_KEY_FILE
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

     --strict-host-key-checking=STRICT_HOST_KEY_CHECKING
        Override the default behavior of StrictHostKeyChecking for the
        connection. By default, StrictHostKeyChecking is set to 'no' the first
        time you connect to an instance, and will be set to 'yes' for all
        subsequent connections. STRICT_HOST_KEY_CHECKING must be one of: yes,
        no, ask.

     --worker=WORKER; default="0"
        TPU worker to connect to. The supported value is a single 0-based index
        of the worker in the case of a TPU Pod. When also using the --command
        flag, it additionally supports a comma-separated list (e.g. '1,4,6'),
        range (e.g. '1-3'), or special keyword ``all" to run the command
        concurrently on each of the specified workers.

        Note that when targeting multiple workers, you should run 'ssh-add'
        with your private key prior to executing the gcloud command. Default:
        'ssh-add ~/.ssh/google_compute_engine'.

     --zone=ZONE
        Zone of the tpu to scp. If not specified and the compute/zone property
        isn't set, you might be prompted to select a zone (interactive mode
        only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

     At most one of these can be specified:

       --ssh-key-expiration=SSH_KEY_EXPIRATION
          The time when the ssh key will be valid until, such as
          "2017-08-29T18:52:51.142Z." This is only valid if the instance is not
          using OS Login. See $ gcloud topic datetimes for information on time
          formats.

       --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER
          The maximum length of time an SSH key is valid for once created and
          installed, e.g. 2m for 2 minutes. See $ gcloud topic datetimes for
          information on duration formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha compute tpus tpu-vm scp
```

### gcloud alpha compute tpus tpu-vm scp

```text
NAME
    gcloud alpha compute tpus tpu-vm scp - copy files to and from a Cloud TPU
        VM via SCP

SYNOPSIS
    gcloud alpha compute tpus tpu-vm scp [[USER@]INSTANCE:]SRC
        [[[USER@]INSTANCE:]SRC ...] [[USER@]INSTANCE:]DEST
        [--batch-size=BATCH_SIZE; default="all"] [--compress] [--dry-run]
        [--force-key-file-overwrite] [--plain] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING]
        [--worker=WORKER; default="0"] [--zone=ZONE]
        [--internal-ip | --tunnel-through-iap]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute tpus tpu-vm scp` | `[[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]` | POSITIONAL ARGUMENTS | One or more of either local file paths or remote Cloud TPU VM paths to copy to the target destination. |
| `gcloud compute tpus tpu-vm scp` | `[[USER@]INSTANCE:]DEST` | POSITIONAL ARGUMENTS | Target file path or directory for the copied source files. |
| `gcloud compute tpus tpu-vm scp` | `--compress` | FLAGS | If set, enables SSH/SCP data compression for the file transfer between the local machine and the Cloud TPU VM. |
| `gcloud compute tpus tpu-vm scp` | `--dry-run` | FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud compute tpus tpu-vm scp` | `--force-key-file-overwrite` | FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute tpus tpu-vm scp` | `--internal-ip` | FLAGS | Connect to TPU VMs using their internal IP addresses rather than their external IP addresses. |
| `gcloud compute tpus tpu-vm scp` | `--plain` | FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud compute tpus tpu-vm scp` | `--recurse` | FLAGS | If set, transfers directories and all of their nested contents recursively between the local file system and the Cloud TPU VM. |
| `gcloud compute tpus tpu-vm scp` | `--scp-flag=SCP_FLAG` | FLAGS | Additional flags to be passed to scp(1). |
| `gcloud compute tpus tpu-vm scp` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |
| `gcloud compute tpus tpu-vm scp` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud compute tpus tpu-vm scp` | `--worker=WORKER` | FLAGS | TPU worker to connect to. Default: "0". |
| `gcloud compute tpus tpu-vm scp` | `--zone=ZONE` | FLAGS | Zone of the tpu to scp. |
| `gcloud compute tpus tpu-vm scp` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud compute tpus tpu-vm scp` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `scp` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/scp (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
