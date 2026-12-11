---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dns/outbound-endpoints
---

# gcloud dns outbound-endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta dns outbound-endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`, `SUBNETWORK_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dns outbound-endpoints create - creates a new Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud beta dns outbound-endpoints create
        (OUTBOUND_ENDPOINT : --location=LOCATION) --network=NETWORK
        --subnetwork=SUBNETWORK [--async] [--description=DESCRIPTION]
        [--endpoint-ip=ENDPOINT_IP] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a new outbound endpoint my-endpoint in us-east1, run:

        $ gcloud beta dns outbound-endpoints create my-endpoint \
            --location=us-east1 \
            --network=projects/PROJECT_ID/global/networks/NETWORK_ID \
            --subnetwork=projects/PROJECT_ID/regions/us-east1/subnetworks/SUBNETWORK_ID --endpoint-ip=10.128.0.5 \
            --description="My outbound endpoint" \
            --project=PROJECT_ID
```

### gcloud beta dns outbound-endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OUTBOUND_ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dns outbound-endpoints delete - deletes a Cloud DNS outbound
        endpoint

SYNOPSIS
    gcloud beta dns outbound-endpoints delete
        (OUTBOUND_ENDPOINT : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an outbound endpoint OUTBOUND_ENDPOINT_ID in us-east1, run:

        $ gcloud beta dns outbound-endpoints delete OUTBOUND_ENDPOINT_ID \
            --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta dns outbound-endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OUTBOUND_ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dns outbound-endpoints describe - describes a Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud beta dns outbound-endpoints describe
        (OUTBOUND_ENDPOINT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an outbound endpoint OUTBOUND_ENDPOINT_ID in us-east1, run:

        $ gcloud beta dns outbound-endpoints describe OUTBOUND_ENDPOINT_ID \
            --location=us-east1 \
            --project=PROJECT_ID
```

### gcloud beta dns outbound-endpoints list

```text
NAME
    gcloud beta dns outbound-endpoints list - lists Cloud DNS outbound
        endpoints in a region

SYNOPSIS
    gcloud beta dns outbound-endpoints list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all outbound endpoints in us-east1, run:

        $ gcloud beta dns outbound-endpoints list --location=us-east1
```

### gcloud beta dns outbound-endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OUTBOUND_ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dns outbound-endpoints update - updates an existing Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud beta dns outbound-endpoints update
        (OUTBOUND_ENDPOINT : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--endpoint-mode=ENDPOINT_MODE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of an outbound endpoint OUTBOUND_ENDPOINT_ID in us-east1,
    run:

        $ gcloud beta dns outbound-endpoints update OUTBOUND_ENDPOINT_ID \
            --location=us-east1 --description="Updated description" \
            --project=PROJECT_ID
```

### gcloud alpha dns outbound-endpoints create

```text
NAME
    gcloud alpha dns outbound-endpoints create - creates a new Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud alpha dns outbound-endpoints create
        (OUTBOUND_ENDPOINT : --location=LOCATION) --network=NETWORK
        --subnetwork=SUBNETWORK [--async] [--description=DESCRIPTION]
        [--endpoint-ip=ENDPOINT_IP] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns outbound-endpoints delete

```text
NAME
    gcloud alpha dns outbound-endpoints delete - deletes a Cloud DNS outbound
        endpoint

SYNOPSIS
    gcloud alpha dns outbound-endpoints delete
        (OUTBOUND_ENDPOINT : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns outbound-endpoints describe

```text
NAME
    gcloud alpha dns outbound-endpoints describe - describes a Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud alpha dns outbound-endpoints describe
        (OUTBOUND_ENDPOINT : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns outbound-endpoints list

```text
NAME
    gcloud alpha dns outbound-endpoints list - lists Cloud DNS outbound
        endpoints in a region

SYNOPSIS
    gcloud alpha dns outbound-endpoints list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns outbound-endpoints update

```text
NAME
    gcloud alpha dns outbound-endpoints update - updates an existing Cloud DNS
        outbound endpoint

SYNOPSIS
    gcloud alpha dns outbound-endpoints update
        (OUTBOUND_ENDPOINT : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--endpoint-mode=ENDPOINT_MODE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta dns outbound-endpoints create` | `OUTBOUND_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the outbound\_endpoint or fully qualified identifier for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints create` | `--network=NETWORK` | REQUIRED FLAGS | VPC network for the outbound endpoint. |
| `gcloud beta dns outbound-endpoints create` | `--subnetwork=SUBNETWORK` | REQUIRED FLAGS | Subnetwork in the same region as the outbound endpoint. |
| `gcloud beta dns outbound-endpoints create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta dns outbound-endpoints create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the outbound endpoint. |
| `gcloud beta dns outbound-endpoints create` | `--endpoint-ip=ENDPOINT_IP` | OPTIONAL FLAGS | IPv4 address for the outbound endpoint on the specified subnetwork. |
| `gcloud beta dns outbound-endpoints create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta dns outbound-endpoints create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta dns outbound-endpoints delete` | `OUTBOUND_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the outbound\_endpoint or fully qualified identifier for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta dns outbound-endpoints delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta dns outbound-endpoints describe` | `OUTBOUND_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the outbound\_endpoint or fully qualified identifier for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta dns outbound-endpoints list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta dns outbound-endpoints list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta dns outbound-endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta dns outbound-endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta dns outbound-endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta dns outbound-endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta dns outbound-endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta dns outbound-endpoints update` | `OUTBOUND_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the outbound\_endpoint or fully qualified identifier for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the outbound\_endpoint. |
| `gcloud beta dns outbound-endpoints update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta dns outbound-endpoints update` | `--description=DESCRIPTION` | FLAGS | A description of the outbound endpoint. |
| `gcloud beta dns outbound-endpoints update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta dns outbound-endpoints update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta dns outbound-endpoints update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta dns outbound-endpoints update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`, `OUTBOUND_ENDPOINT_ID`, `SUBNETWORK_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dns/outbound-endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
