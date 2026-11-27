---
source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/storage/dags
---

# gcloud composer environments storage dags

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud composer environments storage dags delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments storage dags delete - delete DAG files from an
        Cloud Composer environment's Cloud Storage bucket

SYNOPSIS
    gcloud composer environments storage dags delete [TARGET]
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete DAG files from an Cloud Composer environment's Cloud Storage bucket.

EXAMPLES
    To delete the dags in the path path/to/dags, for the environment named
    environment-1 in the location us-east1, run:

        $ gcloud composer environments storage dags delete path/to/dags \
            --environment=environment-1 --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [TARGET]
        A relative path to a file or subdirectory to delete within the dags
        Cloud Storage subdirectory. If not specified, the entire contents of
        the dags subdirectory will be deleted.

REQUIRED FLAGS
     Environment resource - The environment whose DAGs to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments storage dags delete

        $ gcloud beta composer environments storage dags delete
```

### gcloud composer environments storage dags export

Adapted (not in the official docs): in this help text, the `export` examples name the environment with `--environment=myenv --location=LOCATION` instead of a positional argument (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments storage dags export - export DAGs from an
        environment into local storage or Cloud Storage

SYNOPSIS
    gcloud composer environments storage dags export --destination=DESTINATION
        (--environment=ENVIRONMENT : --location=LOCATION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the SOURCE is a directory, it and its contents are are exported
    recursively. If no SOURCE is provided, the entire contents of the
    environment's DAGs directory will be exported. Colliding files in the
    DESTINATION will be overwritten. If a file exists in the DESTINATION but
    there is no corresponding file to overwrite it, it is untouched.

EXAMPLES
    Suppose the environment myenv's Cloud Storage bucket has the following
    structure:

        gs://the-bucket
        |
        +-- dags
        |   |
        |   +-- file1.py
        |   +-- file2.py
        |   |
        |   +-- subdir1
        |   |   |
        |   |   +-- file3.py
        |   |   +-- file4.py

    And the local directory '/foo' has the following structure:

        /foo
        |
        +-- file1.py
        +-- fileX.py
        |   |
        |   +-- subdir1
        |   |   |
        |   |   +-- file3.py
        |   |   +-- fileY.py

    The following command:

        gcloud composer environments storage dags export --environment=myenv --location=LOCATION --destination=/foo

    would result in the following structure in the local '/foo' directory:

        /foo
        |
        +-- file1.py
        +-- file2.py
        +-- fileX.py
        |   |
        |   +-- subdir1
        |   |   |
        |   |   +-- file3.py
        |   |   +-- file4.py
        |   |   +-- fileY.py

    The local files '/foo/file1.py' and '/foo/subdir1/file3.py' will be
    overwritten with the contents of the corresponding files in the Cloud
    Storage bucket.

    If instead we had run

        gcloud composer environments storage dags export --environment=myenv --location=LOCATION --source=subdir1/file3.py --destination=/foo

    the resulting local directory structure would be the following:

        /foo
        |
        +-- file1.py
        +-- file3.py
        +-- fileX.py
        |   |
        |   +-- subdir1
        |   |   |
        |   |   +-- file3.py
        |   |   +-- fileY.py

    No local files would be overwritten since
    'gs://the-bucket/dags/subdir1/file3.py' was written to '/foo/file3.py'
    instead of 'foo/subdir1/file3.py'.

REQUIRED FLAGS
     --destination=DESTINATION
        The path to an existing local directory or a Cloud Storage
        bucket/directory into which to export files.

     Environment resource - The environment from whose Cloud Storage bucket to
     export DAGs. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

OPTIONAL FLAGS
     --source=SOURCE
        An optional relative path to a file or directory to be exported from
        the dags/ subdirectory in the environment's Cloud Storage bucket.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments storage dags export

        $ gcloud beta composer environments storage dags export
```

### gcloud composer environments storage dags import

