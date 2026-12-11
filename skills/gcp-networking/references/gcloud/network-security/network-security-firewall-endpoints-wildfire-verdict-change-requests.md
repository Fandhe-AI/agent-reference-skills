---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/firewall-endpoints/wildfire-verdict-change-requests
---

# gcloud network-security firewall-endpoints wildfire-verdict-change-requests

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security firewall-endpoints wildfire-verdict-change-requests create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`, `FIREWALL_ENDPOINT_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        create - create a WildFire Verdict Change Request

SYNOPSIS
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        create --comment=COMMENT --hash=HASH --verdict=VERDICT
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a WildFire Verdict Change Request.

EXAMPLES
    To create a WildFire Verdict Change Request with hash deadbeef, verdict
    malware and comment bad file, using full resource name for endpoint:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests create \
            --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID --hash=deadbeef --verdict=malware \
            --comment="bad file"

    To create the same verdict change request for a project-level endpoint:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests create \
            --endpoint=projects/PROJECT_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID --hash=deadbeef --verdict=malware \
            --comment="bad file" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --comment=COMMENT
        The comment to be added to the verdict change request. Max length 2048
        characters.

     --hash=HASH
        The hash of the file to submit a verdict change request for.

     --verdict=VERDICT
        The verdict being requested for the file.

     Endpoint resource - The endpoint to which the verdict change request
     belongs. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --endpoint on the command line with a fully
        specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.firewallEndpoints,
        networksecurity.projects.locations.firewallEndpoints].

     This must be specified.

       --endpoint=ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint-name attribute:
          + provide the argument --endpoint on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          Organization ID of the endpoint.

          To set the organization attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.firewallEndpoints].

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --location=LOCATION
        Location of the endpoint

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security firewall-endpoints \
            wildfire-verdict-change-requests create

        $ gcloud beta network-security firewall-endpoints \
            wildfire-verdict-change-requests create
```

### gcloud network-security firewall-endpoints wildfire-verdict-change-requests get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`, `FIREWALL_ENDPOINT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        get - get a WildFire Verdict Change Request

SYNOPSIS
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        get NAME
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a WildFire Verdict Change Request.

EXAMPLES
    To get a WildFire Verdict Change Request with name req-123 and endpoint
    organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests get req-123 \
            --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID

    To get a WildFire Verdict Change Request with name req-123 for a
    project-level endpoint
    projects/PROJECT_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests get req-123 \
            --endpoint=projects/PROJECT_ID/locations/us-central1-a/firewallEndpoints/FIREWALL_ENDPOINT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the verdict change request to get.

REQUIRED FLAGS
     Endpoint resource - The endpoint to which the verdict change request
     belongs. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --endpoint on the command line with a fully
        specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.firewallEndpoints,
        networksecurity.projects.locations.firewallEndpoints].

     This must be specified.

       --endpoint=ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint-name attribute:
          + provide the argument --endpoint on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          Organization ID of the endpoint.

          To set the organization attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.firewallEndpoints].

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --location=LOCATION
        Location of the endpoint

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security firewall-endpoints \
            wildfire-verdict-change-requests get

        $ gcloud beta network-security firewall-endpoints \
            wildfire-verdict-change-requests get
```

### gcloud network-security firewall-endpoints wildfire-verdict-change-requests list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        list - list WildFire Verdict Change Requests

SYNOPSIS
    gcloud network-security firewall-endpoints wildfire-verdict-change-requests
        list (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List WildFire Verdict Change Requests.

EXAMPLES
    To list WildFire Verdict Change Requests for endpoint with full resource
    name
    organizations/1234/locations/us-central1-a/firewallEndpoints/my-endpoint,
    run:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests list \
            --endpoint=organizations/1234/locations/us-central1-a/firewallEndpoints/my-endpoint

    To list WildFire Verdict Change Requests for a project-level endpoint with
    full resource name
    projects/my-project/locations/us-central1-a/firewallEndpoints/my-endpoint,
    run:

        $ gcloud network-security firewall-endpoints \
            wildfire-verdict-change-requests list \
            --endpoint=projects/my-project/locations/us-central1-a/firewallEndpoints/my-endpoint

REQUIRED FLAGS
     Endpoint resource - The endpoint to which the verdict change request
     belongs. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --endpoint on the command line with a fully
        specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.firewallEndpoints,
        networksecurity.projects.locations.firewallEndpoints].

     This must be specified.

       --endpoint=ENDPOINT
          ID of the endpoint or fully qualified identifier for the endpoint.

          To set the endpoint-name attribute:
          + provide the argument --endpoint on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          Organization ID of the endpoint.

          To set the organization attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.firewallEndpoints].

       --zone=ZONE
          Zone of the endpoint.

          To set the zone attribute:
          + provide the argument --endpoint on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument --location on the command line.

FLAGS
     --location=LOCATION
        Location of the endpoint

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

        $ gcloud alpha network-security firewall-endpoints \
            wildfire-verdict-change-requests list

        $ gcloud beta network-security firewall-endpoints \
            wildfire-verdict-change-requests list
```

### gcloud beta network-security firewall-endpoints wildfire-verdict-change-requests create

```text
NAME
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests create - create a WildFire Verdict
        Change Request

SYNOPSIS
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests create --comment=COMMENT --hash=HASH
        --verdict=VERDICT
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security firewall-endpoints wildfire-verdict-change-requests get

```text
NAME
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests get - get a WildFire Verdict Change
        Request

SYNOPSIS
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests get NAME
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security firewall-endpoints wildfire-verdict-change-requests list

```text
NAME
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests list - list WildFire Verdict Change
        Requests

SYNOPSIS
    gcloud beta network-security firewall-endpoints
        wildfire-verdict-change-requests list
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security firewall-endpoints wildfire-verdict-change-requests create

```text
NAME
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests create - create a WildFire Verdict
        Change Request

SYNOPSIS
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests create --comment=COMMENT --hash=HASH
        --verdict=VERDICT
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security firewall-endpoints wildfire-verdict-change-requests get

```text
NAME
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests get - get a WildFire Verdict Change
        Request

SYNOPSIS
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests get NAME
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security firewall-endpoints wildfire-verdict-change-requests list

```text
NAME
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests list - list WildFire Verdict Change
        Requests

SYNOPSIS
    gcloud alpha network-security firewall-endpoints
        wildfire-verdict-change-requests list
        (--endpoint=ENDPOINT : --organization=ORGANIZATION --zone=ZONE)
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--comment=COMMENT` | REQUIRED FLAGS | The comment to be added to the verdict change request. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--hash=HASH` | REQUIRED FLAGS | The hash of the file to submit a verdict change request for. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--verdict=VERDICT` | REQUIRED FLAGS | The verdict being requested for the file. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--endpoint=ENDPOINT` | REQUIRED FLAGS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization ID of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--zone=ZONE` | REQUIRED FLAGS | Zone of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests create` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the endpoint |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests get` | `NAME` | POSITIONAL ARGUMENTS | Name of the verdict change request to get. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests get` | `--endpoint=ENDPOINT` | REQUIRED FLAGS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests get` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization ID of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests get` | `--zone=ZONE` | REQUIRED FLAGS | Zone of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests get` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the endpoint |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--endpoint=ENDPOINT` | REQUIRED FLAGS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization ID of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--zone=ZONE` | REQUIRED FLAGS | Zone of the endpoint. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--location=LOCATION` | FLAGS | Location of the endpoint |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security firewall-endpoints wildfire-verdict-change-requests list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `get` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ORGANIZATION_ID`, `FIREWALL_ENDPOINT_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/firewall-endpoints/wildfire-verdict-change-requests (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
