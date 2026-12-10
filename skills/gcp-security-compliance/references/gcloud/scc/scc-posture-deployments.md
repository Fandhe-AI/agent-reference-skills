---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/posture-deployments
---

# gcloud scc posture-deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc posture-deployments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc posture-deployments create - create a Cloud Security Command
        Center posture deployment

SYNOPSIS
    gcloud scc posture-deployments create
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        --posture-name=POSTURE_NAME --posture-revision-id=POSTURE_REVISION_ID
        --target-resource=TARGET_RESOURCE [--async] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud Security Command Center (SCC) posture deployment. First
    argument is the parent of the posture deployment to be created. Second
    argument is the name of the posture deployment to be created. It is
    followed by details of the posture to be deployed and the target_resource
    to be deployed on.

    LRO operation ID is returned as the response of the command.

EXAMPLES
    Create a posture deployment named posture-deployment-foo-1 within parent
    organizations/123/locations/global on resource folders/456 (i.e. a
    posture-deployment in organization 123, location global, with id
    posture-deployment-foo-1, which deploys posture
    organizations/123/locations/foo-posture with revision-id
    foo-posture-revision-id on folders/456):

        $ gcloud scc posture-deployments create \
           organizations/123/locations/global/postureDeployments/posture-deployment-foo-1 \
            --posture-name=organizations/123/locations/global/foo-posture \
            --posture-revision-id=foo-posture-revision-id \
            --target-resource=projects/456 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Posture deployment resource - The name of the posture deployment to be
     created. For example
     organizations/<organizationID>/locations/<location>/postureDeployments/<postureDeploymentID>.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       POSTURE_DEPLOYMENT
          ID of the posture_deployment or fully qualified identifier for the
          posture_deployment.

          To set the posture_deployment attribute:
          + provide the argument posture_deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --organization on the command line.

REQUIRED FLAGS
     --posture-name=POSTURE_NAME
        Posture that needs to be deployed. Format:
        organizations/<organizationID>/locations/<location>/postures/<postureID>

     --posture-revision-id=POSTURE_REVISION_ID
        Posture revision that needs to be deployed.

     --target-resource=TARGET_RESOURCE
        Name of the workload on which posture deployment is to be created. It
        could be an organization, folder or a project. Possible formats: |
        organizations/<organizationID> | folders/<folderID> |
        projects/<projectID> The above mentioned IDs need to have numeric
        format.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-provided description of the posture deployment.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-deployments create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud scc posture-deployments create organizations/123/locations/global/postureDeployments/posture-deployment-foo-1 \
    --posture-name=organizations/123/locations/global/postures/foo-posture \
    --posture-revision-id=foo-posture-revision-id \
    --target-resource=folders/456 \
    --project=PROJECT_ID
```

### gcloud scc posture-deployments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc posture-deployments delete - delete a Cloud Security Command
        Center posture deployment

SYNOPSIS
    gcloud scc posture-deployments delete
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud Security Command Center (SCC) posture deployment.

EXAMPLES
    Delete the posture deployment named
    organizations/123/locations/global/postureDeployments/posture-deployment-foo
    (i.e. a posture deployment in organization 123, location global, with id
    posture-deployment-foo):

        $ gcloud scc posture-deployments delete \
            organizations/123/locations/global/postureDeployments/posture-deployment-foo \
            --project=PROJECT_ID

    Delete the posture deployment named
    organizations/123/locations/global/postureDeployments/posture-deployment-foo
    (i.e. a posture deployment in organization 123, location global, with id
    posture-deployment-foo) for the ETAG
    ABcdO1Rf5clu7Yhlkwgelo7Vl4tiqd7Sy5iP5SdkSVU

        $ gcloud scc posture-deployments delete \
            organizations/123/locations/global/postureDeployments/posture-deployment-foo \
            --etag=ABcdO1Rf5clu7Yhlkwgelo7Vl4tiqd7Sy5iI5SdkSVU \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Posture deployment resource - The posture deployment to delete. For
     example
     organizations/<organizationID>/locations/<location>/postureDeployments/<postureDeploymentID>.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       POSTURE_DEPLOYMENT
          ID of the posture_deployment or fully qualified identifier for the
          posture_deployment.

          To set the posture_deployment attribute:
          + provide the argument posture_deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        Etag is an optional flag. If the provided Etag doesn't match the server
        generated Etag, the delete operation won't proceed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-deployments delete
```

