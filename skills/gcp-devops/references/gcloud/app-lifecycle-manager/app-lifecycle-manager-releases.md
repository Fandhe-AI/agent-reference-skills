---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/releases
---

# gcloud app-lifecycle-manager releases

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app-lifecycle-manager releases create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`UNIT_KIND_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager releases create - create a release

SYNOPSIS
    gcloud app-lifecycle-manager releases create RELEASE
        --blueprint-package=BLUEPRINT_PACKAGE --unit-kind=UNIT_KIND
        [--input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]] [--labels=[LABELS,...]]
        [--location=LOCATION]
        [--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an App Lifecycle Manager release.

    A release is a new version to be propagated and deployed to units. It
    includes a pointer to a blueprint, which is an Open Container Initiative
    (OCI) image stored in Artifact Registry or another OCI registry.

EXAMPLES
    To create a release named my-release for the unit kind UNIT_KIND_ID in
    location us-central1 from a blueprint in Artifact Registry, run:

        $ gcloud app-lifecycle-manager releases create my-release \
            --location=us-central1 --unit-kind=UNIT_KIND_ID \
            --blueprint-package=us-central1-docker.pkg.dev/my-project/my-repo/my-blueprint:v2 \
            --project=PROJECT_ID

    To create a release named my-release that units can upgrade to only from
    the release my-old-release, with a default value for the input variable
    instance_name and the label env=prod, run:

        $ gcloud app-lifecycle-manager releases create my-release \
            --location=us-central1 --unit-kind=UNIT_KIND_ID \
            --blueprint-package=us-central1-docker.pkg.dev/my-project/my-repo/my-blueprint:v2 --upgradeable-from-releases=my-old-release \
            --input-variable-defaults=variable=instance_name,value=VALUE,type=string --labels=env=prod \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Release resource - Release to create. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument release on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument release on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument release on the command line.

REQUIRED FLAGS
     Blueprint of the release. Blueprints are OCI images that contain all the
     artifacts needed to provision a unit. Metadata, such as the type of
     actuation engine (for example, Terraform) and the version, comes from the
     image manifest. If the hostname is omitted, the regional path to Artifact
     Registry (for example, us-east1-docker.pkg.dev) is assumed.

     This must be specified.

       --blueprint-package=BLUEPRINT_PACKAGE
          URI of the blueprint used by the unit. The blueprint package cannot
          be changed after the release is created.

     UnitKind resource - Unit kind that this release corresponds to. The unit
     kind is required and cannot be changed after the release is created. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --unit-kind on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --unit-kind on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --unit-kind=UNIT_KIND
          ID of the unitKind or fully qualified identifier for the unitKind.

          To set the unit-kind attribute:
          + provide the argument --unit-kind on the command line.

OPTIONAL FLAGS
     --input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]
        Mapping of input variables to default values. A maximum of 100 input
        variables can be specified.

         type
            Name of a supported variable type. Supported types are string, int,
            bool, struct, and list.

         value
            String-encoded value for the variable. Values of type struct or
            list must be JSON-encoded strings.

         variable
            Required, Name of the variable from the actuation configuration.

        Shorthand Example:

            --input-variable-defaults=type=string,value=string,variable=string --input-variable-defaults=type=string,value=string,variable=string

        JSON Example:

            --input-variable-defaults='[{"type": "string", "value": "string", "variable": "string"}]'

        File Example:

            --input-variable-defaults=path_to_file.(yaml|json)

     --labels=[LABELS,...]
        Labels on the resource, which can be used for categorization, similar
        to Kubernetes resource labels.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [release, unit-kind], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     --upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]
        Releases from which a unit can be upgraded to this release. If empty,
        no constraints are applied. If provided, unit upgrade requests to this
        release check and enforce this constraint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager releases create
```

### gcloud app-lifecycle-manager releases delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RELEASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager releases delete - delete a release

