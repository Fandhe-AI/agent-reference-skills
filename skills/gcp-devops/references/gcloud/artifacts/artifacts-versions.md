---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/versions
---

# gcloud artifacts versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts versions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts versions delete - delete an Artifact Registry package
        version

SYNOPSIS
    gcloud artifacts versions delete
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [--async] [--delete-tags] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Artifact Registry package version.

    This command can fail for the following reasons:
      o The specified package version does not exist.
      o The active account does not have permission to delete package
        versions.

EXAMPLES
    To delete version 1.0.0 of PACKAGE_ID under the current project, repository,
    and location, run:

        $ gcloud artifacts versions delete 1.0.0 --package=PACKAGE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Version resource - The Artifact Registry package version to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the version. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the version.

          To set the package attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the version. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --delete-tags
        If specified, all tags associated with the version are deleted.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/

NOTES
    These variants are also available:

        $ gcloud alpha artifacts versions delete

        $ gcloud beta artifacts versions delete
```

### gcloud artifacts versions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts versions describe - describe an Artifact Registry package
        version

SYNOPSIS
    gcloud artifacts versions describe
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [--show-package-vulnerability] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Artifact Registry package version.

    This command can fail for the following reasons:
      o The specified package version does not exist.
      o The active account does not have permission to describe package
        versions.

EXAMPLES
    To describe version 1.0.0 of PACKAGE_ID under the current project, repository,
    and location, run:

        $ gcloud artifacts versions describe 1.0.0 --package=PACKAGE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Version resource - The Artifact Registry package version to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the version. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the version.

          To set the package attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the version. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

FLAGS
     --show-package-vulnerability
        Include vulnerability metadata in the output.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud artifacts versions export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts versions export - export an Artifact Registry package
        version

SYNOPSIS
    gcloud artifacts versions export
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --gcs-destination=GCS_DESTINATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export files of an Artifact Registry package version to a Google Cloud
    Storage path.

EXAMPLES
    To export version 1.0.0 of package PACKAGE_ID to a Google Cloud Storage path
    gs://my-bucket/sub-folder under the current project, repository, and
    location, run:

        $ gcloud artifacts versions export 1.0.0 --package=PACKAGE_ID \
          --gcs-destination=gs://my-bucket/sub-folder \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Version resource - The Artifact Registry version name. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the version.

          To set the location attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          Package of the version.

          To set the package attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          Repository of the version.

          To set the repository attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --gcs-destination=GCS_DESTINATION
        Google Cloud Storage path to export the artifact to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud artifacts versions list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts versions list - list Artifact Registry package versions

SYNOPSIS
    gcloud artifacts versions list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry versions in the specified package.

    To specify the maximum number of versions to list, use the --limit flag.

EXAMPLES
    The following command lists a maximum of five packages versions:

        $ gcloud artifacts versions list --limit=5

    To list versions of package my_pkg with name as 1.0-SNAPSHOT:

        $ gcloud artifacts versions list --package=my_pkg \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/1.0-SNAPSHOT"'

    To list versions of package my_pkg with a given partial name, use * to
    match any character in name:

        $ gcloud artifacts versions list --package=my_pkg \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/1.0*"'

        $ gcloud artifacts versions list --package=my_pkg \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/*SNAPSHOT"'

    To list versions of package my_pkg that have annotations:

        $ gcloud artifacts versions list --package=my_pkg \
          --filter=annotations:*

    To list versions of package my_pkg with annotations pair as
    [annotation_key: annotation_value]:

        $ gcloud artifacts versions list --package=my_pkg \
          --filter='annotations.annotation_key:annotation_value'

    To list versions of package my_pkg with annotations containing key as
    my_key:

        $ gcloud artifacts versions list --package=my_pkg \
          --filter=annotations.my_key

        If the key or value contains special characters, such as `my.key` and `my.value`, backtick("`") is required:

        $ gcloud artifacts versions list --filter='annotations.`my.key`'

        $ gcloud artifacts versions list \
          --filter='annotations.`my.key`:`my.value`'

    To list versions of package my_pkg with given partial annotation key or
    value, use * to match any character:

        $ gcloud artifacts versions list \
          --filter='annotations.*key:`*.value`'

    To list versions of package my_pkg ordered by create_time:

        $ gcloud artifacts versions list --package=my_pkg \
            --sort-by=create_time

    To list versions of package my_pkg ordered by update_time reversely:

        $ gcloud artifacts versions list --package=my_pkg \
            --sort-by=~update_time

REQUIRED FLAGS
     --package=PACKAGE
        List all versions in a specified artifact, such as a container image or
        a language package.

