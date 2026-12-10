---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/resource-bundles
---

# gcloud container fleet packages resource-bundles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet packages resource-bundles create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles create - create Package
        Rollouts Resource Bundle

SYNOPSIS
    gcloud container fleet packages resource-bundles create NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Package Rollouts Resource Bundle.

EXAMPLES
    To create Resource Bundle cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles create \
             cert-manager --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Resource name.

FLAGS
     --description=DESCRIPTION
        Resource description.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles create

        $ gcloud beta container fleet packages resource-bundles create
```

### gcloud container fleet packages resource-bundles delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles delete - delete Package
        Rollouts Resource Bundle

SYNOPSIS
    gcloud container fleet packages resource-bundles delete NAME [--force]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete Package Rollouts Resource Bundle.

EXAMPLES
    To delete Resource Bundle cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles delete \
             cert-manager --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Resource name.

FLAGS
     --force
        If true, force deletion of any child resources. Otherwise, attempting
        to delete a Resource Bundle with children will fail.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles delete

        $ gcloud beta container fleet packages resource-bundles delete
```

### gcloud container fleet packages resource-bundles describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles describe - describe
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud container fleet packages resource-bundles describe NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe Package Rollouts Resource Bundle.

EXAMPLES
    To describe Resource Bundle cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles describe \
             cert-manager --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Resource name.

FLAGS
     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles describe

        $ gcloud beta container fleet packages resource-bundles describe
```

### gcloud container fleet packages resource-bundles list

```text
NAME
    gcloud container fleet packages resource-bundles list - list Package
        Rollouts Resource Bundles

SYNOPSIS
    gcloud container fleet packages resource-bundles list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Package Rollouts Resource Bundles.

EXAMPLES
    To list Resource Bundles in us-central1, run:

        $ gcloud container fleet packages resource-bundles list \
             --location=us-central1

FLAGS
     --location=LOCATION
        Google Cloud zone or region.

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

        $ gcloud alpha container fleet packages resource-bundles list

        $ gcloud beta container fleet packages resource-bundles list
```

### gcloud container fleet packages resource-bundles releases create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles releases create - create
        Package Rollouts Release

SYNOPSIS
    gcloud container fleet packages resource-bundles releases create
        --resource-bundle=RESOURCE_BUNDLE --source=SOURCE --version=VERSION
        [--lifecycle=LIFECYCLE] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Package Rollouts Release.

EXAMPLES
    To create Release v1.0.0 for Resource Bundle my-bundle, run:

        $ gcloud container fleet packages resource-bundles releases create \
            --version=v1.0.0 --resource-bundle=my-bundle \
            --source=<SOURCE_PATH> \
            --project=PROJECT_ID

    SOURCE_PATH could be a one of the following:
      o A glob pattern for manifest files, e.g. /manifests-dir/*.yaml. This
        will create a Variant for each matching file, inferring the Variant
        name from the file name, e.g. manifest-1.yaml will be used to create
        manifest-1 Variant.
      o A glob pattern for directories of manifest files, e.g.
        /manifests-dirs/*. This will create a Variant for each matching
        directory, inferring the Variant name from the directory name, e.g.
        /manifests-dirs/manifest-1 will be used to create manifest-1 Variant.
        All YAML files under /manifests-dirs/manifest-1/ folder and its
        subfolders will be used to create the Variant.

REQUIRED FLAGS
     --resource-bundle=RESOURCE_BUNDLE
        Resource Bundle name.

     --source=SOURCE
        Source file or directory to create the Release from. e.g.
        --source=manifest.yaml, --source=/manifests-dir/,
        --source=/manifests-dir/*.yaml

     --version=VERSION
        Version of the Release to create.

OPTIONAL FLAGS
     --lifecycle=LIFECYCLE
        Lifecycle of the Release.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles releases \
            create

        $ gcloud beta container fleet packages resource-bundles releases \
            create
```

### gcloud container fleet packages resource-bundles releases delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles releases delete - delete
        Package Rollouts Release

SYNOPSIS
    gcloud container fleet packages resource-bundles releases delete RELEASE
        --resource-bundle=RESOURCE_BUNDLE [--force] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete Package Rollouts Release.