SYNOPSIS
    gcloud app-lifecycle-manager releases delete
        (RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an App Lifecycle Manager release.

    The command prompts for confirmation before the release is deleted.

EXAMPLES
    To delete the release named RELEASE_ID in location us-central1, run:

        $ gcloud app-lifecycle-manager releases delete RELEASE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

    To delete the release named RELEASE_ID in location us-central1 without a
    confirmation prompt, run:

        $ gcloud app-lifecycle-manager releases delete RELEASE_ID \
            --location=us-central1 --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Release resource - Release to delete. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument release on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument release on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument release on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager releases delete
```

### gcloud app-lifecycle-manager releases describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RELEASE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager releases describe - describe a release

SYNOPSIS
    gcloud app-lifecycle-manager releases describe
        (RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display the details of an App Lifecycle Manager release.

EXAMPLES
    To describe the release named RELEASE_ID in location us-central1, run:

        $ gcloud app-lifecycle-manager releases describe RELEASE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

    To display only the unit kind and blueprint of the release named RELEASE_ID
    in location us-central1, run:

        $ gcloud app-lifecycle-manager releases describe RELEASE_ID \
            --location=us-central1 --format="yaml(unitKind,blueprint)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Release resource - Release to describe. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument release on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument release on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument release on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager releases describe
```

### gcloud app-lifecycle-manager releases list

```text
NAME
    gcloud app-lifecycle-manager releases list - list releases

SYNOPSIS
    gcloud app-lifecycle-manager releases list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List App Lifecycle Manager releases.

    If --location is not specified, releases in all locations are listed.

EXAMPLES
    To list all releases in location us-central1, run:

        $ gcloud app-lifecycle-manager releases list --location=us-central1

    To list only the names of releases with the label env=prod in all
    locations, run:

        $ gcloud app-lifecycle-manager releases list \
            --filter="labels.env=prod" --format="value(name)"

FLAGS
     Location resource - Location of the releases to list. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * if left empty, will use the wildcard '-' to list all locations with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * if left empty, will use the wildcard '-' to list all locations.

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
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager releases list
```

### gcloud app-lifecycle-manager releases update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RELEASE_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-lifecycle-manager releases update - update a release

SYNOPSIS
    gcloud app-lifecycle-manager releases update
        (RELEASE : --location=LOCATION)
        [--input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-input-variable-defaults
          | --remove-input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]
          | --add-upgradeable-from-releases=[ADD_UPGRADEABLE_FROM_RELEASES,...]
          --clear-upgradeable-from-releases
          | --remove-upgradeable-from-releases=[REMOVE_UPGRADEABLE_FROM_RELEASES,
          ...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an App Lifecycle Manager release.

EXAMPLES
    To add or update the label env=prod on the release named RELEASE_ID in
    location us-central1, run:

        $ gcloud app-lifecycle-manager releases update RELEASE_ID \
            --location=us-central1 --update-labels=env=prod \
            --project=PROJECT_ID

    To add the release my-old-release to the releases from which units can be
    upgraded to the release named RELEASE_ID, and to add a default value for
    the input variable instance_name, run:

        $ gcloud app-lifecycle-manager releases update RELEASE_ID \
            --location=us-central1 \
            --add-upgradeable-from-releases=my-old-release \
            --add-input-variable-defaults=variable=instance_name,value=VALUE,type=string \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Release resource - Release to update. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument release on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RELEASE
          ID of the release or fully qualified identifier for the release.

          To set the release attribute:
          + provide the argument release on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID

          To set the location attribute:
          + provide the argument release on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     Update input_variable_defaults.

     At most one of these can be specified:

       --input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]
          Set input_variable_defaults to new value. Mapping of input variables
          to default values. A maximum of 100 input variables can be specified.

           type
              Name of a supported variable type. Supported types are string,
              int, bool, struct, and list.

           value
              String-encoded value for the variable. Values of type struct or
              list must be JSON-encoded strings.

           variable
              Name of the variable from the actuation configuration.

          Shorthand Example:

              --input-variable-defaults=type=string,value=string,variable=string --input-variable-defaults=type=string,value=string,variable=string

          JSON Example:

              --input-variable-defaults='[{"type": "string", "value": "string", "variable": "string"}]'

          File Example:

              --input-variable-defaults=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]
            Add new value to input_variable_defaults list. Mapping of input
            variables to default values. A maximum of 100 input variables can
            be specified.

             type
                Name of a supported variable type. Supported types are string,
                int, bool, struct, and list.

             value
                String-encoded value for the variable. Values of type struct or
                list must be JSON-encoded strings.

             variable
                Name of the variable from the actuation configuration.

            Shorthand Example:

                --add-input-variable-defaults=type=string,value=string,variable=string --add-input-variable-defaults=type=string,value=string,variable=string

            JSON Example:

                --add-input-variable-defaults='[{"type": "string", "value": "string", "variable": "string"}]'

            File Example:

                --add-input-variable-defaults=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-input-variable-defaults
              Clear input_variable_defaults value and set to empty list.

           --remove-input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]
              Remove existing value from input_variable_defaults list. Mapping
              of input variables to default values. A maximum of 100 input
              variables can be specified.

               type
                  Name of a supported variable type. Supported types are
                  string, int, bool, struct, and list.

               value
                  String-encoded value for the variable. Values of type struct
                  or list must be JSON-encoded strings.

               variable
                  Name of the variable from the actuation configuration.

              Shorthand Example:

                  --remove-input-variable-defaults=type=string,value=string,variable=string --remove-input-variable-defaults=type=string,value=string,variable=string

              JSON Example:

                  --remove-input-variable-defaults='[{"type": "string", "value": "string", "variable": "string"}]'

              File Example:

                  --remove-input-variable-defaults=path_to_file.(yaml|json)

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels on the resource, which can be used
          for categorization, similar to Kubernetes resource labels.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels on the resource,
            which can be used for categorization, similar to Kubernetes
            resource labels.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

     Update upgradeable_from_releases.

     At most one of these can be specified:

       --upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]
          Set upgradeable_from_releases to new value.

       Or at least one of these can be specified:

         --add-upgradeable-from-releases=[ADD_UPGRADEABLE_FROM_RELEASES,...]
            Add new value to upgradeable_from_releases list.

         At most one of these can be specified:

           --clear-upgradeable-from-releases
              Clear upgradeable_from_releases value and set to empty list.

           --remove-upgradeable-from-releases=[REMOVE_UPGRADEABLE_FROM_RELEASES,...]
              Remove existing value from upgradeable_from_releases list.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the saasservicemgmt/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/app-lifecycle-manager

