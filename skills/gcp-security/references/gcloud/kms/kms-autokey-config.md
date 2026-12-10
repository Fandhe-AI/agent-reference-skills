---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/autokey-config
---

# gcloud kms autokey-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms autokey-config describe

Adapted (not in the official docs): in this help text, the `gcloud kms autokey-config describe` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER`), using the first alternative of each required choice (`--folder=FOLDER`); the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms autokey-config describe - describe the AutokeyConfig of a folder
        or project

SYNOPSIS
    gcloud kms autokey-config describe (--folder=FOLDER | --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms autokey-config describe can be used to retrieve the
    AutokeyConfig of a folder or project.

EXAMPLES
    The following command retrieves the AutokeyConfig of a folder having
    folder-id 123:

        $ gcloud kms autokey-config describe --folder=123 \
            --project=PROJECT_ID

    The following command retrieves the AutokeyConfig of a project having
    project-id my-project:

        $ gcloud kms autokey-config describe --folder=FOLDER --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          The folder id in which the AutokeyConfig resource exists.

       --project=PROJECT
          The project id in which the AutokeyConfig resource exists.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms autokey-config describe

        $ gcloud beta kms autokey-config describe
```

### gcloud kms autokey-config show-effective-config

```text
NAME
    gcloud kms autokey-config show-effective-config - get the effective Cloud
        KMS AutokeyConfig for a given folder or project

SYNOPSIS
    gcloud kms autokey-config show-effective-config
        [--folder=FOLDER | --project=PROJECT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms autokey-config show-effective-config can be used to get the
    effective Cloud KMS AutokeyConfig for a given folder or project.

EXAMPLES
    The following command retrieves the effective Cloud KMS AutokeyConfig for a
    given folder 123:

        $ gcloud kms autokey-config show-effective-config --folder=123

    The following command retrieves the effective Cloud KMS AutokeyConfig for a
    given project my-project:

        $ gcloud kms autokey-config show-effective-config \
            --project=my-project

    If neither flag is provided, then the current project will be used.

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          The folder id in which the AutokeyConfig resource exists.

       --project=PROJECT
          The project id in which the AutokeyConfig resource exists.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms autokey-config show-effective-config

        $ gcloud beta kms autokey-config show-effective-config
```

### gcloud kms autokey-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `update` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms autokey-config update - update the AutokeyConfig for a folder or
        project

SYNOPSIS
    gcloud kms autokey-config update CONFIG_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms autokey-config update can be used to update the AutokeyConfig
    for a folder or project.

POSITIONAL ARGUMENTS
     CONFIG_FILE
        The file containing the AutokeyConfig resource.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms autokey-config update

        $ gcloud beta kms autokey-config update
```

### gcloud beta kms autokey-config describe

```text
NAME
    gcloud beta kms autokey-config describe - describe the AutokeyConfig of a
        folder or project

SYNOPSIS
    gcloud beta kms autokey-config describe
        (--folder=FOLDER | --project=PROJECT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms autokey-config show-effective-config

```text
NAME
    gcloud beta kms autokey-config show-effective-config - get the effective
        Cloud KMS AutokeyConfig for a given folder or project

SYNOPSIS
    gcloud beta kms autokey-config show-effective-config
        [--folder=FOLDER | --project=PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms autokey-config update

```text
NAME
    gcloud beta kms autokey-config update - update the AutokeyConfig for a
        folder or project

SYNOPSIS
    gcloud beta kms autokey-config update CONFIG_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms autokey-config describe

```text
NAME
    gcloud alpha kms autokey-config describe - describe the AutokeyConfig of a
        folder or project

SYNOPSIS
    gcloud alpha kms autokey-config describe
        (--folder=FOLDER | --project=PROJECT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms autokey-config show-effective-config

```text
NAME
    gcloud alpha kms autokey-config show-effective-config - get the effective
        Cloud KMS AutokeyConfig for a given folder or project

SYNOPSIS
    gcloud alpha kms autokey-config show-effective-config
        [--folder=FOLDER | --project=PROJECT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms autokey-config update

```text
NAME
    gcloud alpha kms autokey-config update - update the AutokeyConfig for a
        folder or project

SYNOPSIS
    gcloud alpha kms autokey-config update CONFIG_FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms autokey-config describe` | `--folder=FOLDER` | REQUIRED FLAGS | The folder id in which the AutokeyConfig resource exists. |
| `gcloud kms autokey-config describe` | `--project=PROJECT` | REQUIRED FLAGS | The project id in which the AutokeyConfig resource exists. |
| `gcloud kms autokey-config show-effective-config` | `--folder=FOLDER` | FLAGS | The folder id in which the AutokeyConfig resource exists. |
| `gcloud kms autokey-config show-effective-config` | `--project=PROJECT` | FLAGS | The project id in which the AutokeyConfig resource exists. |
| `gcloud kms autokey-config update` | `CONFIG_FILE` | POSITIONAL ARGUMENTS | The file containing the AutokeyConfig resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud kms autokey-config describe` (added: `--folder=FOLDER`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud kms autokey-config describe` requires one of 2 alternatives; the example uses the first one listed (`--folder=FOLDER`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Removed from the official examples: the `gcloud kms autokey-config update` example in `gcloud help` names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; see the update flags on this page.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/autokey-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