### gcloud scc posture-deployments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc posture-deployments describe - describe a Cloud Security Command
        Center posture deployment

SYNOPSIS
    gcloud scc posture-deployments describe
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Security Command Center (SCC) posture deployment.

EXAMPLES
    To describe posture deployment
    organizations/123/locations/global/postureDeployments/posture-deployment-foo-1        (i.e. a posture deployment
        in organization `123`, location `global`, with ID `posture-deployment-foo-1`), run:

        $ gcloud scc posture-deployments describe \
        organizations/123/locations/global/postureDeployments/posture-deployment-foo-1 \
        --project=PROJECT_ID

        or, run:

        $ gcloud scc posture-deployments describe posture-deployment-foo-1 \
        --organization=ORGANIZATION_ID --location=global \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Posture deployment resource - The posture deployment to describe. For
     example
     organizations/<organizationID>/locations/<location>/postureDeployments/<postureDeploymentID>.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       POSTURE_DEPLOYMENT
          ID of the posture_deployment or fully qualified identifier for the
          posture_deployment.

          To set the posture_deployment attribute:
          + provide the argument posture_deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --organization on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-deployments describe
```

### gcloud scc posture-deployments list

```text
NAME
    gcloud scc posture-deployments list - list the details of the Cloud
        Security Command Center posture deployments

SYNOPSIS
    gcloud scc posture-deployments list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the Cloud Security Command Center (SCC) posture
    deployments for the specified organization.

EXAMPLES
    To list Cloud Security Command Center posture deployments for organization
    123 in the global location, run:

        $ gcloud scc posture-deployments list \
            organizations/123/locations/global

        $ gcloud scc posture-deployments list --organization=123 \
            --location=global

POSITIONAL ARGUMENTS
     Exactly one of these must be specified:

       [PARENT]
          Parent of Cloud Security Command Center posture deployments.
          Formatted as organizations/<organizationID>/locations/<location>.

       Or at least one of these can be specified:

         Specify organization and location using flags.

         --location=LOCATION
            When data residency controls are enabled, this attribute specifies
            the location in which the resource is located and applicable.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --organization=ORGANIZATION
            The organization ID (e.g., 123) that contains the resource.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-deployments list
