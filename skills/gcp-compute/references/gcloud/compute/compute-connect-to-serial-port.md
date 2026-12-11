---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/connect-to-serial-port
---

# gcloud compute connect-to-serial-port

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute connect-to-serial-port

Adapted (not in the official docs): in this help text, the `connect-to-serial-port` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute connect-to-serial-port - connect to the serial port of an
        instance

SYNOPSIS
    gcloud compute connect-to-serial-port [USER@]INSTANCE [--dry-run]
        [--extra-args=KEY=VALUE,[KEY=VALUE,...]] [--force-key-file-overwrite]
        [--location=LOCATION] [--port=PORT; default=1]
        [--ssh-key-file=SSH_KEY_FILE] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute connect-to-serial-port allows users to connect to, and
    interact with, a VM's virtual serial port using ssh as the secure,
    authenticated transport protocol.

    The user must first enable serial port access to a given VM by setting the
    'serial-port-enable=true' metadata key-value pair. Setting
    'serial-port-enable' on the project-level metadata enables serial port
    access to all VMs in the project.

    This command uses the same SSH key pair as the gcloud compute ssh command
    and also ensures that the user's public SSH key is present in the project's
    metadata. If the user does not have a public SSH key, one is generated
    using ssh-keygen.

EXAMPLES
    To connect to the serial port of the instance 'my-instance' in zone
    'us-central1-f', run:

        $ gcloud compute connect-to-serial-port my-instance \
            --zone=us-central1-f \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [USER@]INSTANCE
        Specifies the user/instance for the serial port connection.

        USER specifies the username to authenticate as. If omitted, the current
        OS user is selected.

FLAGS
     --dry-run
        If provided, the ssh command is printed to standard out rather than
        being executed.

     --extra-args=KEY=VALUE,[KEY=VALUE,...]
        Optional arguments can be passed to the serial port connection by
        passing key-value pairs to this flag, such as max-connections=N or
        replay-lines=N. See
        https://cloud.google.com/compute/docs/instances/interacting-with-serial-console
        for additional options.

     --force-key-file-overwrite
        If enabled, the gcloud command-line tool will regenerate and overwrite
        the files associated with a broken SSH key without asking for
        confirmation in both interactive and non-interactive environments.

        If disabled, the files associated with a broken SSH key will not be
        regenerated and will fail in both interactive and non-interactive
        environments.

     --location=LOCATION
        If provided, the region in which the serial console connection will
        occur. Must be the region of the VM to connect to.

     --port=PORT; default=1
        The number of the requested serial port. Can be 1-4, default is 1.

        Instances can support up to four serial ports. By default, this command
        will connect to the first serial port. Setting this flag will connect
        to the requested serial port.

     --ssh-key-file=SSH_KEY_FILE
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

     --zone=ZONE
        Zone of the instance to connect to. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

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

        $ gcloud alpha compute connect-to-serial-port

        $ gcloud beta compute connect-to-serial-port
```

### gcloud beta compute connect-to-serial-port

```text
NAME
    gcloud beta compute connect-to-serial-port - connect to the serial port of
        an instance

SYNOPSIS
    gcloud beta compute connect-to-serial-port [USER@]INSTANCE [--dry-run]
        [--extra-args=KEY=VALUE,[KEY=VALUE,...]] [--force-key-file-overwrite]
        [--location=LOCATION] [--port=PORT; default=1]
        [--ssh-key-file=SSH_KEY_FILE] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute connect-to-serial-port

```text
NAME
    gcloud alpha compute connect-to-serial-port - connect to the serial port of
        an instance

SYNOPSIS
    gcloud alpha compute connect-to-serial-port [USER@]INSTANCE [--dry-run]
        [--extra-args=KEY=VALUE,[KEY=VALUE,...]] [--force-key-file-overwrite]
        [--location=LOCATION] [--port=PORT; default=1]
        [--ssh-key-file=SSH_KEY_FILE] [--zone=ZONE]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute connect-to-serial-port` | `[USER@]INSTANCE` | POSITIONAL ARGUMENTS | Specifies the user/instance for the serial port connection. USER specifies the username to authenticate as. If omitted, the current OS user is selected. |
| `gcloud compute connect-to-serial-port` | `--dry-run` | FLAGS | If provided, the ssh command is printed to standard out rather than being executed. |
| `gcloud compute connect-to-serial-port` | `--extra-args=KEY=VALUE,[KEY=VALUE,...]` | FLAGS | Optional arguments can be passed to the serial port connection by passing key-value pairs to this flag, such as max-connections=N or replay-lines=N. |
| `gcloud compute connect-to-serial-port` | `--force-key-file-overwrite` | FLAGS | If enabled, the gcloud command-line tool will regenerate and overwrite the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute connect-to-serial-port` | `--location=LOCATION` | FLAGS | If provided, the region in which the serial console connection will occur. |
| `gcloud compute connect-to-serial-port` | `--port=PORT` | FLAGS | The number of the requested serial port. Default: 1. |
| `gcloud compute connect-to-serial-port` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |
| `gcloud compute connect-to-serial-port` | `--zone=ZONE` | FLAGS | Zone of the instance to connect to. |
| `gcloud compute connect-to-serial-port` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud compute connect-to-serial-port` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `connect-to-serial-port` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/connect-to-serial-port (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
