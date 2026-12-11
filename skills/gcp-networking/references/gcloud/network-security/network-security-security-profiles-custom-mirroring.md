---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/security-profiles/custom-mirroring
---

# gcloud network-security security-profiles custom-mirroring

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security security-profiles custom-mirroring create

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security security-profiles custom-mirroring create - create
        a new Custom Mirroring Profile

SYNOPSIS
    gcloud network-security security-profiles custom-mirroring create
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        (--mirroring-endpoint-group=MIRRORING_ENDPOINT_GROUP
          : --mirroring-endpoint-group-location=MIRRORING_ENDPOINT_GROUP_LOCATION --mirroring-endpoint-group-project=MIRRORING_ENDPOINT_GROUP_PROJECT)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Custom Mirroring Security Profile.

EXAMPLES
    To create a Custom Mirroring Security Profile named mirroring-profile
    linked to a Mirroring Endpoint Group (q.v.), run:

        $ gcloud network-security security-profiles custom-mirroring \
          create mirroring-profile --description="A Mirroring Profile" \
          --mirroring-endpoint-group=projects/my-project/locations/global/mirroringEndpointGroups/my-mep

POSITIONAL ARGUMENTS
     Security profile resource - Security Profile Name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument security_profile on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.securityProfiles,
        networksecurity.projects.locations.securityProfiles].

     This must be specified.

       SECURITY_PROFILE
          ID of the security_profile or fully qualified identifier for the
          security_profile.

          To set the security_profile attribute:
          + provide the argument security_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the security profile.

          To set the location attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization ID to which the changes should apply.

          To set the organization attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.securityProfiles].

REQUIRED FLAGS
     Mirroring endpoint group resource - Mirroring Endpoint Group. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --mirroring-endpoint-group=MIRRORING_ENDPOINT_GROUP
          ID of the mirroring endpoint group or fully qualified identifier for
          the mirroring endpoint group.

          To set the id attribute:
          + provide the argument --mirroring-endpoint-group on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mirroring-endpoint-group-location=MIRRORING_ENDPOINT_GROUP_LOCATION
          Location of the mirroring endpoint group.

          To set the location attribute:
          + provide the argument --mirroring-endpoint-group on the command
            line with a fully specified name;
          + provide the argument --mirroring-endpoint-group-location on the
            command line;
          + provide the argument --location on the command line;
          + provide the argument security_profile on the command line with a
            fully specified name.

       --mirroring-endpoint-group-project=MIRRORING_ENDPOINT_GROUP_PROJECT
          Project ID of the mirroring endpoint group.

          To set the project attribute:
          + provide the argument --mirroring-endpoint-group on the command
            line with a fully specified name;
          + provide the argument --mirroring-endpoint-group-project on the
            command line;
          + provide the argument --project on the command line;
          + set the property core/project;
          + provide the argument security_profile on the command line with a
            fully specified name.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is False.

     --description=DESCRIPTION
        Brief description of the security profile

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security security-profiles custom-mirroring \
            create

        $ gcloud beta network-security security-profiles custom-mirroring \
            create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud network-security security-profiles custom-mirroring create mirroring-profile \
    --organization=ORGANIZATION_ID \
    --location=global \
    --description="A Mirroring Profile" \
    --mirroring-endpoint-group=projects/PROJECT_ID/locations/global/mirroringEndpointGroups/MIRRORING_ENDPOINT_GROUP_ID
```

### gcloud network-security security-profiles custom-mirroring delete

```text
NAME
    gcloud network-security security-profiles custom-mirroring delete - delete
        a Custom Mirroring Profile

SYNOPSIS
    gcloud network-security security-profiles custom-mirroring delete
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified Security Profile.

EXAMPLES
    To delete a Security Profile called my-security-profile run:

        $ gcloud network-security security-profiles custom-mirroring \
          delete my-security-profile