FLAGS
     Repository resource - The Artifact Registry repository. If not specified,
     the current artifacts/repository is used. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --repository on the command line with a fully
        specified name;
      * set the property artifacts/repository with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        Location of the repository.

        To set the location attribute:
        * provide the argument --repository on the command line with a fully
          specified name;
        * set the property artifacts/repository with a fully specified name;
        * provide the argument --location on the command line;
        * set the property artifacts/location.

     --repository=REPOSITORY
        ID of the repository or fully qualified identifier for the repository.

        To set the repository attribute:
        * provide the argument --repository on the command line;
        * set the property artifacts/repository.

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

NOTES
    These variants are also available:

        $ gcloud alpha artifacts versions list

        $ gcloud beta artifacts versions list
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud artifacts versions list \
    --package=my_pkg \
    --limit=5

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/1.0-SNAPSHOT"'

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/1.0*"'

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/*SNAPSHOT"'

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='annotations.`my.key`'

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='annotations.`my.key`:`my.value`'

gcloud artifacts versions list \
    --package=my_pkg \
    --filter='annotations.*key:`*.value`'
```

### gcloud artifacts versions update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts versions update - update annotations on an Artifact
        Registry package version

SYNOPSIS
    gcloud artifacts versions update
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [--annotations=[ANNOTATIONS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update annotations on an Artifact Registry package version.

EXAMPLES
    To update annotations on version 1.0.0 of my-pkg when the project ID,
    repository and location defaults are set, run the following command:

    CAUTION: This command will overwrite any existing annotations on the
    version.

        $ gcloud artifacts versions update 1.0.0 --package=PACKAGE_ID \
          --annotations=key1=value1,key2=value2 \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

    To clear all annotations on the version run the following command:

        $ gcloud artifacts versions update 1.0.0 --package=PACKAGE_ID \
          --annotations={} \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Version resource - The Artifact Registry package version to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the version. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the version.

          To set the package attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the version. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument version on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

FLAGS
     --annotations=[ANNOTATIONS,...]
        List of annotations in the format of KEY=VALUE pairs to add, update, or
        remove. Duplicate keys will be overwritten. For more details on
        annotations, see https://google.aip.dev/148#annotations.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

        Shorthand Example:

            --annotations=string=string

        JSON Example:

            --annotations='{"string": "string"}'

        File Example:

            --annotations=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud beta artifacts versions delete

```text
NAME
    gcloud beta artifacts versions delete - delete an Artifact Registry package
        version

SYNOPSIS
    gcloud beta artifacts versions delete
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [--async] [--delete-tags] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts versions list

```text
NAME
    gcloud beta artifacts versions list - list Artifact Registry package
        versions

SYNOPSIS
    gcloud beta artifacts versions list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts versions delete

```text
NAME
    gcloud alpha artifacts versions delete - delete an Artifact Registry
        package version

SYNOPSIS
    gcloud alpha artifacts versions delete
        (VERSION
          : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [--async] [--delete-tags] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts versions list

```text
NAME
    gcloud alpha artifacts versions list - list Artifact Registry package
        versions

SYNOPSIS
    gcloud alpha artifacts versions list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts versions delete` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud artifacts versions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the version. |
| `gcloud artifacts versions delete` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the version. |
| `gcloud artifacts versions delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the version. |
| `gcloud artifacts versions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts versions delete` | `--delete-tags` | FLAGS | If specified, all tags associated with the version are deleted. |
| `gcloud artifacts versions describe` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud artifacts versions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the version. |
| `gcloud artifacts versions describe` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the version. |
| `gcloud artifacts versions describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the version. |
| `gcloud artifacts versions describe` | `--show-package-vulnerability` | FLAGS | Include vulnerability metadata in the output. |
| `gcloud artifacts versions export` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud artifacts versions export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the version. |
| `gcloud artifacts versions export` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | Package of the version. |
| `gcloud artifacts versions export` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Repository of the version. |
| `gcloud artifacts versions export` | `--gcs-destination=GCS_DESTINATION` | REQUIRED FLAGS | Google Cloud Storage path to export the artifact to. |
| `gcloud artifacts versions list` | `--package=PACKAGE` | REQUIRED FLAGS | List all versions in a specified artifact, such as a container image or a language package. |
| `gcloud artifacts versions list` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts versions list` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts versions update` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud artifacts versions update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the version. |
| `gcloud artifacts versions update` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the version. |
| `gcloud artifacts versions update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the version. |
| `gcloud artifacts versions update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | List of annotations in the format of KEY=VALUE pairs to add, update, or remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PACKAGE_ID`), also in their descriptions. Examples that omit the `--location` / `--repository` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` / `--repository` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example omits `--package`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --package: Must be specified"); the runnable form adds `--package=my_pkg`, the package named by the other examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
