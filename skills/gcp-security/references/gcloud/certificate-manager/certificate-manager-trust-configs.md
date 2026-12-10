---
source: https://docs.cloud.google.com/sdk/gcloud/reference/certificate-manager/trust-configs
---

# gcloud certificate-manager trust-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud certificate-manager trust-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION` (the help text gives `global` as its default), to make the location explicit; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs create - create TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs create
        (TRUST_CONFIG : --location=LOCATION)
        (--allowlisted-certificates=[ALLOWLISTED_CERTIFICATES,...]
          --trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]) [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a TrustConfig.

EXAMPLES
    To create a TrustConfig from PEM certificate files, run:

        $ gcloud certificate-manager trust-configs create my-trust-config \
            --description="my description" \
            --labels=my-key1=my-value1,my-key2=my-value2 \
            --trust-store=trust-anchors=ta.pem,intermediate-cas="ica1.pem;ica2.pem" \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     TrustConfig resource - Name of the TrustConfig to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

REQUIRED FLAGS
     At least one of these must be specified:

       --allowlisted-certificates=[ALLOWLISTED_CERTIFICATES,...]
          Allowlisted PEM-encoded certificates. Certificates should be provided
          in files. For multiple file names, separate them by a comma (',').
          One file can contain multiple certificates.

          Examples:

              Single file: --allowlisted-certificates=ac.pem

              Multiple files: --allowlisted-certificates=ac1.pem,ac2.pem

       --trust-store=[intermediate-cas=INTERMEDIATE-CAS],[trust-anchors=TRUST-ANCHORS]
          Trust Store with the given trust anchor and intermediate CA
          PEM-encoded certificates. Certificates should be provided in files.
          For multiple file names, separate them by a semicolon (';') and quote
          them ('"'). One file can contain multiple certificates. Intermediate
          CAs are optional.

          Examples:

              Single files: --trust-store trust-anchors=ta.pem,intermediate-cas=ica.pem

              No intermediate CAs: --trust-store trust-anchors=ta.pem

              Multiple files: --trust-store trust-anchors="ta1.pem;ta2.pem",intermediate-cas="ica1.pem;ica2.pem"

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs create

        $ gcloud beta certificate-manager trust-configs create
```

### gcloud certificate-manager trust-configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRUST_CONFIG_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs delete - delete TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs delete
        (TRUST_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified TrustConfig.

EXAMPLES
    To delete a TrustConfig called 'TRUST_CONFIG_ID', run:

        $ gcloud certificate-manager trust-configs delete TRUST_CONFIG_ID \
            --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TrustConfig resource - Name of the TrustConfig you want to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        The current etag of the asset. If an etag is provided and does not
        match the current etag of the asset, the deletion will be blocked.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs delete

        $ gcloud beta certificate-manager trust-configs delete
```

### gcloud certificate-manager trust-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRUST_CONFIG_ID`), and adds `--location=LOCATION` (the help text gives `global` as its default), to make the location explicit with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs describe - show details about a
        TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs describe
        (TRUST_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a TrustConfig.

EXAMPLES
    To show details about an existing trust config, run:

        $ gcloud certificate-manager trust-configs describe TRUST_CONFIG_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     TrustConfig resource - The TrustConfig you want to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs describe

        $ gcloud beta certificate-manager trust-configs describe
```

### gcloud certificate-manager trust-configs export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRUST_CONFIG_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs export - export TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs export
        (TRUST_CONFIG : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a TrustConfig.

EXAMPLES
    To export a TrustConfig, run:

        $ gcloud certificate-manager trust-configs export TRUST_CONFIG_ID \
            --destination=my-trust-config.yaml --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TrustConfig resource - Name of the TrustConfig to export. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs export

        $ gcloud beta certificate-manager trust-configs export
```

### gcloud certificate-manager trust-configs import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs import - import TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs import
        (TRUST_CONFIG : --location=LOCATION) [--async] [--source=SOURCE]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a TrustConfig.

EXAMPLES
    To import a TrustConfig from a YAML file, run:

        $ gcloud certificate-manager trust-configs import my-trust-config \
            --source=my-trust-config.yaml --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TrustConfig resource - Name of the TrustConfig to import. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

     --update-mask=UPDATE_MASK
        Update mask used to specify fields to be overwritten in the TrustConfig
        by import. TrustConfig must already exist. Fields specified in the
        update-mask are relative to the TrustConfig. The flag can be a
        comma-separated list of updatable non-nested fields, e.g. description
        or trust_stores. Valid example: --update-mask=description,trust_stores.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs import

        $ gcloud beta certificate-manager trust-configs import
```

### gcloud certificate-manager trust-configs list

```text
NAME
    gcloud certificate-manager trust-configs list - list all TrustConfigs in a
        project

SYNOPSIS
    gcloud certificate-manager trust-configs list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing TrustConfigs.

EXAMPLES
    To list existing TrustConfigs, run:

        $ gcloud certificate-manager trust-configs list

FLAGS
     Location resource - The location (defaults to '-') of the resources. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs list

        $ gcloud beta certificate-manager trust-configs list
```

### gcloud certificate-manager trust-configs update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS shows and the target project (`TRUST_CONFIG_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRUST_CONFIG_ID`), and adds `--location=LOCATION` (the help text gives `global` as its default), to make the location explicit; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud certificate-manager trust-configs update - update TrustConfig

SYNOPSIS
    gcloud certificate-manager trust-configs update
        (TRUST_CONFIG : --location=LOCATION)
        [--add-allowlisted-certificates=[ADD_ALLOWLISTED_CERTIFICATES,...]]
        [--async] [--description=DESCRIPTION]
        [--trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]] [--update-labels=[KEY=VALUE,...]]
        [--clear-allowlisted-certificates
          | --remove-allowlisted-certificates=[REMOVE_ALLOWLISTED_CERTIFICATES,
          ...]] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a TrustConfig.

EXAMPLES
    To update a TrustConfig, run:

        $ gcloud certificate-manager trust-configs update TRUST_CONFIG_ID \
            --description="updated description" \
            --trust-store=trust-anchors=ta.pem,intermediate-cas="ica1.pem;ica2.pem" \
            --update-labels=my-key1=my-updated-value1 \
            --remove-labels=my-key2 \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     TrustConfig resource - Name of the TrustConfig to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument trust_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRUST_CONFIG
          ID of the trustConfig or fully qualified identifier for the
          trustConfig.

          To set the trust_config attribute:
          + provide the argument trust_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Certificate Manager location.

          To set the location attribute:
          + provide the argument trust_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + default value of location is [global].

FLAGS
     --add-allowlisted-certificates=[ADD_ALLOWLISTED_CERTIFICATES,...]
        Add allowlisted PEM-encoded certificates. Certificates should be
        provided in files. For multiple file names, separate them by a comma
        (','). One file can contain multiple certificates.

        Examples:

            Single file: --add-allowlisted-certificates=ac.pem

            Multiple files: --add-allowlisted-certificates=ac1.pem,ac2.pem

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Human-readable description of the resource.

     --trust-store=[intermediate-cas=INTERMEDIATE-CAS],[trust-anchors=TRUST-ANCHORS]
        Trust Store with the given trust anchor and intermediate CA PEM-encoded
        certificates. Certificates should be provided in files. For multiple
        file names, separate them by a semicolon (';') and quote them ('"').
        One file can contain multiple certificates. Intermediate CAs are
        optional.

        Examples:

            Single files: --trust-store trust-anchors=ta.pem,intermediate-cas=ica.pem

            No intermediate CAs: --trust-store trust-anchors=ta.pem

            Multiple files: --trust-store trust-anchors="ta1.pem;ta2.pem",intermediate-cas="ica1.pem;ica2.pem"

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-allowlisted-certificates
          Clear all allowlisted certificates.

       --remove-allowlisted-certificates=[REMOVE_ALLOWLISTED_CERTIFICATES,...]
          Remove allowlisted PEM-encoded certificates. Certificates should be
          provided in files. For multiple file names, separate them by a comma
          (','). One file can contain multiple certificates.

          Examples:

              Single file: --remove-allowlisted-certificates=ac.pem

              Multiple files: --remove-allowlisted-certificates=ac1.pem,ac2.pem

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud certificate-manager trust-configs update TRUST_CONFIG_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud certificate-manager trust-configs update TRUST_CONFIG_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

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

API REFERENCE
    This command uses the certificatemanager/v1 API. The full documentation for
    this API can be found at:
    https://docs.cloud.google.com/certificate-manager/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha certificate-manager trust-configs update

        $ gcloud beta certificate-manager trust-configs update
```

### gcloud beta certificate-manager trust-configs create

```text
NAME
    gcloud beta certificate-manager trust-configs create - create TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs create
        (TRUST_CONFIG : --location=LOCATION)
        (--allowlisted-certificates=[ALLOWLISTED_CERTIFICATES,...]
          --trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]) [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs delete

```text
NAME
    gcloud beta certificate-manager trust-configs delete - delete TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs delete
        (TRUST_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs describe

```text
NAME
    gcloud beta certificate-manager trust-configs describe - show details about
        a TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs describe
        (TRUST_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs export

```text
NAME
    gcloud beta certificate-manager trust-configs export - export TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs export
        (TRUST_CONFIG : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs import

```text
NAME
    gcloud beta certificate-manager trust-configs import - import TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs import
        (TRUST_CONFIG : --location=LOCATION) [--async] [--source=SOURCE]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs list

```text
NAME
    gcloud beta certificate-manager trust-configs list - list all TrustConfigs
        in a project

SYNOPSIS
    gcloud beta certificate-manager trust-configs list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta certificate-manager trust-configs update

```text
NAME
    gcloud beta certificate-manager trust-configs update - update TrustConfig

SYNOPSIS
    gcloud beta certificate-manager trust-configs update
        (TRUST_CONFIG : --location=LOCATION)
        [--add-allowlisted-certificates=[ADD_ALLOWLISTED_CERTIFICATES,...]]
        [--async] [--description=DESCRIPTION]
        [--trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]] [--update-labels=[KEY=VALUE,...]]
        [--clear-allowlisted-certificates
          | --remove-allowlisted-certificates=[REMOVE_ALLOWLISTED_CERTIFICATES,
          ...]] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs create

```text
NAME
    gcloud alpha certificate-manager trust-configs create - create TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs create
        (TRUST_CONFIG : --location=LOCATION)
        (--allowlisted-certificates=[ALLOWLISTED_CERTIFICATES,...]
          --trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]) [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs delete

```text
NAME
    gcloud alpha certificate-manager trust-configs delete - delete TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs delete
        (TRUST_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs describe

```text
NAME
    gcloud alpha certificate-manager trust-configs describe - show details
        about a TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs describe
        (TRUST_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs export

```text
NAME
    gcloud alpha certificate-manager trust-configs export - export TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs export
        (TRUST_CONFIG : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs import

```text
NAME
    gcloud alpha certificate-manager trust-configs import - import TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs import
        (TRUST_CONFIG : --location=LOCATION) [--async] [--source=SOURCE]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs list

```text
NAME
    gcloud alpha certificate-manager trust-configs list - list all TrustConfigs
        in a project

SYNOPSIS
    gcloud alpha certificate-manager trust-configs list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha certificate-manager trust-configs update

```text
NAME
    gcloud alpha certificate-manager trust-configs update - update TrustConfig

SYNOPSIS
    gcloud alpha certificate-manager trust-configs update
        (TRUST_CONFIG : --location=LOCATION)
        [--add-allowlisted-certificates=[ADD_ALLOWLISTED_CERTIFICATES,...]]
        [--async] [--description=DESCRIPTION]
        [--trust-store=[intermediate-cas=INTERMEDIATE-CAS],
          [trust-anchors=TRUST-ANCHORS]] [--update-labels=[KEY=VALUE,...]]
        [--clear-allowlisted-certificates
          | --remove-allowlisted-certificates=[REMOVE_ALLOWLISTED_CERTIFICATES,
          ...]] [--clear-labels | --remove-labels=[KEY,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud certificate-manager trust-configs create` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs create` | `--allowlisted-certificates=[ALLOWLISTED_CERTIFICATES,...]` | REQUIRED FLAGS | Allowlisted PEM-encoded certificates. |
| `gcloud certificate-manager trust-configs create` | `--trust-store=[intermediate-cas=INTERMEDIATE-CAS],[trust-anchors=TRUST-ANCHORS]` | REQUIRED FLAGS | Trust Store with the given trust anchor and intermediate CA PEM-encoded certificates. |
| `gcloud certificate-manager trust-configs create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager trust-configs create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Human-readable description of the resource. |
| `gcloud certificate-manager trust-configs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud certificate-manager trust-configs create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud certificate-manager trust-configs delete` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager trust-configs delete` | `--etag=ETAG` | FLAGS | The current etag of the asset. |
| `gcloud certificate-manager trust-configs describe` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs export` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud certificate-manager trust-configs import` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager trust-configs import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud certificate-manager trust-configs import` | `--update-mask=UPDATE_MASK` | FLAGS | Update mask used to specify fields to be overwritten in the TrustConfig by import. |
| `gcloud certificate-manager trust-configs list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud certificate-manager trust-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud certificate-manager trust-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud certificate-manager trust-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud certificate-manager trust-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud certificate-manager trust-configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud certificate-manager trust-configs update` | `TRUST_CONFIG` | POSITIONAL ARGUMENTS | ID of the trustConfig or fully qualified identifier for the trustConfig. |
| `gcloud certificate-manager trust-configs update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Certificate Manager location. |
| `gcloud certificate-manager trust-configs update` | `--add-allowlisted-certificates=[ADD_ALLOWLISTED_CERTIFICATES,...]` | FLAGS | Add allowlisted PEM-encoded certificates. |
| `gcloud certificate-manager trust-configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud certificate-manager trust-configs update` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the resource. |
| `gcloud certificate-manager trust-configs update` | `--trust-store=[intermediate-cas=INTERMEDIATE-CAS],[trust-anchors=TRUST-ANCHORS]` | FLAGS | Trust Store with the given trust anchor and intermediate CA PEM-encoded certificates. |
| `gcloud certificate-manager trust-configs update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud certificate-manager trust-configs update` | `--clear-allowlisted-certificates` | FLAGS | Clear all allowlisted certificates. |
| `gcloud certificate-manager trust-configs update` | `--remove-allowlisted-certificates=[REMOVE_ALLOWLISTED_CERTIFICATES,...]` | FLAGS | Remove allowlisted PEM-encoded certificates. |
| `gcloud certificate-manager trust-configs update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud certificate-manager trust-configs update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `import` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TRUST_CONFIG_ID`), also in their descriptions. Examples that omit `--location` add `--location=LOCATION` to make the location explicit (the help text gives `global` as its default, so a short ID without it also resolves to `global`; the explicit flag keeps the target unambiguous).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud certificate-manager trust-configs update` (added: `TRUST_CONFIG_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit `--location` with the short ID add `--location=LOCATION` to make the location explicit (the help text gives `global` as its default).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/certificate-manager/trust-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