POSITIONAL ARGUMENTS
     Security profile resource - Security Profile Name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument security_profile on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.securityProfiles,
        networksecurity.projects.locations.securityProfiles].

     This must be specified.

       SECURITY_PROFILE
          ID of the security_profile or fully qualified identifier for the
          security_profile.

          To set the security_profile attribute:
          + provide the argument security_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the security profile.

          To set the location attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization ID to which the changes should apply.

          To set the organization attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.securityProfiles].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is False.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security security-profiles custom-mirroring \
            delete

        $ gcloud beta network-security security-profiles custom-mirroring \
            delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security security-profiles custom-mirroring delete SECURITY_PROFILE_ID \
    --organization=ORGANIZATION_ID \
    --location=global
```

### gcloud network-security security-profiles custom-mirroring describe

```text
NAME
    gcloud network-security security-profiles custom-mirroring describe -
        describe a Custom Mirroring Profile

SYNOPSIS
    gcloud network-security security-profiles custom-mirroring describe
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of the Security Profile.

EXAMPLES
    To show details of a Security Profile named my-mirroring-sp run:

        $ gcloud network-security security-profiles custom-mirroring \
          describe my-mirroring-sp --organization=1234 --location=global

POSITIONAL ARGUMENTS
     Security profile resource - Security Profile Name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument security_profile on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.securityProfiles,
        networksecurity.projects.locations.securityProfiles].

     This must be specified.

       SECURITY_PROFILE
          ID of the security_profile or fully qualified identifier for the
          security_profile.

          To set the security_profile attribute:
          + provide the argument security_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the security profile.

          To set the location attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization ID to which the changes should apply.

          To set the organization attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.securityProfiles].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security security-profiles custom-mirroring \
            describe

        $ gcloud beta network-security security-profiles custom-mirroring \
            describe
```

### gcloud network-security security-profiles custom-mirroring list

```text
NAME
    gcloud network-security security-profiles custom-mirroring list - list
        Custom Mirroring Security Profiles

SYNOPSIS
    gcloud network-security security-profiles custom-mirroring list
        [--location=LOCATION : --organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Custom Mirroring Security Profiles.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To list Custom Mirroring security profiles in an organization, run:

        $ gcloud network-security security-profiles custom-mirroring list \
            --organization=12345 --location=global

FLAGS
     Location resource - Parent resource for the list operation. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project. This resource can be one of the
        following types: [networksecurity.organizations.locations,
        networksecurity.projects.locations].

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --organization=ORGANIZATION
        Organization ID of the location.

        To set the organization attribute:
        * provide the argument --location on the command line with a fully
          specified name;
        * provide the argument --organization on the command line. Must be
          specified for resource of type
          [networksecurity.organizations.locations].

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

        $ gcloud alpha network-security security-profiles custom-mirroring \
            list

        $ gcloud beta network-security security-profiles custom-mirroring \
            list
```

### gcloud network-security security-profiles custom-mirroring update

```text
NAME
    gcloud network-security security-profiles custom-mirroring update - updates
        a Custom Mirroring Profile

SYNOPSIS
    gcloud network-security security-profiles custom-mirroring update
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Custom Mirroring Security Profile.

    The supported fields for update are description and labels.

EXAMPLES
    To update the description of a Custom Mirroring Security Profile named
    mirroring-profile, run:

        $ gcloud network-security security-profiles custom-mirroring \
          update mirroring-profile --description="A new description" \
          --organization=1234567890 --location=global

    To change the labels of a Custom Mirroring Security Profile named
    mirroring-profile, run:

        $ gcloud network-security security-profiles custom-mirroring \
          update mirroring-profile \
          --update-labels=key1=value1,key2=value2 \
          --delete-labels=key3,key4 --organization=1234567890 \
          --location=glob

POSITIONAL ARGUMENTS
     Security profile resource - Security Profile Name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument security_profile on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.securityProfiles,
        networksecurity.projects.locations.securityProfiles].

     This must be specified.

       SECURITY_PROFILE
          ID of the security_profile or fully qualified identifier for the
          security_profile.

          To set the security_profile attribute:
          + provide the argument security_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the security profile.

          To set the location attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          Organization ID to which the changes should apply.

          To set the organization attribute:
          + provide the argument security_profile on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.securityProfiles].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is False.

     --description=DESCRIPTION
        Brief description of the security profile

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

              $ gcloud network-security security-profiles custom-mirroring \
                update --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-security security-profiles custom-mirroring \
                update --clear-labels --update-labels foo=bar,baz=qux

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

        $ gcloud alpha network-security security-profiles custom-mirroring \
            update

        $ gcloud beta network-security security-profiles custom-mirroring \
            update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-security security-profiles custom-mirroring update mirroring-profile \
    --update-labels=key1=value1,key2=value2 \
    --remove-labels=key3,key4 \
    --organization=ORGANIZATION_ID \
    --location=global
