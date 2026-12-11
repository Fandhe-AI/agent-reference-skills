---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/tags
---

# gcloud artifacts tags

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts tags create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts tags create - create an Artifact Registry tag

SYNOPSIS
    gcloud artifacts tags create
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Artifact Registry tag.

    This command can fail for the following reasons:
      o A tag with the same name already exists.
      o The specified version or package does not exist.
      o The active account does not have permission to create tags.
      o The specified package format doesn't support tag operations (e.g.
        maven).

EXAMPLES
    To create a tag with the name my-tag for version 1.0.0 of package PACKAGE_ID
    under the current project, repository, and location, run:

        $ gcloud artifacts tags create my-tag --version=1.0.0 \
            --package=PACKAGE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Tag resource - The Artifact Registry tag to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tag on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TAG
          ID of the tag or fully qualified identifier for the tag.

          To set the tag attribute:
          + provide the argument tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the tag. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the tag.

          To set the package attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the tag. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --version=VERSION
        The version associated with the tag.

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

        $ gcloud alpha artifacts tags create

        $ gcloud beta artifacts tags create
```

### gcloud artifacts tags delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`, `TAG_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts tags delete - delete an Artifact Registry tag

SYNOPSIS
    gcloud artifacts tags delete
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Artifact Registry tag.

    This command can fail for the following reasons:
      o The specified tag does not exist.
      o The specified version or package does not exist.
      o The active account does not have permission to delete tags.
      o The specified package format doesn't support tag operations (e.g.
        maven).

EXAMPLES
    To delete tag TAG_ID in package PACKAGE_ID under the current project,
    repository, and location, run:

        $ gcloud artifacts tags delete TAG_ID --package=PACKAGE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Tag resource - The Artifact Registry tag to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tag on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TAG
          ID of the tag or fully qualified identifier for the tag.

          To set the tag attribute:
          + provide the argument tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the tag. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the tag.

          To set the package attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the tag. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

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

        $ gcloud alpha artifacts tags delete

        $ gcloud beta artifacts tags delete
```

### gcloud artifacts tags export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts tags export - export an Artifact Registry package version
        by tag

SYNOPSIS
    gcloud artifacts tags export
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --gcs-destination=GCS_DESTINATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export files of an Artifact Registry package version by tag to a Google
    Cloud Storage path.

EXAMPLES
    To export by tag t1 of package PACKAGE_ID to a Google Cloud Storage path
    gs://my-bucket/sub-folder under the current project, repository, and
    location, run:

        $ gcloud artifacts tags export t1 --package=PACKAGE_ID \
          --gcs-destination=gs://my-bucket/sub-folder \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Tag resource - The Artifact Registry tag name. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tag on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TAG
          ID of the tag or fully qualified identifier for the tag.

          To set the tag attribute:
          + provide the argument tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the tag.

          To set the location attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          Package of the tag.

          To set the package attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          Repository of the tag.

          To set the repository attribute:
          + provide the argument tag on the command line with a fully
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

### gcloud artifacts tags list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts tags list - list Artifact Registry tags

SYNOPSIS
    gcloud artifacts tags list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry tags in the specified package.

    This command can fail for the following reasons:
      o The specified version or package does not exist.
      o The active account does not have permission to list tags.
      o The specified package format doesn't support tag operations (e.g.
        maven).

    To specify the maximum number of tags to list, use the --limit flag.

