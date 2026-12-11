---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/goldengate-connections
---

# gcloud oracle-database goldengate-connections (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database goldengate-connections delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connections delete - delete a
        GoldengateConnection

SYNOPSIS
    gcloud oracle-database goldengate-connections delete
        (GOLDENGATE_CONNECTION : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a GoldengateConnection.

EXAMPLES
    To delete a GoldengateConnection with id GOLDENGATE_CONNECTION_ID in the location
    us-east4, run:

        $ gcloud oracle-database goldengate-connections delete \
            GOLDENGATE_CONNECTION_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnection resource - The name of the GoldengateConnection in
     the following format:
     projects/{project}/locations/{location}/goldengateConnections/{goldengate_connection}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION
          ID of the goldengateConnection or fully qualified identifier for the
          goldengateConnection.

          To set the goldengate_connection attribute:
          + provide the argument goldengate_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnection resource.

          To set the location attribute:
          + provide the argument goldengate_connection on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connections describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connections describe - get details of a
        GoldengateConnection

SYNOPSIS
    gcloud oracle-database goldengate-connections describe
        (GOLDENGATE_CONNECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a GoldengateConnection.

EXAMPLES
    To get a GoldengateConnection with id GOLDENGATE_CONNECTION_ID in the location
    us-east4, run:

        $ gcloud oracle-database goldengate-connections describe \
            GOLDENGATE_CONNECTION_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnection resource - The name of the GoldengateConnection in
     the following format:
     projects/{project}/locations/{location}/goldengateConnections/{goldengate_connection}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION
          ID of the goldengateConnection or fully qualified identifier for the
          goldengateConnection.

          To set the goldengate_connection attribute:
          + provide the argument goldengate_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnection resource.

          To set the location attribute:
          + provide the argument goldengate_connection on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connections list

```text
NAME
    gcloud oracle-database goldengate-connections list - list all
        GoldengateConnections

SYNOPSIS
    gcloud oracle-database goldengate-connections list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all GoldengateConnections.

EXAMPLES
    To list all GoldengateConnections in the location us-east4, run:

        $ gcloud oracle-database goldengate-connections list \
            --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for GoldengateConnections in the
     following format: projects/{project}/locations/{location}. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connections update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connections update - update labels of a
        GoldengateConnection

SYNOPSIS
    gcloud oracle-database goldengate-connections update
        (GOLDENGATE_CONNECTION : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update labels of a GoldengateConnection. Only labels can be updated on this
    resource; use --update-labels, --remove-labels or --clear-labels to manage
    them.

EXAMPLES
    To add or update labels on a GoldengateConnection with id GOLDENGATE_CONNECTION_ID in
    the location us-east4, run:

        $ gcloud oracle-database goldengate-connections update \
            GOLDENGATE_CONNECTION_ID --location=us-east4 \
            --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the GoldengateConnection, run:

        $ gcloud oracle-database goldengate-connections update \
            GOLDENGATE_CONNECTION_ID --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the GoldengateConnection, run:

        $ gcloud oracle-database goldengate-connections update \
            GOLDENGATE_CONNECTION_ID --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnection resource - Identifier. The name of the
     GoldengateConnection resource in the following format:
     projects/{project}/locations/{region}/goldengateConnections/{goldengate_connection}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION
          ID of the goldengateConnection or fully qualified identifier for the
          goldengateConnection.

          To set the goldengate_connection attribute:
          + provide the argument goldengate_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnection resource.

          To set the location attribute:
          + provide the argument goldengate_connection on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. The labels or tags associated with the
          GoldengateConnection.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. The labels or tags
            associated with the GoldengateConnection.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud oracle-database goldengate-connections delete` | `GOLDENGATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the goldengateConnection or fully qualified identifier for the goldengateConnection. |
| `gcloud oracle-database goldengate-connections delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnection resource. |
| `gcloud oracle-database goldengate-connections delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database goldengate-connections delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database goldengate-connections describe` | `GOLDENGATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the goldengateConnection or fully qualified identifier for the goldengateConnection. |
| `gcloud oracle-database goldengate-connections describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnection resource. |
| `gcloud oracle-database goldengate-connections list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database goldengate-connections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database goldengate-connections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database goldengate-connections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database goldengate-connections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database goldengate-connections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database goldengate-connections update` | `GOLDENGATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the goldengateConnection or fully qualified identifier for the goldengateConnection. |
| `gcloud oracle-database goldengate-connections update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnection resource. |
| `gcloud oracle-database goldengate-connections update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database goldengate-connections update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database goldengate-connections update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database goldengate-connections update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database goldengate-connections update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database goldengate-connections update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`GOLDENGATE_CONNECTION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/goldengate-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
