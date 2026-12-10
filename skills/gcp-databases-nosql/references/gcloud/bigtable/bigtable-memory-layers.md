---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/bigtable/memory-layers
---

# gcloud bigtable memory-layers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta bigtable memory-layers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta bigtable memory-layers describe - describe a Bigtable memory
        layer

SYNOPSIS
    gcloud beta bigtable memory-layers describe (CLUSTER : --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To view a memory layer's description, run:

        $ gcloud beta bigtable memory-layers describe CLUSTER_ID \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID
```

### gcloud beta bigtable memory-layers list

```text
NAME
    gcloud beta bigtable memory-layers list - list Bigtable memory layers

SYNOPSIS
    gcloud beta bigtable memory-layers list [--cluster=CLUSTER]
        [--instance=INSTANCE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all memory layers in an instance, run:

        $ gcloud beta bigtable memory-layers list --instance=INSTANCE_NAME

    To list all memory layers in a cluster, run:

        $ gcloud beta bigtable memory-layers list --instance=INSTANCE_NAME \
            --cluster=CLUSTER_NAME
```

### gcloud beta bigtable memory-layers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta bigtable memory-layers update - update a Bigtable memory layer

SYNOPSIS
    gcloud beta bigtable memory-layers update (CLUSTER : --instance=INSTANCE)
        (--disable | --enable) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable a memory layer, run:

        $ gcloud beta bigtable memory-layers update CLUSTER_ID \
            --instance=INSTANCE_ID --enable \
            --project=PROJECT_ID

    To disable a memory layer, run:

        $ gcloud beta bigtable memory-layers update CLUSTER_ID \
            --instance=INSTANCE_ID --disable \
            --project=PROJECT_ID
```

### gcloud alpha bigtable memory-layers describe

```text
NAME
    gcloud alpha bigtable memory-layers describe - describe a Bigtable memory
        layer

SYNOPSIS
    gcloud alpha bigtable memory-layers describe
        (CLUSTER : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable memory-layers list

```text
NAME
    gcloud alpha bigtable memory-layers list - list Bigtable memory layers

SYNOPSIS
    gcloud alpha bigtable memory-layers list [--cluster=CLUSTER]
        [--instance=INSTANCE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable memory-layers update

```text
NAME
    gcloud alpha bigtable memory-layers update - update a Bigtable memory layer

SYNOPSIS
    gcloud alpha bigtable memory-layers update (CLUSTER : --instance=INSTANCE)
        (--disable | --enable) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta bigtable memory-layers describe` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud beta bigtable memory-layers describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the cluster. |
| `gcloud beta bigtable memory-layers list` | `--cluster=CLUSTER` | FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud beta bigtable memory-layers list` | `--instance=INSTANCE` | FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta bigtable memory-layers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta bigtable memory-layers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta bigtable memory-layers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta bigtable memory-layers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta bigtable memory-layers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta bigtable memory-layers update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud beta bigtable memory-layers update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the cluster. |
| `gcloud beta bigtable memory-layers update` | `--disable` | REQUIRED FLAGS | Disable the memory layer for the cluster. |
| `gcloud beta bigtable memory-layers update` | `--enable` | REQUIRED FLAGS | Enable the memory layer for the cluster. |
| `gcloud beta bigtable memory-layers update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/bigtable/memory-layers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
