---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/cdn-edge-extensions
---

# gcloud service-extensions cdn-edge-extensions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta service-extensions cdn-edge-extensions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CDN_EDGE_EXTENSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions cdn-edge-extensions delete - delete a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud beta service-extensions cdn-edge-extensions delete
        (CDN_EDGE_EXTENSION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a global CdnEdgeExtension resource named CDN_EDGE_EXTENSION_ID,
    run:

        $ gcloud beta service-extensions cdn-edge-extensions delete \
            CDN_EDGE_EXTENSION_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta service-extensions cdn-edge-extensions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CDN_EDGE_EXTENSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions cdn-edge-extensions describe - describe a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud beta service-extensions cdn-edge-extensions describe
        (CDN_EDGE_EXTENSION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To show details about the global CdnEdgeExtension resource named
    CDN_EDGE_EXTENSION_ID.

        $ gcloud beta service-extensions cdn-edge-extensions describe \
            CDN_EDGE_EXTENSION_ID --location=global \
            --project=PROJECT_ID
```

### gcloud beta service-extensions cdn-edge-extensions import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions cdn-edge-extensions import - import a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud beta service-extensions cdn-edge-extensions import
        (CDN_EDGE_EXTENSION : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import a global CdnEdgeExtension resource named my-cdn-edge-extension
    from a YAML file, run:

        $ gcloud beta service-extensions cdn-edge-extensions import \
          my-cdn-edge-extension --source=my-cdn-edge-extension.yaml \
          --location=global \
          --project=PROJECT_ID
```

### gcloud beta service-extensions cdn-edge-extensions list

```text
NAME
    gcloud beta service-extensions cdn-edge-extensions list - list
        CdnEdgeExtension resources

SYNOPSIS
    gcloud beta service-extensions cdn-edge-extensions list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all global CdnEdgeExtension resources in the current project, run:

        $ gcloud beta service-extensions cdn-edge-extensions list \
            --location=global
```

### gcloud alpha service-extensions cdn-edge-extensions delete

```text
NAME
    gcloud alpha service-extensions cdn-edge-extensions delete - delete a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud alpha service-extensions cdn-edge-extensions delete
        (CDN_EDGE_EXTENSION : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions cdn-edge-extensions describe

```text
NAME
    gcloud alpha service-extensions cdn-edge-extensions describe - describe a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud alpha service-extensions cdn-edge-extensions describe
        (CDN_EDGE_EXTENSION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions cdn-edge-extensions import

```text
NAME
    gcloud alpha service-extensions cdn-edge-extensions import - import a
        CdnEdgeExtension resource

SYNOPSIS
    gcloud alpha service-extensions cdn-edge-extensions import
        (CDN_EDGE_EXTENSION : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions cdn-edge-extensions list

```text
NAME
    gcloud alpha service-extensions cdn-edge-extensions list - list
        CdnEdgeExtension resources

SYNOPSIS
    gcloud alpha service-extensions cdn-edge-extensions list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta service-extensions cdn-edge-extensions delete` | `CDN_EDGE_EXTENSION` | POSITIONAL ARGUMENTS | ID of the CdnEdgeExtension or fully qualified identifier for the CdnEdgeExtension. |
| `gcloud beta service-extensions cdn-edge-extensions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud region in which the resource is located. |
| `gcloud beta service-extensions cdn-edge-extensions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions cdn-edge-extensions describe` | `CDN_EDGE_EXTENSION` | POSITIONAL ARGUMENTS | ID of the CdnEdgeExtension or fully qualified identifier for the CdnEdgeExtension. |
| `gcloud beta service-extensions cdn-edge-extensions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud region in which the resource is located. |
| `gcloud beta service-extensions cdn-edge-extensions import` | `CDN_EDGE_EXTENSION` | POSITIONAL ARGUMENTS | ID of the CdnEdgeExtension or fully qualified identifier for the CdnEdgeExtension. |
| `gcloud beta service-extensions cdn-edge-extensions import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud region in which the resource is located. |
| `gcloud beta service-extensions cdn-edge-extensions import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions cdn-edge-extensions import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta service-extensions cdn-edge-extensions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CDN_EDGE_EXTENSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/cdn-edge-extensions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
