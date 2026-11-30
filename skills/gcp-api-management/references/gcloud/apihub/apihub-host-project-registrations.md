---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/host-project-registrations
---

# gcloud apihub host-project-registrations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub host-project-registrations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create` example passes the registration ID as the positional argument and the project in the format `projects/...` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub host-project-registrations create - create a Host Project
        Registration

SYNOPSIS
    gcloud apihub host-project-registrations create
        (HOST_PROJECT_REGISTRATION : --location=LOCATION)
        --gcp-project=GCP_PROJECT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a host project registration

    Note: The positional argument for Host Project Registration ID is currently
    not supported. Please use the --host-project-registration flag to specify
    the Host Project Registration ID.

EXAMPLES
    To register a host project with the ID my-registration, run:

        $ gcloud apihub host-project-registrations create \
            my-registration \
            --gcp-project=projects/my-gcp-project --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     HostProjectRegistration resource - Identifier. The name of the host
     project registration. Format:
     "projects/{project}/locations/{location}/hostProjectRegistrations/{host_project_registration}".
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument host_project_registration on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HOST_PROJECT_REGISTRATION
          ID of the hostProjectRegistration or fully qualified identifier for
          the hostProjectRegistration.

          To set the host_project_registration attribute:
          + provide the argument host_project_registration on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the hostProjectRegistration resource.

          To set the location attribute:
          + provide the argument host_project_registration on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --gcp-project=GCP_PROJECT
        Google cloud project name in the format: "projects/abc" or
        "projects/123". As input, project name with either project id or number
        are accepted. As output, this field will contain project number.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub host-project-registrations create
```

### gcloud apihub host-project-registrations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HOST_PROJECT_REGISTRATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub host-project-registrations describe - describe a Host Project
        Registration

SYNOPSIS
    gcloud apihub host-project-registrations describe
        (HOST_PROJECT_REGISTRATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a host project registration

EXAMPLES
    To describe a host project registration with the ID HOST_PROJECT_REGISTRATION_ID, run:

        $ gcloud apihub host-project-registrations describe \
            HOST_PROJECT_REGISTRATION_ID --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     HostProjectRegistration resource - Host project registration resource
     name.
     projects/{project}/locations/{location}/hostProjectRegistrations/{host_project_registration_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument host_project_registration on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HOST_PROJECT_REGISTRATION
          ID of the hostProjectRegistration or fully qualified identifier for
          the hostProjectRegistration.

          To set the host_project_registration attribute:
          + provide the argument host_project_registration on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the hostProjectRegistration resource.

          To set the location attribute:
          + provide the argument host_project_registration on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub host-project-registrations describe
```

### gcloud apihub host-project-registrations list

```text
NAME
    gcloud apihub host-project-registrations list - list Host Project
        Registrations

SYNOPSIS
    gcloud apihub host-project-registrations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List host project registrations

EXAMPLES
    To list all host project registrations in project my-project and location
    us-central1, run:

        $ gcloud apihub host-project-registrations list \
            --project=my-project --location=us-central1

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of host
     projects. Format: projects/*/locations/* This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub host-project-registrations list
```

### gcloud alpha apihub host-project-registrations create

```text
NAME
    gcloud alpha apihub host-project-registrations create - create a Host
        Project Registration

SYNOPSIS
    gcloud alpha apihub host-project-registrations create
        (HOST_PROJECT_REGISTRATION : --location=LOCATION)
        --gcp-project=GCP_PROJECT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub host-project-registrations describe

```text
NAME
    gcloud alpha apihub host-project-registrations describe - describe a Host
        Project Registration

SYNOPSIS
    gcloud alpha apihub host-project-registrations describe
        (HOST_PROJECT_REGISTRATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub host-project-registrations list

```text
NAME
    gcloud alpha apihub host-project-registrations list - list Host Project
        Registrations

SYNOPSIS
    gcloud alpha apihub host-project-registrations list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub host-project-registrations create` | `HOST_PROJECT_REGISTRATION` | POSITIONAL ARGUMENTS | ID of the hostProjectRegistration or fully qualified identifier for the hostProjectRegistration. |
| `gcloud apihub host-project-registrations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the hostProjectRegistration resource. |
| `gcloud apihub host-project-registrations create` | `--gcp-project=GCP_PROJECT` | REQUIRED FLAGS | Google cloud project name in the format: "projects/abc" or "projects/123". |
| `gcloud apihub host-project-registrations describe` | `HOST_PROJECT_REGISTRATION` | POSITIONAL ARGUMENTS | ID of the hostProjectRegistration or fully qualified identifier for the hostProjectRegistration. |
| `gcloud apihub host-project-registrations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the hostProjectRegistration resource. |
| `gcloud apihub host-project-registrations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub host-project-registrations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub host-project-registrations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub host-project-registrations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub host-project-registrations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub host-project-registrations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the example of `gcloud apihub host-project-registrations create` in `gcloud help` passes the new ID as `--host-project-registration=my-registration`, but the SYNOPSIS takes it as the positional `HOST_PROJECT_REGISTRATION` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --host-project-registration=my-registration"); it also passes `--gcp-project=my-gcp-project`, while the `--gcp-project` description gives the format "projects/abc" or "projects/123", so this page writes `--gcp-project=projects/my-gcp-project`. The DESCRIPTION of the command says "The positional argument for Host Project Registration ID is currently not supported. Please use the --host-project-registration flag to specify the Host Project Registration ID.", but gcloud 593.0.0 has no `--host-project-registration` flag; the command definition (`lib/surface/apihub/host_project_registrations/_partials/_create_ga.yaml`: `is_positional: true`, `request_id_field: hostProjectRegistrationId`) takes the ID only as the positional argument. This page passes `my-registration` as the positional argument (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/host-project-registrations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
