---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/delete
---

# gcloud kms keys delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms keys delete

```text
NAME
    gcloud kms keys delete - delete a key

SYNOPSIS
    gcloud kms keys delete KEY [--keyring=KEYRING] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The following command deletes key frodo within keyring fellowship and
    location us-east1:

        $ gcloud kms keys delete frodo --location=us-east1 \
            --keyring=fellowship

POSITIONAL ARGUMENTS
     KEY
        Name of the key to delete.

FLAGS
     --keyring=KEYRING
        Key ring of the key.

     --location=LOCATION
        Location of the key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys delete

        $ gcloud beta kms keys delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud kms keys delete KEY_ID \
    --keyring=KEYRING \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta kms keys delete

```text
NAME
    gcloud beta kms keys delete - delete a key

SYNOPSIS
    gcloud beta kms keys delete KEY [--keyring=KEYRING] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys delete

```text
NAME
    gcloud alpha kms keys delete - delete a key

SYNOPSIS
    gcloud alpha kms keys delete KEY [--keyring=KEYRING] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms keys delete` | `KEY` | POSITIONAL ARGUMENTS | Name of the key to delete. |
| `gcloud kms keys delete` | `--keyring=KEYRING` | FLAGS | Key ring of the key. |
| `gcloud kms keys delete` | `--location=LOCATION` | FLAGS | Location of the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud kms keys delete` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud kms keys delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
