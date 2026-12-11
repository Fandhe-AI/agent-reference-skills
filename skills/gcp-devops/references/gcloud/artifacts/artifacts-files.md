---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/files
---

# gcloud artifacts files

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts files delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files delete - delete an Artifact Registry file

SYNOPSIS
    gcloud artifacts files delete
        (FILE : --location=LOCATION --repository=REPOSITORY) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Artifact Registry file.

    This command can fail for the following reasons:
      o The specified file does not exist.
      o The active account does not have permission to delete files.
      o The repository is not a Generic repository.

EXAMPLES
    To delete a file named pkg:1.0.0:file1.txt under the current project,
    repository, and location, run:

        $ gcloud artifacts files delete pkg:v0.0.1:file1.txt \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     File resource - The Artifact Registry file to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument file on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FILE
          ID of the file or fully qualified identifier for the file.

          To set the file attribute:
          + provide the argument file on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the file. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the file. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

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
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

### gcloud artifacts files describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files describe - describe an Artifact Registry file

SYNOPSIS
    gcloud artifacts files describe
        (FILE : --location=LOCATION --repository=REPOSITORY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Artifact Registry file.

    The file hashes are displayed as hex strings.

    This command can fail for the following reasons:
      o The specified file does not exist.
      o The active account does not have permission to view file.

EXAMPLES
    To describe a file named my-file.txt under the current project, repository,
    and location, run:

        $ gcloud artifacts files describe my-file.txt \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     File resource - The Artifact Registry file to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument file on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FILE
          ID of the file or fully qualified identifier for the file.

          To set the file attribute:
          + provide the argument file on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the file. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the file. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument file on the command line with a fully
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

### gcloud artifacts files download

Adapted (not in the official docs): in this help text, the `download` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files download - download an Artifact Registry file

SYNOPSIS
    gcloud artifacts files download
        (FILE : --location=LOCATION --repository=REPOSITORY)
        --destination=DESTINATION [--allow-overwrite]
        [--local-filename=LOCAL_FILENAME] [--parallelism=PARALLELISM]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Downloads an Artifact Registry file based on file name.

EXAMPLES
    To download a file named myfile in project PROJECT_ID under repository
    REPOSITORY_ID in us-central1 to the local path ~/:

        $ gcloud artifacts files download --location=us-central1 \
          --project=PROJECT_ID --repository=REPOSITORY_ID --destination=~/ \
          myfile

    To download a file named myfile in project PROJECT_ID under repository
    REPOSITORY_ID in us-central1 to the local path ~/ using parallel multipart
    download with 4 threads:

        $ gcloud artifacts files download --location=us-central1 \
          --project=PROJECT_ID --repository=REPOSITORY_ID --destination=~/ \
          --parallelism=4 myfile

    To download a file named myfile in project PROJECT_ID under repository
    REPOSITORY_ID in us-central1 to the local path ~/ with file overwriting enabled:

        $ gcloud artifacts files download --location=us-central1 \
          --project=PROJECT_ID --repository=REPOSITORY_ID --destination=~/ \
          myfile --allow-overwrite

POSITIONAL ARGUMENTS
     File resource - The Artifact Registry file name. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument file on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FILE
          ID of the file or fully qualified identifier for the file.

          To set the name attribute:
          + provide the argument file on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the file.

          To set the location attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          Repository of the file.

          To set the repository attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

REQUIRED FLAGS
     --destination=DESTINATION
        The path where you want to download the file.

OPTIONAL FLAGS
     --allow-overwrite
        If specified, the command overwrites an existing file

     --local-filename=LOCAL_FILENAME
        If specified, the name of the downloaded file on the local system is
        set to the value you use for LOCAL_FILENAME. Otherwise the name of the
        downloaded file is based on the file name in the registry.

     --parallelism=PARALLELISM
        Specifies the number of threads to use for downloading the file in
        parallel.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud artifacts files list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files list - list Artifact Registry files

SYNOPSIS
    gcloud artifacts files list [--package=PACKAGE] [--tag=TAG]
        [--version=VERSION] [--location=LOCATION --repository=REPOSITORY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry files in the specified repository and location.

    To specify the maximum number of files to list, use the --limit flag.

EXAMPLES
    To list files in the current project under repository my-repo in us:

        $ gcloud artifacts files list --repository=my-repo --location=us

    The following command lists a maximum of five files:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --limit=5

    To list files in the current project under repository my-repo in us owned
    by package my-package:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --package=my-package

    To list files in the current project under repository my-repo in us owned
    by package my-package and version 1.0.0:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --package=my-package --version=1.0.0

    To list files in the current project under repository my-repo in us owned
    by package my-package and tag name my-tag:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --package=my-package --tag=my-tag

    To list files with name as my-file:

        $ gcloud artifacts files list \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/files/my-file"'

    To list files with a given partial name, use * to match any character in
    name:

        $ gcloud artifacts files list \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/files/*file"'

        $ gcloud artifacts files list \
          --filter='name="projects/my-project/locations/us/repositories/my-repo/files/my-*"'

    To list files that have annotations:

        $ gcloud artifacts files list --filter=annotations:*

    To list files with annotations pair as [annotation_key: annotation_value]

        $ gcloud artifacts files list \
          --filter='annotations.annotation_key:annotation_value'

    To list files with annotations containing key as my_key:

        $ gcloud artifacts files list --filter='annotations.my_key'

        If the key or value contains special characters, such as `my.key` and `my.value`, backtick("`") is required:

        $ gcloud artifacts files list --filter='annotations.`my.key`'

        $ gcloud artifacts files list \
          --filter='annotations.`my.key`:`my.value`'

    To list files with given partial annotation key or value, use * to match
    any character:

        $ gcloud artifacts files list --filter='annotations.*key:`*.value`'

    To list files in the current project under repository my-repo in us,
    ordering by create_time:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --sort-by=create_time

    To list files in the current project under repository my-repo in us,
    ordering by update_time reversely:

        $ gcloud artifacts files list --repository=my-repo --location=us \
          --sort-by=~update_time

FLAGS
     --package=PACKAGE
        List all files in a specified artifact, such as a container image or a
        language package. If you do not use --tag or --version in the command,
        the command lists files in all versions of the artifact.

     --tag=TAG
        List all files in the artifact version with the specified tag. This
        flag only works with formats that use tags, such as container images.
        Use the --package flag to specify the artifact.

     --version=VERSION
        List all files in the specified artifact version. Use the --package
        flag to specify the artifact.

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

        $ gcloud alpha artifacts files list

        $ gcloud beta artifacts files list
```

### gcloud artifacts files update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, `--repository=REPOSITORY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files update - update annotations on an Artifact Registry
        file

SYNOPSIS
    gcloud artifacts files update
        (FILE : --location=LOCATION --repository=REPOSITORY)
        [--annotations=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update annotations on an Artifact Registry file.

EXAMPLES
    To update annotations on a file named my-file.txt when the project ID,
    repository and location defaults are set, run the following command:

    CAUTION: This command will overwrite any existing annotations on the file.

        $ gcloud artifacts files update my-file.txt \
          --annotations=key1=value1,key2=value2 \
          --project=PROJECT_ID \
          --location=LOCATION \
          --repository=REPOSITORY

    To clear all annotations on the file run the following command:

        $ gcloud artifacts files update my-file.txt --annotations={} \
            --project=PROJECT_ID \
            --location=LOCATION \
            --repository=REPOSITORY

POSITIONAL ARGUMENTS
     File resource - The Artifact Registry file to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument file on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FILE
          ID of the file or fully qualified identifier for the file.

          To set the file attribute:
          + provide the argument file on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the file. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

       --repository=REPOSITORY
          The repository associated with the file. Overrides the default
          artifacts/repository property value for this command invocation. To
          configure the default repository, use the command: gcloud config set
          artifacts/repository.

          To set the repository attribute:
          + provide the argument file on the command line with a fully
            specified name;
          + provide the argument --repository on the command line;
          + set the property artifacts/repository.

FLAGS
     --annotations=[KEY=VALUE,...]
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

### gcloud artifacts files upload

Adapted (not in the official docs): in this help text, the `upload` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts files upload - uploads files to Artifact Registry

SYNOPSIS
    gcloud artifacts files upload
        (--source=SOURCE | --source-directory=SOURCE_DIRECTORY) [--async]
        [--file=FILE] [--file-type=FILE_TYPE; default="attachment"]
        [--skip-existing] [--location=LOCATION --repository=REPOSITORY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Uploads files to Artifact Registry.

EXAMPLES
    To upload an attachment file located in /path/to/file/ to a repository in
    "us-central1":

        $ gcloud artifacts files upload --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --file=myfile \
          --source=/path/to/file/

    To upload an artifact file located in /path/to/file/ to a repository in
    "us-central1":

        $ gcloud artifacts files upload --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --file=myfile \
          --source=/path/to/file/ --file-type=artifact

    To upload all files located in directory /path/to/file/ to a repository in
    "us-central1" as attachment files:

        $ gcloud artifacts files upload --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo \
          --source-directory=/path/to/file/ --file-type=attachment

REQUIRED FLAGS
     Exactly one of these must be specified:

       --source=SOURCE
          The path to the file you are uploading.

       --source-directory=SOURCE_DIRECTORY
          The directory you are uploading.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --file=FILE
        The name under which the file will be uploaded. If not specified, the
        name of the local file is used.

     --file-type=FILE_TYPE; default="attachment"
        The type of the file to upload. FILE_TYPE must be one of:

            attachment
               The file represents an attachment file.
            artifact
               The file represents an artifact.

     --skip-existing
        If specified, skip uploading files that already exist in the
        repository, and continue to upload the remaining files.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud beta artifacts files list

```text
NAME
    gcloud beta artifacts files list - list Artifact Registry files

SYNOPSIS
    gcloud beta artifacts files list [--package=PACKAGE] [--tag=TAG]
        [--version=VERSION] [--location=LOCATION --repository=REPOSITORY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts files list

```text
NAME
    gcloud alpha artifacts files list - list Artifact Registry files

SYNOPSIS
    gcloud alpha artifacts files list [--package=PACKAGE] [--tag=TAG]
        [--version=VERSION] [--location=LOCATION --repository=REPOSITORY]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts files delete` | `FILE` | POSITIONAL ARGUMENTS | ID of the file or fully qualified identifier for the file. |
| `gcloud artifacts files delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the file. |
| `gcloud artifacts files delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the file. |
| `gcloud artifacts files delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts files describe` | `FILE` | POSITIONAL ARGUMENTS | ID of the file or fully qualified identifier for the file. |
| `gcloud artifacts files describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the file. |
| `gcloud artifacts files describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the file. |
| `gcloud artifacts files download` | `FILE` | POSITIONAL ARGUMENTS | ID of the file or fully qualified identifier for the file. |
| `gcloud artifacts files download` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the file. |
| `gcloud artifacts files download` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Repository of the file. |
| `gcloud artifacts files download` | `--destination=DESTINATION` | REQUIRED FLAGS | The path where you want to download the file. |
| `gcloud artifacts files download` | `--allow-overwrite` | OPTIONAL FLAGS | If specified, the command overwrites an existing file |
| `gcloud artifacts files download` | `--local-filename=LOCAL_FILENAME` | OPTIONAL FLAGS | If specified, the name of the downloaded file on the local system is set to the value you use for LOCAL\_FILENAME. |
| `gcloud artifacts files download` | `--parallelism=PARALLELISM` | OPTIONAL FLAGS | Specifies the number of threads to use for downloading the file in parallel. |
| `gcloud artifacts files list` | `--package=PACKAGE` | FLAGS | List all files in a specified artifact, such as a container image or a language package. |
| `gcloud artifacts files list` | `--tag=TAG` | FLAGS | List all files in the artifact version with the specified tag. |
| `gcloud artifacts files list` | `--version=VERSION` | FLAGS | List all files in the specified artifact version. |
| `gcloud artifacts files list` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts files list` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts files list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud artifacts files list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud artifacts files list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud artifacts files list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud artifacts files update` | `FILE` | POSITIONAL ARGUMENTS | ID of the file or fully qualified identifier for the file. |
| `gcloud artifacts files update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the file. |
| `gcloud artifacts files update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | The repository associated with the file. |
| `gcloud artifacts files update` | `--annotations=[KEY=VALUE,...]` | FLAGS | List of annotations in the format of KEY=VALUE pairs to add, update, or remove. |
| `gcloud artifacts files upload` | `--source=SOURCE` | REQUIRED FLAGS | The path to the file you are uploading. |
| `gcloud artifacts files upload` | `--source-directory=SOURCE_DIRECTORY` | REQUIRED FLAGS | The directory you are uploading. |
| `gcloud artifacts files upload` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts files upload` | `--file=FILE` | OPTIONAL FLAGS | The name under which the file will be uploaded. |
| `gcloud artifacts files upload` | `--file-type=FILE_TYPE` | OPTIONAL FLAGS | The type of the file to upload. Default: "attachment". |
| `gcloud artifacts files upload` | `--skip-existing` | OPTIONAL FLAGS | If specified, skip uploading files that already exist in the repository, and continue to upload the remaining files. |
| `gcloud artifacts files upload` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the repository. |
| `gcloud artifacts files upload` | `--repository=REPOSITORY` | OPTIONAL FLAGS | ID of the repository or fully qualified identifier for the repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `download` / `update` / `upload` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`), also in their descriptions. Examples that omit the `--location` / `--repository` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` / `--repository` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`, `--repository=REPOSITORY`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/files (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
