---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/print-settings
---

# gcloud artifacts print-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts print-settings gradle

Adapted (not in the official docs): in this help text, the `gradle` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts print-settings gradle - print a snippet to add a
        repository to the Gradle build.gradle file

SYNOPSIS
    gcloud artifacts print-settings gradle [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print a snippet to add a repository to the Gradle build.gradle file.

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud artifacts print-settings gradle \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud artifacts print-settings gradle --repository="my-repository" \
            --project=PROJECT_ID

    To print a snippet using service account key:

        $ gcloud artifacts print-settings gradle --json-key=path/to/key.json \
            --project=PROJECT_ID

FLAGS
     --json-key=JSON_KEY
        Path to service account JSON key. If not specified, current active
        service account credentials or a placeholder for gcloud credentials is
        used.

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

        $ gcloud alpha artifacts print-settings gradle

        $ gcloud beta artifacts print-settings gradle
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts print-settings gradle \
    --repository=REPOSITORY_ID \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings gradle \
    --repository="my-repository" \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings gradle \
    --repository=REPOSITORY_ID \
    --location=us \
    --json-key=path/to/key.json \
    --project=PROJECT_ID
```

### gcloud artifacts print-settings mvn

Adapted (not in the official docs): in this help text, the `mvn` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts print-settings mvn - print a snippet to add a Maven
        repository to the pom.xml file

SYNOPSIS
    gcloud artifacts print-settings mvn [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print a snippet to add a Maven repository to the pom.xml file.

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud artifacts print-settings mvn \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud artifacts print-settings mvn --repository="my-repository" \
            --project=PROJECT_ID

    To print a snippet using service account key:

        $ gcloud artifacts print-settings mvn --json-key=path/to/key.json \
            --project=PROJECT_ID

FLAGS
     --json-key=JSON_KEY
        Path to service account JSON key. If not specified, current active
        service account credentials or a placeholder for gcloud credentials is
        used.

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

        $ gcloud alpha artifacts print-settings mvn

        $ gcloud beta artifacts print-settings mvn
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts print-settings mvn \
    --repository=REPOSITORY_ID \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings mvn \
    --repository="my-repository" \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings mvn \
    --repository=REPOSITORY_ID \
    --location=us \
    --json-key=path/to/key.json \
    --project=PROJECT_ID
```

### gcloud artifacts print-settings npm

Adapted (not in the official docs): in this help text, the `npm` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts print-settings npm - print credential settings to add to
        the .npmrc file

SYNOPSIS
    gcloud artifacts print-settings npm [--json-key=JSON_KEY] [--scope=SCOPE]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print credential settings to add to the .npmrc file for connecting to an
    npm repository.

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud artifacts print-settings npm \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud artifacts print-settings npm --repository="my-repository" \
            --project=PROJECT_ID

    To print a snippet using service account key:

        $ gcloud artifacts print-settings npm --json-key=path/to/key.json \
            --project=PROJECT_ID

    To print a snippet for the repository set in the artifacts/repository
    property with scope @my-company:

        $ gcloud artifacts print-settings npm --scope=@my-company \
            --project=PROJECT_ID

FLAGS
     --json-key=JSON_KEY
        Path to service account JSON key. If not specified, current active
        service account credentials or a placeholder for gcloud credentials is
        used.

     --scope=SCOPE
        The scope to associate with the Artifact Registry registry. If not
        specified, Artifact Registry is set as the default registry.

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

        $ gcloud alpha artifacts print-settings npm

        $ gcloud beta artifacts print-settings npm
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts print-settings npm \
    --repository=REPOSITORY_ID \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings npm \
    --repository="my-repository" \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings npm \
    --repository=REPOSITORY_ID \
    --location=us \
    --json-key=path/to/key.json \
    --project=PROJECT_ID

gcloud artifacts print-settings npm \
    --repository=REPOSITORY_ID \
    --location=us \
    --scope=@my-company \
    --project=PROJECT_ID
```

### gcloud artifacts print-settings python

Adapted (not in the official docs): in this help text, the `python` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts print-settings python - print credential settings to add
        to the .pypirc and pip.conf files

SYNOPSIS
    gcloud artifacts print-settings python [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print credential settings to add to the .pypirc and pip.conf files for
    connecting to a Python package repository.

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud artifacts print-settings python \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud artifacts print-settings python --repository="my-repository" \
            --project=PROJECT_ID

    To print a snippet using service account key:

        $ gcloud artifacts print-settings python --json-key=path/to/key.json \
            --project=PROJECT_ID

FLAGS
     --json-key=JSON_KEY
        Path to service account JSON key. If not specified, output returns
        either credentials for an active service account or a placeholder for
        the current user account.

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

        $ gcloud alpha artifacts print-settings python

        $ gcloud beta artifacts print-settings python
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud artifacts print-settings python \
    --repository=REPOSITORY_ID \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings python \
    --repository="my-repository" \
    --location=us \
    --project=PROJECT_ID

gcloud artifacts print-settings python \
    --repository=REPOSITORY_ID \
    --location=us \
    --json-key=path/to/key.json \
    --project=PROJECT_ID
```

### gcloud beta artifacts print-settings apt

Adapted (not in the official docs): in this help text, the `apt` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta artifacts print-settings apt - print settings to add to the
        sources.list.d directory

SYNOPSIS
    gcloud beta artifacts print-settings apt
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud beta artifacts print-settings apt \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud beta artifacts print-settings apt \
            --repository="my-repository" \
            --project=PROJECT_ID
```

### gcloud beta artifacts print-settings gradle

```text
NAME
    gcloud beta artifacts print-settings gradle - print a snippet to add a
        repository to the Gradle build.gradle file

SYNOPSIS
    gcloud beta artifacts print-settings gradle [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts print-settings mvn

```text
NAME
    gcloud beta artifacts print-settings mvn - print a snippet to add a Maven
        repository to the pom.xml file

SYNOPSIS
    gcloud beta artifacts print-settings mvn [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts print-settings npm

```text
NAME
    gcloud beta artifacts print-settings npm - print credential settings to add
        to the .npmrc file

SYNOPSIS
    gcloud beta artifacts print-settings npm [--json-key=JSON_KEY]
        [--scope=SCOPE] [--location=LOCATION --repository=REPOSITORY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts print-settings python

```text
NAME
    gcloud beta artifacts print-settings python - print credential settings to
        add to the .pypirc and pip.conf files

SYNOPSIS
    gcloud beta artifacts print-settings python [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts print-settings yum

Adapted (not in the official docs): in this help text, the `yum` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta artifacts print-settings yum - print settings to add to the
        yum.repos.d directory

SYNOPSIS
    gcloud beta artifacts print-settings yum
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print a snippet for the repository set in the artifacts/repository
    property in the default location:

        $ gcloud beta artifacts print-settings yum \
            --project=PROJECT_ID

    To print a snippet for repository my-repository in the default location:

        $ gcloud beta artifacts print-settings yum \
            --repository="my-repository" \
            --project=PROJECT_ID
```

### gcloud alpha artifacts print-settings apt

```text
NAME
    gcloud alpha artifacts print-settings apt - print settings to add to the
        sources.list.d directory

SYNOPSIS
    gcloud alpha artifacts print-settings apt
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts print-settings gradle

```text
NAME
    gcloud alpha artifacts print-settings gradle - print a snippet to add a
        repository to the Gradle build.gradle file

SYNOPSIS
    gcloud alpha artifacts print-settings gradle [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts print-settings mvn

```text
NAME
    gcloud alpha artifacts print-settings mvn - print a snippet to add a Maven
        repository to the pom.xml file

SYNOPSIS
    gcloud alpha artifacts print-settings mvn [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts print-settings npm

```text
NAME
    gcloud alpha artifacts print-settings npm - print credential settings to
        add to the .npmrc file

SYNOPSIS
    gcloud alpha artifacts print-settings npm [--json-key=JSON_KEY]
        [--scope=SCOPE] [--location=LOCATION --repository=REPOSITORY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts print-settings python

```text
NAME
    gcloud alpha artifacts print-settings python - print credential settings to
        add to the .pypirc and pip.conf files

SYNOPSIS
    gcloud alpha artifacts print-settings python [--json-key=JSON_KEY]
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts print-settings yum

```text
NAME
    gcloud alpha artifacts print-settings yum - print settings to add to the
        yum.repos.d directory

SYNOPSIS
    gcloud alpha artifacts print-settings yum
        [--location=LOCATION --repository=REPOSITORY] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts print-settings gradle` | `--json-key=JSON_KEY` | FLAGS | Path to service account JSON key. |
| `gcloud artifacts print-settings gradle` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts print-settings gradle` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts print-settings mvn` | `--json-key=JSON_KEY` | FLAGS | Path to service account JSON key. |
| `gcloud artifacts print-settings mvn` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts print-settings mvn` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts print-settings npm` | `--json-key=JSON_KEY` | FLAGS | Path to service account JSON key. |
| `gcloud artifacts print-settings npm` | `--scope=SCOPE` | FLAGS | The scope to associate with the Artifact Registry registry. |
| `gcloud artifacts print-settings npm` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts print-settings npm` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts print-settings python` | `--json-key=JSON_KEY` | FLAGS | Path to service account JSON key. |
| `gcloud artifacts print-settings python` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud artifacts print-settings python` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud beta artifacts print-settings apt` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud beta artifacts print-settings apt` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud beta artifacts print-settings yum` | `--location=LOCATION` | FLAGS | Location of the repository. |
| `gcloud beta artifacts print-settings yum` | `--repository=REPOSITORY` | FLAGS | ID of the repository or fully qualified identifier for the repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `apt` / `gradle` / `mvn` / `npm` / `python` / `yum` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example relies on the `artifacts/repository` and `artifacts/location` properties, which `gcloud help` describes as set already ("the repository set in the artifacts/repository property in the default location"); without them gcloud 593.0.0 fails ("Failed to find attribute [repository]" and "Failed to find attribute [location]"); the runnable form passes the placeholder `--repository=REPOSITORY_ID` (an example that names the repository, such as `my-repository`, keeps it as the help gives it) and `--location=us`, the `us` location used elsewhere in the Artifact Registry help.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/print-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
