---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/private-connections
---

# gcloud datastream private-connections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream private-connections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream private-connections create - create a Datastream private
        connection

SYNOPSIS
    gcloud datastream private-connections create
        (PRIVATE_CONNECTION : --location=LOCATION) --display-name=DISPLAY_NAME
        (--network-attachment=NETWORK_ATTACHMENT | --subnet=SUBNET --vpc=VPC)
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Datastream private connection

EXAMPLES
    To create a privateConnection with VPC Peering called
    'my-privateConnection', run:

        $ gcloud datastream private-connections create \
          my-privateConnection --location=us-central1 \
          --display-name=my-privateConnection --vpc=vpc-example \
          --subnet=10.0.0.0/29 \
          --project=PROJECT_ID

    To create a privateConnection with PSC Interface called
    'my-privateConnection', run:

        $ gcloud datastream private-connections create \
          my-privateConnection --location=us-central1 \
          --display-name=my-privateConnection \
          --network-attachment=network-attachment-example \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Private connection resource - The private connection to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the private_connection or fully qualified identifier for the
          private_connection.

          To set the private_connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the private_connection.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Friendly name for the private connection.

     Exactly one of these must be specified:

       Arguments for Private Service Connect Interface configuration.

       --network-attachment=NETWORK_ATTACHMENT
          Full URI of the network attachment that datastream will connect to.
          For example, this would be of the form:
          network-attachment=projects/test-project/regions/us-central1/networkAttachments/my-na

       Arguments for VPC Peering configuration.

       --subnet=SUBNET
          A free subnet for peering. (CIDR of /29).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Vpc resource - Resource ID of the VPC network to peer with. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --vpc on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       This must be specified.

         --vpc=VPC
            ID of the vpc or fully qualified identifier for the vpc.

            To set the vpc attribute:
            - provide the argument --vpc on the command line.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --validate-only
        If set, the request will retrieve the project id to allow in the
        network attachment Datastream will connect to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream private-connections create
```

### gcloud datastream private-connections delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream private-connections delete - delete a Datastream private
        connection

SYNOPSIS
    gcloud datastream private-connections delete
        (PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--force] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a private connection. You must set the --force parameter to ensure
    that the private connectivity configuration is deleted properly.

EXAMPLES
    To delete a private connection:

        $ gcloud datastream private-connections delete PRIVATE_CONNECTION \
          --location=us-central1 --force \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Private connection resource - Private connection resource - Private
     connection to delete. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the private_connection or fully qualified identifier for the
          private_connection.

          To set the private_connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --force
        You must set the force to ensure that the private connectivity
        configuration is deleted properly.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream private-connections delete
```

### gcloud datastream private-connections describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream private-connections describe - show details about a
        Datastream private connection

SYNOPSIS
    gcloud datastream private-connections describe
        (PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a private connection.

EXAMPLES
    To show details about a private connection, run:

        $ gcloud datastream private-connections describe \
            PRIVATE_CONNECTION_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Private connection resource - The private connection you want to get the
     details of. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument private_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PRIVATE_CONNECTION
          ID of the private_connection or fully qualified identifier for the
          private_connection.

          To set the private_connection attribute:
          + provide the argument private_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream private-connections describe
```

### gcloud datastream private-connections list

```text
NAME
    gcloud datastream private-connections list - list private connections

SYNOPSIS
    gcloud datastream private-connections list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List private connections.

EXAMPLES
    To list all private connections in a project and location 'us-central1',
    run:

        $ gcloud datastream private-connections list --location=us-central1

REQUIRED FLAGS
     Location resource - The location you want to list the private connections
     for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream private-connections list
```

### gcloud beta datastream private-connections create

```text
NAME
    gcloud beta datastream private-connections create - create a Datastream
        private connection

SYNOPSIS
    gcloud beta datastream private-connections create
        (PRIVATE_CONNECTION : --location=LOCATION) --display-name=DISPLAY_NAME
        (--subnet=SUBNET --vpc-name=VPC_NAME) [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream private-connections delete

```text
NAME
    gcloud beta datastream private-connections delete - delete a Datastream
        private connection

SYNOPSIS
    gcloud beta datastream private-connections delete
        (PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream private-connections describe

```text
NAME
    gcloud beta datastream private-connections describe - show details about a
        Datastream private connection

SYNOPSIS
    gcloud beta datastream private-connections describe
        (PRIVATE_CONNECTION : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream private-connections list

```text
NAME
    gcloud beta datastream private-connections list - list private connections

SYNOPSIS
    gcloud beta datastream private-connections list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream private-connections create` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud datastream private-connections create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the private\_connection. |
| `gcloud datastream private-connections create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly name for the private connection. |
| `gcloud datastream private-connections create` | `--network-attachment=NETWORK_ATTACHMENT` | REQUIRED FLAGS | Full URI of the network attachment that datastream will connect to. |
| `gcloud datastream private-connections create` | `--subnet=SUBNET` | REQUIRED FLAGS | A free subnet for peering. |
| `gcloud datastream private-connections create` | `--vpc=VPC` | REQUIRED FLAGS | ID of the vpc or fully qualified identifier for the vpc. |
| `gcloud datastream private-connections create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream private-connections create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud datastream private-connections create` | `--validate-only` | OPTIONAL FLAGS | If set, the request will retrieve the project id to allow in the network attachment Datastream will connect to. |
| `gcloud datastream private-connections delete` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud datastream private-connections delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream private-connections delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream private-connections delete` | `--force` | FLAGS | You must set the force to ensure that the private connectivity configuration is deleted properly. |
| `gcloud datastream private-connections describe` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud datastream private-connections describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream private-connections describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream private-connections list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud datastream private-connections list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream private-connections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastream private-connections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datastream private-connections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datastream private-connections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastream private-connections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta datastream private-connections create`: "Datastream beta version is deprecated. Please use\`gcloud datastream private-connections create command instead."; `gcloud beta datastream private-connections delete`: "This command has been deprecated. Use gcloud datastream private\_connections delete instead."; `gcloud beta datastream private-connections describe`: "This command has been deprecated. Use gcloud datastream private\_connections describe instead."; `gcloud beta datastream private-connections list`: "This command has been deprecated. Use gcloud datastream private\_connections list instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/private-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
