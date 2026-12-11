---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/cancel
---

# gcloud builds cancel

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds cancel - cancel an ongoing build

SYNOPSIS
    gcloud builds cancel BUILDS [BUILDS ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel an ongoing build.

EXAMPLES
    To cancel a build 123-456-789:

        $ gcloud builds cancel '123-456-789' \
            --project=PROJECT_ID

    You may also cancel multiple builds at the same time:

        $ gcloud builds cancel '123-456-789', '987-654-321' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     BUILDS [BUILDS ...]
        IDs of builds to cancel

FLAGS
     --region=REGION
        The region of the Cloud Build Service to use. Must be set to a
        supported region name (e.g. us-central1). If unset, builds/region,
        which is the default region to use when working with Cloud Build
        resources, is used. If builds/region is unset, region is set to global.
        Note: Region must be specified in 2nd gen repo; global is not
        supported.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds cancel

        $ gcloud beta builds cancel
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud builds cancel '123-456-789' '987-654-321' \
    --project=PROJECT_ID
```

### gcloud beta builds cancel

```text
NAME
    gcloud beta builds cancel - cancel an ongoing build

SYNOPSIS
    gcloud beta builds cancel BUILDS [BUILDS ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds cancel

```text
NAME
    gcloud alpha builds cancel - cancel an ongoing build

SYNOPSIS
    gcloud alpha builds cancel BUILDS [BUILDS ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds cancel` | `BUILDS [BUILDS ...]` | POSITIONAL ARGUMENTS | IDs of builds to cancel |
| `gcloud builds cancel` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the multiple-builds example separates the IDs with a comma (`'123-456-789', '987-654-321'`); BUILDS is a space-separated list (SYNOPSIS `BUILDS [BUILDS ...]`), so the comma would become part of the first ID; the runnable form drops it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/cancel (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