EXAMPLES
    To delete Release v1.0.0 of cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles releases delete \
             v1.0.0 --location=us-central1 --resource-bundle=cert-manager \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RELEASE
        Release identifier, either a version or tag.

REQUIRED FLAGS
     --resource-bundle=RESOURCE_BUNDLE
        Resource Bundle name.

OPTIONAL FLAGS
     --force
        If true, force deletion of any child resources. Otherwise, attempting
        to delete a Release with children will fail.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles releases \
            delete

        $ gcloud beta container fleet packages resource-bundles releases \
            delete
```

### gcloud container fleet packages resource-bundles releases describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles releases describe -
        describe Package Rollouts Release

SYNOPSIS
    gcloud container fleet packages resource-bundles releases describe RELEASE
        --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe Package Rollouts Release.

EXAMPLES
    To view release v1.0.0 of cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles releases \
             describe v1.0.0 --location=us-central1 \
             --resource-bundle=cert-manager \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RELEASE
        Release identifier, either a version or tag.

REQUIRED FLAGS
     --resource-bundle=RESOURCE_BUNDLE
        Resource Bundle name.

OPTIONAL FLAGS
     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles releases \
            describe

        $ gcloud beta container fleet packages resource-bundles releases \
            describe
```

### gcloud container fleet packages resource-bundles releases list

```text
NAME
    gcloud container fleet packages resource-bundles releases list - list
        Releases of a Resource Bundle

SYNOPSIS
    gcloud container fleet packages resource-bundles releases list
        --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Releases of a Resource Bundle.

EXAMPLES
    To list all Releases for bundle cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles releases list \
             --resource-bundle=cert-manager --location=us-central1

REQUIRED FLAGS
     --resource-bundle=RESOURCE_BUNDLE
        Resource Bundle name.

FLAGS
     --location=LOCATION
        Google Cloud zone or region.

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

        $ gcloud alpha container fleet packages resource-bundles releases \
            list

        $ gcloud beta container fleet packages resource-bundles releases list
```

### gcloud container fleet packages resource-bundles releases update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles releases update - update
        Package Rollouts Release

SYNOPSIS
    gcloud container fleet packages resource-bundles releases update RELEASE
        --resource-bundle=RESOURCE_BUNDLE [--lifecycle=LIFECYCLE]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update Package Rollouts Release.

EXAMPLES
    To update Release v1.0.0 for Resource Bundle my-bundle in us-central1, run:

        $ gcloud container fleet packages resource-bundles releases update \
             --version=v1.0.0 --resource-bundle=my-bundle \
             --lifecycle=PUBLISHED \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RELEASE
        Release identifier, either a version or tag.

REQUIRED FLAGS
     --resource-bundle=RESOURCE_BUNDLE
        Resource Bundle name.

OPTIONAL FLAGS
     --lifecycle=LIFECYCLE
        Lifecycle of the Release.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles releases \
            update

        $ gcloud beta container fleet packages resource-bundles releases \
            update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container fleet packages resource-bundles releases update v1.0.0 \
    --resource-bundle=my-bundle \
    --lifecycle=PUBLISHED \
    --project=PROJECT_ID
```

### gcloud container fleet packages resource-bundles update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `update` example adds a field to change (`--description=DESCRIPTION`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages resource-bundles update - update Package
        Rollouts Resource Bundle

SYNOPSIS
    gcloud container fleet packages resource-bundles update NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update Package Rollouts Resource Bundle.

EXAMPLES
    To update Resource Bundle cert-manager in us-central1, run:

        $ gcloud container fleet packages resource-bundles update \
             cert-manager --location=us-central1 ... \
             --project=PROJECT_ID --description=DESCRIPTION

POSITIONAL ARGUMENTS
     NAME
        Resource name.

FLAGS
     --description=DESCRIPTION
        Resource description.

     --location=LOCATION
        Google Cloud zone or region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages resource-bundles update

        $ gcloud beta container fleet packages resource-bundles update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container fleet packages resource-bundles update cert-manager \
    --location=us-central1 \
    --description=DESCRIPTION \
    --project=PROJECT_ID
```

