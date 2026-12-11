---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe
---

# gcloud compute forwarding-rules describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute forwarding-rules describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute forwarding-rules describe - display detailed information
        about a forwarding rule

SYNOPSIS
    gcloud compute forwarding-rules describe NAME [--view=VIEW]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute forwarding-rules describe displays all data associated with
    a forwarding rule in a project.

EXAMPLES
    To get details about a global forwarding rule, run:

        $ gcloud compute forwarding-rules describe FORWARDING-RULE --global \
            --project=PROJECT_ID

    To get details about a regional forwarding rule, run:

        $ gcloud compute forwarding-rules describe FORWARDING-RULE \
            --region=us-central1 \
            --project=PROJECT_ID

    To get full details, including any extensions attached to the rule, run:

        $ gcloud compute forwarding-rules describe FORWARDING-RULE \
            --region=us-central1 --view=FULL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the forwarding rule to describe.

FLAGS
     --view=VIEW
        The view of the forwarding rule to return. BASIC includes the standard
        fields. FULL includes standard fields plus any extensions attached to
        the forwarding rule. VIEW must be one of: BASIC, FULL.

     At most one of these can be specified:

       --global
          If set, the forwarding rule is global.

       --region=REGION
          Region of the forwarding rule to describe. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute forwarding-rules describe

        $ gcloud beta compute forwarding-rules describe
```

### gcloud beta compute forwarding-rules describe

```text
NAME
    gcloud beta compute forwarding-rules describe - display detailed
        information about a forwarding rule

SYNOPSIS
    gcloud beta compute forwarding-rules describe NAME [--view=VIEW]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute forwarding-rules describe

```text
NAME
    gcloud alpha compute forwarding-rules describe - display detailed
        information about a forwarding rule

SYNOPSIS
    gcloud alpha compute forwarding-rules describe NAME [--view=VIEW]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute forwarding-rules describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the forwarding rule to describe. |
| `gcloud compute forwarding-rules describe` | `--view=VIEW` | FLAGS | The view of the forwarding rule to return. |
| `gcloud compute forwarding-rules describe` | `--global` | FLAGS | If set, the forwarding rule is global. |
| `gcloud compute forwarding-rules describe` | `--region=REGION` | FLAGS | Region of the forwarding rule to describe. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