NOTES
    This variant is also available:

        $ gcloud beta app-lifecycle-manager releases update
```

### gcloud beta app-lifecycle-manager releases create

```text
NAME
    gcloud beta app-lifecycle-manager releases create - create a release

SYNOPSIS
    gcloud beta app-lifecycle-manager releases create RELEASE
        --blueprint-package=BLUEPRINT_PACKAGE --unit-kind=UNIT_KIND
        [--input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]] [--labels=[LABELS,...]]
        [--location=LOCATION]
        [--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager releases delete

```text
NAME
    gcloud beta app-lifecycle-manager releases delete - delete a release

SYNOPSIS
    gcloud beta app-lifecycle-manager releases delete
        (RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager releases describe

```text
NAME
    gcloud beta app-lifecycle-manager releases describe - describe a release

SYNOPSIS
    gcloud beta app-lifecycle-manager releases describe
        (RELEASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager releases list

```text
NAME
    gcloud beta app-lifecycle-manager releases list - list releases

SYNOPSIS
    gcloud beta app-lifecycle-manager releases list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-lifecycle-manager releases update

```text
NAME
    gcloud beta app-lifecycle-manager releases update - update a release

SYNOPSIS
    gcloud beta app-lifecycle-manager releases update
        (RELEASE : --location=LOCATION)
        [--input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]
          | --add-input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE] --clear-input-variable-defaults
          | --remove-input-variable-defaults=[type=TYPE],
          [value=VALUE],[variable=VARIABLE]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]
          | --add-upgradeable-from-releases=[ADD_UPGRADEABLE_FROM_RELEASES,...]
          --clear-upgradeable-from-releases
          | --remove-upgradeable-from-releases=[REMOVE_UPGRADEABLE_FROM_RELEASES,
          ...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app-lifecycle-manager releases create` | `RELEASE` | POSITIONAL ARGUMENTS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager releases create` | `--blueprint-package=BLUEPRINT_PACKAGE` | REQUIRED FLAGS | URI of the blueprint used by the unit. |
| `gcloud app-lifecycle-manager releases create` | `--unit-kind=UNIT_KIND` | REQUIRED FLAGS | ID of the unitKind or fully qualified identifier for the unitKind. |
| `gcloud app-lifecycle-manager releases create` | `--input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | OPTIONAL FLAGS | Mapping of input variables to default values. |
| `gcloud app-lifecycle-manager releases create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels on the resource, which can be used for categorization, similar to Kubernetes resource labels. |
| `gcloud app-lifecycle-manager releases create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[release, unit-kind\], provides fallback value for resource location attribute. |
| `gcloud app-lifecycle-manager releases create` | `--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]` | OPTIONAL FLAGS | Releases from which a unit can be upgraded to this release. |
| `gcloud app-lifecycle-manager releases delete` | `RELEASE` | POSITIONAL ARGUMENTS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager releases delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager releases describe` | `RELEASE` | POSITIONAL ARGUMENTS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager releases describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager releases list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud app-lifecycle-manager releases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app-lifecycle-manager releases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app-lifecycle-manager releases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app-lifecycle-manager releases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app-lifecycle-manager releases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app-lifecycle-manager releases update` | `RELEASE` | POSITIONAL ARGUMENTS | ID of the release or fully qualified identifier for the release. |
| `gcloud app-lifecycle-manager releases update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud app-lifecycle-manager releases update` | `--input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Set input\_variable\_defaults to new value. |
| `gcloud app-lifecycle-manager releases update` | `--add-input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Add new value to input\_variable\_defaults list. |
| `gcloud app-lifecycle-manager releases update` | `--clear-input-variable-defaults` | FLAGS | Clear input\_variable\_defaults value and set to empty list. |
| `gcloud app-lifecycle-manager releases update` | `--remove-input-variable-defaults=[type=TYPE],[value=VALUE],[variable=VARIABLE]` | FLAGS | Remove existing value from input\_variable\_defaults list. |
| `gcloud app-lifecycle-manager releases update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud app-lifecycle-manager releases update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud app-lifecycle-manager releases update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud app-lifecycle-manager releases update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud app-lifecycle-manager releases update` | `--upgradeable-from-releases=[UPGRADEABLE_FROM_RELEASES,...]` | FLAGS | Set upgradeable\_from\_releases to new value. |
| `gcloud app-lifecycle-manager releases update` | `--add-upgradeable-from-releases=[ADD_UPGRADEABLE_FROM_RELEASES,...]` | FLAGS | Add new value to upgradeable\_from\_releases list. |
| `gcloud app-lifecycle-manager releases update` | `--clear-upgradeable-from-releases` | FLAGS | Clear upgradeable\_from\_releases value and set to empty list. |
| `gcloud app-lifecycle-manager releases update` | `--remove-upgradeable-from-releases=[REMOVE_UPGRADEABLE_FROM_RELEASES,...]` | FLAGS | Remove existing value from upgradeable\_from\_releases list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--add-input-variable-defaults=key=value,...` / `--input-variable-defaults=key=value,...` are written as placeholders (`RELEASE_ID`, `UNIT_KIND_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app-lifecycle-manager/releases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
