---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/alloydb/endpoints
---

# gcloud alloydb endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta alloydb endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `INSTANCE_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta alloydb endpoints create - creates a new AlloyDB endpoint

SYNOPSIS
    gcloud beta alloydb endpoints create ENDPOINT --endpoint-type=ENDPOINT_TYPE
        --region=REGION --target-instances=[TARGET_INSTANCES,...] [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a new write endpoint for an instance, run:

        $ gcloud beta alloydb endpoints create my-endpoint \
            --region=us-central1 --endpoint-type=WRITE_ENDPOINT \
            --target-instances=projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID/instances/INSTANCE_ID \
            --project=PROJECT_ID
```

### gcloud beta alloydb endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta alloydb endpoints delete - deletes an AlloyDB endpoint

SYNOPSIS
    gcloud beta alloydb endpoints delete ENDPOINT --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an endpoint, run:

        $ gcloud beta alloydb endpoints delete ENDPOINT_ID \
            --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta alloydb endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta alloydb endpoints describe - describe an AlloyDB endpoint in a
        given project and region

SYNOPSIS
    gcloud beta alloydb endpoints describe ENDPOINT --region=REGION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an endpoint, run:

        $ gcloud beta alloydb endpoints describe ENDPOINT_ID \
            --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta alloydb endpoints list

```text
NAME
    gcloud beta alloydb endpoints list - list AlloyDB endpoints in a given
        project and region

SYNOPSIS
    gcloud beta alloydb endpoints list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list endpoints, run:

        $ gcloud beta alloydb endpoints list --region=us-central1
```

### gcloud beta alloydb endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `ENDPOINT_ID`, `INSTANCE_ID_1`, `INSTANCE_ID_2`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta alloydb endpoints update - update an AlloyDB endpoint

SYNOPSIS
    gcloud beta alloydb endpoints update ENDPOINT --region=REGION
        --target-instances=[TARGET_INSTANCES,...] [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an endpoint, run:

        $ gcloud beta alloydb endpoints update ENDPOINT_ID \
            --region=us-central1 \
            --target-instances=projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID/instances/INSTANCE_ID_1,projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID/instances/INSTANCE_ID_2 \
            --project=PROJECT_ID
```

### gcloud alpha alloydb endpoints create

```text
NAME
    gcloud alpha alloydb endpoints create - creates a new AlloyDB endpoint

SYNOPSIS
    gcloud alpha alloydb endpoints create ENDPOINT
        --endpoint-type=ENDPOINT_TYPE --region=REGION
        --target-instances=[TARGET_INSTANCES,...] [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb endpoints delete

```text
NAME
    gcloud alpha alloydb endpoints delete - deletes an AlloyDB endpoint

SYNOPSIS
    gcloud alpha alloydb endpoints delete ENDPOINT --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb endpoints describe

```text
NAME
    gcloud alpha alloydb endpoints describe - describe an AlloyDB endpoint in a
        given project and region

SYNOPSIS
    gcloud alpha alloydb endpoints describe ENDPOINT --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb endpoints list

```text
NAME
    gcloud alpha alloydb endpoints list - list AlloyDB endpoints in a given
        project and region

SYNOPSIS
    gcloud alpha alloydb endpoints list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb endpoints update

```text
NAME
    gcloud alpha alloydb endpoints update - update an AlloyDB endpoint

SYNOPSIS
    gcloud alpha alloydb endpoints update ENDPOINT --region=REGION
        --target-instances=[TARGET_INSTANCES,...] [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta alloydb endpoints create` | `ENDPOINT` | POSITIONAL ARGUMENTS | AlloyDB endpoint ID |
| `gcloud beta alloydb endpoints create` | `--endpoint-type=ENDPOINT_TYPE` | REQUIRED FLAGS | Specifies endpoint type. |
| `gcloud beta alloydb endpoints create` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud beta alloydb endpoints create` | `--target-instances=[TARGET_INSTANCES,...]` | REQUIRED FLAGS | Comma-separated list of target instances that the endpoint will direct traffic to.For example, --target-instances=projects/my-project/locations/us-central1/clusters/my-cluster/instances/my-instance.For WRITE endpoint, only one target instance is allowed. |
| `gcloud beta alloydb endpoints create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta alloydb endpoints delete` | `ENDPOINT` | POSITIONAL ARGUMENTS | AlloyDB endpoint ID |
| `gcloud beta alloydb endpoints delete` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud beta alloydb endpoints delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta alloydb endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | AlloyDB endpoint ID |
| `gcloud beta alloydb endpoints describe` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud beta alloydb endpoints list` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). Default: "-". |
| `gcloud beta alloydb endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta alloydb endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta alloydb endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta alloydb endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta alloydb endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta alloydb endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | AlloyDB endpoint ID |
| `gcloud beta alloydb endpoints update` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud beta alloydb endpoints update` | `--target-instances=[TARGET_INSTANCES,...]` | REQUIRED FLAGS | Comma-separated list of target instances that the endpoint will direct traffic to.For example, --target-instances=projects/my-project/locations/us-central1/clusters/my-cluster/instances/my-instance.For WRITE endpoint, only one target instance is allowed. |
| `gcloud beta alloydb endpoints update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `ENDPOINT_ID`, `INSTANCE_ID`, `INSTANCE_ID_1`, `INSTANCE_ID_2`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/alloydb/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
