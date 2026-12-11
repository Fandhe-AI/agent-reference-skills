---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bms/serial-console-ssh-keys
---

# gcloud bms serial-console-ssh-keys

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha bms serial-console-ssh-keys add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERIAL_CONSOLE_SSH_KEY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bms serial-console-ssh-keys add - add a public SSH key to the
        project for accessing the interactive serial console in Bare Metal
        Solution

SYNOPSIS
    gcloud alpha bms serial-console-ssh-keys add SERIAL_CONSOLE_SSH_KEY
        (--key=KEY | --key-file=KEY_FILE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add an SSH key called SERIAL_CONSOLE_SSH_KEY_ID in project PROJECT_ID with a public key
    ABC6695

        $ gcloud alpha bms serial-console-ssh-keys add SERIAL_CONSOLE_SSH_KEY_ID \
            --project=PROJECT_ID --key=ABC6695

    To add an SSH key called SERIAL_CONSOLE_SSH_KEY_ID in project PROJECT_ID with a public key
    stored in /home/user/.ssh/id_rsa.pub

        $ gcloud alpha bms serial-console-ssh-keys add SERIAL_CONSOLE_SSH_KEY_ID \
            --project=PROJECT_ID --key-file=/home/user/.ssh/id_rsa.pub
```

### gcloud alpha bms serial-console-ssh-keys list

```text
NAME
    gcloud alpha bms serial-console-ssh-keys list - list the SSH keys added to
        the project for accessing the interactive serial console in Bare Metal
        Solution

SYNOPSIS
    gcloud alpha bms serial-console-ssh-keys list [--filter=EXPRESSION]
        [--limit=LIMIT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all interactive serial console SSH keys within the project, run:

        $ gcloud alpha bms serial-console-ssh-keys list
```

### gcloud alpha bms serial-console-ssh-keys remove

Adapted (not in the official docs): in this help text, the `remove` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERIAL_CONSOLE_SSH_KEY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bms serial-console-ssh-keys remove - remove an SSH key that is
        used to access the interactive serial console in Bare Metal Solution
        given its name

SYNOPSIS
    gcloud alpha bms serial-console-ssh-keys remove SERIAL_CONSOLE_SSH_KEY
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an SSH key called SERIAL_CONSOLE_SSH_KEY_ID run:

        $ gcloud alpha bms serial-console-ssh-keys remove SERIAL_CONSOLE_SSH_KEY_ID \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha bms serial-console-ssh-keys add` | `SERIAL_CONSOLE_SSH_KEY` | POSITIONAL ARGUMENTS | ID of the serial\_console\_ssh\_key or fully qualified identifier for the serial\_console\_ssh\_key. |
| `gcloud alpha bms serial-console-ssh-keys add` | `--key=KEY` | REQUIRED FLAGS | The SSH public key to add for the interactive serial console |
| `gcloud alpha bms serial-console-ssh-keys add` | `--key-file=KEY_FILE` | REQUIRED FLAGS | The path to a file containing an SSH public key to add for the interactive serial console |
| `gcloud alpha bms serial-console-ssh-keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha bms serial-console-ssh-keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha bms serial-console-ssh-keys remove` | `SERIAL_CONSOLE_SSH_KEY` | POSITIONAL ARGUMENTS | ID of the serial\_console\_ssh\_key or fully qualified identifier for the serial\_console\_ssh\_key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `remove` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERIAL_CONSOLE_SSH_KEY_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bms/serial-console-ssh-keys (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