```

### gcloud scc posture-deployments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "organizations/123/locations/global:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc posture-deployments update - update the given Cloud Security
        Command Center posture deployment

SYNOPSIS
    gcloud scc posture-deployments update
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--etag=ETAG]
        [--update-mask=UPDATE_MASK]
        [--posture-id=POSTURE_ID --posture-revision-id=POSTURE_REVISION_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Security Command Center (SCC) posture deployment.

    Fields specified in update-mask flag are updated. Updatable fields are
    description and posture_name with posture_revision-id. The target_resource
    for a posture deployment cannot be updated. The posture deployment to be
    updated should be in ACTIVE State. An empty or "" update-mask implies that
    posture-id and posture-revision-id are to be updated. If posture details of
    posture deployment need to be updated, then the desired posture needs to be
    in ACTIVE state. LRO operation ID is returned as the response of the
    command.

EXAMPLES
    Update the description of the posture deployment named
    foo-posture-deployment in the organization
    organizations/123/locations/global:

        $ gcloud scc posture-deployments update \
            organizations/123/locations/global/postureDeployments/foo-posture-deployment --update-mask=description \
            --description="updated-description" \
            --project=PROJECT_ID

    Update posture deployment named foo-posture-deployment with the posture
    named foo-posture and revision_id abcdefgh in the organization
    organizations/123/locations/global:

        $ gcloud scc posture-deployments update \
            organizations/123/locations/global/postureDeployments/foo-posture-deployment \
            --update-mask=posture_id,posture_revision-id \
            --posture-id=foo-posture --posture-revision-id=abcdefgh \
            --project=PROJECT_ID

        Update posture deployment named `foo-posture-deployment` with the posture named `foo-posture` and revision_id `abcdefgh` in the organization `organizations/123/locations/global`:
         $ gcloud scc posture-deployments update \
             organizations/123/locations/global/postureDeployments/foo-posture-deployment --posture-id=foo-posture \
             --posture-revision-id=abcdefgh \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Posture deployment resource - The posture deployment to update. For
     example
     organizations/<organizationID>/locations/<location>/postureDeployments/<postureDeploymentID>.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       POSTURE_DEPLOYMENT
          ID of the posture_deployment or fully qualified identifier for the
          posture_deployment.

          To set the posture_deployment attribute:
          + provide the argument posture_deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument posture_deployment on the command line with
            a fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Updated description of posture deployment.

     --etag=ETAG
        Etag is an optional flag. If the provided Etag doesn't match the server
        generated Etag, the update operation won't proceed.

     --update-mask=UPDATE_MASK
        Comma-separated string containing list of fields to be updated.

     --posture-id=POSTURE_ID
        Relative name of the posture to be updated, like
        organizations/<organizationID>/locations/<location>/postures/<postureID>.

     --posture-revision-id=POSTURE_REVISION_ID
        Revision ID of the posture to be updated.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-deployments update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud scc posture-deployments update organizations/123/locations/global/postureDeployments/foo-posture-deployment \
    --update-mask=description \
    --description="updated-description" \
    --project=PROJECT_ID

gcloud scc posture-deployments update organizations/123/locations/global/postureDeployments/foo-posture-deployment \
    --update-mask=posture_id,posture_revision_id \
    --posture-id=organizations/123/locations/global/postures/foo-posture \
    --posture-revision-id=abcdefgh \
    --project=PROJECT_ID

gcloud scc posture-deployments update organizations/123/locations/global/postureDeployments/foo-posture-deployment \
    --posture-id=organizations/123/locations/global/postures/foo-posture \
    --posture-revision-id=abcdefgh \
    --project=PROJECT_ID
```

### gcloud alpha scc posture-deployments create

```text
NAME
    gcloud alpha scc posture-deployments create - create a Cloud Security
        Command Center posture deployment

SYNOPSIS
    gcloud alpha scc posture-deployments create
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        --posture-name=POSTURE_NAME --posture-revision-id=POSTURE_REVISION_ID
        --target-resource=TARGET_RESOURCE [--async] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc posture-deployments delete

```text
NAME
    gcloud alpha scc posture-deployments delete - delete a Cloud Security
        Command Center posture deployment

SYNOPSIS
    gcloud alpha scc posture-deployments delete
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc posture-deployments describe

```text
NAME
    gcloud alpha scc posture-deployments describe - describe a Cloud Security
        Command Center posture deployment

SYNOPSIS
    gcloud alpha scc posture-deployments describe
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc posture-deployments list

```text
NAME
    gcloud alpha scc posture-deployments list - list the details of the Cloud
        Security Command Center posture deployments

SYNOPSIS
    gcloud alpha scc posture-deployments list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc posture-deployments update

