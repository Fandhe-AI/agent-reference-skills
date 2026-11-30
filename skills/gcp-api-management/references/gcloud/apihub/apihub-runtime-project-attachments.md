---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/runtime-project-attachments
---

# gcloud apihub runtime-project-attachments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub runtime-project-attachments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create` example passes the attachment ID as the positional argument and the runtime project in the format `projects/...` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub runtime-project-attachments create - create a Runtime Project
        Attachment

SYNOPSIS
    gcloud apihub runtime-project-attachments create
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        --runtime-project=RUNTIME_PROJECT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a runtime project attachment

    Note: The positional argument for Runtime Project Attachment ID is
    currently not supported. Please use the --runtime-project-attachment flag
    to specify the Runtime Project Attachment ID.

EXAMPLES
    To create a runtime project attachment with the ID my-attachment, run:

        $ gcloud apihub runtime-project-attachments create \
            my-attachment \
            --runtime-project=projects/my-runtime-project --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     RuntimeProjectAttachment resource - Identifier. The resource name of a
     runtime project attachment. Format:
     "projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}".
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_project_attachment on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_PROJECT_ATTACHMENT
          ID of the runtimeProjectAttachment or fully qualified identifier for
          the runtimeProjectAttachment.

          To set the runtime_project_attachment attribute:
          + provide the argument runtime_project_attachment on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the runtimeProjectAttachment resource.

          To set the location attribute:
          + provide the argument runtime_project_attachment on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --runtime-project=RUNTIME_PROJECT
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

        $ gcloud alpha apihub runtime-project-attachments create
```

### gcloud apihub runtime-project-attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_PROJECT_ATTACHMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub runtime-project-attachments delete - delete a Runtime Project
        Attachment

SYNOPSIS
    gcloud apihub runtime-project-attachments delete
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a runtime project attachment

EXAMPLES
    To delete a runtime project attachment with the ID RUNTIME_PROJECT_ATTACHMENT_ID, run:

        $ gcloud apihub runtime-project-attachments delete RUNTIME_PROJECT_ATTACHMENT_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     RuntimeProjectAttachment resource - The name of the Runtime Project
     Attachment to delete. Format:
     projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_project_attachment on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_PROJECT_ATTACHMENT
          ID of the runtimeProjectAttachment or fully qualified identifier for
          the runtimeProjectAttachment.

          To set the runtime_project_attachment attribute:
          + provide the argument runtime_project_attachment on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the runtimeProjectAttachment resource.

          To set the location attribute:
          + provide the argument runtime_project_attachment on the command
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

        $ gcloud alpha apihub runtime-project-attachments delete
```

### gcloud apihub runtime-project-attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_PROJECT_ATTACHMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the positional argument description of `describe` names the Runtime Project Attachment (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub runtime-project-attachments describe - describe a Runtime
        Project Attachment

SYNOPSIS
    gcloud apihub runtime-project-attachments describe
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a runtime project attachment

EXAMPLES
    To describe a runtime project attachment with the ID RUNTIME_PROJECT_ATTACHMENT_ID, run:

        $ gcloud apihub runtime-project-attachments describe RUNTIME_PROJECT_ATTACHMENT_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     RuntimeProjectAttachment resource - The name of the Runtime Project
     Attachment to retrieve. Format:
     projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument runtime_project_attachment on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME_PROJECT_ATTACHMENT
          ID of the runtimeProjectAttachment or fully qualified identifier for
          the runtimeProjectAttachment.

          To set the runtime_project_attachment attribute:
          + provide the argument runtime_project_attachment on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the runtimeProjectAttachment resource.

          To set the location attribute:
          + provide the argument runtime_project_attachment on the command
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

        $ gcloud alpha apihub runtime-project-attachments describe
```

### gcloud apihub runtime-project-attachments list

```text
NAME
    gcloud apihub runtime-project-attachments list - list Runtime Project
        Attachments

SYNOPSIS
    gcloud apihub runtime-project-attachments list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List runtime project attachments

EXAMPLES
    To list all runtime project attachments in project my-project and location
    us-central1, run:

        $ gcloud apihub runtime-project-attachments list \
            --project=my-project --location=us-central1

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of runtime
     project attachments. Format: projects/{project}/locations/{location} This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

        $ gcloud alpha apihub runtime-project-attachments list
```

### gcloud apihub runtime-project-attachments lookup

```text
NAME
    gcloud apihub runtime-project-attachments lookup - lookup a runtime project
        attachment

