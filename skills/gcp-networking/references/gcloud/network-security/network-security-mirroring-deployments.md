---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/mirroring-deployments
---

# gcloud network-security mirroring-deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security mirroring-deployments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FORWARDING_RULE_ID`, `MIRRORING_DEPLOYMENT_GROUP_ID`); the example starts on its own line instead of after "run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployments create - create a Mirroring
        Deployment

SYNOPSIS
    gcloud network-security mirroring-deployments create
        (MIRRORING_DEPLOYMENT : --location=LOCATION)
        (--forwarding-rule=FORWARDING_RULE
          : --forwarding-rule-location=FORWARDING_RULE_LOCATION)
        (--mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP
          : --mirroring-deployment-group-location=MIRRORING_DEPLOYMENT_GROUP_LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a mirroring deployment. Successful creation of a deployment results
    in a deployment in ACTIVE state. Check the progress of deployment creation
    by using gcloud network-security mirroring-deployments list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To create a mirroring deployment called my-deployment, in project ID
    PROJECT_ID and zone us-central1-a, run:

        $ gcloud network-security mirroring-deployments create \
            my-deployment --project=PROJECT_ID --location=us-central1-a \
            --deployment-group-location=global \
            --forwarding-rule=FORWARDING_RULE_ID \
            --forwarding-rule-location=us-central1 \
            --mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP_ID

    OR

        $ gcloud network-security mirroring-deployments create \
            my-deployment --project=PROJECT_ID --location=us-central1-a \
            --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
            --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

    OR

        $ gcloud network-security mirroring-deployments create \
            projects/PROJECT_ID/locations/us-central1/mirroringDeployments/my-deployment \
            --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
            --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

    OR

        $ gcloud network-security mirroring-deployments create \
            projects/PROJECT_ID/locations/us-central1/mirroringDeployments/my-deployment \
            --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
            --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID \
            --description="my-description"

POSITIONAL ARGUMENTS
     Mirroring deployment resource - Mirroring Deployment. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT
          ID of the mirroring deployment or fully qualified identifier for the
          mirroring deployment.

          To set the deployment-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     ForwardingRule resource - Mirroring Deployment Forwarding Rule. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --forwarding-rule on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --forwarding-rule=FORWARDING_RULE
          ID of the forwardingRule or fully qualified identifier for the
          forwardingRule.

          To set the forwarding-rule-id attribute:
          + provide the argument --forwarding-rule on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --forwarding-rule-location=FORWARDING_RULE_LOCATION
          The Cloud region for the forwardingRule.

          To set the forwarding-rule-location attribute:
          + provide the argument --forwarding-rule on the command line with a
            fully specified name;
          + provide the argument --forwarding-rule-location on the command
            line.

     Mirroring deployment group resource - Mirroring Deployment Group. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --mirroring-deployment-group on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP
          ID of the mirroring deployment group or fully qualified identifier
          for the mirroring deployment group.

          To set the id attribute:
          + provide the argument --mirroring-deployment-group on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mirroring-deployment-group-location=MIRRORING_DEPLOYMENT_GROUP_LOCATION
          Location of the mirroring deployment group.

          To set the location attribute:
          + provide the argument --mirroring-deployment-group on the command
            line with a fully specified name;
          + provide the argument --mirroring-deployment-group-location on the
            command line;
          + provide the argument
            networksecurity.projects.locations.mirroringDeployments on the
            command line with a fully specified name.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the mirroring deployment

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-wait=MAX_WAIT; default="20m"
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

        $ gcloud alpha network-security mirroring-deployments create

        $ gcloud beta network-security mirroring-deployments create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud network-security mirroring-deployments create my-deployment \
    --project=PROJECT_ID \
    --location=us-central1-a \
    --mirroring-deployment-group-location=global \
    --forwarding-rule=FORWARDING_RULE_ID \
    --forwarding-rule-location=us-central1 \
    --mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP_ID

gcloud network-security mirroring-deployments create my-deployment \
    --project=PROJECT_ID \
    --location=us-central1-a \
    --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
    --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

gcloud network-security mirroring-deployments create projects/PROJECT_ID/locations/us-central1-a/mirroringDeployments/my-deployment \
    --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
    --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID

gcloud network-security mirroring-deployments create projects/PROJECT_ID/locations/us-central1-a/mirroringDeployments/my-deployment \
    --forwarding-rule=projects/PROJECT_ID/regions/us-central1/forwardingRules/FORWARDING_RULE_ID \
    --mirroring-deployment-group=projects/PROJECT_ID/locations/global/mirroringDeploymentGroups/MIRRORING_DEPLOYMENT_GROUP_ID \
    --description="my-description"
```

### gcloud network-security mirroring-deployments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`MIRRORING_DEPLOYMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployments delete - delete a Mirroring
        Deployment

SYNOPSIS
    gcloud network-security mirroring-deployments delete
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a mirroring deployment. Check the progress of deployment deletion by
    using gcloud network-security mirroring-deployments list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To delete a mirroring deployment called MIRRORING_DEPLOYMENT_ID in location
    us-central1, run:

        $ gcloud network-security mirroring-deployments delete \
            MIRRORING_DEPLOYMENT_ID --location=us-central1-a --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Mirroring deployment resource - Mirroring Deployment. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT
          ID of the mirroring deployment or fully qualified identifier for the
          mirroring deployment.

          To set the deployment-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --max-wait=MAX_WAIT; default="20m"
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

        $ gcloud alpha network-security mirroring-deployments delete

        $ gcloud beta network-security mirroring-deployments delete
```

### gcloud network-security mirroring-deployments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`MIRRORING_DEPLOYMENT_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployments describe - describe a
        Mirroring Deployment

SYNOPSIS
    gcloud network-security mirroring-deployments describe
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a mirroring deployment.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To get a description of a mirroring deployment called MIRRORING_DEPLOYMENT_ID in zone
    us-central1-a, run:

        $ gcloud network-security mirroring-deployments describe \
            MIRRORING_DEPLOYMENT_ID --location=us-central1-a --project=PROJECT_ID

    OR

        $ gcloud network-security mirroring-deployments describe \
            projects/PROJECT_ID/locations/us-central1-a/mirroringDeployments/MIRRORING_DEPLOYMENT_ID

POSITIONAL ARGUMENTS
     Mirroring deployment resource - Mirroring Deployment. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT
          ID of the mirroring deployment or fully qualified identifier for the
          mirroring deployment.

          To set the deployment-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployments describe

        $ gcloud beta network-security mirroring-deployments describe
```

### gcloud network-security mirroring-deployments list

```text
NAME
    gcloud network-security mirroring-deployments list - list Mirroring
        Deployments

SYNOPSIS
    gcloud network-security mirroring-deployments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List mirroring deployments.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To list mirroring deployments in project my-project and zone us-central1-a,
    run:

        $ gcloud network-security mirroring-deployments list \
            --project=my-project --location=us-central1-a

    To list mirroring deployments from all zones, run:

        $ gcloud network-security mirroring-deployments list \
            --project=my-project --location=-

FLAGS
     Location resource - Zone of the deployment This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Location of the Mirroring Deployment. Defaults to a wildcard with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Location of the Mirroring Deployment. Defaults to a wildcard.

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

        $ gcloud alpha network-security mirroring-deployments list

        $ gcloud beta network-security mirroring-deployments list
```

### gcloud network-security mirroring-deployments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resource with a placeholder (`MIRRORING_DEPLOYMENT_ID`), also in its description; the `--clear-labels` example in the flag descriptions that `gcloud help` writes on one line with the command adds the arguments that the SYNOPSIS requires (`MIRRORING_DEPLOYMENT_ID --location=LOCATION`); the other `--clear-labels` example is left verbatim (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security mirroring-deployments update - update a Mirroring
        Deployment

SYNOPSIS
    gcloud network-security mirroring-deployments update
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a mirroring deployment. Check the progress of deployment update by
    using gcloud network-security mirroring-deployments list.

    For examples refer to the EXAMPLES section below.

EXAMPLES
    To update labels k1 and k2, run:

        $ gcloud network-security mirroring-deployments update \
            MIRRORING_DEPLOYMENT_ID --project=PROJECT_ID --location=us-central1-a \
            --update-labels=k1=v1,k2=v2

    To remove labels k3 and k4, run:

        $ gcloud network-security mirroring-deployments update \
            MIRRORING_DEPLOYMENT_ID --project=PROJECT_ID --location=us-central1-a \
            --remove-labels=k3,k4

    To clear all labels from the mirroring deployment, run:

        $ gcloud network-security mirroring-deployments update \
            MIRRORING_DEPLOYMENT_ID --project=PROJECT_ID --location=us-central1-a \
            --clear-labels

    To update description to 'new description', run:

        $ gcloud network-security mirroring-deployments update \
            MIRRORING_DEPLOYMENT_ID --project=PROJECT_ID --location=us-central1-a \
            --description="new description"

POSITIONAL ARGUMENTS
     Mirroring deployment resource - Mirroring Deployment. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument MIRRORING_DEPLOYMENT on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MIRRORING_DEPLOYMENT
          ID of the mirroring deployment or fully qualified identifier for the
          mirroring deployment.

          To set the deployment-id attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the mirroring deployment.

          To set the location attribute:
          + provide the argument MIRRORING_DEPLOYMENT on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description of the mirroring deployment

     --max-wait=MAX_WAIT; default="20m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-security mirroring-deployments update MIRRORING_DEPLOYMENT_ID --location=LOCATION --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-security mirroring-deployments update \
                --clear-labels --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security mirroring-deployments update

        $ gcloud beta network-security mirroring-deployments update
```

### gcloud beta network-security mirroring-deployments create

```text
NAME
    gcloud beta network-security mirroring-deployments create - create a
        Mirroring Deployment

SYNOPSIS
    gcloud beta network-security mirroring-deployments create
        (MIRRORING_DEPLOYMENT : --location=LOCATION)
        (--forwarding-rule=FORWARDING_RULE
          : --forwarding-rule-location=FORWARDING_RULE_LOCATION)
        (--mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP
          : --mirroring-deployment-group-location=MIRRORING_DEPLOYMENT_GROUP_LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployments delete

```text
NAME
    gcloud beta network-security mirroring-deployments delete - delete a
        Mirroring Deployment

SYNOPSIS
    gcloud beta network-security mirroring-deployments delete
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployments describe

```text
NAME
    gcloud beta network-security mirroring-deployments describe - describe a
        Mirroring Deployment

SYNOPSIS
    gcloud beta network-security mirroring-deployments describe
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployments list

```text
NAME
    gcloud beta network-security mirroring-deployments list - list Mirroring
        Deployments

SYNOPSIS
    gcloud beta network-security mirroring-deployments list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security mirroring-deployments update

```text
NAME
    gcloud beta network-security mirroring-deployments update - update a
        Mirroring Deployment

SYNOPSIS
    gcloud beta network-security mirroring-deployments update
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployments create

```text
NAME
    gcloud alpha network-security mirroring-deployments create - create a
        Mirroring Deployment

SYNOPSIS
    gcloud alpha network-security mirroring-deployments create
        (MIRRORING_DEPLOYMENT : --location=LOCATION)
        (--forwarding-rule=FORWARDING_RULE
          : --forwarding-rule-location=FORWARDING_RULE_LOCATION)
        (--mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP
          : --mirroring-deployment-group-location=MIRRORING_DEPLOYMENT_GROUP_LOCATION)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployments delete

```text
NAME
    gcloud alpha network-security mirroring-deployments delete - delete a
        Mirroring Deployment

SYNOPSIS
    gcloud alpha network-security mirroring-deployments delete
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--max-wait=MAX_WAIT; default="20m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployments describe

```text
NAME
    gcloud alpha network-security mirroring-deployments describe - describe a
        Mirroring Deployment

SYNOPSIS
    gcloud alpha network-security mirroring-deployments describe
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployments list

```text
NAME
    gcloud alpha network-security mirroring-deployments list - list Mirroring
        Deployments

SYNOPSIS
    gcloud alpha network-security mirroring-deployments list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security mirroring-deployments update

```text
NAME
    gcloud alpha network-security mirroring-deployments update - update a
        Mirroring Deployment

SYNOPSIS
    gcloud alpha network-security mirroring-deployments update
        (MIRRORING_DEPLOYMENT : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--max-wait=MAX_WAIT; default="20m"]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security mirroring-deployments create` | `MIRRORING_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the mirroring deployment or fully qualified identifier for the mirroring deployment. |
| `gcloud network-security mirroring-deployments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment. |
| `gcloud network-security mirroring-deployments create` | `--forwarding-rule=FORWARDING_RULE` | REQUIRED FLAGS | ID of the forwardingRule or fully qualified identifier for the forwardingRule. |
| `gcloud network-security mirroring-deployments create` | `--forwarding-rule-location=FORWARDING_RULE_LOCATION` | REQUIRED FLAGS | The Cloud region for the forwardingRule. |
| `gcloud network-security mirroring-deployments create` | `--mirroring-deployment-group=MIRRORING_DEPLOYMENT_GROUP` | REQUIRED FLAGS | ID of the mirroring deployment group or fully qualified identifier for the mirroring deployment group. |
| `gcloud network-security mirroring-deployments create` | `--mirroring-deployment-group-location=MIRRORING_DEPLOYMENT_GROUP_LOCATION` | REQUIRED FLAGS | Location of the mirroring deployment group. |
| `gcloud network-security mirroring-deployments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the mirroring deployment |
| `gcloud network-security mirroring-deployments create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-security mirroring-deployments create` | `--max-wait=MAX_WAIT` | OPTIONAL FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployments delete` | `MIRRORING_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the mirroring deployment or fully qualified identifier for the mirroring deployment. |
| `gcloud network-security mirroring-deployments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment. |
| `gcloud network-security mirroring-deployments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployments delete` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployments describe` | `MIRRORING_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the mirroring deployment or fully qualified identifier for the mirroring deployment. |
| `gcloud network-security mirroring-deployments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment. |
| `gcloud network-security mirroring-deployments list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security mirroring-deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security mirroring-deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security mirroring-deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security mirroring-deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security mirroring-deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security mirroring-deployments update` | `MIRRORING_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the mirroring deployment or fully qualified identifier for the mirroring deployment. |
| `gcloud network-security mirroring-deployments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the mirroring deployment. |
| `gcloud network-security mirroring-deployments update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security mirroring-deployments update` | `--description=DESCRIPTION` | FLAGS | Description of the mirroring deployment |
| `gcloud network-security mirroring-deployments update` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "20m". |
| `gcloud network-security mirroring-deployments update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-security mirroring-deployments update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-security mirroring-deployments update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MIRRORING_DEPLOYMENT_ID`, `FORWARDING_RULE_ID`, `MIRRORING_DEPLOYMENT_GROUP_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud network-security mirroring-deployments update` (added: `MIRRORING_DEPLOYMENT_ID --location=LOCATION`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); this page adds them to the examples that `gcloud help` writes on one line with the command, as the SYNOPSIS placeholders. Replace them with your values. The other `--clear-labels` examples (one in `gcloud network-security mirroring-deployments update`) are left verbatim and also omit them; add the same arguments when you run one.
- Corrected from the official docs: the help puts the `gcloud network-security mirroring-deployments create` example on the same line as the sentence before it ("... run:        $ gcloud network-security mirroring-deployments create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` examples that give the deployment as a full resource name use `projects/my-project/locations/us-central1/...`, a region, but deployments are zonal: the other `create` examples on this page pass `--location=us-central1-a` ("in project my-project and zone us-central1-a"), and the `list` command describes its location as "Zone of the deployment"; the runnable form uses `locations/us-central1-a`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the first `create` example passes `--deployment-group-location=global`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --deployment-group-location=global (did you mean '--mirroring-deployment-group-location'?)"); the runnable form uses `--mirroring-deployment-group-location`, the flag in the SYNOPSIS.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the first `create` example puts `$ gcloud` on the same line as `run:`; the runnable form starts the command on its own line.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/mirroring-deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
