---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/os-images
---

# gcloud bms os-images

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bms os-images describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--region=REGION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bms os-images describe - describe Bare Metal Solution OS images in a
        project

SYNOPSIS
    gcloud bms os-images describe (OS_IMAGE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe Bare Metal Solution OS image in a project.

EXAMPLES
    To describe given OS image within the project, run:

        $ gcloud bms os-images describe my-os-image --project=my-project \
            --region=REGION

POSITIONAL ARGUMENTS
     Os image resource - os_image. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument os_image on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OS_IMAGE
          ID of the os_image or fully qualified identifier for the os_image.

          To set the os_image attribute:
          + provide the argument os_image on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Region of the resource.

          To set the region attribute:
          + provide the argument os_image on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + global is the only supported location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha bms os-images describe
```

### gcloud bms os-images list

```text
NAME
    gcloud bms os-images list - list Bare Metal Solution OS images in a project

SYNOPSIS
    gcloud bms os-images list [--filter=EXPRESSION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Bare Metal Solution OS images in a project.

EXAMPLES
    To list all OS images within the project, run:

        $ gcloud bms os-images list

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

        $ gcloud alpha bms os-images list
```

### gcloud alpha bms os-images describe

```text
NAME
    gcloud alpha bms os-images describe - describe Bare Metal Solution OS
        images in a project

SYNOPSIS
    gcloud alpha bms os-images describe (OS_IMAGE : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bms os-images list

```text
NAME
    gcloud alpha bms os-images list - list Bare Metal Solution OS images in a
        project

SYNOPSIS
    gcloud alpha bms os-images list [--filter=EXPRESSION] [--limit=LIMIT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bms os-images describe` | `OS_IMAGE` | POSITIONAL ARGUMENTS | ID of the os\_image or fully qualified identifier for the os\_image. |
| `gcloud bms os-images describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Region of the resource. |
| `gcloud bms os-images list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bms os-images list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--region`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--region=REGION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bms/os-images (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