EXAMPLES
    To list tags for package my-package:

        $ gcloud artifacts tags list --package=my-package

    The following command lists a maximum of five tags for package my-package:

        $ gcloud artifacts tags list --package=my-package --limit=5

    To list tags of package my-package with name as my-tag:

        $ gcloud artifacts tags list --package=my-package \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my-package/tags/my-tag"'

    To list tags of package my-package with a given partial name, use * to
    match any character in name:

        $ gcloud artifacts tags list --package=my-package \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my-package/tags/my*"'

        $ gcloud artifacts tags list --package=my-package \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my-package/tags/*tag"'

REQUIRED FLAGS
     --package=PACKAGE
        List all tags in a specified artifact, such as a container image or a
        language package.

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

        $ gcloud alpha artifacts tags list

        $ gcloud beta artifacts tags list
```

### gcloud artifacts tags update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`, `TAG_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts tags update - update an Artifact Registry tag

SYNOPSIS
    gcloud artifacts tags update
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Artifact Registry tag.

    This command can fail for the following reasons:
      o The tag does not exist.
      o The specified version or package does not exist.
      o The active account does not have permission to update tags.
      o The specified package format doesn't support tag operations (e.g.
        maven).

EXAMPLES
    To update a tag with the name TAG_ID to version 1.0.0 of package PACKAGE_ID
    from another version, run:

        $ gcloud artifacts tags update TAG_ID --version=1.0.0 \
            --package=PACKAGE_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Tag resource - The Artifact Registry tag to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tag on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TAG
          ID of the tag or fully qualified identifier for the tag.

          To set the tag attribute:
          + provide the argument tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the tag. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --package=PACKAGE
          The package associated with the tag.

          To set the package attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --package on the command line.

       --repository=REPOSITORY
          The repository associated with the tag. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument tag on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --version=VERSION
        The version associated with the tag.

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

        $ gcloud alpha artifacts tags update

        $ gcloud beta artifacts tags update
```

### gcloud beta artifacts tags create

```text
NAME
    gcloud beta artifacts tags create - create an Artifact Registry tag

SYNOPSIS
    gcloud beta artifacts tags create
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts tags delete

```text
NAME
    gcloud beta artifacts tags delete - delete an Artifact Registry tag

SYNOPSIS
    gcloud beta artifacts tags delete
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts tags list

```text
NAME
    gcloud beta artifacts tags list - list Artifact Registry tags

SYNOPSIS
    gcloud beta artifacts tags list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts tags update

```text
NAME
    gcloud beta artifacts tags update - update an Artifact Registry tag

SYNOPSIS
    gcloud beta artifacts tags update
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts tags create

```text
NAME
    gcloud alpha artifacts tags create - create an Artifact Registry tag

SYNOPSIS
    gcloud alpha artifacts tags create
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts tags delete

```text
NAME
    gcloud alpha artifacts tags delete - delete an Artifact Registry tag

SYNOPSIS
    gcloud alpha artifacts tags delete
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts tags list

```text
NAME
    gcloud alpha artifacts tags list - list Artifact Registry tags

SYNOPSIS
    gcloud alpha artifacts tags list --package=PACKAGE
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts tags update

```text
NAME
    gcloud alpha artifacts tags update - update an Artifact Registry tag

SYNOPSIS
    gcloud alpha artifacts tags update
        (TAG : --location=LOCATION --package=PACKAGE --repository=REPOSITORY)
        --version=VERSION [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts tags create` | `TAG` | POSITIONAL ARGUMENTS | ID of the tag or fully qualified identifier for the tag. |
| `gcloud artifacts tags create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the tag. |
| `gcloud artifacts tags create` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the tag. |
| `gcloud artifacts tags create` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the tag. |
| `gcloud artifacts tags create` | `--version=VERSION` | REQUIRED FLAGS | The version associated with the tag. |
| `gcloud artifacts tags delete` | `TAG` | POSITIONAL ARGUMENTS | ID of the tag or fully qualified identifier for the tag. |
| `gcloud artifacts tags delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the tag. |
| `gcloud artifacts tags delete` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the tag. |
| `gcloud artifacts tags delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the tag. |
| `gcloud artifacts tags export` | `TAG` | POSITIONAL ARGUMENTS | ID of the tag or fully qualified identifier for the tag. |
| `gcloud artifacts tags export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the tag. |
| `gcloud artifacts tags export` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | Package of the tag. |
| `gcloud artifacts tags export` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Repository of the tag. |
| `gcloud artifacts tags export` | `--gcs-destination=GCS_DESTINATION` | REQUIRED FLAGS | Google Cloud Storage path to export the artifact to. |
| `gcloud artifacts tags list` | `--package=PACKAGE` | REQUIRED FLAGS | List all tags in a specified artifact, such as a container image or a language package. |
| `gcloud artifacts tags list` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts tags list` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts tags list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts tags list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts tags list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts tags list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts tags update` | `TAG` | POSITIONAL ARGUMENTS | ID of the tag or fully qualified identifier for the tag. |
| `gcloud artifacts tags update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the tag. |
| `gcloud artifacts tags update` | `--package=PACKAGE` | POSITIONAL ARGUMENTS | The package associated with the tag. |
| `gcloud artifacts tags update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the tag. |
| `gcloud artifacts tags update` | `--version=VERSION` | REQUIRED FLAGS | The version associated with the tag. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PACKAGE_ID`, `TAG_ID`), also in their descriptions. Examples that omit the `--location` / `--repository` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/tags (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
