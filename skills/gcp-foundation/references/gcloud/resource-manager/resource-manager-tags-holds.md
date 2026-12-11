---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/holds
---

# gcloud resource-manager tags holds

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager tags holds create

Adapted (not in the official docs): in this help text, the `create` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags holds create - create a TagHold resource

SYNOPSIS
    gcloud resource-manager tags holds create PARENT --holder=HOLDER
        [--help-link=HELP_LINK] [--location=LOCATION] [--origin=ORIGIN]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a TagHold under a TagValue, indicating that the TagValue is being
    used by a holder (cloud resource) from an (optional) origin. The TagValue
    can be represented with its numeric id or its namespaced name of
    {parent_namespace}/{tag_key_short_name}/{tag_value_short_name}.

EXAMPLES
    To create a TagHold on tagValues/123, with holder cloud-resource-holder,
    origin creator-origin, in region us-central1-a, with help link
    www.example.help.link.com, run:

        $ gcloud resource-manager tags holds create tagValues/123 \
          --holder=cloud-resource-holder --origin=creator-origin \
          --help-link=www.example.help.link.com --location=us-central1-a \
          --project=PROJECT_ID

    To create a TagHold under TagValue test under TagKey env in organization id
    789, with holder cloud-resource-holder, run:

        $ gcloud resource-manager tags holds create 789/env/test \
          --holder=cloud-resource-holder \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PARENT
        Tag value name or namespaced name.

REQUIRED FLAGS
     --holder=HOLDER
        The name of the resource where the TagValue is being used. Must be less
        than 200 characters.

OPTIONAL FLAGS
     --help-link=HELP_LINK
        A URL where an end user can learn more about removing this hold.

     --location=LOCATION
        Region or zone where the TagHold will be stored. If not provided, the
        TagHold will be stored in a "global" region.

     --origin=ORIGIN
        An optional string representing the origin of this request. This field
        should include human-understandable information to distinguish origins
        from each other. Must be less than 200 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags holds create

        $ gcloud beta resource-manager tags holds create
```

### gcloud resource-manager tags holds delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager tags holds delete - delete a TagHold

SYNOPSIS
    gcloud resource-manager tags holds delete TAG_HOLD_NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a TagHold given its full name, specified as
    tagValues/{tag_value_id}/tagHolds/{tag_hold_id}.

EXAMPLES
    To delete a TagHold under tagValue/111 with id abc-123-def in region
    us-central1-a, run:

        $ gcloud resource-manager tags holds delete \
            tagValue/111/tagHolds/abc-123-def --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TAG_HOLD_NAME
        TagHold given its full name, specified as
        tagValues/{tag_value_id}/tagHolds/{tag_hold_id}

FLAGS
     --location=LOCATION
        Region where the TagHold is stored. If not provided, the API will
        attempt to find and delete the specified TagHold from the "global"
        region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags holds delete

        $ gcloud beta resource-manager tags holds delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud resource-manager tags holds delete tagValues/111/tagHolds/abc-123-def \
    --location=us-central1-a \
    --project=PROJECT_ID
```

### gcloud resource-manager tags holds list

```text
NAME
    gcloud resource-manager tags holds list - list TagHolds under the specified
        TagValue

SYNOPSIS
    gcloud resource-manager tags holds list PARENT [--holder=HOLDER]
        [--location=LOCATION] [--origin=ORIGIN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List TagHolds under a TagValue. The TagValue can be represented with its
    numeric id or its namespaced name of
    {parent_namespace}/{tag_key_short_name}/{tag_value_short_name}. Limited to
    TagHolds stored in a single --location: if none is provided, the API will
    assume the "global" location. Optional filters are --holder and --origin:
    if provided, returned TagHolds' holder and origin fields must match the
    exact flag value.

EXAMPLES
    To list TagHolds for tagValues/456 in us-central1-a, run:

        $ gcloud resource-manager tags holds list tagValues/456 \
            --location=us-central1-a

    To list TagHolds for tagValues/456, with holder cloud-holder-resource and
    origin creator-origin, run:

        $ gcloud resource-manager tags holds list tagValues/456 \
            --holder=cloud-holder-resource --origin=creator-origin

POSITIONAL ARGUMENTS
     PARENT
        TagValue resource name or namespaced name to list TagHolds for. This
        field should be in the form tagValues/<id> or
        <parent_namespace>/<tagkey_short_name>/<short_name>.

FLAGS
     --holder=HOLDER
        The holder field of the TagHold to match exactly. If not provided, the
        API will return all matching TagHolds disregarding the holder field.

     --location=LOCATION
        Region where the matching TagHolds are stored. If not provided, the API
        will attempt to retrieve matching TagHolds from the "global" region.

     --origin=ORIGIN
        The origin field of the TagHold to match exactly. If not provided, the
        API will return all matching TagHolds disregarding the origin field.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager tags holds list

        $ gcloud beta resource-manager tags holds list
```