### gcloud beta container fleet packages resource-bundles create

```text
NAME
    gcloud beta container fleet packages resource-bundles create - create
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud beta container fleet packages resource-bundles create NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles delete

```text
NAME
    gcloud beta container fleet packages resource-bundles delete - delete
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud beta container fleet packages resource-bundles delete NAME [--force]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles describe

```text
NAME
    gcloud beta container fleet packages resource-bundles describe - describe
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud beta container fleet packages resource-bundles describe NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles list

```text
NAME
    gcloud beta container fleet packages resource-bundles list - list Package
        Rollouts Resource Bundles

SYNOPSIS
    gcloud beta container fleet packages resource-bundles list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles releases create

```text
NAME
    gcloud beta container fleet packages resource-bundles releases create -
        create Package Rollouts Release

SYNOPSIS
    gcloud beta container fleet packages resource-bundles releases create
        --resource-bundle=RESOURCE_BUNDLE --source=SOURCE --version=VERSION
        [--lifecycle=LIFECYCLE] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles releases delete

```text
NAME
    gcloud beta container fleet packages resource-bundles releases delete -
        delete Package Rollouts Release

SYNOPSIS
    gcloud beta container fleet packages resource-bundles releases delete
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--force]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles releases describe

```text
NAME
    gcloud beta container fleet packages resource-bundles releases describe -
        describe Package Rollouts Release

SYNOPSIS
    gcloud beta container fleet packages resource-bundles releases describe
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles releases list

```text
NAME
    gcloud beta container fleet packages resource-bundles releases list - list
        Releases of a Resource Bundle

SYNOPSIS
    gcloud beta container fleet packages resource-bundles releases list
        --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles releases update

```text
NAME
    gcloud beta container fleet packages resource-bundles releases update -
        update Package Rollouts Release

SYNOPSIS
    gcloud beta container fleet packages resource-bundles releases update
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--lifecycle=LIFECYCLE]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet packages resource-bundles update

```text
NAME
    gcloud beta container fleet packages resource-bundles update - update
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud beta container fleet packages resource-bundles update NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles create

```text
NAME
    gcloud alpha container fleet packages resource-bundles create - create
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles create NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles delete

```text
NAME
    gcloud alpha container fleet packages resource-bundles delete - delete
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles delete NAME
        [--force] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles describe

```text
NAME
    gcloud alpha container fleet packages resource-bundles describe - describe
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles describe NAME
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles list

```text
NAME
    gcloud alpha container fleet packages resource-bundles list - list Package
        Rollouts Resource Bundles

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles releases create

```text
NAME
    gcloud alpha container fleet packages resource-bundles releases create -
        create Package Rollouts Release

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles releases create
        --resource-bundle=RESOURCE_BUNDLE --source=SOURCE --version=VERSION
        [--lifecycle=LIFECYCLE] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles releases delete

```text
NAME
    gcloud alpha container fleet packages resource-bundles releases delete -
        delete Package Rollouts Release

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles releases delete
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--force]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles releases describe

