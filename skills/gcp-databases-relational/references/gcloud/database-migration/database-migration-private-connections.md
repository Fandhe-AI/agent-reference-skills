---
source: https://docs.cloud.google.com/sdk/gcloud/reference/database-migration/private-connections
---

# gcloud database-migration private-connections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud database-migration private-connections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and replaces `--location=us-central1` with `--region=us-central1`, because the SYNOPSIS takes the region with `--region` and has no `--location` flag; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud database-migration private-connections create - create a Database
        Migration private connection

SYNOPSIS
    gcloud database-migration private-connections create
        (PRIVATE_CONNECTION : --region=REGION) --display-name=DISPLAY_NAME
        (--network-attachment=NETWORK_ATTACHMENT | --reserved-public-ip
          | --reserved-public-ip-nat-ips-count=RESERVED_PUBLIC_IP_NAT_IPS_COUNT
          | --subnet=SUBNET --vpc=VPC) [--no-async]
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--skip-validation] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Database Migration private connection

EXAMPLES
    To create a private connection with VPC Peering called
    'my-private-connection', run:

        $ gcloud database-migration private-connections create \
          my-private-connection --region=us-central1 \
          --display-name=my-private-connection --vpc=vpc-example \
          --subnet=10.0.0.0/29 \
          --project=PROJECT_ID

        To create a private connection with PSC Interface called 'my-privateConnection', run:

        $ gcloud database-migration private-connections create \
          my-private-connection --region=us-central1 \
          --display-name=my-private-connection \
          --network-attachment=network-attachment-example \
          --project=PROJECT_ID

        To use a private connection, all migrations and connection profiles that use this configuration must be in the same region.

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

       --region=REGION
          The Cloud region for the private_connection.

          To set the region attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        A user-friendly name for the private connection. The display name can
        include letters, numbers, spaces, and hyphens, and must start with a
        letter. The maximum length allowed is 60 characters.

     Exactly one of these must be specified:

       Arguments for Private Service Connect Interface configuration.

       --network-attachment=NETWORK_ATTACHMENT
          Full URI of the network attachment that datastream will connect
          to.For example, this would be of the
          form:network-attachment=projects/test-project/regions/us-central1/networkAttachments/my-na

       Arguments for Reserved Public IP configuration.

       At most one of these can be specified:

         --reserved-public-ip
            Creates the private connection using reserved public IP addresses.
            If this flag is provided without
            --reserved-public-ip-nat-ips-count, a default of 1 IP address is
            reserved.

         --reserved-public-ip-nat-ips-count=RESERVED_PUBLIC_IP_NAT_IPS_COUNT
            Number of static public IP addresses to reserve for the private
            connection. Specifying this flag automatically enables reserved
            public IPs, making the --reserved-public-ip flag optional.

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
     --no-async
        Waits for the operation in progress to complete before returning.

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

     --skip-validation
        Creates the private connection without running prior verifications.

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
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud database-migration private-connections create my-private-connection \
    --region=us-central1 \
    --display-name=my-private-connection \
    --network-attachment=projects/PROJECT_ID/regions/us-central1/networkAttachments/network-attachment-example \
    --project=PROJECT_ID
```

### gcloud database-migration private-connections delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud database-migration private-connections delete - delete a Database
        Migration private connection

SYNOPSIS
    gcloud database-migration private-connections delete
        (PRIVATE_CONNECTION : --region=REGION) [--no-async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Database Migration private connection

EXAMPLES
    To delete a private connection called 'PRIVATE_CONNECTION_ID', run:

        $ gcloud database-migration private-connections delete \
          PRIVATE_CONNECTION_ID --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Private connection resource - The private connection to delete. The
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

       --region=REGION
          The Cloud region for the private_connection.

          To set the region attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --region on the command line.

FLAGS
     --no-async
        Waits for the operation in progress to complete before returning.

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

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud database-migration private-connections describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CONNECTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud database-migration private-connections describe - show details about
        a database migration private connection

SYNOPSIS
    gcloud database-migration private-connections describe
        (PRIVATE_CONNECTION : --region=REGION) [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a private connection.

EXAMPLES
    To show details about a private connection called 'PRIVATE_CONNECTION_ID',
    run:

        $ gcloud database-migration private-connections describe \
            PRIVATE_CONNECTION_ID --region=us-central1 \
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

       --region=REGION
          The name of the region.

          To set the region attribute:
          + provide the argument private_connection on the command line with
            a fully specified name;
          + provide the argument --region on the command line.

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
    This command uses the datamigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/database-migration/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

### gcloud database-migration private-connections list

```text
NAME
    gcloud database-migration private-connections list - list private
        connections