SYNOPSIS
    gcloud apihub runtime-project-attachments lookup --location=LOCATION
        --service-project=SERVICE_PROJECT [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lookup a runtime project attachment.

EXAMPLES
    To lookup a runtime project attachment for a specific service project, run:

        $ gcloud apihub runtime-project-attachments lookup \
            --service-project=my-service-project --location=us-central1

REQUIRED FLAGS
     --location=LOCATION
        The location of the runtime project attachment.

     --service-project=SERVICE_PROJECT
        The service project ID to lookup attachment for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apihub runtime-project-attachments lookup
```

### gcloud alpha apihub runtime-project-attachments create

```text
NAME
    gcloud alpha apihub runtime-project-attachments create - create a Runtime
        Project Attachment

SYNOPSIS
    gcloud alpha apihub runtime-project-attachments create
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        --runtime-project=RUNTIME_PROJECT [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub runtime-project-attachments delete

```text
NAME
    gcloud alpha apihub runtime-project-attachments delete - delete a Runtime
        Project Attachment

SYNOPSIS
    gcloud alpha apihub runtime-project-attachments delete
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub runtime-project-attachments describe

```text
NAME
    gcloud alpha apihub runtime-project-attachments describe - describe a
        Runtime Project Attachment

SYNOPSIS
    gcloud alpha apihub runtime-project-attachments describe
        (RUNTIME_PROJECT_ATTACHMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub runtime-project-attachments list

```text
NAME
    gcloud alpha apihub runtime-project-attachments list - list Runtime Project
        Attachments

SYNOPSIS
    gcloud alpha apihub runtime-project-attachments list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub runtime-project-attachments lookup

```text
NAME
    gcloud alpha apihub runtime-project-attachments lookup - lookup a runtime
        project attachment

SYNOPSIS
    gcloud alpha apihub runtime-project-attachments lookup --location=LOCATION
        --service-project=SERVICE_PROJECT [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub runtime-project-attachments create` | `RUNTIME_PROJECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the runtimeProjectAttachment or fully qualified identifier for the runtimeProjectAttachment. |
| `gcloud apihub runtime-project-attachments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the runtimeProjectAttachment resource. |
| `gcloud apihub runtime-project-attachments create` | `--runtime-project=RUNTIME_PROJECT` | REQUIRED FLAGS | Google cloud project name in the format: "projects/abc" or "projects/123". |
| `gcloud apihub runtime-project-attachments delete` | `RUNTIME_PROJECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the runtimeProjectAttachment or fully qualified identifier for the runtimeProjectAttachment. |
| `gcloud apihub runtime-project-attachments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the runtimeProjectAttachment resource. |
| `gcloud apihub runtime-project-attachments describe` | `RUNTIME_PROJECT_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the runtimeProjectAttachment or fully qualified identifier for the runtimeProjectAttachment. |
| `gcloud apihub runtime-project-attachments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the runtimeProjectAttachment resource. |
| `gcloud apihub runtime-project-attachments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub runtime-project-attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub runtime-project-attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub runtime-project-attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub runtime-project-attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub runtime-project-attachments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub runtime-project-attachments lookup` | `--location=LOCATION` | REQUIRED FLAGS | The location of the runtime project attachment. |
| `gcloud apihub runtime-project-attachments lookup` | `--service-project=SERVICE_PROJECT` | REQUIRED FLAGS | The service project ID to lookup attachment for. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RUNTIME_PROJECT_ATTACHMENT_ID`), also in their descriptions.
- Corrected from the official docs: the example of `gcloud apihub runtime-project-attachments create` in `gcloud help` passes the new ID as `--runtime-project-attachment=my-attachment`, but the SYNOPSIS takes it as the positional `RUNTIME_PROJECT_ATTACHMENT` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --runtime-project-attachment=my-attachment"); it also passes `--runtime-project=my-runtime-project`, while the `--runtime-project` description gives the format "projects/abc" or "projects/123", so this page writes `--runtime-project=projects/my-runtime-project`. The DESCRIPTION of the command says "The positional argument for Runtime Project Attachment ID is currently not supported. Please use the --runtime-project-attachment flag to specify the Runtime Project Attachment ID.", but gcloud 593.0.0 has no `--runtime-project-attachment` flag; the command definition (`lib/surface/apihub/runtime_project_attachments/_partials/_create_ga.yaml`: `is_positional: true`, `request_id_field: runtimeProjectAttachmentId`) takes the ID only as the positional argument. This page passes `my-attachment` as the positional argument (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs: the positional argument description of `gcloud apihub runtime-project-attachments describe` in `gcloud help` (593.0.0; the alpha help is the same) reads "RuntimeProjectAttachment resource - The name of the API resource to retrieve.", naming an API resource although the format that follows is `projects/{project}/locations/{location}/runtimeProjectAttachments/{runtime_project_attachment}` (the `delete` help reads "The name of the Runtime Project Attachment to delete."). This page writes "The name of the Runtime Project Attachment to retrieve." (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/runtime-project-attachments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