```text
NAME
    gcloud alpha scc posture-deployments update - update the given Cloud
        Security Command Center posture deployment

SYNOPSIS
    gcloud alpha scc posture-deployments update
        (POSTURE_DEPLOYMENT : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--etag=ETAG]
        [--update-mask=UPDATE_MASK]
        [--posture-id=POSTURE_ID --posture-revision-id=POSTURE_REVISION_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc posture-deployments create` | `POSTURE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the posture\_deployment or fully qualified identifier for the posture\_deployment. |
| `gcloud scc posture-deployments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc posture-deployments create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc posture-deployments create` | `--posture-name=POSTURE_NAME` | REQUIRED FLAGS | Posture that needs to be deployed. |
| `gcloud scc posture-deployments create` | `--posture-revision-id=POSTURE_REVISION_ID` | REQUIRED FLAGS | Posture revision that needs to be deployed. |
| `gcloud scc posture-deployments create` | `--target-resource=TARGET_RESOURCE` | REQUIRED FLAGS | Name of the workload on which posture deployment is to be created. |
| `gcloud scc posture-deployments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud scc posture-deployments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-provided description of the posture deployment. |
| `gcloud scc posture-deployments delete` | `POSTURE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the posture\_deployment or fully qualified identifier for the posture\_deployment. |
| `gcloud scc posture-deployments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc posture-deployments delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc posture-deployments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud scc posture-deployments delete` | `--etag=ETAG` | FLAGS | Etag is an optional flag. |
| `gcloud scc posture-deployments describe` | `POSTURE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the posture\_deployment or fully qualified identifier for the posture\_deployment. |
| `gcloud scc posture-deployments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc posture-deployments describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc posture-deployments list` | `[PARENT]` | POSITIONAL ARGUMENTS | Parent of Cloud Security Command Center posture deployments. |
| `gcloud scc posture-deployments list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. |
| `gcloud scc posture-deployments list` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization ID (e.g., 123) that contains the resource. |
| `gcloud scc posture-deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc posture-deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc posture-deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc posture-deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud scc posture-deployments update` | `POSTURE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the posture\_deployment or fully qualified identifier for the posture\_deployment. |
| `gcloud scc posture-deployments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc posture-deployments update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc posture-deployments update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud scc posture-deployments update` | `--description=DESCRIPTION` | FLAGS | Updated description of posture deployment. |
| `gcloud scc posture-deployments update` | `--etag=ETAG` | FLAGS | Etag is an optional flag. |
| `gcloud scc posture-deployments update` | `--update-mask=UPDATE_MASK` | FLAGS | Comma-separated string containing list of fields to be updated. |
| `gcloud scc posture-deployments update` | `--posture-id=POSTURE_ID` | FLAGS | Relative name of the posture to be updated, like organizations/\<organizationID\>/locations/\<location\>/postures/\<postureID\>. |
| `gcloud scc posture-deployments update` | `--posture-revision-id=POSTURE_REVISION_ID` | FLAGS | Revision ID of the posture to be updated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud scc posture-deployments update` example on the same line as the sentence before it ("... organizations/123/locations/global:        $ gcloud scc posture-deployments update ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example is described as deploying the posture "on resource folders/456" but passes `--target-resource=projects/456`; the runnable form uses `folders/456`, the resource the description names.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example passes `--posture-name=organizations/123/locations/global/foo-posture` (and its description says `organizations/123/locations/foo-posture`), but `--posture-name` takes "organizations/<organizationID>/locations/<location>/postures/<postureID>" (REQUIRED FLAGS); the runnable form adds the missing `postures/` segment.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example passes `--update-mask=posture_id,posture_revision-id`; `posture_revision-id` mixes `_` and `-` and is not a field name. The `PostureDeployment` fields are `postureId` and `postureRevisionId` (securityposture v1 Discovery document), written `posture_id` and `posture_revision_id` in a field mask, so the runnable form uses `--update-mask=posture_id,posture_revision_id`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` examples pass `--posture-id=foo-posture`, but `--posture-id` is the "Relative name of the posture to be updated, like organizations/<organizationID>/locations/<location>/postures/<postureID>"; the runnable form passes the relative name of `foo-posture` in `organizations/123/locations/global`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the two `update` examples put `$ gcloud` on the same line as the preceding sentence; the runnable form starts each command on its own line.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/posture-deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
