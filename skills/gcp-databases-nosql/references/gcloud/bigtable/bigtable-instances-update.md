---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/update
---

# gcloud bigtable instances update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances update - modify an existing Bigtable instance

SYNOPSIS
    gcloud bigtable instances update INSTANCE [--display-name=DISPLAY_NAME]
        [--edition=EDITION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Modify an existing Bigtable instance.

EXAMPLES
    To update the display name for an instance, run:

        $ gcloud bigtable instances update INSTANCE_ID \
            --display-name="Updated Instance Name" \
            --project=PROJECT_ID

    To update the edition for an instance to ENTERPRISE_PLUS, run:

        $ gcloud bigtable instances update INSTANCE_ID \
            --edition=ENTERPRISE_PLUS \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The instance to update. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        Friendly name of the instance.

     --edition=EDITION
        The edition of the instance. EDITION must be one of: ENTERPRISE,
        ENTERPRISE_PLUS.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances update

        $ gcloud beta bigtable instances update
```

### gcloud beta bigtable instances update

```text
NAME
    gcloud beta bigtable instances update - modify an existing Bigtable
        instance

SYNOPSIS
    gcloud beta bigtable instances update INSTANCE
        [--display-name=DISPLAY_NAME] [--edition=EDITION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances update

```text
NAME
    gcloud alpha bigtable instances update - modify an existing Bigtable
        instance

SYNOPSIS
    gcloud alpha bigtable instances update INSTANCE
        [--display-name=DISPLAY_NAME] [--edition=EDITION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud bigtable instances update` | `--display-name=DISPLAY_NAME` | FLAGS | Friendly name of the instance. |
| `gcloud bigtable instances update` | `--edition=EDITION` | FLAGS | The edition of the instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