```

### gcloud beta network-security security-profiles custom-mirroring create

```text
NAME
    gcloud beta network-security security-profiles custom-mirroring create -
        create a new Custom Mirroring Profile

SYNOPSIS
    gcloud beta network-security security-profiles custom-mirroring create
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        (--mirroring-endpoint-group=MIRRORING_ENDPOINT_GROUP
          : --mirroring-endpoint-group-location=MIRRORING_ENDPOINT_GROUP_LOCATION --mirroring-endpoint-group-project=MIRRORING_ENDPOINT_GROUP_PROJECT)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security security-profiles custom-mirroring delete

```text
NAME
    gcloud beta network-security security-profiles custom-mirroring delete -
        delete a Custom Mirroring Profile

SYNOPSIS
    gcloud beta network-security security-profiles custom-mirroring delete
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security security-profiles custom-mirroring describe

```text
NAME
    gcloud beta network-security security-profiles custom-mirroring describe -
        describe a Custom Mirroring Profile

SYNOPSIS
    gcloud beta network-security security-profiles custom-mirroring describe
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security security-profiles custom-mirroring list

```text
NAME
    gcloud beta network-security security-profiles custom-mirroring list - list
        Custom Mirroring Security Profiles

SYNOPSIS
    gcloud beta network-security security-profiles custom-mirroring list
        [--location=LOCATION : --organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security security-profiles custom-mirroring update

```text
NAME
    gcloud beta network-security security-profiles custom-mirroring update -
        updates a Custom Mirroring Profile

SYNOPSIS
    gcloud beta network-security security-profiles custom-mirroring update
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles custom-mirroring create

```text
NAME
    gcloud alpha network-security security-profiles custom-mirroring create -
        create a new Custom Mirroring Profile

SYNOPSIS
    gcloud alpha network-security security-profiles custom-mirroring create
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        (--mirroring-endpoint-group=MIRRORING_ENDPOINT_GROUP
          : --mirroring-endpoint-group-location=MIRRORING_ENDPOINT_GROUP_LOCATION --mirroring-endpoint-group-project=MIRRORING_ENDPOINT_GROUP_PROJECT)
        [--async] [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--mirroring-deployment-groups=[MIRRORING_DEPLOYMENT_GROUPS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles custom-mirroring delete

```text
NAME
    gcloud alpha network-security security-profiles custom-mirroring delete -
        delete a Custom Mirroring Profile

SYNOPSIS
    gcloud alpha network-security security-profiles custom-mirroring delete
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles custom-mirroring describe

```text
NAME
    gcloud alpha network-security security-profiles custom-mirroring describe -
        describe a Custom Mirroring Profile

SYNOPSIS
    gcloud alpha network-security security-profiles custom-mirroring describe
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles custom-mirroring list

```text
NAME
    gcloud alpha network-security security-profiles custom-mirroring list -
        list Custom Mirroring Security Profiles

