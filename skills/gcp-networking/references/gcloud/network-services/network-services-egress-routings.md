---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/egress-routings
---

# gcloud network-services egress-routings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha network-services egress-routings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ID`, `SERVICE_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services egress-routings create - create an Egress
        Routing

SYNOPSIS
    gcloud alpha network-services egress-routings create
        (EGRESS_ROUTING : --location=LOCATION) --gateway=GATEWAY
        --sources=[workloadUri=WORKLOADURI] [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an egress routing my-egress-routing in location us-central1, run:

        $ gcloud alpha network-services egress-routings create \
            my-egress-routing --location=us-central1 \
            --gateway=//networkservices.googleapis.com/projects/PROJECT_ID/locations/us-central1/gateways/GATEWAY_ID \
            --sources="workloadUri=//run.googleapis.com/projects/PROJECT_ID/locations/us-central1/services/SERVICE_ID" \
            --project=PROJECT_ID
```

### gcloud alpha network-services egress-routings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EGRESS_ROUTING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services egress-routings delete - delete an Egress
        Routing

SYNOPSIS
    gcloud alpha network-services egress-routings delete
        (EGRESS_ROUTING : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the egress routing EGRESS_ROUTING_ID in location us-central1,
    run:

        $ gcloud alpha network-services egress-routings delete \
            EGRESS_ROUTING_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha network-services egress-routings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EGRESS_ROUTING_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services egress-routings describe - get details of an
        Egress Routing

SYNOPSIS
    gcloud alpha network-services egress-routings describe
        (EGRESS_ROUTING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the egress routing EGRESS_ROUTING_ID in location us-central1,
    run:

        $ gcloud alpha network-services egress-routings describe \
            EGRESS_ROUTING_ID --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha network-services egress-routings list

```text
NAME
    gcloud alpha network-services egress-routings list - list Egress Routings

SYNOPSIS
    gcloud alpha network-services egress-routings list --location=LOCATION
        [--return-partial-success] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all egress routings in location us-central1, run:

        $ gcloud alpha network-services egress-routings list \
            --location=us-central1
```

### gcloud alpha network-services egress-routings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EGRESS_ROUTING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services egress-routings update - update an Egress
        Routing

SYNOPSIS
    gcloud alpha network-services egress-routings update
        (EGRESS_ROUTING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--gateway=GATEWAY]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--sources=[workloadUri=WORKLOADURI]
          | --add-sources=[workloadUri=WORKLOADURI] --clear-sources
          | --remove-sources=[workloadUri=WORKLOADURI]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of the egress routing EGRESS_ROUTING_ID in
    location us-central1, run:

        $ gcloud alpha network-services egress-routings update \
            EGRESS_ROUTING_ID --location=us-central1 \
            --description="Updated description" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha network-services egress-routings create` | `EGRESS_ROUTING` | POSITIONAL ARGUMENTS | ID of the egressRouting or fully qualified identifier for the egressRouting. |
| `gcloud alpha network-services egress-routings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the egressRouting resource. |
| `gcloud alpha network-services egress-routings create` | `--gateway=GATEWAY` | REQUIRED FLAGS | The resource URI of the Policy Enforcement Point (PEP) where matched egress traffic must be redirected. |
| `gcloud alpha network-services egress-routings create` | `--sources=[workloadUri=WORKLOADURI]` | REQUIRED FLAGS | Required, Specifies the source workloads to which this EgressRouting rule applies. |
| `gcloud alpha network-services egress-routings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services egress-routings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A free-text description of the resource. |
| `gcloud alpha network-services egress-routings create` | `--etag=ETAG` | OPTIONAL FLAGS | Etag of the resource. |
| `gcloud alpha network-services egress-routings create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Set of label tags associated with the EgressRouting resource. |
| `gcloud alpha network-services egress-routings delete` | `EGRESS_ROUTING` | POSITIONAL ARGUMENTS | ID of the egressRouting or fully qualified identifier for the egressRouting. |
| `gcloud alpha network-services egress-routings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the egressRouting resource. |
| `gcloud alpha network-services egress-routings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services egress-routings delete` | `--etag=ETAG` | FLAGS | The etag of the EgressRouting to delete. |
| `gcloud alpha network-services egress-routings describe` | `EGRESS_ROUTING` | POSITIONAL ARGUMENTS | ID of the egressRouting or fully qualified identifier for the egressRouting. |
| `gcloud alpha network-services egress-routings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the egressRouting resource. |
| `gcloud alpha network-services egress-routings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha network-services egress-routings list` | `--return-partial-success` | FLAGS | If true, allow partial responses for multi-regional Aggregated List requests. |
| `gcloud alpha network-services egress-routings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha network-services egress-routings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha network-services egress-routings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha network-services egress-routings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha network-services egress-routings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha network-services egress-routings update` | `EGRESS_ROUTING` | POSITIONAL ARGUMENTS | ID of the egressRouting or fully qualified identifier for the egressRouting. |
| `gcloud alpha network-services egress-routings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the egressRouting resource. |
| `gcloud alpha network-services egress-routings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services egress-routings update` | `--description=DESCRIPTION` | FLAGS | A free-text description of the resource. |
| `gcloud alpha network-services egress-routings update` | `--etag=ETAG` | FLAGS | Etag of the resource. |
| `gcloud alpha network-services egress-routings update` | `--gateway=GATEWAY` | FLAGS | The resource URI of the Policy Enforcement Point (PEP) where matched egress traffic must be redirected. |
| `gcloud alpha network-services egress-routings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha network-services egress-routings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha network-services egress-routings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha network-services egress-routings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud alpha network-services egress-routings update` | `--sources=[workloadUri=WORKLOADURI]` | FLAGS | Set sources to new value. |
| `gcloud alpha network-services egress-routings update` | `--add-sources=[workloadUri=WORKLOADURI]` | FLAGS | Add new value to sources list. |
| `gcloud alpha network-services egress-routings update` | `--clear-sources` | FLAGS | Clear sources value and set to empty list. |
| `gcloud alpha network-services egress-routings update` | `--remove-sources=[workloadUri=WORKLOADURI]` | FLAGS | Remove existing value from sources list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EGRESS_ROUTING_ID`, `GATEWAY_ID`, `PROJECT_ID`, `SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/egress-routings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
