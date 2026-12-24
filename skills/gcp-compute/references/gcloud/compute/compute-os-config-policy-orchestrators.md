---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/policy-orchestrators
---

# gcloud compute os-config policy-orchestrators

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute os-config policy-orchestrators create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config policy-orchestrators create - create a policy
        orchestrator

SYNOPSIS
    gcloud compute os-config policy-orchestrators create
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        --policy-type=POLICY_TYPE [--action=ACTION; default="upsert"] [--async]
        [--description=DESCRIPTION] [--include-folders=INCLUDE_FOLDERS]
        [--include-locations=INCLUDE_LOCATIONS]
        [--include-projects=INCLUDE_PROJECTS] [--policy-file=POLICY_FILE]
        [--policy-id=POLICY_ID] [--state=STATE; default="ACTIVE"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a policy orchestrator.

EXAMPLES
    To create a policy orchestrator my-orchestrator in folder FOLDER_ID for OS
    policy assignment with config file /path/to/file/config.yaml, run:

        $ gcloud compute os-config policy-orchestrators create \
            my-orchestrator --folder=FOLDER_ID \
            --policy-type os_policy_assignment_v1 \
            --policy-file=/path/to/file/config.yaml

    To create a policy orchestrator my-orchestrator in folder FOLDER_ID that
    deletes OS Policy assignments with id my-policy, run:

        $ gcloud compute os-config policy-orchestrators create \
            my-orchestrator --folder=FOLDER_ID \
            --policy-type os_policy_assignment_v1 --action delete \
            --policy-id my-policy

POSITIONAL ARGUMENTS
     Policy orchestrator resource - ID or fully qualified resource identifier
     of the policy orchestrator to create. Specify the value as a short ID (for
     example, my-orchestrator) or as a fully qualified resource path (for
     example,
     projects/my-project/locations/global/policyOrchestrators/my-orchestrator).
     If you provide a short ID, then you must specify the parent folder
     (--folder), organization (--organization), or project (--project or the
     core/project property). The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy_orchestrator on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [policy_orchestrator_project,
        policy_orchestrator_folder, policy_orchestrator_organization].

     This must be specified.

       POLICY_ORCHESTRATOR
          ID of the policy_orchestrator or fully qualified identifier for the
          policy_orchestrator.

          To set the policy_orchestrator attribute:
          + provide the argument policy_orchestrator on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder of the policy_orchestrator.

          To set the folder attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [policy_orchestrator_folder].

       --organization=ORGANIZATION
          Organization of the policy_orchestrator.

          To set the organization attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [policy_orchestrator_organization].

REQUIRED FLAGS
     --policy-type=POLICY_TYPE
        Type of policy to use for the policy orchestrator, specified as a
        string enum. Currently, the only supported value is
        os_policy_assignment_v1, which corresponds to the OS policy assignment
        format version 1. POLICY_TYPE must be (only one value is supported):

         os_policy_assignment_v1
            OS policy assignment v1.

OPTIONAL FLAGS
     --action=ACTION; default="upsert"
        Action to be taken on policy. ACTION must be one of:

         delete
            Delete a policy with a given name. policy-id must be specified.
         upsert
            Create or update a policy. policy-file must be specified.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the policy orchestrator.

     --include-folders=INCLUDE_FOLDERS
        Applies policy to selected folders. Comma-separated list of folder
        numbers. Can beused together with --include-projects.

     --include-locations=INCLUDE_LOCATIONS
        Comma-separated list of Google Cloud locations (such as zones, for
        example, us-central1-a,us-east4-b) where the policy orchestrator
        applies the policy. Specifying this flag restricts the scope of the
        orchestrator to only the provided locations.

     --include-projects=INCLUDE_PROJECTS
        Applies policy to selected projects. Comma-separated list of project
        numbers. Can be used together with --include-folders.

     --policy-file=POLICY_FILE
        Absolute path to the OS policy assignment file on your local client.
        File must be in either JSON or YAML format. This file defines the OS
        policies that you want to apply to your VMs, the target VMs that you
        want to apply the policies to, and the rollout rate at which to apply
        the OS policies on a zonal level. For more information about this
        resource and sample OS policy assignment files, see
        https://cloud.google.com/compute/docs/os-configuration-management/working-with-os-policies#os-policy-assignment.

     --policy-id=POLICY_ID
        Unique identifier of the orchestrated OS policy assignment resource
        (for example, nginx-baseline-8). This value must be provided as a plain
        text string and is required when --action=delete.

     --state=STATE; default="ACTIVE"
        State of the policy orchestrator. STATE must be one of:

         active
            Creates a policy orchestrator in ACTIVE state.
         stopped
            Creates a policy orchestrator in STOPPED state.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

NOTES
    These variants are also available:

        $ gcloud alpha compute os-config policy-orchestrators create

        $ gcloud beta compute os-config policy-orchestrators create
```

### gcloud compute os-config policy-orchestrators delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`FOLDER_ID`, `POLICY_ORCHESTRATOR_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config policy-orchestrators delete - delete a policy
        orchestrator

SYNOPSIS
    gcloud compute os-config policy-orchestrators delete
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a policy orchestrator and cancel ongoing rollouts (best-effort).

EXAMPLES
    To delete a policy orchestrator POLICY_ORCHESTRATOR_ID in the folder FOLDER_ID:

        $ gcloud compute os-config policy-orchestrators delete \
            POLICY_ORCHESTRATOR_ID --folder=FOLDER_ID

POSITIONAL ARGUMENTS
     Policy orchestrator resource - ID or fully qualified resource identifier
     of the policy orchestrator to delete. Specify the value as a short ID (for
     example, my-orchestrator) or as a fully qualified resource path (for
     example,
     projects/my-project/locations/global/policyOrchestrators/my-orchestrator).
     If you provide a short ID, then you must specify the parent folder
     (--folder), organization (--organization), or project (--project or the
     core/project property). The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy_orchestrator on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [policy_orchestrator_project,
        policy_orchestrator_folder, policy_orchestrator_organization].

     This must be specified.

       POLICY_ORCHESTRATOR
          ID of the policy_orchestrator or fully qualified identifier for the
          policy_orchestrator.

          To set the policy_orchestrator attribute:
          + provide the argument policy_orchestrator on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder of the policy_orchestrator.

          To set the folder attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [policy_orchestrator_folder].

       --organization=ORGANIZATION
          Organization of the policy_orchestrator.

          To set the organization attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [policy_orchestrator_organization].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

NOTES
    These variants are also available:

        $ gcloud alpha compute os-config policy-orchestrators delete

        $ gcloud beta compute os-config policy-orchestrators delete
```

### gcloud compute os-config policy-orchestrators describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ORCHESTRATOR_ID`), also in its description, for checking a resource before a change (give it the same ID and the same `--folder`, `--organization` or `--project` as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config policy-orchestrators describe - describe a policy
        orchestrator

SYNOPSIS
    gcloud compute os-config policy-orchestrators describe
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the details of a policy orchestrator.

EXAMPLES
    To describe a policy orchestrator POLICY_ORCHESTRATOR_ID:

        $ gcloud compute os-config policy-orchestrators describe \
            POLICY_ORCHESTRATOR_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy orchestrator resource - ID or fully qualified resource identifier
     of the policy orchestrator to describe. Specify the value as a short ID
     (for example, my-orchestrator) or as a fully qualified resource path (for
     example,
     projects/my-project/locations/global/policyOrchestrators/my-orchestrator).
     If you provide a short ID, then you must specify the parent folder
     (--folder), organization (--organization), or project (--project or the
     core/project property). The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy_orchestrator on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [policy_orchestrator_project,
        policy_orchestrator_folder, policy_orchestrator_organization].

     This must be specified.

       POLICY_ORCHESTRATOR
          ID of the policy_orchestrator or fully qualified identifier for the
          policy_orchestrator.

          To set the policy_orchestrator attribute:
          + provide the argument policy_orchestrator on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder of the policy_orchestrator.

          To set the folder attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [policy_orchestrator_folder].

       --organization=ORGANIZATION
          Organization of the policy_orchestrator.

          To set the organization attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [policy_orchestrator_organization].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

NOTES
    These variants are also available:

        $ gcloud alpha compute os-config policy-orchestrators describe

        $ gcloud beta compute os-config policy-orchestrators describe
```

### gcloud compute os-config policy-orchestrators list

```text
NAME
    gcloud compute os-config policy-orchestrators list - list policy
        orchestrators

SYNOPSIS
    gcloud compute os-config policy-orchestrators list
        [--folder=FOLDER --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List policy orchestrators.

EXAMPLES
    To list the policy orchestrators in folder 123456, run:

        $ gcloud compute os-config policy-orchestrators list --folder 123456

FLAGS
     Project folder organization resource - Project, folder or organization to
     list policy orchestrators from. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [project_a, folder_a, organization_a].

     --folder=FOLDER
        ID of the project_folder_organization or fully qualified identifier for
        the project_folder_organization.

        To set the folder attribute:
        * provide the argument --folder on the command line. Must be
          specified for resource of type [folder_a].

     --organization=ORGANIZATION
        ID of the project_folder_organization or fully qualified identifier for
        the project_folder_organization.

        To set the organization attribute:
        * provide the argument --organization on the command line. Must be
          specified for resource of type [organization_a].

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
    This command uses the osconfig/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

NOTES
    These variants are also available:

        $ gcloud alpha compute os-config policy-orchestrators list

        $ gcloud beta compute os-config policy-orchestrators list
```

### gcloud compute os-config policy-orchestrators update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`FOLDER_ID`, `POLICY_ORCHESTRATOR_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config policy-orchestrators update - update a policy
        orchestrator

SYNOPSIS
    gcloud compute os-config policy-orchestrators update
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--action=ACTION] [--async] [--description=DESCRIPTION]
        [--policy-file=POLICY_FILE] [--policy-id=POLICY_ID] [--state=STATE]
        [--clear-folders | --include-folders=INCLUDE_FOLDERS]
        [--clear-locations | --include-locations=INCLUDE_LOCATIONS]
        [--clear-projects | --include-projects=INCLUDE_PROJECTS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a policy orchestrator.

EXAMPLES
    To update an policy orchestrator POLICY_ORCHESTRATOR_ID in folder FOLDER_ID with
    config file /path/to/file/config.yaml, run:

        $ gcloud compute os-config policy-orchestrators update \
            POLICY_ORCHESTRATOR_ID --folder=FOLDER_ID \
            --policy-file=/path/to/file/config.yaml

    To update an policy orchestrator POLICY_ORCHESTRATOR_ID in folder FOLDER_ID with
    state STOPPED, run:

        $ gcloud compute os-config policy-orchestrators update \
            POLICY_ORCHESTRATOR_ID --folder=FOLDER_ID --state=stopped

POSITIONAL ARGUMENTS
     Policy orchestrator resource - ID or fully qualified resource identifier
     of the policy orchestrator to update. Specify the value as a short ID (for
     example, my-orchestrator) or as a fully qualified resource path (for
     example,
     projects/my-project/locations/global/policyOrchestrators/my-orchestrator).
     If you provide a short ID, then you must specify the parent folder
     (--folder), organization (--organization), or project (--project or the
     core/project property). The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy_orchestrator on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [policy_orchestrator_project,
        policy_orchestrator_folder, policy_orchestrator_organization].

     This must be specified.

       POLICY_ORCHESTRATOR
          ID of the policy_orchestrator or fully qualified identifier for the
          policy_orchestrator.

          To set the policy_orchestrator attribute:
          + provide the argument policy_orchestrator on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          Folder of the policy_orchestrator.

          To set the folder attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type [policy_orchestrator_folder].

       --organization=ORGANIZATION
          Organization of the policy_orchestrator.

          To set the organization attribute:
          + provide the argument policy_orchestrator on the command line with
            a fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type [policy_orchestrator_organization].

FLAGS
     --action=ACTION
        Action to be taken on policy. ACTION must be one of:

         delete
            Delete a policy with a given name. policy-id must be specified.
         upsert
            Create or update a policy. policy-file must be specified.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the policy orchestrator.

     --policy-file=POLICY_FILE
        Absolute path to the OS policy assignment file on your local client.
        File must be in either JSON or YAML format. This file defines the OS
        policies that you want to apply to your VMs, the target VMs that you
        want to apply the policies to, and the rollout rate at which to apply
        the OS policies on a zonal level. For more information about this
        resource and sample OS policy assignment files, see
        https://cloud.google.com/compute/docs/os-configuration-management/working-with-os-policies#os-policy-assignment.

     --policy-id=POLICY_ID
        Unique name of the OS policy assignment that the update targets,
        specified as a string ID (for example, baseline-policy). Required when
        you specify --action=DELETE.

     --state=STATE
        State of the policy orchestrator. STATE must be one of:

         active
            Updates the policy orchestrator to ACTIVE state.
         stopped
            Updates the policy orchestrator to STOPPED state.

     Folders to include in the policy orchestrator. Comma-separated list of
     folder numbers. If --include-folders is set, --clear-folders must not be
     set.

     At most one of these can be specified:

       --clear-folders
          If set, clears all included folders from the policy orchestrator
          selectors and removes folder-based targeting restrictions.

       --include-folders=INCLUDE_FOLDERS
          Comma-separated list of numeric Google Cloud folder IDs to which the
          policy orchestrator applies (for example, 123456,789012). If you
          specify this flag, then this flag replaces any previously included
          folders in the policy orchestrator's resource hierarchy selector with
          the listed folders. You can use this flag together with
          --include-projects.

     Locations to include in the policy orchestrator, e.g. us-central1-a. If
     include-locations is set, clear-locations must not be set.

     At most one of these can be specified:

       --clear-locations
          If set, clears all included locations from the policy orchestrator
          selectors and removes location-based targeting restrictions.

       --include-locations=INCLUDE_LOCATIONS
          Comma-separated list of Google Cloud locations to which the policy
          orchestrator applies (for example, us-central1-a,us-west1-b). If you
          specify this flag, then this flag replaces any previously included
          locations in the policy orchestrator's location selector and
          restricts the orchestrator rollout to the listed locations.

     Projects to include in the policy orchestrator. Comma separated list of
     project numbers. If include-projects is set, clear-projects must not be
     set.

     At most one of these can be specified:

       --clear-projects
          If set, clears all included projects from the policy orchestrator
          selectors and removes project-based targeting restrictions.

       --include-projects=INCLUDE_PROJECTS
          Comma-separated list of Google Cloud project numbers to which the
          policy orchestrator applies (for example, 123456789012,987654321098).
          If you specify this flag, then this flag replaces any previously
          included projects in the policy orchestrator's resource hierarchy
          selector with the listed projects. You can use this flag together
          with --include-folders.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the osconfig/v2 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/docs/osconfig/rest

NOTES
    These variants are also available:

        $ gcloud alpha compute os-config policy-orchestrators update

        $ gcloud beta compute os-config policy-orchestrators update
```

### gcloud beta compute os-config policy-orchestrators create

```text
NAME
    gcloud beta compute os-config policy-orchestrators create - create a policy
        orchestrator

SYNOPSIS
    gcloud beta compute os-config policy-orchestrators create
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        --policy-type=POLICY_TYPE [--action=ACTION; default="upsert"] [--async]
        [--description=DESCRIPTION] [--include-folders=INCLUDE_FOLDERS]
        [--include-locations=INCLUDE_LOCATIONS]
        [--include-projects=INCLUDE_PROJECTS] [--policy-file=POLICY_FILE]
        [--policy-id=POLICY_ID] [--state=STATE; default="ACTIVE"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config policy-orchestrators delete

```text
NAME
    gcloud beta compute os-config policy-orchestrators delete - delete a policy
        orchestrator

SYNOPSIS
    gcloud beta compute os-config policy-orchestrators delete
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config policy-orchestrators describe

```text
NAME
    gcloud beta compute os-config policy-orchestrators describe - describe a
        policy orchestrator

SYNOPSIS
    gcloud beta compute os-config policy-orchestrators describe
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config policy-orchestrators list

```text
NAME
    gcloud beta compute os-config policy-orchestrators list - list policy
        orchestrators

SYNOPSIS
    gcloud beta compute os-config policy-orchestrators list
        [--folder=FOLDER --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config policy-orchestrators update

```text
NAME
    gcloud beta compute os-config policy-orchestrators update - update a policy
        orchestrator

SYNOPSIS
    gcloud beta compute os-config policy-orchestrators update
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--action=ACTION] [--async] [--description=DESCRIPTION]
        [--policy-file=POLICY_FILE] [--policy-id=POLICY_ID] [--state=STATE]
        [--clear-folders | --include-folders=INCLUDE_FOLDERS]
        [--clear-locations | --include-locations=INCLUDE_LOCATIONS]
        [--clear-projects | --include-projects=INCLUDE_PROJECTS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config policy-orchestrators create

```text
NAME
    gcloud alpha compute os-config policy-orchestrators create - create a
        policy orchestrator

SYNOPSIS
    gcloud alpha compute os-config policy-orchestrators create
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        --policy-type=POLICY_TYPE [--action=ACTION; default="upsert"] [--async]
        [--description=DESCRIPTION] [--include-folders=INCLUDE_FOLDERS]
        [--include-locations=INCLUDE_LOCATIONS]
        [--include-projects=INCLUDE_PROJECTS] [--policy-file=POLICY_FILE]
        [--policy-id=POLICY_ID] [--state=STATE; default="ACTIVE"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config policy-orchestrators delete

```text
NAME
    gcloud alpha compute os-config policy-orchestrators delete - delete a
        policy orchestrator

SYNOPSIS
    gcloud alpha compute os-config policy-orchestrators delete
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config policy-orchestrators describe

```text
NAME
    gcloud alpha compute os-config policy-orchestrators describe - describe a
        policy orchestrator

SYNOPSIS
    gcloud alpha compute os-config policy-orchestrators describe
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config policy-orchestrators list

```text
NAME
    gcloud alpha compute os-config policy-orchestrators list - list policy
        orchestrators

SYNOPSIS
    gcloud alpha compute os-config policy-orchestrators list
        [--folder=FOLDER --organization=ORGANIZATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute os-config policy-orchestrators update

```text
NAME
    gcloud alpha compute os-config policy-orchestrators update - update a
        policy orchestrator

SYNOPSIS
    gcloud alpha compute os-config policy-orchestrators update
        (POLICY_ORCHESTRATOR : --folder=FOLDER --organization=ORGANIZATION)
        [--action=ACTION] [--async] [--description=DESCRIPTION]
        [--policy-file=POLICY_FILE] [--policy-id=POLICY_ID] [--state=STATE]
        [--clear-folders | --include-folders=INCLUDE_FOLDERS]
        [--clear-locations | --include-locations=INCLUDE_LOCATIONS]
        [--clear-projects | --include-projects=INCLUDE_PROJECTS]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute os-config policy-orchestrators create` | `POLICY_ORCHESTRATOR` | POSITIONAL ARGUMENTS | ID of the policy\_orchestrator or fully qualified identifier for the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators create` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators create` | `--policy-type=POLICY_TYPE` | REQUIRED FLAGS | Type of policy to use for the policy orchestrator, specified as a string enum. |
| `gcloud compute os-config policy-orchestrators create` | `--action=ACTION` | OPTIONAL FLAGS | Action to be taken on policy. Default: "upsert". |
| `gcloud compute os-config policy-orchestrators create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config policy-orchestrators create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the policy orchestrator. |
| `gcloud compute os-config policy-orchestrators create` | `--include-folders=INCLUDE_FOLDERS` | OPTIONAL FLAGS | Applies policy to selected folders. |
| `gcloud compute os-config policy-orchestrators create` | `--include-locations=INCLUDE_LOCATIONS` | OPTIONAL FLAGS | Comma-separated list of Google Cloud locations (such as zones, for example, us-central1-a,us-east4-b) where the policy orchestrator applies the policy. |
| `gcloud compute os-config policy-orchestrators create` | `--include-projects=INCLUDE_PROJECTS` | OPTIONAL FLAGS | Applies policy to selected projects. |
| `gcloud compute os-config policy-orchestrators create` | `--policy-file=POLICY_FILE` | OPTIONAL FLAGS | Absolute path to the OS policy assignment file on your local client. |
| `gcloud compute os-config policy-orchestrators create` | `--policy-id=POLICY_ID` | OPTIONAL FLAGS | Unique identifier of the orchestrated OS policy assignment resource (for example, nginx-baseline-8). |
| `gcloud compute os-config policy-orchestrators create` | `--state=STATE` | OPTIONAL FLAGS | State of the policy orchestrator. Default: "ACTIVE". |
| `gcloud compute os-config policy-orchestrators delete` | `POLICY_ORCHESTRATOR` | POSITIONAL ARGUMENTS | ID of the policy\_orchestrator or fully qualified identifier for the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators delete` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config policy-orchestrators describe` | `POLICY_ORCHESTRATOR` | POSITIONAL ARGUMENTS | ID of the policy\_orchestrator or fully qualified identifier for the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators list` | `--folder=FOLDER` | FLAGS | ID of the project\_folder\_organization or fully qualified identifier for the project\_folder\_organization. |
| `gcloud compute os-config policy-orchestrators list` | `--organization=ORGANIZATION` | FLAGS | ID of the project\_folder\_organization or fully qualified identifier for the project\_folder\_organization. |
| `gcloud compute os-config policy-orchestrators list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute os-config policy-orchestrators list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute os-config policy-orchestrators list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute os-config policy-orchestrators list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute os-config policy-orchestrators list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute os-config policy-orchestrators update` | `POLICY_ORCHESTRATOR` | POSITIONAL ARGUMENTS | ID of the policy\_orchestrator or fully qualified identifier for the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators update` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | Folder of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization of the policy\_orchestrator. |
| `gcloud compute os-config policy-orchestrators update` | `--action=ACTION` | FLAGS | Action to be taken on policy. |
| `gcloud compute os-config policy-orchestrators update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config policy-orchestrators update` | `--description=DESCRIPTION` | FLAGS | Description of the policy orchestrator. |
| `gcloud compute os-config policy-orchestrators update` | `--policy-file=POLICY_FILE` | FLAGS | Absolute path to the OS policy assignment file on your local client. |
| `gcloud compute os-config policy-orchestrators update` | `--policy-id=POLICY_ID` | FLAGS | Unique name of the OS policy assignment that the update targets, specified as a string ID (for example, baseline-policy). |
| `gcloud compute os-config policy-orchestrators update` | `--state=STATE` | FLAGS | State of the policy orchestrator. |
| `gcloud compute os-config policy-orchestrators update` | `--clear-folders` | FLAGS | If set, clears all included folders from the policy orchestrator selectors and removes folder-based targeting restrictions. |
| `gcloud compute os-config policy-orchestrators update` | `--include-folders=INCLUDE_FOLDERS` | FLAGS | Comma-separated list of numeric Google Cloud folder IDs to which the policy orchestrator applies (for example, 123456,789012). |
| `gcloud compute os-config policy-orchestrators update` | `--clear-locations` | FLAGS | If set, clears all included locations from the policy orchestrator selectors and removes location-based targeting restrictions. |
| `gcloud compute os-config policy-orchestrators update` | `--include-locations=INCLUDE_LOCATIONS` | FLAGS | Comma-separated list of Google Cloud locations to which the policy orchestrator applies (for example, us-central1-a,us-west1-b). |
| `gcloud compute os-config policy-orchestrators update` | `--clear-projects` | FLAGS | If set, clears all included projects from the policy orchestrator selectors and removes project-based targeting restrictions. |
| `gcloud compute os-config policy-orchestrators update` | `--include-projects=INCLUDE_PROJECTS` | FLAGS | Comma-separated list of Google Cloud project numbers to which the policy orchestrator applies (for example, 123456789012,987654321098). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same ID and scope as the change: the `delete` and `update` examples use `--folder=FOLDER_ID`, so check with `--folder=FOLDER_ID` instead of `--project`. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (placeholders for existing resources): the `create`, `delete` and `update` examples in `gcloud help` name an existing folder (`123456`) and policy orchestrator (`my-orchestrator`) that change resources when run; the Adapted examples here use the placeholders `FOLDER_ID` and `POLICY_ORCHESTRATOR_ID` (also in the description sentence), so replace them with your own IDs before running; the rest of the command is as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/policy-orchestrators (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
