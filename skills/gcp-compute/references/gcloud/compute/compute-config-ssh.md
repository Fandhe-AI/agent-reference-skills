---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/config-ssh
---

# gcloud compute config-ssh

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute config-ssh

Adapted (not in the official docs): in this help text, the `config-ssh` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute config-ssh - populate SSH config files with Host entries
        from each instance

SYNOPSIS
    gcloud compute config-ssh [--dry-run] [--force-key-file-overwrite]
        [--remove] [--ssh-config-file=SSH_CONFIG_FILE]
        [--ssh-key-file=SSH_KEY_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute config-ssh makes SSHing to virtual machine instances easier
    by adding an alias for each instance to the user SSH configuration
    (~/.ssh/config) file.

    In most cases, it is sufficient to run:

        $ gcloud compute config-ssh

    Each instance will be given an alias of the form NAME.ZONE.PROJECT. For
    example, if example-instance resides in us-central1-a, you can SSH to it by
    running:

        $ ssh example-instance.us-central1-a.MY-PROJECT

    On some platforms, the host alias can be tab-completed, making the long
    alias less daunting to type.

    The aliases created interface with SSH-based programs like scp(1), so it is
    possible to use the aliases elsewhere:

        $ scp ~/MY-FILE example-instance.us-central1-a.MY-PROJECT:~

    Whenever instances are added, removed, or their external IP addresses are
    changed, the remove command must be run to clear the existing configuration
    and then the command can set executed to set the configuration to the
    current state.

    This command ensures that the user's public SSH key is present in the
    project's metadata. If the user does not have a public SSH key, one is
    generated using ssh-keygen(1) (if the --quiet flag is given, the generated
    key will have an empty passphrase).

EXAMPLES
    To populate SSH config file with Host entries from each running instance,
    run:

        $ gcloud compute config-ssh \
            --project=PROJECT_ID

    To populate an alternative per-user SSH configuration file, run:

        $ gcloud compute config-ssh \
            --ssh-config-file=/home/alice/.ssh/custom_gcp_config \
            --project=PROJECT_ID

    To remove the change to the SSH config file by this command, run:

        $ gcloud compute config-ssh --remove \
            --project=PROJECT_ID

FLAGS
     --dry-run
        If provided, the proposed changes to the SSH config file are printed to
        standard output and no actual changes are made.

     --force-key-file-overwrite
        If set, regenerates and overwrites the files associated with a broken
        SSH key without asking for confirmation in both interactive and
        non-interactive environments.

        If disabled using --no-force-key-file-overwrite, the files associated
        with a broken SSH key are not regenerated and the command fails in both
        interactive and non-interactive environments.

     --remove
        If provided, any changes made to the SSH config file by this tool are
        reverted.

     --ssh-config-file=SSH_CONFIG_FILE
        Either an absolute or relative file path to an alternative per-user SSH
        configuration file where Compute Engine host aliases and settings are
        written. This is ~/.ssh/config by default.

     --ssh-key-file=SSH_KEY_FILE
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute config-ssh

        $ gcloud beta compute config-ssh
```

### gcloud beta compute config-ssh

```text
NAME
    gcloud beta compute config-ssh - populate SSH config files with Host
        entries from each instance

SYNOPSIS
    gcloud beta compute config-ssh [--dry-run] [--force-key-file-overwrite]
        [--remove] [--ssh-config-file=SSH_CONFIG_FILE]
        [--ssh-key-file=SSH_KEY_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute config-ssh

```text
NAME
    gcloud alpha compute config-ssh - populate SSH config files with Host
        entries from each instance

SYNOPSIS
    gcloud alpha compute config-ssh [--dry-run] [--force-key-file-overwrite]
        [--remove] [--ssh-config-file=SSH_CONFIG_FILE]
        [--ssh-key-file=SSH_KEY_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute config-ssh` | `--dry-run` | FLAGS | If provided, the proposed changes to the SSH config file are printed to standard output and no actual changes are made. |
| `gcloud compute config-ssh` | `--force-key-file-overwrite` | FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud compute config-ssh` | `--remove` | FLAGS | If provided, any changes made to the SSH config file by this tool are reverted. |
| `gcloud compute config-ssh` | `--ssh-config-file=SSH_CONFIG_FILE` | FLAGS | Either an absolute or relative file path to an alternative per-user SSH configuration file where Compute Engine host aliases and settings are written. |
| `gcloud compute config-ssh` | `--ssh-key-file=SSH_KEY_FILE` | FLAGS | The path to the SSH key file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `config-ssh` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/config-ssh (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
