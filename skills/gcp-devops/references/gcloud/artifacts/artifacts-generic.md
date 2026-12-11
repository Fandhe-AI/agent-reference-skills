---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/generic
---

# gcloud artifacts generic

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts generic download

Adapted (not in the official docs): in this help text, the `download` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts generic download - download a generic artifact from a
        generic artifact repository

SYNOPSIS
    gcloud artifacts generic download --destination=DESTINATION
        --package=ARTIFACT --version=VERSION [--chunk-size=CHUNK_SIZE]
        [--name=NAME] [--parallelism=PARALLELISM]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Download a generic artifact from a generic artifact repository.

EXAMPLES
    To download version v0.1.0 of myfile.txt located in a repository in
    "us-central1" to /path/to/destination/:

        $ gcloud artifacts generic download --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --destination=/path/to/destination/ \
          --name=myfile.txt

    To download version v0.1.0 of myfile.txt located in a repository in
    "us-central1" to /path/to/destination/ using parallel multipart download
    with 4 threads:

        $ gcloud artifacts generic download --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --destination=/path/to/destination/ \
          --name=myfile.txt --parallelism=4

    To download version v0.1.0 of myfile.txt in 8000 byte chunks located in a
    repository in "us-central1" to /path/to/destination/:

        $ gcloud artifacts generic download --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --destination=/path/to/destination/ \
          --name=myfile.txt --chunk-size=8000

    To download all files of version v0.1.0 and package mypackage located in a
    repository in "us-central1" to /path/to/destination/ while maintaining the
    folder hierarchy:

        $ gcloud artifacts generic download --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --destination=/path/to/destination/

REQUIRED FLAGS
     --destination=DESTINATION
        The path where you want to save the downloaded file.

     --package=ARTIFACT
        The artifact to download.

     --version=VERSION
        The version of the artifact to download.

OPTIONAL FLAGS
     --chunk-size=CHUNK_SIZE
        If specified, the chunk size (bytes) to use for downloading the
        package.

     --name=NAME
        If specified, the file name within the artifact to download.

     --parallelism=PARALLELISM
        Specifies the number of threads to use for downloading the file in
        parallel.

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

NOTES
    These variants are also available:

        $ gcloud alpha artifacts generic download

        $ gcloud beta artifacts generic download
```

### gcloud artifacts generic upload

Adapted (not in the official docs): in this help text, the `upload` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts generic upload - uploads an artifact to a generic
        repository

SYNOPSIS
    gcloud artifacts generic upload --package=PACKAGE --version=VERSION
        (--source=SOURCE | --source-directory=SOURCE_DIRECTORY) [--async]
        [--destination-path=DESTINATION_PATH] [--skip-existing]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Uploads an artifact to a generic repository.

EXAMPLES
    To upload version v0.1.0 of a generic artifact located in /path/to/file/ to
    a repository in "us-central1":

        $ gcloud artifacts generic upload --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --source=/path/to/file/

    To upload version v0.1.0 of a generic artifact located in /path/to/file/ to
    a repository in "us-central1" within a folder structure:

        $ gcloud artifacts generic upload --location=us-central1 \
          --project=PROJECT_ID --repository=myrepo --package=mypackage \
          --version=v0.1.0 --source=/path/to/file/ \
          --destination-path=folder/file

REQUIRED FLAGS
     --package=PACKAGE
        The package to upload.

     --version=VERSION
        The version of the package. You cannot overwrite an existing version in
        the repository.

     Exactly one of these must be specified:

       --source=SOURCE
          The path to the file you are uploading.

       --source-directory=SOURCE_DIRECTORY
          The directory you are uploading.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --destination-path=DESTINATION_PATH
        Use to specify the path to upload a generic artifact to within a folder
        structure.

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

NOTES
    These variants are also available:

        $ gcloud alpha artifacts generic upload

        $ gcloud beta artifacts generic upload
```

### gcloud beta artifacts generic download

```text
NAME
    gcloud beta artifacts generic download - download a generic artifact from a
        generic artifact repository

SYNOPSIS
    gcloud beta artifacts generic download --destination=DESTINATION
        --package=ARTIFACT --version=VERSION [--chunk-size=CHUNK_SIZE]
        [--name=NAME] [--parallelism=PARALLELISM]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts generic upload

```text
NAME
    gcloud beta artifacts generic upload - uploads an artifact to a generic
        repository

SYNOPSIS
    gcloud beta artifacts generic upload --package=PACKAGE --version=VERSION
        (--source=SOURCE | --source-directory=SOURCE_DIRECTORY) [--async]
        [--destination-path=DESTINATION_PATH] [--skip-existing]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts generic download

```text
NAME
    gcloud alpha artifacts generic download - download a generic artifact from
        a generic artifact repository

SYNOPSIS
    gcloud alpha artifacts generic download --destination=DESTINATION
        --package=ARTIFACT --version=VERSION [--chunk-size=CHUNK_SIZE]
        [--name=NAME] [--parallelism=PARALLELISM]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts generic upload

```text
NAME
    gcloud alpha artifacts generic upload - uploads an artifact to a generic
        repository

SYNOPSIS
    gcloud alpha artifacts generic upload --package=PACKAGE --version=VERSION
        (--source=SOURCE | --source-directory=SOURCE_DIRECTORY) [--async]
        [--destination-path=DESTINATION_PATH] [--skip-existing]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts generic download` | `--destination=DESTINATION` | REQUIRED FLAGS | The path where you want to save the downloaded file. |
| `gcloud artifacts generic download` | `--package=ARTIFACT` | REQUIRED FLAGS | The artifact to download. |
| `gcloud artifacts generic download` | `--version=VERSION` | REQUIRED FLAGS | The version of the artifact to download. |
| `gcloud artifacts generic download` | `--chunk-size=CHUNK_SIZE` | OPTIONAL FLAGS | If specified, the chunk size (bytes) to use for downloading the package. |
| `gcloud artifacts generic download` | `--name=NAME` | OPTIONAL FLAGS | If specified, the file name within the artifact to download. |
| `gcloud artifacts generic download` | `--parallelism=PARALLELISM` | OPTIONAL FLAGS | Specifies the number of threads to use for downloading the file in parallel. |
| `gcloud artifacts generic download` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the repository. |
| `gcloud artifacts generic download` | `--repository=REPOSITORY` | OPTIONAL FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts generic upload` | `--package=PACKAGE` | REQUIRED FLAGS | The package to upload. |
| `gcloud artifacts generic upload` | `--version=VERSION` | REQUIRED FLAGS | The version of the package. |
| `gcloud artifacts generic upload` | `--source=SOURCE` | REQUIRED FLAGS | The path to the file you are uploading. |
| `gcloud artifacts generic upload` | `--source-directory=SOURCE_DIRECTORY` | REQUIRED FLAGS | The directory you are uploading. |
| `gcloud artifacts generic upload` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts generic upload` | `--destination-path=DESTINATION_PATH` | OPTIONAL FLAGS | Use to specify the path to upload a generic artifact to within a folder structure. |
| `gcloud artifacts generic upload` | `--skip-existing` | OPTIONAL FLAGS | If specified, skip uploading files that already exist in the repository, and continue to upload the remaining files. |
| `gcloud artifacts generic upload` | `--location=LOCATION` | OPTIONAL FLAGS | Location of the repository. |
| `gcloud artifacts generic upload` | `--repository=REPOSITORY` | OPTIONAL FLAGS | ID of the repository or fully qualified identifier for the repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `download` / `upload` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/generic (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