SYNOPSIS
    gcloud alpha network-security security-profiles custom-mirroring list
        [--location=LOCATION : --organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security security-profiles custom-mirroring update

```text
NAME
    gcloud alpha network-security security-profiles custom-mirroring update -
        updates a Custom Mirroring Profile

SYNOPSIS
    gcloud alpha network-security security-profiles custom-mirroring update
        (SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--add-mirroring-deployment-groups=[MIRRORING-DEPLOYMENT-GROUPS,...]
          | --clear-mirroring-deployment-groups
          | --remove-mirroring-deployment-groups=[MIRRORING-DEPLOYMENT-GROUPS,
          ...]] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security security-profiles custom-mirroring create` | `SECURITY_PROFILE` | POSITIONAL ARGUMENTS | ID of the security\_profile or fully qualified identifier for the security\_profile. |
| `gcloud network-security security-profiles custom-mirroring create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the security profile. |
| `gcloud network-security security-profiles custom-mirroring create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID to which the changes should apply. |
| `gcloud network-security security-profiles custom-mirroring create` | `--mirroring-endpoint-group=MIRRORING_ENDPOINT_GROUP` | REQUIRED FLAGS | ID of the mirroring endpoint group or fully qualified identifier for the mirroring endpoint group. |
| `gcloud network-security security-profiles custom-mirroring create` | `--mirroring-endpoint-group-location=MIRRORING_ENDPOINT_GROUP_LOCATION` | REQUIRED FLAGS | Location of the mirroring endpoint group. |
| `gcloud network-security security-profiles custom-mirroring create` | `--mirroring-endpoint-group-project=MIRRORING_ENDPOINT_GROUP_PROJECT` | REQUIRED FLAGS | Project ID of the mirroring endpoint group. |
| `gcloud network-security security-profiles custom-mirroring create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security security-profiles custom-mirroring create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Brief description of the security profile |
| `gcloud network-security security-profiles custom-mirroring create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-security security-profiles custom-mirroring delete` | `SECURITY_PROFILE` | POSITIONAL ARGUMENTS | ID of the security\_profile or fully qualified identifier for the security\_profile. |
| `gcloud network-security security-profiles custom-mirroring delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the security profile. |
| `gcloud network-security security-profiles custom-mirroring delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID to which the changes should apply. |
| `gcloud network-security security-profiles custom-mirroring delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security security-profiles custom-mirroring describe` | `SECURITY_PROFILE` | POSITIONAL ARGUMENTS | ID of the security\_profile or fully qualified identifier for the security\_profile. |
| `gcloud network-security security-profiles custom-mirroring describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the security profile. |
| `gcloud network-security security-profiles custom-mirroring describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID to which the changes should apply. |
| `gcloud network-security security-profiles custom-mirroring list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security security-profiles custom-mirroring list` | `--organization=ORGANIZATION` | FLAGS | Organization ID of the location. |
| `gcloud network-security security-profiles custom-mirroring list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security security-profiles custom-mirroring list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security security-profiles custom-mirroring list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security security-profiles custom-mirroring list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security security-profiles custom-mirroring list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-security security-profiles custom-mirroring update` | `SECURITY_PROFILE` | POSITIONAL ARGUMENTS | ID of the security\_profile or fully qualified identifier for the security\_profile. |
| `gcloud network-security security-profiles custom-mirroring update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the security profile. |
| `gcloud network-security security-profiles custom-mirroring update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID to which the changes should apply. |
| `gcloud network-security security-profiles custom-mirroring update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security security-profiles custom-mirroring update` | `--description=DESCRIPTION` | FLAGS | Brief description of the security profile |
| `gcloud network-security security-profiles custom-mirroring update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-security security-profiles custom-mirroring update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-security security-profiles custom-mirroring update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `create` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MIRRORING_ENDPOINT_GROUP_ID`, `ORGANIZATION_ID`, `SECURITY_PROFILE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the security profile name; the SYNOPSIS is `(SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)`, and gcloud 593.0.0 fails with "[security_profile] resource missing required data" because `--location` is set only by a fully specified name or the flag (and `--organization` only by a fully specified name or the flag); the runnable form adds `--organization=ORGANIZATION_ID --location=global`, the placeholder organization ID and the location of the other examples on this page.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the label `update` example passes `--delete-labels=key3,key4`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --delete-labels=key3,key4 (did you mean '--update-labels'?)"); the SYNOPSIS flag that removes labels is `--remove-labels`, which the runnable form uses.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the same example ends with `--location=glob`, while the other examples on this page use `--location=global`; the runnable form uses `--location=global`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/security-profiles/custom-mirroring (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
