---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compliance-manager/cloud-control-deployments
---

# gcloud compliance-manager cloud-control-deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compliance-manager cloud-control-deployments describe

```text
NAME
    gcloud compliance-manager cloud-control-deployments describe - get a cloud
        control deployment

SYNOPSIS
    gcloud compliance-manager cloud-control-deployments describe
        (CLOUD_CONTROL_DEPLOYMENT
          : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details for a specific cloud control deployment.

EXAMPLES
    To get the cloud control deployment my-cloud-control-deployment-id in
    organization my-organization-id and location global, run:

        $ gcloud compliance-manager cloud-control-deployments describe \
            my-cloud-control-deployment-id \
            --organization=my-organization-id --location=global

    To get the cloud control deployment my-cloud-control-deployment-id in
    project my-project-number and location global, run:

        $ gcloud compliance-manager cloud-control-deployments describe \
            my-cloud-control-deployment-id --project=my-project-number \
            --location=global

POSITIONAL ARGUMENTS
     CloudControlDeployment resource - The name for the cloud control
     deployment, in the format
     organizations/{organization}/locations/{location}/cloudControlDeployments/{cloud_control_deployment}
     or
     projects/{project}/locations/{location}/cloudControlDeployments/{cloud_control_deployment}.
     The only supported location is global. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cloud_control_deployment on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types:
        [cloudsecuritycompliance.organizations.locations.cloudControlDeployments,
        cloudsecuritycompliance.projects.locations.cloudControlDeployments].

     This must be specified.

       CLOUD_CONTROL_DEPLOYMENT
          ID of the cloudControlDeployment or fully qualified identifier for
          the cloudControlDeployment.

          To set the cloud_control_deployment attribute:
          + provide the argument cloud_control_deployment on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the cloudControlDeployment resource.

          To set the location attribute:
          + provide the argument cloud_control_deployment on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization id of the cloudControlDeployment resource.

          To set the organization attribute:
          + provide the argument cloud_control_deployment on the command line
            with a fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations.cloudControlDeployments].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

### gcloud compliance-manager cloud-control-deployments list

```text
NAME
    gcloud compliance-manager cloud-control-deployments list - list Cloud
        Control Deployments

SYNOPSIS
    gcloud compliance-manager cloud-control-deployments list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List cloud control deployments for a given project or organization and
    location.

EXAMPLES
    To list all cloud control deployments in organization my-organization-id
    and location global, run:

        $ gcloud compliance-manager cloud-control-deployments list \
            --organization=my-organization-id --location=global

    To list all cloud control deployments in project my-project-number and
    location global, run:

        $ gcloud compliance-manager cloud-control-deployments list \
            --project=my-project-number --location=global

REQUIRED FLAGS
     Location resource - The parent resource for the cloud control deployment,
     in the format organizations/{organization}/locations/{location} or
     projects/{project}/locations/{location}. The only supported location is
     global. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [cloudsecuritycompliance.organizations.locations,
        cloudsecuritycompliance.projects.locations].

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --organization=ORGANIZATION
          The organization id of the location resource.

          To set the organization attribute:
          + provide the argument --location on the command line with a fully
            specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [cloudsecuritycompliance.organizations.locations].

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
    This command uses the cloudsecuritycompliance/v1 API. The full
    documentation for this API can be found at:
    https://cloud.google.com/security-command-center#compliance-management
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compliance-manager cloud-control-deployments describe` | `CLOUD_CONTROL_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the cloudControlDeployment or fully qualified identifier for the cloudControlDeployment. |
| `gcloud compliance-manager cloud-control-deployments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the cloudControlDeployment resource. |
| `gcloud compliance-manager cloud-control-deployments describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the cloudControlDeployment resource. |
| `gcloud compliance-manager cloud-control-deployments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud compliance-manager cloud-control-deployments list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization id of the location resource. |
| `gcloud compliance-manager cloud-control-deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compliance-manager cloud-control-deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compliance-manager cloud-control-deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compliance-manager cloud-control-deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compliance-manager cloud-control-deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compliance-manager/cloud-control-deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
