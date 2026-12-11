---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/ssh-keys
---

# gcloud bms ssh-keys

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bms ssh-keys add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SSH_KEY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms ssh-keys add - add a public SSH key to the project in Bare Metal
        Solution

SYNOPSIS
    gcloud bms ssh-keys add SSH_KEY (--key=KEY | --key-file=KEY_FILE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a public SSH key to the project in Bare Metal Solution.

EXAMPLES
    To add an SSH key called SSH_KEY_ID in project PROJECT_ID with a public key
    ABC6695

        $ gcloud bms ssh-keys add SSH_KEY_ID --project=PROJECT_ID \
            --key=ABC6695

    To add an SSH key called SSH_KEY_ID in project PROJECT_ID with a public key
    stored in /home/user/.ssh/id_rsa.pub

        $ gcloud bms ssh-keys add SSH_KEY_ID --project=PROJECT_ID \
            --key-file=/home/user/.ssh/id_rsa.pub

POSITIONAL ARGUMENTS
     SSH key resource - ssh_key. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument ssh_key on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the region attribute:
      * provide the argument ssh_key on the command line with a fully
        specified name;
      * global is the only supported location.

     This must be specified.

       SSH_KEY
          ID of the SSH key or fully qualified identifier for the SSH key.

          To set the ssh_key attribute:
          + provide the argument ssh_key on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --key=KEY
          The SSH public key to add

       --key-file=KEY_FILE
          The path to a file containing an SSH public key to add

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms ssh-keys add
```

### gcloud bms ssh-keys list

```text
NAME
    gcloud bms ssh-keys list - list the SSH keys added to the project in Bare
        Metal Solution

SYNOPSIS
    gcloud bms ssh-keys list [--filter=EXPRESSION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the SSH keys added to the project in Bare Metal Solution.

EXAMPLES
    To list all SSH keys within the project, run:

        $ gcloud bms ssh-keys list

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms ssh-keys list
```

### gcloud bms ssh-keys remove

Adapted (not in the official docs): in this help text, the `remove` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SSH_KEY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms ssh-keys remove - remove an SSH key in Bare Metal Solution given
        its name

SYNOPSIS
    gcloud bms ssh-keys remove SSH_KEY [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an SSH key in Bare Metal Solution given its name.

EXAMPLES
    To remove an SSH key called SSH_KEY_ID run:

        $ gcloud bms ssh-keys remove SSH_KEY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SSH key resource - ssh_key. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument ssh_key on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the region attribute:
      * provide the argument ssh_key on the command line with a fully
        specified name;
      * global is the only supported location.

     This must be specified.

       SSH_KEY
          ID of the SSH key or fully qualified identifier for the SSH key.

          To set the ssh_key attribute:
          + provide the argument ssh_key on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms ssh-keys remove
```

### gcloud alpha bms ssh-keys add

```text
NAME
    gcloud alpha bms ssh-keys add - add a public SSH key to the project in Bare
        Metal Solution

SYNOPSIS
    gcloud alpha bms ssh-keys add SSH_KEY (--key=KEY | --key-file=KEY_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms ssh-keys list

```text
NAME
    gcloud alpha bms ssh-keys list - list the SSH keys added to the project in
        Bare Metal Solution

SYNOPSIS
    gcloud alpha bms ssh-keys list [--filter=EXPRESSION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms ssh-keys remove

```text
NAME
    gcloud alpha bms ssh-keys remove - remove an SSH key in Bare Metal Solution
        given its name

SYNOPSIS
    gcloud alpha bms ssh-keys remove SSH_KEY [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bms ssh-keys add` | `SSH_KEY` | POSITIONAL ARGUMENTS | ID of the SSH key or fully qualified identifier for the SSH key. |
| `gcloud bms ssh-keys add` | `--key=KEY` | REQUIRED FLAGS | The SSH public key to add |
| `gcloud bms ssh-keys add` | `--key-file=KEY_FILE` | REQUIRED FLAGS | The path to a file containing an SSH public key to add |
| `gcloud bms ssh-keys list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bms ssh-keys list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bms ssh-keys remove` | `SSH_KEY` | POSITIONAL ARGUMENTS | ID of the SSH key or fully qualified identifier for the SSH key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `remove` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SSH_KEY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/ssh-keys (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
