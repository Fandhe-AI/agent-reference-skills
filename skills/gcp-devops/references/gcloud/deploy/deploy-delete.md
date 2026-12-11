---
source: https://docs.cloud.google.com/sdk/gcloud/reference/deploy/delete
---

# gcloud deploy delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud deploy delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud deploy delete - deletes Delivery Pipeline(s), Target(s), Custom
        Target Type(s), and Automation(s) in a yaml configuration

SYNOPSIS
    gcloud deploy delete --file=FILE [--force] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes Delivery Pipeline(s), Target(s), Custom Target Type(s), and
    Automation(s) in a yaml configuration.

EXAMPLES
    To delete the resources in a Cloud Deploy YAML file deploy.yaml:

        $ gcloud deploy delete --file=deploy.yaml --region=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --file=FILE
        Path to yaml file containing Delivery Pipeline(s), Target(s)
        declarative definitions.

OPTIONAL FLAGS
     --force
        If true, the delivery pipeline and its sub-resources (releases and
        rollouts) are deleted.

     Location resource - The Cloud region of {resource}. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property deploy/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the location or fully qualified identifier for the location.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property deploy/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha deploy delete

        $ gcloud beta deploy delete
```

### gcloud beta deploy delete

```text
NAME
    gcloud beta deploy delete - deletes Delivery Pipeline(s), Target(s), Custom
        Target Type(s), and Automation(s) in a yaml configuration

SYNOPSIS
    gcloud beta deploy delete --file=FILE [--force] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deploy delete

```text
NAME
    gcloud alpha deploy delete - deletes Delivery Pipeline(s), Target(s),
        Custom Target Type(s), and Automation(s) in a yaml configuration

SYNOPSIS
    gcloud alpha deploy delete --file=FILE [--force] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud deploy delete` | `--file=FILE` | REQUIRED FLAGS | Path to yaml file containing Delivery Pipeline(s), Target(s) declarative definitions. |
| `gcloud deploy delete` | `--force` | OPTIONAL FLAGS | If true, the delivery pipeline and its sub-resources (releases and rollouts) are deleted. |
| `gcloud deploy delete` | `--region=REGION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/deploy/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
