---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/endpoints/quota
---

# gcloud endpoints quota

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha endpoints quota create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create`, `update` and `delete` examples follow their SYNOPSIS for `--metric` and `--override-id` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha endpoints quota create - create a quota override for a
        consumer

SYNOPSIS
    gcloud alpha endpoints quota create --consumer=CONSUMER --metric=METRIC
        --service=SERVICE --unit=UNIT --value=VALUE
        [--dimensions=[KEY=VALUE,...]] [--force] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a quota override for a project with project number, run:

        $ gcloud alpha endpoints quota create \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To create a quota override for a project with project ID, run:

        $ gcloud alpha endpoints quota create \
            --service=example.googleapis.com --consumer=projects/hello \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To create a quota override for an organization, run:

        $ gcloud alpha endpoints quota create \
            --service=example.googleapis.com --consumer=organizations/555 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To force the creation of a quota override with dimensions, run:

        $ gcloud alpha endpoints quota create \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --dimensions=regions=us-central1 \
            --dimensions=zones=us-central1-c --value=360 --force \
            --project=PROJECT_ID
```

### gcloud alpha endpoints quota delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha endpoints quota delete - delete a quota override for a
        consumer

SYNOPSIS
    gcloud alpha endpoints quota delete --consumer=CONSUMER --metric=METRIC
        --override-id=OVERRIDE_ID --service=SERVICE --unit=UNIT [--force]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a quota override for a project with project number, run:

        $ gcloud alpha endpoints quota delete \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --override-id=OVERRIDE_ID \
            --project=PROJECT_ID

    To delete a quota override for a project with project ID, run:

        $ gcloud alpha endpoints quota delete \
            --service=example.googleapis.com --consumer=projects/hello \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --override-id=OVERRIDE_ID \
            --project=PROJECT_ID

    To delete a quota override for an organization, run:

        $ gcloud alpha endpoints quota delete \
            --service=example.googleapis.com --consumer=organizations/555 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --override-id=OVERRIDE_ID \
            --project=PROJECT_ID

    To force the deletion of a quota override, run:

        $ gcloud alpha endpoints quota delete \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --override-id=OVERRIDE_ID --force \
            --project=PROJECT_ID
```

### gcloud alpha endpoints quota list

Adapted (not in the official docs): in this help text, the second and fourth `list` examples pass the consumers that their descriptions name (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha endpoints quota list - list service quota metrics for a
        consumer

SYNOPSIS
    gcloud alpha endpoints quota list --consumer=CONSUMER --service=SERVICE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the quota metrics for service 'example.googleapis.com' and consumer
    'projects/12321', run:

        $ gcloud alpha endpoints quota list \
            --service=example.googleapis.com --consumer=projects/12321

    To list the quota metrics for service 'example.googleapis.com' and consumer
    'projects/hello-world', run:

        $ gcloud alpha endpoints quota list \
            --service=example.googleapis.com --consumer=projects/hello-world

    To list the quota metrics for service 'example.googleapis.com' and consumer
    'folders/12345', run:

        $ gcloud alpha endpoints quota list \
            --service=example.googleapis.com --consumer=folders/12345

    To list the quota metrics for service 'example.googleapis.com' and consumer
    'organizations/54321', run:

        $ gcloud alpha endpoints quota list \
            --service=example.googleapis.com --consumer=organizations/54321
```

### gcloud alpha endpoints quota update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha endpoints quota update - update a quota override for a
        consumer