### gcloud beta resource-manager tags holds create

```text
NAME
    gcloud beta resource-manager tags holds create - create a TagHold resource

SYNOPSIS
    gcloud beta resource-manager tags holds create PARENT --holder=HOLDER
        [--help-link=HELP_LINK] [--location=LOCATION] [--origin=ORIGIN]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags holds delete

```text
NAME
    gcloud beta resource-manager tags holds delete - delete a TagHold

SYNOPSIS
    gcloud beta resource-manager tags holds delete TAG_HOLD_NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager tags holds list

```text
NAME
    gcloud beta resource-manager tags holds list - list TagHolds under the
        specified TagValue

SYNOPSIS
    gcloud beta resource-manager tags holds list PARENT [--holder=HOLDER]
        [--location=LOCATION] [--origin=ORIGIN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags holds create

```text
NAME
    gcloud alpha resource-manager tags holds create - create a TagHold resource

SYNOPSIS
    gcloud alpha resource-manager tags holds create PARENT --holder=HOLDER
        [--help-link=HELP_LINK] [--location=LOCATION] [--origin=ORIGIN]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags holds delete

```text
NAME
    gcloud alpha resource-manager tags holds delete - delete a TagHold

SYNOPSIS
    gcloud alpha resource-manager tags holds delete TAG_HOLD_NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager tags holds list

```text
NAME
    gcloud alpha resource-manager tags holds list - list TagHolds under the
        specified TagValue

SYNOPSIS
    gcloud alpha resource-manager tags holds list PARENT [--holder=HOLDER]
        [--location=LOCATION] [--origin=ORIGIN] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager tags holds create` | `PARENT` | POSITIONAL ARGUMENTS | Tag value name or namespaced name. |
| `gcloud resource-manager tags holds create` | `--holder=HOLDER` | REQUIRED FLAGS | The name of the resource where the TagValue is being used. |
| `gcloud resource-manager tags holds create` | `--help-link=HELP_LINK` | OPTIONAL FLAGS | A URL where an end user can learn more about removing this hold. |
| `gcloud resource-manager tags holds create` | `--location=LOCATION` | OPTIONAL FLAGS | Region or zone where the TagHold will be stored. |
| `gcloud resource-manager tags holds create` | `--origin=ORIGIN` | OPTIONAL FLAGS | An optional string representing the origin of this request. |
| `gcloud resource-manager tags holds delete` | `TAG_HOLD_NAME` | POSITIONAL ARGUMENTS | TagHold given its full name, specified as tagValues/{tag\_value\_id}/tagHolds/{tag\_hold\_id} |
| `gcloud resource-manager tags holds delete` | `--location=LOCATION` | FLAGS | Region where the TagHold is stored. |
| `gcloud resource-manager tags holds list` | `PARENT` | POSITIONAL ARGUMENTS | TagValue resource name or namespaced name to list TagHolds for. |
| `gcloud resource-manager tags holds list` | `--holder=HOLDER` | FLAGS | The holder field of the TagHold to match exactly. |
| `gcloud resource-manager tags holds list` | `--location=LOCATION` | FLAGS | Region where the matching TagHolds are stored. |
| `gcloud resource-manager tags holds list` | `--origin=ORIGIN` | FLAGS | The origin field of the TagHold to match exactly. |
| `gcloud resource-manager tags holds list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager tags holds list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager tags holds list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager tags holds list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager tags holds list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing). Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same group where it exists.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): `tagValue/...` in the example is corrected to `tagValues/...`, the TagValue resource name format (`tagValues/{numeric_id}`) required by the flags.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/holds (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
