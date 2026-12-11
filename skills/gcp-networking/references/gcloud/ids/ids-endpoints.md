---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ids/endpoints
---

# gcloud ids endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ids endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ids endpoints create - create a Cloud IDS endpoint

SYNOPSIS
    gcloud ids endpoints create (ENDPOINT : --zone=ZONE) --network=NETWORK
        --severity=SEVERITY [--async] [--description=DESCRIPTION]
        [--enable-traffic-logs] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an endpoint for the specified VPC network. Successful creation of an
    endpoint results in an endpoint in READY state. Check the progress of
    endpoint creation by using gcloud alpha ids endpoints list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To create an endpoint called my-endpoint for VPC network my-net, in zone
    us-central1-a, alerting on LOW threats or higher, run:

        $ gcloud ids endpoints create my-endpoint --network=my-net \
            --zone=us-central1-a --project=PROJECT_ID --severity=LOW

    To create an endpoint called my-endpoint for VPC network my-net, in zone
    us-central1-a, alerting on LOW threats or higher, excluding threat IDs 1000
    and 2000, run:

        $ gcloud ids endpoints create my-endpoint --network=my-net \
            --zone=us-central1-a --project=PROJECT_ID --severity=LOW \
            --threat-exceptions=1000,2000

POSITIONAL ARGUMENTS
     Endpoint resource - endpoint. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line.

REQUIRED FLAGS
     --network=NETWORK
        Name of the VPC network to monitor

     --severity=SEVERITY
        Minimum severity of threats to report on. SEVERITY must be one of:
        INFORMATIONAL, LOW, MEDIUM, HIGH, CRITICAL.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the endpoint.

     --enable-traffic-logs
        Whether to enable traffic logs on the endpoint. Enabling traffic logs
        can generate a large number of logs which can increase costs in Cloud
        Logging.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     --threat-exceptions=[exc1,exc2,...,...]
        List of threat IDs to be excepted from alerting. Passing empty list
        clears the exceptions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ids endpoints create

        $ gcloud beta ids endpoints create
```

### gcloud ids endpoints delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ids endpoints delete - delete a Cloud IDS endpoint

SYNOPSIS
    gcloud ids endpoints delete (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud IDS endpoint.

EXAMPLES
    To delete an endpoint called ENDPOINT_ID in project PROJECT_ID and zone
    us-central1-a, run:

        $ gcloud ids endpoints delete ENDPOINT_ID --project=PROJECT_ID \
            --zone=us-central1-a

    OR

        $ gcloud ids endpoints delete \
            projects/PROJECT_ID/locations/us-central1-a/endpoints/ENDPOINT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - endpoint. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ids endpoints delete

        $ gcloud beta ids endpoints delete
```

### gcloud ids endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ids endpoints describe - describe a Cloud IDS endpoint