Adapted (not in the official docs): in this help text, the `import` examples name the environment with `--environment=myenv --location=LOCATION` instead of a positional argument, and name the target project with the `PROJECT_ID` placeholder (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments storage dags import - import DAGs from local
        storage or Cloud Storage into an environment

SYNOPSIS
    gcloud composer environments storage dags import --source=SOURCE
        (--environment=ENVIRONMENT : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the SOURCE is a directory, it and its contents are imported recursively.
    Colliding files in the environment's Cloud Storage bucket will be
    overwritten. If a file exists in the bucket but is not present in the
    SOURCE, it is not removed.

EXAMPLES
    Suppose the '/foo' directory in the local filesystem has the following
    structure:

        foo
        |
        +-- subdir1
        |   |
        |   +-- file1.txt
        |   +-- file2.txt
        |
        +-- subdir2
        |   |
        |   +-- file3.txt
        |   +-- file4.txt

    And the environment myenv's Cloud Storage bucket has the following
    structure:

        gs://the-bucket
        |
        +-- dags
        |   |
        |   +-- foo
        |   |   |
        |   |   +-- subdir1
        |   |   |   |
        |   |   |   +-- bar.txt

    The following command:

        gcloud composer environments storage dags import --environment=myenv --location=LOCATION --source=/foo --project=PROJECT_ID

    would result in the following structure in myenv's Cloud Storage bucket:

        gs://the-bucket
        |
        +-- dags
        |   |
        |   +-- foo
        |   |   |
        |   |   +-- subdir1
        |   |   |   |
        |   |   |   +-- bar.txt
        |   |   |   +-- file1.txt
        |   |   |   +-- file2.txt
        |   |   |
        |   |   +-- subdir2
        |   |   |   |
        |   |   |   +-- file3.txt
        |   |   |   +-- file4.txt

    If instead we had run

        gcloud composer environments storage dags import --environment=myenv --location=LOCATION --source=/foo --destination=bar --project=PROJECT_ID

    the resulting bucket structure would be the following:

        gs://the-bucket
        |
        +-- dags
        |   |
        |   +-- foo
        |   |   |
        |   |   +-- subdir1
        |   |   |   |
        |   |   |   +-- bar.txt
        |   |
        |   +-- bar
        |   |   |
        |   |   +-- foo
        |   |   |   |
        |   |   |   +-- subdir1
        |   |   |   |   |
        |   |   |   |   +-- file1.txt
        |   |   |   |   +-- file2.txt
        |   |   |   |
        |   |   |   +-- subdir2
        |   |   |   |   |
        |   |   |   |   +-- file3.txt
        |   |   |   |   +-- file4.txt

REQUIRED FLAGS
     --source=SOURCE
        Path to a local directory/file or Cloud Storage bucket/object to be
        imported into the dags/ subdirectory in the environment's Cloud Storage
        bucket. Cloud Storage paths must begin with 'gs://'.

     Environment resource - The environment into whose Cloud Storage bucket to
     import DAGs. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

OPTIONAL FLAGS
     --destination=DESTINATION
        An optional subdirectory under the dags/ directory in the environment's
        Cloud Storage bucket into which to import files. May contain forward
        slashes to delimit multiple levels of subdirectory nesting, but should
        not contain leading or trailing slashes. If the DESTINATION does not
        exist, it will be created.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments storage dags import

        $ gcloud beta composer environments storage dags import
```

### gcloud composer environments storage dags list

```text
NAME
    gcloud composer environments storage dags list - list the DAG files for a
        Cloud Composer environment

SYNOPSIS
    gcloud composer environments storage dags list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the DAG files for a Cloud Composer environment.

EXAMPLES
    To list the dags for the Cloud Composer environment environment-1 and
    location us-central1, run:

        $ gcloud composer environments storage dags list \
            --environment=environment-1 --location=us-central1

REQUIRED FLAGS
     Environment resource - The environment for which to list DAGs. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments storage dags list

        $ gcloud beta composer environments storage dags list
```

### gcloud beta composer environments storage dags delete

```text
NAME
    gcloud beta composer environments storage dags delete - delete DAG files
        from an Cloud Composer environment's Cloud Storage bucket

SYNOPSIS
    gcloud beta composer environments storage dags delete [TARGET]
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta composer environments storage dags export

```text
NAME
    gcloud beta composer environments storage dags export - export DAGs from an
        environment into local storage or Cloud Storage

SYNOPSIS
    gcloud beta composer environments storage dags export
        --destination=DESTINATION
        (--environment=ENVIRONMENT : --location=LOCATION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta composer environments storage dags import

```text
NAME
    gcloud beta composer environments storage dags import - import DAGs from
        local storage or Cloud Storage into an environment

SYNOPSIS
    gcloud beta composer environments storage dags import --source=SOURCE
        (--environment=ENVIRONMENT : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta composer environments storage dags list

```text
NAME
    gcloud beta composer environments storage dags list - list the DAG files
        for a Cloud Composer environment

SYNOPSIS
    gcloud beta composer environments storage dags list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments storage dags delete

```text
NAME
    gcloud alpha composer environments storage dags delete - delete DAG files
        from an Cloud Composer environment's Cloud Storage bucket

SYNOPSIS
    gcloud alpha composer environments storage dags delete [TARGET]
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments storage dags export

```text
NAME
    gcloud alpha composer environments storage dags export - export DAGs from
        an environment into local storage or Cloud Storage

SYNOPSIS
    gcloud alpha composer environments storage dags export
        --destination=DESTINATION
        (--environment=ENVIRONMENT : --location=LOCATION) [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments storage dags import

```text
NAME
    gcloud alpha composer environments storage dags import - import DAGs from
        local storage or Cloud Storage into an environment

SYNOPSIS
    gcloud alpha composer environments storage dags import --source=SOURCE
        (--environment=ENVIRONMENT : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments storage dags list

```text
NAME
    gcloud alpha composer environments storage dags list - list the DAG files
        for a Cloud Composer environment

SYNOPSIS
    gcloud alpha composer environments storage dags list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud composer environments storage dags delete` | `[TARGET]` | POSITIONAL ARGUMENTS | A relative path to a file or subdirectory to delete within the dags Cloud Storage subdirectory. (When it is omitted, the help says: "If not specified, the entire contents of the dags subdirectory will be deleted.") |
| `gcloud composer environments storage dags delete` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments storage dags delete` | `--location=LOCATION` | REQUIRED FLAGS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments storage dags export` | `--destination=DESTINATION` | REQUIRED FLAGS | The path to an existing local directory or a Cloud Storage bucket/directory into which to export files. |
| `gcloud composer environments storage dags export` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments storage dags export` | `--location=LOCATION` | REQUIRED FLAGS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments storage dags export` | `--source=SOURCE` | OPTIONAL FLAGS | An optional relative path to a file or directory to be exported from the dags/ subdirectory in the environment's Cloud Storage bucket. |
| `gcloud composer environments storage dags import` | `--source=SOURCE` | REQUIRED FLAGS | Path to a local directory/file or Cloud Storage bucket/object to be imported into the dags/ subdirectory in the environment's Cloud Storage bucket. |
| `gcloud composer environments storage dags import` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments storage dags import` | `--location=LOCATION` | REQUIRED FLAGS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments storage dags import` | `--destination=DESTINATION` | OPTIONAL FLAGS | An optional subdirectory under the dags/ directory in the environment's Cloud Storage bucket into which to import files. |
| `gcloud composer environments storage dags list` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments storage dags list` | `--location=LOCATION` | REQUIRED FLAGS | Region where Composer environment runs or in which to create the environment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `export` and `import` examples of `gcloud composer environments storage dags` pass the environment as a positional argument (for example `gcloud composer environments storage dags export myenv --destination=/foo` and `gcloud composer environments storage dags import myenv --source=/foo`), but the SYNOPSIS of these commands has no positional argument and takes the environment with `(--environment=ENVIRONMENT : --location=LOCATION)`; gcloud 593.0.0 rejects the examples ("unrecognized arguments: myenv"). This page writes `--environment=myenv --location=LOCATION` in the four examples (Adapted; `LOCATION` is the region of the environment).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/storage/dags (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
