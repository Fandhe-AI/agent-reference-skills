---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/attachments
---

# gcloud artifacts attachments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts attachments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts attachments create - creates an Artifact Registry
        attachment in a repository

SYNOPSIS
    gcloud artifacts attachments create
        (ATTACHMENT : --location=LOCATION --repository=REPOSITORY)
        --attachment-type=ATTACHMENT_TYPE --files=[FILES,...] --target=TARGET
        [--attachment-namespace=ATTACHMENT_NAMESPACE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates an Artifact Registry attachment in a repository.

EXAMPLES
    To create an attachment for target
    projects/PROJECT_ID/locations/us-central1/packages/mypackage/versions/sha256:123
    using a file located in /path/to/file/sbom.json:

        $ gcloud artifacts attachments create \
          --target=projects/PROJECT_ID/locations/us-central1/packages/mypackage/versions/sha256:123 --files=/path/to/file/sbom.json \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Attachment resource - The Artifact Registry attachment name. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ATTACHMENT
          ID of the attachment or fully qualified identifier for the
          attachment.

          To set the name attribute:
          + provide the argument attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the attachment.

          To set the location attribute:
          + provide the argument attachment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          Repository of the attachment.

          To set the repository attribute:
          + provide the argument attachment on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --attachment-type=ATTACHMENT_TYPE
        Type of the attachment

     --files=[FILES,...]
        Comma-seperated list of files that are part of this attachment

     --target=TARGET
        Target of the attachment, should be fully qualified version name

OPTIONAL FLAGS
     --attachment-namespace=ATTACHMENT_NAMESPACE
        Namespace of the attachment

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud artifacts attachments create my-attachment \
    --target=projects/PROJECT_ID/locations/us-central1/repositories/REPOSITORY_ID/packages/mypackage/versions/sha256:123 \
    --files=/path/to/file/sbom.json \
    --attachment-type=ATTACHMENT_TYPE \
    --repository=REPOSITORY_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud artifacts attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ATTACHMENT_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts attachments delete - delete an Artifact Registry
        attachment

SYNOPSIS
    gcloud artifacts attachments delete
        (ATTACHMENT : --location=LOCATION --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Artifact Registry attachment.

EXAMPLES
    To delete an attachment ATTACHMENT_ID under the current project,
    repository, and location, run:

        $ gcloud artifacts attachments delete ATTACHMENT_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Attachment resource - The Artifact Registry attachment to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ATTACHMENT
          ID of the attachment or fully qualified identifier for the
          attachment.

          To set the attachment attribute:
          + provide the argument attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the attachment. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument attachment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the attachment. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument attachment on the command line with a fully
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
```

### gcloud artifacts attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ATTACHMENT_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts attachments describe - describe an Artifact Registry
        attachment

SYNOPSIS
    gcloud artifacts attachments describe
        (ATTACHMENT : --location=LOCATION --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Artifact Registry attachment.

    This command can fail for the following reasons:
      o The specified attachment does not exist.
      o The active account does not have permission to view attachments.

EXAMPLES
    To describe an attachment named ATTACHMENT_ID under the current project,
    repository, and location, run:

        $ gcloud artifacts attachments describe ATTACHMENT_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     Attachment resource - The Artifact Registry attachment to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ATTACHMENT
          ID of the attachment or fully qualified identifier for the
          attachment.

          To set the attachment attribute:
          + provide the argument attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the attachment. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument attachment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the attachment. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument attachment on the command line with a fully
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
```

### gcloud artifacts attachments download

Adapted (not in the official docs): in this help text, the `download` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PACKAGE_ID`, `REPOSITORY_ID`), and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts attachments download - download an Artifact Registry
        attachment from a repository

SYNOPSIS
    gcloud artifacts attachments download
        [ATTACHMENT : --location=LOCATION --repository=REPOSITORY]
        --destination=DESTINATION [--chunk-size=CHUNK_SIZE]
        [--oci-version-name=OCI_VERSION_NAME] [--parallelism=PARALLELISM]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Download an Artifact Registry attachment from a repository.

EXAMPLES
    To download the attachment my-attachment to /path/to/destination/:

        $ gcloud artifacts attachments download my-attachment \
          --destination=/path/to/destination/ \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

    To download the attachment my-attachment in 8000 byte chunks to
    /path/to/destination/:

        $ gcloud artifacts attachments download my-attachment \
          --destination=/path/to/destination/ --chunk-size=8000 \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

    To download the attachment my-attachment using parallel multipart download
    with 4 threads:

        $ gcloud artifacts attachments download my-attachment \
          --destination=/path/to/destination/ --parallelism=4 \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

    For Docker-format repositories only: to download the attachment stored in
    the OCI version
    projects/PROJECT_ID/locations/us/repositories/REPOSITORY_ID/packages/PACKAGE_ID/versions/sha256:123
    to /path/to/destination/:

        $ gcloud artifacts attachments download \
          --oci-version-name=projects/PROJECT_ID/locations/us/repositories/REPOSITORY_ID/packages/PACKAGE_ID/versions/sha256:123 \
            --destination=/path/to/destination/ \
            --project=PROJECT_ID

    For Docker-format repositories only: to download the attachment stored in
    the OCI version with URI
    us-docker.pkg.dev/PROJECT_ID/REPOSITORY_ID/PACKAGE_ID@sha256:123 to
    /path/to/destination/:

        $ gcloud artifacts attachments download \
          --oci-version-name=us-docker.pkg.dev/PROJECT_ID/REPOSITORY_ID/PACKAGE_ID@sha256:123 --destination=/path/to/destination/ \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Attachment resource - The Artifact Registry attachment name. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument attachment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     ATTACHMENT
        ID of the attachment or fully qualified identifier for the attachment.

        To set the name attribute:
        * provide the argument attachment on the command line.

        This positional argument must be specified if any of the other
        arguments in this group are specified.

     --location=LOCATION
        Location of the attachment.

        To set the location attribute:
        * provide the argument attachment on the command line with a fully
          specified name;
        * provide the argument --location on the command line;
        * set the property artifacts/location.

     --repository=REPOSITORY
        Repository of the attachment.

        To set the repository attribute:
        * provide the argument attachment on the command line with a fully
          specified name;
        * provide the argument --repository on the command line;
        * set the property artifacts/repository.

REQUIRED FLAGS
     --destination=DESTINATION
        Path where you want to save the downloaded attachment files.

OPTIONAL FLAGS
     --chunk-size=CHUNK_SIZE
        If specified, the chunk size (bytes) to use for downloading the
        package.

     --oci-version-name=OCI_VERSION_NAME
        For Docker-format repositories only. The version name of the OCI
        artifact to download.

     --parallelism=PARALLELISM
        Specifies the number of threads to use for downloading the attachment
        files in parallel.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud artifacts attachments list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts attachments list - list Artifact Registry attachments

SYNOPSIS
    gcloud artifacts attachments list [--target=TARGET]
        [--location=LOCATION --repository=REPOSITORY] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry attachments in the specified repository and
    project.

    To specify the maximum number of attachments to list, use the --limit flag.

EXAMPLES
    The following command lists a maximum of five attachments:

        $ gcloud artifacts attachments list --limit=5

    The following command lists attachments with target
    projects/my-project/locations/us/repositories/my-repo/packages/my-package/versions/sha256:123:

        $ gcloud artifacts attachments list \
          --target=projects/my-project/locations/us/repositories/my-repo/packages/my-package/versions/sha256:123

FLAGS
     --target=TARGET
        Target for the list of attachments.

     Repository resource - Parent repository for the list of attachments. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --repository on the command line with a fully
        specified name;
      * set the property artifacts/repository with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        Location of the repository. Overrides the default artifacts/location
        property value for this command invocation. To configure the default
        location, use the command: gcloud config set artifacts/location.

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

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud artifacts attachments list \
    --repository=my-repo \
    --location=us \
    --limit=5

gcloud artifacts attachments list \
    --repository=my-repo \
    --location=us \
    --target=projects/my-project/locations/us/repositories/my-repo/packages/my-package/versions/sha256:123
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts attachments create` | `ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the attachment or fully qualified identifier for the attachment. |
| `gcloud artifacts attachments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the attachment. |
| `gcloud artifacts attachments create` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Repository of the attachment. |
| `gcloud artifacts attachments create` | `--attachment-type=ATTACHMENT_TYPE` | REQUIRED FLAGS | Type of the attachment |
| `gcloud artifacts attachments create` | `--files=[FILES,...]` | REQUIRED FLAGS | Comma-seperated list of files that are part of this attachment |
| `gcloud artifacts attachments create` | `--target=TARGET` | REQUIRED FLAGS | Target of the attachment, should be fully qualified version name |
| `gcloud artifacts attachments create` | `--attachment-namespace=ATTACHMENT_NAMESPACE` | OPTIONAL FLAGS | Namespace of the attachment |
| `gcloud artifacts attachments delete` | `ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the attachment or fully qualified identifier for the attachment. |
| `gcloud artifacts attachments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the attachment. |
| `gcloud artifacts attachments delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the attachment. |
| `gcloud artifacts attachments describe` | `ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the attachment or fully qualified identifier for the attachment. |
| `gcloud artifacts attachments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the attachment. |
| `gcloud artifacts attachments describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the attachment. |
| `gcloud artifacts attachments download` | `ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the attachment or fully qualified identifier for the attachment. |
| `gcloud artifacts attachments download` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the attachment. |
| `gcloud artifacts attachments download` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Repository of the attachment. |
| `gcloud artifacts attachments download` | `--destination=DESTINATION` | REQUIRED FLAGS | Path where you want to save the downloaded attachment files. |
| `gcloud artifacts attachments download` | `--chunk-size=CHUNK_SIZE` | OPTIONAL FLAGS | If specified, the chunk size (bytes) to use for downloading the package. |
| `gcloud artifacts attachments download` | `--oci-version-name=OCI_VERSION_NAME` | OPTIONAL FLAGS | For Docker-format repositories only. |
| `gcloud artifacts attachments download` | `--parallelism=PARALLELISM` | OPTIONAL FLAGS | Specifies the number of threads to use for downloading the attachment files in parallel. |
| `gcloud artifacts attachments list` | `--target=TARGET` | FLAGS | Target for the list of attachments. |
| `gcloud artifacts attachments list` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts attachments list` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `download` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ATTACHMENT_ID`, `PACKAGE_ID`, `REPOSITORY_ID`), also in their descriptions. Examples that omit the `--location` / `--repository` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` / `--repository` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example omits `--attachment-type`, the attachment name and the repository, which the SYNOPSIS requires (gcloud 593.0.0: "argument ... --attachment-type: Must be specified"); the help gives no value for `--attachment-type` ("Type of the attachment"), so the runnable form uses the placeholders `ATTACHMENT_TYPE` and `REPOSITORY_ID`, the name `my-attachment` (the attachment that the example creates, left as it is) and `us-central1` (from the target and the other examples); the example's `--target` also lacks the `repositories/REPOSITORY/` segment of an Artifact Registry version name (`projects/PROJECT/locations/LOCATION/repositories/REPOSITORY/packages/PACKAGE/versions/VERSION`, as in the `download` and `list` examples on this page), so the runnable form inserts `repositories/REPOSITORY_ID/`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example relies on a repository (and location) that is set already ("under the current project, repository, and location"); without them gcloud 593.0.0 fails ("Error parsing [repository] ... Failed to find attribute [repository]"); the runnable form passes `--repository=my-repo --location=us`, the repository and location of the paths in the examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/attachments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