SYNOPSIS
    gcloud ids endpoints describe (ENDPOINT : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud IDS endpoint.

EXAMPLES
    To get a description of a endpoint called ENDPOINT_ID in project PROJECT_ID and
    zone us-central1-a, run:

        $ gcloud ids endpoints describe ENDPOINT_ID --project=PROJECT_ID \
            --zone=us-central1-a

    OR

        $ gcloud ids endpoints describe \
            projects/PROJECT_ID/locations/us-central1-a/endpoints/ENDPOINT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - endpoint. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ids endpoints describe

        $ gcloud beta ids endpoints describe
```

### gcloud ids endpoints list

```text
NAME
    gcloud ids endpoints list - list Cloud IDS endpoints

SYNOPSIS
    gcloud ids endpoints list [--project=PROJECT_ID] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Cloud IDS endpoints in a project.

EXAMPLES
        $ gcloud ids endpoints list --project=my-project

    The project is automatically read from the core/project property if it is
    defined.

COMMONLY USED FLAGS
     --project=PROJECT_ID
        The Google Cloud project ID to use for this invocation. If omitted,
        then the current project is assumed; the current project can be listed
        using gcloud config list --format='text(core.project)' and can be set
        using gcloud config set project PROJECTID.

        --project and its fallback core/project property play two roles in the
        invocation: they specify both the project of the resource to operate
        on, and the project for API enablement checks, quota, and billing. To
        specify a different project for quota and billing, use the
        --billing-project flag or the billing/quota_project property.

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

        $ gcloud alpha ids endpoints list

        $ gcloud beta ids endpoints list
```

### gcloud ids endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ids endpoints update - update an existing Cloud IDS endpoint

SYNOPSIS
    gcloud ids endpoints update (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the endpoint for the specified VPC network. Check the progress of
    endpoint update by using gcloud alpha ids endpoints list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To update an endpoint called ENDPOINT_ID, excluding threat IDs 1000 and
    2000, run:

        $ gcloud ids endpoints update ENDPOINT_ID \
            --threat-exceptions=1000,2000 \
            --project=PROJECT_ID

    To update an endpoint called ENDPOINT_ID, clearing the excluded threat
    list, run:

        $ gcloud ids endpoints update ENDPOINT_ID --threat-exceptions= \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Endpoint resource - endpoint. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument endpoint on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint attribute:
          + provide the argument endpoint on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     --threat-exceptions=[exc1,exc2,...,...]
        List of threat IDs to be excepted from alerting. Passing empty list
        clears the exceptions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ids endpoints update

        $ gcloud beta ids endpoints update
```

### gcloud beta ids endpoints create

```text
NAME
    gcloud beta ids endpoints create - create a Cloud IDS endpoint

SYNOPSIS
    gcloud beta ids endpoints create (ENDPOINT : --zone=ZONE) --network=NETWORK
        --severity=SEVERITY [--async] [--description=DESCRIPTION]
        [--enable-traffic-logs] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ids endpoints delete

```text
NAME
    gcloud beta ids endpoints delete - delete a Cloud IDS endpoint

SYNOPSIS
    gcloud beta ids endpoints delete (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ids endpoints describe

```text
NAME
    gcloud beta ids endpoints describe - describe a Cloud IDS endpoint

SYNOPSIS
    gcloud beta ids endpoints describe (ENDPOINT : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ids endpoints list

```text
NAME
    gcloud beta ids endpoints list - list Cloud IDS endpoints

SYNOPSIS
    gcloud beta ids endpoints list [--project=PROJECT_ID] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ids endpoints update

```text
NAME
    gcloud beta ids endpoints update - update an existing Cloud IDS endpoint

SYNOPSIS
    gcloud beta ids endpoints update (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ids endpoints create

```text
NAME
    gcloud alpha ids endpoints create - create a Cloud IDS endpoint

SYNOPSIS
    gcloud alpha ids endpoints create (ENDPOINT : --zone=ZONE)
        --network=NETWORK --severity=SEVERITY [--async]
        [--description=DESCRIPTION] [--enable-traffic-logs]
        [--labels=[KEY=VALUE,...]] [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ids endpoints delete

```text
NAME
    gcloud alpha ids endpoints delete - delete a Cloud IDS endpoint

SYNOPSIS
    gcloud alpha ids endpoints delete (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ids endpoints describe

```text
NAME
    gcloud alpha ids endpoints describe - describe a Cloud IDS endpoint

SYNOPSIS
    gcloud alpha ids endpoints describe (ENDPOINT : --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ids endpoints list

```text
NAME
    gcloud alpha ids endpoints list - list Cloud IDS endpoints

SYNOPSIS
    gcloud alpha ids endpoints list [--project=PROJECT_ID]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ids endpoints update

```text
NAME
    gcloud alpha ids endpoints update - update an existing Cloud IDS endpoint

SYNOPSIS
    gcloud alpha ids endpoints update (ENDPOINT : --zone=ZONE) [--async]
        [--max-wait=MAX_WAIT; default="60m"]
        [--threat-exceptions=[exc1,exc2,...,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ids endpoints create` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ids endpoints create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the endpoint. |
| `gcloud ids endpoints create` | `--network=NETWORK` | REQUIRED FLAGS | Name of the VPC network to monitor |
| `gcloud ids endpoints create` | `--severity=SEVERITY` | REQUIRED FLAGS | Minimum severity of threats to report on. |
| `gcloud ids endpoints create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ids endpoints create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the endpoint. |
| `gcloud ids endpoints create` | `--enable-traffic-logs` | OPTIONAL FLAGS | Whether to enable traffic logs on the endpoint. |
| `gcloud ids endpoints create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ids endpoints create` | `--max-wait=MAX_WAIT` | OPTIONAL FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud ids endpoints create` | `--threat-exceptions=[exc1,exc2,...,...]` | OPTIONAL FLAGS | List of threat IDs to be excepted from alerting. |
| `gcloud ids endpoints delete` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ids endpoints delete` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the endpoint. |
| `gcloud ids endpoints delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ids endpoints delete` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud ids endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ids endpoints describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the endpoint. |
| `gcloud ids endpoints list` | `--project=PROJECT_ID` | COMMONLY USED FLAGS | The Google Cloud project ID to use for this invocation. |
| `gcloud ids endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ids endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ids endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ids endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ids endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ids endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud ids endpoints update` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the endpoint. |
| `gcloud ids endpoints update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ids endpoints update` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud ids endpoints update` | `--threat-exceptions=[exc1,exc2,...,...]` | FLAGS | List of threat IDs to be excepted from alerting. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ENDPOINT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ids/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