```text
NAME
    gcloud alpha container fleet packages resource-bundles releases describe -
        describe Package Rollouts Release

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles releases describe
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles releases list

```text
NAME
    gcloud alpha container fleet packages resource-bundles releases list - list
        Releases of a Resource Bundle

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles releases list
        --resource-bundle=RESOURCE_BUNDLE [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles releases update

```text
NAME
    gcloud alpha container fleet packages resource-bundles releases update -
        update Package Rollouts Release

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles releases update
        RELEASE --resource-bundle=RESOURCE_BUNDLE [--lifecycle=LIFECYCLE]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages resource-bundles update

```text
NAME
    gcloud alpha container fleet packages resource-bundles update - update
        Package Rollouts Resource Bundle

SYNOPSIS
    gcloud alpha container fleet packages resource-bundles update NAME
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet packages resource-bundles create` | `NAME` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud container fleet packages resource-bundles create` | `--description=DESCRIPTION` | FLAGS | Resource description. |
| `gcloud container fleet packages resource-bundles create` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles delete` | `NAME` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud container fleet packages resource-bundles delete` | `--force` | FLAGS | If true, force deletion of any child resources. |
| `gcloud container fleet packages resource-bundles delete` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles describe` | `NAME` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud container fleet packages resource-bundles describe` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles list` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container fleet packages resource-bundles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container fleet packages resource-bundles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container fleet packages resource-bundles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container fleet packages resource-bundles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container fleet packages resource-bundles releases create` | `--resource-bundle=RESOURCE_BUNDLE` | REQUIRED FLAGS | Resource Bundle name. |
| `gcloud container fleet packages resource-bundles releases create` | `--source=SOURCE` | REQUIRED FLAGS | Source file or directory to create the Release from. e.g. --source=manifest.yaml, --source=/manifests-dir/, --source=/manifests-dir/\*.yaml |
| `gcloud container fleet packages resource-bundles releases create` | `--version=VERSION` | REQUIRED FLAGS | Version of the Release to create. |
| `gcloud container fleet packages resource-bundles releases create` | `--lifecycle=LIFECYCLE` | OPTIONAL FLAGS | Lifecycle of the Release. |
| `gcloud container fleet packages resource-bundles releases create` | `--location=LOCATION` | OPTIONAL FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles releases delete` | `RELEASE` | POSITIONAL ARGUMENTS | Release identifier, either a version or tag. |
| `gcloud container fleet packages resource-bundles releases delete` | `--resource-bundle=RESOURCE_BUNDLE` | REQUIRED FLAGS | Resource Bundle name. |
| `gcloud container fleet packages resource-bundles releases delete` | `--force` | OPTIONAL FLAGS | If true, force deletion of any child resources. |
| `gcloud container fleet packages resource-bundles releases delete` | `--location=LOCATION` | OPTIONAL FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles releases describe` | `RELEASE` | POSITIONAL ARGUMENTS | Release identifier, either a version or tag. |
| `gcloud container fleet packages resource-bundles releases describe` | `--resource-bundle=RESOURCE_BUNDLE` | REQUIRED FLAGS | Resource Bundle name. |
| `gcloud container fleet packages resource-bundles releases describe` | `--location=LOCATION` | OPTIONAL FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles releases list` | `--resource-bundle=RESOURCE_BUNDLE` | REQUIRED FLAGS | Resource Bundle name. |
| `gcloud container fleet packages resource-bundles releases list` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles releases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container fleet packages resource-bundles releases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container fleet packages resource-bundles releases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container fleet packages resource-bundles releases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container fleet packages resource-bundles releases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container fleet packages resource-bundles releases update` | `RELEASE` | POSITIONAL ARGUMENTS | Release identifier, either a version or tag. |
| `gcloud container fleet packages resource-bundles releases update` | `--resource-bundle=RESOURCE_BUNDLE` | REQUIRED FLAGS | Resource Bundle name. |
| `gcloud container fleet packages resource-bundles releases update` | `--lifecycle=LIFECYCLE` | OPTIONAL FLAGS | Lifecycle of the Release. |
| `gcloud container fleet packages resource-bundles releases update` | `--location=LOCATION` | OPTIONAL FLAGS | Google Cloud zone or region. |
| `gcloud container fleet packages resource-bundles update` | `NAME` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud container fleet packages resource-bundles update` | `--description=DESCRIPTION` | FLAGS | Resource description. |
| `gcloud container fleet packages resource-bundles update` | `--location=LOCATION` | FLAGS | Google Cloud zone or region. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (update example): the `gcloud container fleet packages resource-bundles update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the release `update` example passes the release as `--version=v1.0.0`, but the SYNOPSIS takes it as the positional `RELEASE` and has no `--version` flag (gcloud 593.0.0: "unrecognized arguments: --version=v1.0.0"); the runnable form passes `v1.0.0` as the positional argument.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the resource bundle `update` example ends with a literal `...` in place of the flags to change, which gcloud 593.0.0 rejects as an unrecognized argument; the runnable form passes `--description=DESCRIPTION`, the only field the SYNOPSIS lets `update` change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/resource-bundles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
