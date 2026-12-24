---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/scp
---

# gcloud compute scp

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute scp

Adapted (not in the official docs): in this help text, the `scp` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute scp - copy files to and from Google Compute Engine virtual
        machines via scp

SYNOPSIS
    gcloud compute scp [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        [[USER@]INSTANCE:]DEST [--compress] [--dry-run]
        [--force-key-file-overwrite] [--plain] [--port=PORT] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--internal-ip | --tunnel-through-iap]
        [--network=NETWORK --region=REGION : --dest-group=DEST_GROUP]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute scp securely copies files between a virtual machine instance
    and your local machine using the scp command.

    This command works for Linux VMs and Windows Server 2019 and later VMs that
    have SSH enabled
    (https://cloud.google.com/compute/docs/connect/windows-ssh).

    In order to set up a successful transfer, follow these guidelines:
      o Prefix remote file names with the virtual machine instance name
        (e.g., example-instance:~/FILE or USER@example-instance:~/FILE).
      o Local file names can be used as is (e.g., ~/FILE).
      o File names containing a colon (``:'') must be invoked by either their
        absolute path or a path that begins with ``./''.
      o When the destination of your transfer is local, all source files must
        be from the same virtual machine.
      o When the destination of your transfer is remote instead, all sources
        must be local.
      o When the destination is Windows Server, the source must be using a
        similar SSH version.

    USER specifies the username with which to connect. If omitted, the local
    operating system username is used. If OS Login is enabled, the username is
    defaulted to the OS Login user. Note that relative paths like ~/ are
    resolved relative to this user's home directory on the remote virtual
    machine. If you are not using OS Login and the user account you expect to
    log in as differs from your local username, explicitly specify USER@ (e.g.,
    ubuntu@example-instance) to ensure files are placed in the expected
    directory.

    Under the covers, scp(1) is used to facilitate the transfer.

    If the --region and --network flags are provided, then --plain and
    --tunnel-through-iap are implied and any remote file names must be prefixed
    with the remote IP address instead of the instance name. This is most
    useful for connecting to on-prem resources.

EXAMPLES
    To copy a remote directory, ~/narnia, from example-instance to the
    ~/wardrobe directory of your local host, run:

        $ gcloud compute scp --recurse example-instance:~/narnia ~/wardrobe \
            --project=PROJECT_ID

    Conversely, files from your local computer can be copied to a virtual
    machine:

        $ gcloud compute scp ~/localtest.txt ~/localtest2.txt \
            example-instance:~/narnia \
            --project=PROJECT_ID

    To copy files to a specific user's home directory on the remote virtual
    machine, prefix the instance with the username:

        $ gcloud compute scp ~/localtest.txt user@example-instance:~/path \
            --project=PROJECT_ID

    Remote Windows-based virtual machines require you to provide a path using
    backslash notation:

        $ gcloud compute scp ~/localtest.txt ~/localtest2.txt \
            example-windows-instance:"C:\Users\Public" \
            --project=PROJECT_ID

    Paths for remote Windows-based virtual machines which contain spaces in
    directory name should be appropriately protected with a pair of nested
    single and double quotes:

        $ gcloud compute scp ~/localtest.txt \
            'example-windows-instance:"C:\Users\Public\Test Folder"' \
            --project=PROJECT_ID

    If the zone cannot be determined, you will be prompted for it. Use the
    --zone flag to avoid being prompted:

        $ gcloud compute scp --recurse example-instance:~/narnia \
            ~/wardrobe --zone=us-central1-a \
            --project=PROJECT_ID

    To specify the project, zone, and recurse all together, run:

        $ gcloud compute scp --project=PROJECT_ID \
            --zone="us-east1-b" --recurse ~/foo-folder/ gcp-instance-name:~/

    You can limit the allowed time to ssh. For example, to allow a key to be
    used through 2019:

        $ gcloud compute scp --recurse example-instance:~/narnia \
            ~/wardrobe --ssh-key-expiration="2020-01-01T00:00:00:00Z" \
            --project=PROJECT_ID

    Or alternatively, allow access for the next two minutes:

        $ gcloud compute scp --recurse example-instance:~/narnia \
            ~/wardrobe --ssh-key-expire-after=2m \
            --project=PROJECT_ID

    To use the IP address of your remote VM (eg, for on-prem), you must also
    specify the --region and --network flags:

        $ gcloud compute scp 10.1.2.3:~/narnia ~/wardrobe \
            --region=us-central1 --network=default \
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
     --compress
        If set, enables inline data compression in the underlying SSH
        connection during the file transfer.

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

     --port=PORT
        Network port number used to connect to the Compute Engine instance over
        SSH (for example, 2222). If not specified, defaults to port 22.

     --recurse
        If set, copies directories and their nested contents recursively. This
        flag is required when the specified source is a directory.

     --scp-flag=SCP_FLAG
        Extra flag to be sent to scp. This flag may be repeated.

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

       --internal-ip
          Connect to instances using their internal IP addresses rather than
          their external IP addresses. Use this to connect from one instance to
          another on the same VPC network, over a VPN connection, or between
          two peered VPC networks.

          For this connection to work, you must configure your networks and
          firewall to allow SSH connections to the internal IP address of the
          instance to which you want to connect.

          To learn how to use this flag, see
          https://cloud.google.com/compute/docs/instances/connecting-advanced#sshbetweeninstances.

       --tunnel-through-iap
          Tunnel the ssh connection through Cloud Identity-Aware Proxy for TCP
          forwarding.

          To learn more, see the IAP for TCP forwarding documentation
          (https://cloud.google.com/iap/docs/tcp-forwarding-overview).

     --network=NETWORK
        Configures the VPC network to use when connecting via IP address or
        FQDN.

     --region=REGION
        Configures the region to use when connecting via IP address or FQDN.

     --dest-group=DEST_GROUP
        Configures the destination group to use when connecting via IP address
        or FQDN.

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

        $ gcloud alpha compute scp

        $ gcloud beta compute scp
```

### gcloud beta compute scp

```text
NAME
    gcloud beta compute scp - copy files to and from Google Compute Engine
        virtual machines via scp

SYNOPSIS
    gcloud beta compute scp [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        [[USER@]INSTANCE:]DEST [--compress] [--dry-run]
        [--force-key-file-overwrite] [--plain] [--port=PORT] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--internal-ip | --tunnel-through-iap]
        [--network=NETWORK --region=REGION : --dest-group=DEST_GROUP]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute scp

```text
NAME
    gcloud alpha compute scp - copy files to and from Google Compute Engine
        virtual machines via scp

SYNOPSIS
    gcloud alpha compute scp [[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]
        [[USER@]INSTANCE:]DEST [--compress] [--dry-run]
        [--force-key-file-overwrite] [--plain] [--port=PORT] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--zone=ZONE]
        [--internal-ip | --tunnel-through-iap]
        [--network=NETWORK --region=REGION : --dest-group=DEST_GROUP]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute scp` | `[[USER@]INSTANCE:]SRC [[[USER@]INSTANCE:]SRC ...]` | POSITIONAL ARGUMENTS | One or more source file or directory paths to copy. |
| `gcloud compute scp` | `[[USER@]INSTANCE:]DEST` | POSITIONAL ARGUMENTS | Target file or directory path where the source files are copied. |
| `gcloud compute scp` | `--compress` | FLAGS | If set, enables inline data compression in the underlying SSH connection during the file transfer. |
| `gcloud compute scp` | `--dry-run` | FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud compute scp` | `--force-key-file-overwrite` | FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute scp` | `--plain` | FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud compute scp` | `--port=PORT` | FLAGS | Network port number used to connect to the Compute Engine instance over SSH (for example, 2222). |
| `gcloud compute scp` | `--recurse` | FLAGS | If set, copies directories and their nested contents recursively. |
| `gcloud compute scp` | `--scp-flag=SCP_FLAG` | FLAGS | Extra flag to be sent to scp. |
| `gcloud compute scp` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |
| `gcloud compute scp` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud compute scp` | `--zone=ZONE` | FLAGS | The zone of the instance to copy files to/from. |
| `gcloud compute scp` | `--internal-ip` | FLAGS | Connect to instances using their internal IP addresses rather than their external IP addresses. |
| `gcloud compute scp` | `--tunnel-through-iap` | FLAGS | Tunnel the ssh connection through Cloud Identity-Aware Proxy for TCP forwarding. |
| `gcloud compute scp` | `--network=NETWORK` | FLAGS | Configures the VPC network to use when connecting via IP address or FQDN. |
| `gcloud compute scp` | `--region=REGION` | FLAGS | Configures the region to use when connecting via IP address or FQDN. |
| `gcloud compute scp` | `--dest-group=DEST_GROUP` | FLAGS | Configures the destination group to use when connecting via IP address or FQDN. |
| `gcloud compute scp` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud compute scp` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `scp` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/scp (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
