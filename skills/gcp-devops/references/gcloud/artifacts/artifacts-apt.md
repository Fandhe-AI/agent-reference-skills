---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/apt
---

# gcloud artifacts apt

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts apt import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts apt import - import one or more Debian packages into an
        artifact repository

SYNOPSIS
    gcloud artifacts apt import [[REPOSITORY] --location=LOCATION]
        --gcs-source=[GCS_SOURCE,...] [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud artifacts apt import imports Debian packages from Google Cloud
    Storage into the specified artifact repository.

EXAMPLES
    To import the package my-package.deb from Google Cloud Storage into
    my-repo, run:

        $ gcloud artifacts apt import my-repo --location=us-central1 \
            --gcs-source=gs://my-bucket/path/to/my-package.deb \
            --project=PROJECT_ID

    To import the packages my-package.deb and other-package.deb into my-repo,
    run:

        $ gcloud artifacts apt import my-repo --location=us-central1 \
            --gcs-source=gs://my-bucket/path/to/my-package.deb,gs://my-bucket/path/to/other-package.deb \
            --project=PROJECT_ID

    To import all packages from my-directory into my-repo, run:

        $ gcloud artifacts apt import my-repo --location=us-central1 \
            --gcs-source=gs://my-bucket/my-directory/* \
            --project=PROJECT_ID

    To import all packages in all subdirectories from a Google Cloud Storage
    bucket into my-repo, run:

        $ gcloud artifacts apt import my-repo --location=us-central1 \
            --gcs-source=gs://my-bucket/** \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Artifact Registry repository. If not specified,
     the current artifacts/repository is used. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * set the property artifacts/repository with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [REPOSITORY]
        ID of the repository or fully qualified identifier for the repository.

        To set the repository attribute:
        * provide the argument repository on the command line;
        * set the property artifacts/repository.

     --location=LOCATION
        Location of the repository.

        To set the location attribute:
        * provide the argument repository on the command line with a fully
          specified name;
        * set the property artifacts/repository with a fully specified name;
        * provide the argument --location on the command line;
        * set the property artifacts/location.

REQUIRED FLAGS
     --gcs-source=[GCS_SOURCE,...]
        The Google Cloud Storage location of a package to import. To import
        multiple packages, use wildcards at the end of the path.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts apt import

        $ gcloud beta artifacts apt import
```

### gcloud artifacts apt upload

Adapted (not in the official docs): in this help text, the `upload` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts apt upload - upload a Debian package to an artifact
        repository

SYNOPSIS
    gcloud artifacts apt upload [[REPOSITORY] --location=LOCATION]
        --source=SOURCE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud artifacts apt upload uploads a Debian package to the specified
    artifact repository.

EXAMPLES
    To upload the package my-package.deb to my-repo, run:

        $ gcloud artifacts apt upload my-repo --location=us-central1 \
            --source=my-package.deb \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Artifact Registry repository. If not specified,
     the current artifacts/repository is used. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * set the property artifacts/repository with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [REPOSITORY]
        ID of the repository or fully qualified identifier for the repository.

        To set the repository attribute:
        * provide the argument repository on the command line;
        * set the property artifacts/repository.

     --location=LOCATION
        Location of the repository.

        To set the location attribute:
        * provide the argument repository on the command line with a fully
          specified name;
        * set the property artifacts/repository with a fully specified name;
        * provide the argument --location on the command line;
        * set the property artifacts/location.

REQUIRED FLAGS
     --source=SOURCE
        The path of a package to upload.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha artifacts apt upload

        $ gcloud beta artifacts apt upload
```

### gcloud beta artifacts apt import

```text
NAME
    gcloud beta artifacts apt import - import one or more Debian packages into
        an artifact repository

SYNOPSIS
    gcloud beta artifacts apt import [[REPOSITORY] --location=LOCATION]
        --gcs-source=[GCS_SOURCE,...] [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts apt upload

```text
NAME
    gcloud beta artifacts apt upload - upload a Debian package to an artifact
        repository

SYNOPSIS
    gcloud beta artifacts apt upload [[REPOSITORY] --location=LOCATION]
        --source=SOURCE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts apt import

```text
NAME
    gcloud alpha artifacts apt import - import one or more Debian packages into
        an artifact repository

SYNOPSIS
    gcloud alpha artifacts apt import [[REPOSITORY] --location=LOCATION]
        --gcs-source=[GCS_SOURCE,...] [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts apt upload

```text
NAME
    gcloud alpha artifacts apt upload - upload a Debian package to an artifact
        repository

SYNOPSIS
    gcloud alpha artifacts apt upload [[REPOSITORY] --location=LOCATION]
        --source=SOURCE [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts apt import` | `[REPOSITORY]` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts apt import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the repository. |
| `gcloud artifacts apt import` | `--gcs-source=[GCS_SOURCE,...]` | REQUIRED FLAGS | The Google Cloud Storage location of a package to import. |
| `gcloud artifacts apt import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud artifacts apt upload` | `[REPOSITORY]` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts apt upload` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the repository. |
| `gcloud artifacts apt upload` | `--source=SOURCE` | REQUIRED FLAGS | The path of a package to upload. |
| `gcloud artifacts apt upload` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` / `upload` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/apt (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