SYNOPSIS
    gcloud alpha endpoints quota update --consumer=CONSUMER --metric=METRIC
        --service=SERVICE --unit=UNIT --value=VALUE
        [--dimensions=[KEY=VALUE,...]] [--force] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a quota override for project with project number, run:

        $ gcloud alpha endpoints quota update \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To update a quota override for project with project ID, run:

        $ gcloud alpha endpoints quota update \
            --service=example.googleapis.com --consumer=projects/hello \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To update a quota override for an organization, run:

        $ gcloud alpha endpoints quota update \
            --service=example.googleapis.com --consumer=organizations/555 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} --value=360 \
            --project=PROJECT_ID

    To force the update of a quota override, run:

        $ gcloud alpha endpoints quota update \
            --service=example.googleapis.com --consumer=projects/12321 \
            --metric=example.googleapis.com/default_requests \
            --unit=1/min/{project} \
            --dimensions=regions=us-central1 \
            --dimensions=zones=us-central1-c --value=360 --force \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha endpoints quota create` | `--consumer=CONSUMER` | REQUIRED FLAGS | The consumer to create a quota override for. |
| `gcloud alpha endpoints quota create` | `--metric=METRIC` | REQUIRED FLAGS | The metric to create a quota override for. |
| `gcloud alpha endpoints quota create` | `--service=SERVICE` | REQUIRED FLAGS | The service to create a quota override for. |
| `gcloud alpha endpoints quota create` | `--unit=UNIT` | REQUIRED FLAGS | The unit of a metric to create a quota override for. |
| `gcloud alpha endpoints quota create` | `--value=VALUE` | REQUIRED FLAGS | The value of the override. |
| `gcloud alpha endpoints quota create` | `--dimensions=[KEY=VALUE,...]` | OPTIONAL FLAGS | The dimensions of the override, e.g. for specific locations. |
| `gcloud alpha endpoints quota create` | `--force` | OPTIONAL FLAGS | Force override creation even if the change results in a substantial decrease in available quota. |
| `gcloud alpha endpoints quota delete` | `--consumer=CONSUMER` | REQUIRED FLAGS | The consumer to delete a quota override for. |
| `gcloud alpha endpoints quota delete` | `--metric=METRIC` | REQUIRED FLAGS | The metric to delete a quota override for. |
| `gcloud alpha endpoints quota delete` | `--override-id=OVERRIDE_ID` | REQUIRED FLAGS | The override ID of the override previous created. |
| `gcloud alpha endpoints quota delete` | `--service=SERVICE` | REQUIRED FLAGS | The service to delete a quota override for. |
| `gcloud alpha endpoints quota delete` | `--unit=UNIT` | REQUIRED FLAGS | The unit of a metric to delete a quota override for. |
| `gcloud alpha endpoints quota delete` | `--force` | OPTIONAL FLAGS | Force override deletion even if the change results in a substantial decrease in available quota. |
| `gcloud alpha endpoints quota list` | `--consumer=CONSUMER` | REQUIRED FLAGS | The consumer to list metrics for. |
| `gcloud alpha endpoints quota list` | `--service=SERVICE` | REQUIRED FLAGS | The service to list metrics for. |
| `gcloud alpha endpoints quota list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha endpoints quota list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha endpoints quota list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha endpoints quota list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha endpoints quota list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha endpoints quota update` | `--consumer=CONSUMER` | REQUIRED FLAGS | The consumer to update override for. |
| `gcloud alpha endpoints quota update` | `--metric=METRIC` | REQUIRED FLAGS | The metric to update a quota override for. |
| `gcloud alpha endpoints quota update` | `--service=SERVICE` | REQUIRED FLAGS | The service to update a quota override for. |
| `gcloud alpha endpoints quota update` | `--unit=UNIT` | REQUIRED FLAGS | The unit of a metric to update a quota override for. |
| `gcloud alpha endpoints quota update` | `--value=VALUE` | REQUIRED FLAGS | The value of the override. |
| `gcloud alpha endpoints quota update` | `--dimensions=[KEY=VALUE,...]` | OPTIONAL FLAGS | The dimensions of the override, e.g. for specific locations. |
| `gcloud alpha endpoints quota update` | `--force` | OPTIONAL FLAGS | Force override update even if the change results in a substantial decrease in available quota. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: in the alpha `gcloud alpha endpoints quota` help, the fourth `create` example writes `metric=...` without `--`, the `update` examples pass `--override-id=hello123` although the `update` SYNOPSIS has no `--override-id` flag, and the `delete` examples omit `--override-id`, which the `delete` SYNOPSIS requires; gcloud 593.0.0 rejects them ("unrecognized arguments: metric=...", "unrecognized arguments: --override-id=hello123", "argument --override-id: Must be specified."). This page writes `--metric=`, drops `--override-id` from `update` and adds `--override-id=OVERRIDE_ID` to `delete` (Adapted; the help says "The override ID can be found from list command output.").
- Corrected from the official docs: two `list` examples of `gcloud alpha endpoints quota list` in `gcloud help` pass a consumer other than the one their description names: "To list the quota metrics for service 'example.googleapis.com' and consumer 'projects/hello-world', run:" passes `--consumer=projects/helloworld`, and "To list the quota metrics for service 'example.googleapis.com' and consumer 'organizations/54321', run:" passes `--consumer=folders/54321` (a folder, not an organization). This page passes the consumers that the descriptions name, `--consumer=projects/hello-world` and `--consumer=organizations/54321` (Adapted; the parse was checked with gcloud 593.0.0).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/endpoints/quota (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