SYNOPSIS
    gcloud database-migration private-connections list --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List private connections.

EXAMPLES
    To list all private connections in the current project and location
    'us-central1', run:

        $ gcloud database-migration private-connections list \
            --region=us-central1

REQUIRED FLAGS
     Region resource - The region you want to list the private connections for.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the region or fully qualified identifier for the region.

          To set the region attribute:
          + provide the argument --region on the command line.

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
    This command uses the datamigration/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/database-migration/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud database-migration private-connections create` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud database-migration private-connections create` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the private\_connection. |
| `gcloud database-migration private-connections create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | A user-friendly name for the private connection. |
| `gcloud database-migration private-connections create` | `--network-attachment=NETWORK_ATTACHMENT` | REQUIRED FLAGS | Full URI of the network attachment that datastream will connect to.For example, this would be of the form:network-attachment=projects/test-project/regions/us-central1/networkAttachments/my-na |
| `gcloud database-migration private-connections create` | `--reserved-public-ip` | REQUIRED FLAGS | Creates the private connection using reserved public IP addresses. |
| `gcloud database-migration private-connections create` | `--reserved-public-ip-nat-ips-count=RESERVED_PUBLIC_IP_NAT_IPS_COUNT` | REQUIRED FLAGS | Number of static public IP addresses to reserve for the private connection. |
| `gcloud database-migration private-connections create` | `--subnet=SUBNET` | REQUIRED FLAGS | A free subnet for peering. |
| `gcloud database-migration private-connections create` | `--vpc=VPC` | REQUIRED FLAGS | ID of the vpc or fully qualified identifier for the vpc. |
| `gcloud database-migration private-connections create` | `--no-async` | OPTIONAL FLAGS | Waits for the operation in progress to complete before returning. |
| `gcloud database-migration private-connections create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud database-migration private-connections create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud database-migration private-connections create` | `--skip-validation` | OPTIONAL FLAGS | Creates the private connection without running prior verifications. |
| `gcloud database-migration private-connections create` | `--validate-only` | OPTIONAL FLAGS | If set, the request will retrieve the project id to allow in the network attachment Datastream will connect to. |
| `gcloud database-migration private-connections delete` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud database-migration private-connections delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the private\_connection. |
| `gcloud database-migration private-connections delete` | `--no-async` | FLAGS | Waits for the operation in progress to complete before returning. |
| `gcloud database-migration private-connections delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud database-migration private-connections describe` | `PRIVATE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud database-migration private-connections describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region. |
| `gcloud database-migration private-connections describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud database-migration private-connections list` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud database-migration private-connections list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud database-migration private-connections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud database-migration private-connections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud database-migration private-connections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud database-migration private-connections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud database-migration private-connections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PRIVATE_CONNECTION_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example passes `--network-attachment=network-attachment-example`, but the flag description on this page asks for the full URI of the network attachment (`projects/test-project/regions/us-central1/networkAttachments/my-na`), so the runnable form passes `--network-attachment=projects/PROJECT_ID/regions/us-central1/networkAttachments/network-attachment-example`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes `--location=us-central1`, but the SYNOPSIS of this command takes the region with `--region` and has no `--location` flag (gcloud 593.0.0: "unrecognized arguments: --location=us-central1"); the runnable form uses `--region=us-central1`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/database-migration/private-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
