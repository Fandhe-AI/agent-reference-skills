---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/copy-files
---

# gcloud compute copy-files

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute copy-files

Adapted (not in the official docs): in this help text, the `copy-files` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute copy-files - copy files to and from Google Compute Engine
        virtual machines via scp

SYNOPSIS
    gcloud compute copy-files [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        [[USER@]INSTANCE:]DEST [--dry-run] [--force-key-file-overwrite]
        [--plain] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute copy-files copies files between a virtual machine instance
    and your local machine using the scp command. This command does not work
    for Windows VMs.

    To denote a remote file, prefix the file name with the virtual machine
    instance name (e.g., example-instance:~/FILE). To denote a local file, do
    not add a prefix to the file name (e.g., ~/FILE).

    If a file contains a colon (``:''), you must specify it by either using an
    absolute path or a path that begins with ``./''.

    Under the covers, scp(1) or pscp (on Windows) is used to facilitate the
    transfer.

    When the destination is local, all sources must be the same virtual machine
    instance. When the destination is remote, all sources must be local.

EXAMPLES
    To copy a remote directory '~/REMOTE-DIR' on the instance of
    'example-instance' to '~/LOCAL-DIR' on the local host, run:

        $ gcloud compute copy-files example-instance:~/REMOTE-DIR \
            ~/LOCAL-DIR --zone=us-central1-a \
            --project=PROJECT_ID

    To copy files from your local host to a virtual machine, run:

        $ gcloud compute copy-files ~/LOCAL-FILE-1 ~/LOCAL-FILE-2 \
            example-instance:~/REMOTE-DIR --zone=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        One or more source file or directory paths to copy. Sources can be
        local filesystem paths or remote instance paths formatted as
        [[USER@]INSTANCE:]SRC (for example,
        admin@example-instance:~/config.txt). For scp commands, --recurse must
        also be specified when copying directories (copy-files copies
        directories recursively by default).

     [[USER@]INSTANCE:]DEST
        Target file or directory path where the source files are copied. When
        copying files from the local machine to a remote Compute Engine
        instance, specify the instance name (and optional username) followed by
        a colon and the remote path ([[USER@]INSTANCE:]DEST, for example,
        example-instance:~/workspace/). When copying files from a remote
        instance to the local machine, specify a local filesystem path (for
        example, /tmp/downloads/).

FLAGS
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

     --plain
        Suppress the automatic addition of ssh(1)/scp(1) flags. This flag is
        useful if you want to take care of authentication yourself or use
        specific ssh/scp features.

     --ssh-key-file=SSH_KEY_FILE
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

     --strict-host-key-checking=STRICT_HOST_KEY_CHECKING
        Override the default behavior of StrictHostKeyChecking for the
        connection. By default, StrictHostKeyChecking is set to 'no' the first
        time you connect to an instance, and will be set to 'yes' for all
        subsequent connections. STRICT_HOST_KEY_CHECKING must be one of: yes,
        no, ask.

     --zone=ZONE
        The zone of the instance to copy files to/from.

        If not specified and the compute/zone property isn't set, you might be
        prompted to select a zone (interactive mode only).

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
    These variants are also available:

        $ gcloud alpha compute copy-files

        $ gcloud beta compute copy-files
```

### gcloud beta compute copy-files

```text
NAME
    gcloud beta compute copy-files - copy files to and from Google Compute
        Engine virtual machines via scp

SYNOPSIS
    gcloud beta compute copy-files [[USER@]INSTANCE:]SRC
        [[[USER@]INSTANCE:]SRC ...] [[USER@]INSTANCE:]DEST [--dry-run]
        [--force-key-file-overwrite] [--plain] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute copy-files

```text
NAME
    gcloud alpha compute copy-files - copy files to and from Google Compute
        Engine virtual machines via scp

SYNOPSIS
    gcloud alpha compute copy-files [[USER@]INSTANCE:]SRC
        [[[USER@]INSTANCE:]SRC ...] [[USER@]INSTANCE:]DEST [--dry-run]
        [--force-key-file-overwrite] [--plain] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute copy-files` | `[[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]` | POSITIONAL ARGUMENTS | One or more source file or directory paths to copy. |
| `gcloud compute copy-files` | `[[USER@]INSTANCE:]DEST` | POSITIONAL ARGUMENTS | Target file or directory path where the source files are copied. |
| `gcloud compute copy-files` | `--dry-run` | FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud compute copy-files` | `--force-key-file-overwrite` | FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute copy-files` | `--plain` | FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud compute copy-files` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |
| `gcloud compute copy-files` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud compute copy-files` | `--zone=ZONE` | FLAGS | The zone of the instance to copy files to/from. |
| `gcloud compute copy-files` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud compute copy-files` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- Note on the `SRC` argument description: the text is shared with `gcloud compute scp`. `gcloud compute copy-files` has no `--recurse` flag (its SYNOPSIS does not list one), and as the same description says, it copies directories recursively by default.
- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `copy-files` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/copy-files (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
