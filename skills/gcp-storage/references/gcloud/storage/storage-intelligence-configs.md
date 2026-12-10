---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/intelligence-configs
---

# gcloud storage intelligence-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage intelligence-configs describe

```text
NAME
    gcloud storage intelligence-configs describe - describes storage
        intelligence configuration

SYNOPSIS
    gcloud storage intelligence-configs describe
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe storage intelligence config for the organization, sub-folder or
    project.

EXAMPLES
    The following command describes storage intelligence config for the
    sub-folder with id 123456.

        $ gcloud storage intelligence-configs describe --sub-folder=123456

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Specifies organization id for the storage intelligence config.

       --project=PROJECT
          Specifies project for the storage intelligence config.

       --sub-folder=SUB_FOLDER
          Specifies sub-folder id for the storage intelligence config.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage intelligence-configs describe
```

### gcloud storage intelligence-configs disable

Adapted (not in the official docs): in this help text, the `gcloud storage intelligence-configs disable` example adds the arguments that the SYNOPSIS requires (`--organization=ORGANIZATION`), using the first alternative of each required choice (`--organization=ORGANIZATION`); the `disable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage intelligence-configs disable - disables storage intelligence

SYNOPSIS
    gcloud storage intelligence-configs disable
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable storage intelligence for the organization, sub-folder or project.

EXAMPLES
    The following command disables storage intelligence for the project.

        $ gcloud storage intelligence-configs disable --organization=ORGANIZATION --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Specifies organization id for the storage intelligence config.

       --project=PROJECT
          Specifies project for the storage intelligence config.

       --sub-folder=SUB_FOLDER
          Specifies sub-folder id for the storage intelligence config.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage intelligence-configs disable
```

### gcloud storage intelligence-configs enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage intelligence-configs enable - enables storage intelligence

SYNOPSIS
    gcloud storage intelligence-configs enable
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER)
        [--trial-edition
          --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
          --exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable storage intelligence plan for the organization, sub-folder or
    project along with filters. The command sets STANDARD edition by default if
    no other edition flags like ``--trial-edition`` are specified.

EXAMPLES
    To remove buckets from the storage intelligence plan, Use the following
    command with --exclude-bucket-id-regexes flag. to specify list of bucket id
    regexes.,

        $ gcloud storage intelligence-configs enable --organization=my-org \
            --exclude-bucket-id-regexes="my-bucket-.*"

    To apply location based filters in the storage intelligence plan, Use
    --include-locations or --exclude-locations flags to specify allowed list of
    locations or excluded list of locations. The following command updates
    storage intelligence plan of sub-folder 123456 with the specified list of
    included locations.,

        $ gcloud storage intelligence-configs enable --sub-folder=123456 \
            --include-locations="us-east1","us-west1"

    The following command enables storage intelligence with Trial edition for
    the given project,

        $ gcloud storage intelligence-configs enable --project=PROJECT_ID \
            --trial-edition

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Specifies organization id for the storage intelligence config.

       --project=PROJECT
          Specifies project for the storage intelligence config.

       --sub-folder=SUB_FOLDER
          Specifies sub-folder id for the storage intelligence config.

SETTINGS FLAGS
     --trial-edition
        Enables Storage Intelligence for TRIAL edition.

     At most one of these can be specified:

       --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          Sets filter for bucket id regexes to exclude. Accepts list of bucket
          id regexes in comma separated format. If the regex contains special
          characters that may have a specific meaning in the shell, escape them
          using backslashes(\). To clear bucket id regexes list, provide flag
          with an empty list. e.g --exclude-bucket-id-regexes="" or
          --exclude-bucket-id-regexes= .

       --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
          Sets filter for bucket id regexes to include. Accepts list of bucket
          id regexes in comma separated format. If the regex contains special
          characters that may have a specific meaning in the shell, escape them
          using backslashes(\). To clear bucket id regexes list, provide flag
          with empty list. e.g --include-bucket-id-regexes="" or
          --include-bucket-id-regexes= .

     At most one of these can be specified:

       --exclude-locations=[EXCLUDE_LOCATIONS,...]
          Comma separated list of locations
          (https://cloud.google.com/storage/docs/locations#available-locations)
          to exclude in storage intelligence filter. To clear excluded
          locations, provide flag with empty list. e.g --exclude-locations=""
          or --exclude-locations= .

       --include-locations=[INCLUDE_LOCATIONS,...]
          Comma separated list of locations
          (https://cloud.google.com/storage/docs/locations#available-locations)
          to include in storage intelligence filter. To clear included
          locations, provide flag with empty list. e.g --include-locations=""
          or --include-locations= .

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage intelligence-configs enable
```

### gcloud storage intelligence-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage intelligence-configs update - updates storage intelligence
        configuration

SYNOPSIS
    gcloud storage intelligence-configs update
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER)
        (--inherit-from-parent | --trial-edition
          --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
          --exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update storage intelligence configuration for the organization, sub-folder
    or project. The command sets STANDARD edition by default if no other
    edition flags like ``--trial-edition`` or ``--inherit-from-parent`` are
    specified.

EXAMPLES
    To limit buckets in the storage intelligence configuration, Use the
    following command with --include-bucket-id-regexes flag. to specify list of
    bucket ids and bucket id regexes.,

        $ gcloud storage intelligence-configs update --organization=my-org \
            --include-bucket-id-regexes=my-bucket-.*

    To apply location based filters in the storage intelligence configuration,
    Use --include-locations or --exclude-locations flags to specify allowed
    list of locations or excluded list of locations. The following command
    updates storage intelligence configuration of sub-folder 123456 with the
    specified list of excluded locations.,

        $ gcloud storage intelligence-configs update --sub-folder=123456 \
            --exclude-locations=us-east1,us-west1

    The following command updates storage intelligence for the given project by
    inheriting existing storage intelligence configuration from the
    hierarchical parent resource.,

        $ gcloud storage intelligence-configs update --project=PROJECT_ID \
            --inherit-from-parent

    To clear included locations from the project storage intelligence, Use the
    following command.,

        $ gcloud storage intelligence-configs update --project=PROJECT_ID \
            --include-locations=

REQUIRED FLAGS
     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Specifies organization id for the storage intelligence config.

       --project=PROJECT
          Specifies project for the storage intelligence config.

       --sub-folder=SUB_FOLDER
          Specifies sub-folder id for the storage intelligence config.

     Exactly one of these must be specified:

       --inherit-from-parent
          Specifies storage intelligence config to be inherited from parent.

       Or at least one of these can be specified:

         --trial-edition
            Enables Storage Intelligence for TRIAL edition.

         At most one of these can be specified:

           --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
              Sets filter for bucket id regexes to exclude. Accepts list of
              bucket id regexes in comma separated format. If the regex
              contains special characters that may have a specific meaning in
              the shell, escape them using backslashes(\). To clear bucket id
              regexes list, provide flag with an empty list. e.g
              --exclude-bucket-id-regexes="" or --exclude-bucket-id-regexes= .

           --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
              Sets filter for bucket id regexes to include. Accepts list of
              bucket id regexes in comma separated format. If the regex
              contains special characters that may have a specific meaning in
              the shell, escape them using backslashes(\). To clear bucket id
              regexes list, provide flag with empty list. e.g
              --include-bucket-id-regexes="" or --include-bucket-id-regexes= .

         At most one of these can be specified:

           --exclude-locations=[EXCLUDE_LOCATIONS,...]
              Comma separated list of locations
              (https://cloud.google.com/storage/docs/locations#available-locations)
              to exclude in storage intelligence filter. To clear excluded
              locations, provide flag with empty list. e.g
              --exclude-locations="" or --exclude-locations= .

           --include-locations=[INCLUDE_LOCATIONS,...]
              Comma separated list of locations
              (https://cloud.google.com/storage/docs/locations#available-locations)
              to include in storage intelligence filter. To clear included
              locations, provide flag with empty list. e.g
              --include-locations="" or --include-locations= .

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage intelligence-configs update
```

### gcloud alpha storage intelligence-configs describe

```text
NAME
    gcloud alpha storage intelligence-configs describe - describes storage
        intelligence configuration

SYNOPSIS
    gcloud alpha storage intelligence-configs describe
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage intelligence-configs disable

```text
NAME
    gcloud alpha storage intelligence-configs disable - disables storage
        intelligence

SYNOPSIS
    gcloud alpha storage intelligence-configs disable
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage intelligence-configs enable

```text
NAME
    gcloud alpha storage intelligence-configs enable - enables storage
        intelligence

SYNOPSIS
    gcloud alpha storage intelligence-configs enable
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER)
        [--trial-edition
          --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
          --exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage intelligence-configs update

```text
NAME
    gcloud alpha storage intelligence-configs update - updates storage
        intelligence configuration

SYNOPSIS
    gcloud alpha storage intelligence-configs update
        (--organization=ORGANIZATION | --project=PROJECT
          | --sub-folder=SUB_FOLDER)
        (--inherit-from-parent | --trial-edition
          --exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]
          | --include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]
          --exclude-locations=[EXCLUDE_LOCATIONS,...]
          | --include-locations=[INCLUDE_LOCATIONS,...]) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage intelligence-configs describe` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Specifies organization id for the storage intelligence config. |
| `gcloud storage intelligence-configs describe` | `--project=PROJECT` | REQUIRED FLAGS | Specifies project for the storage intelligence config. |
| `gcloud storage intelligence-configs describe` | `--sub-folder=SUB_FOLDER` | REQUIRED FLAGS | Specifies sub-folder id for the storage intelligence config. |
| `gcloud storage intelligence-configs disable` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Specifies organization id for the storage intelligence config. |
| `gcloud storage intelligence-configs disable` | `--project=PROJECT` | REQUIRED FLAGS | Specifies project for the storage intelligence config. |
| `gcloud storage intelligence-configs disable` | `--sub-folder=SUB_FOLDER` | REQUIRED FLAGS | Specifies sub-folder id for the storage intelligence config. |
| `gcloud storage intelligence-configs enable` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Specifies organization id for the storage intelligence config. |
| `gcloud storage intelligence-configs enable` | `--project=PROJECT` | REQUIRED FLAGS | Specifies project for the storage intelligence config. |
| `gcloud storage intelligence-configs enable` | `--sub-folder=SUB_FOLDER` | REQUIRED FLAGS | Specifies sub-folder id for the storage intelligence config. |
| `gcloud storage intelligence-configs enable` | `--trial-edition` | SETTINGS FLAGS | Enables Storage Intelligence for TRIAL edition. |
| `gcloud storage intelligence-configs enable` | `--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]` | SETTINGS FLAGS | Sets filter for bucket id regexes to exclude. |
| `gcloud storage intelligence-configs enable` | `--include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]` | SETTINGS FLAGS | Sets filter for bucket id regexes to include. |
| `gcloud storage intelligence-configs enable` | `--exclude-locations=[EXCLUDE_LOCATIONS,...]` | SETTINGS FLAGS | Comma separated list of locations (https://cloud.google.com/storage/docs/locations#available-locations) to exclude in storage intelligence filter. |
| `gcloud storage intelligence-configs enable` | `--include-locations=[INCLUDE_LOCATIONS,...]` | SETTINGS FLAGS | Comma separated list of locations (https://cloud.google.com/storage/docs/locations#available-locations) to include in storage intelligence filter. |
| `gcloud storage intelligence-configs update` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Specifies organization id for the storage intelligence config. |
| `gcloud storage intelligence-configs update` | `--project=PROJECT` | REQUIRED FLAGS | Specifies project for the storage intelligence config. |
| `gcloud storage intelligence-configs update` | `--sub-folder=SUB_FOLDER` | REQUIRED FLAGS | Specifies sub-folder id for the storage intelligence config. |
| `gcloud storage intelligence-configs update` | `--inherit-from-parent` | REQUIRED FLAGS | Specifies storage intelligence config to be inherited from parent. |
| `gcloud storage intelligence-configs update` | `--trial-edition` | REQUIRED FLAGS | Enables Storage Intelligence for TRIAL edition. |
| `gcloud storage intelligence-configs update` | `--exclude-bucket-id-regexes=[EXCLUDE_BUCKET_ID_REGEXES,...]` | REQUIRED FLAGS | Sets filter for bucket id regexes to exclude. |
| `gcloud storage intelligence-configs update` | `--include-bucket-id-regexes=[INCLUDE_BUCKET_ID_REGEXES,...]` | REQUIRED FLAGS | Sets filter for bucket id regexes to include. |
| `gcloud storage intelligence-configs update` | `--exclude-locations=[EXCLUDE_LOCATIONS,...]` | REQUIRED FLAGS | Comma separated list of locations (https://cloud.google.com/storage/docs/locations#available-locations) to exclude in storage intelligence filter. |
| `gcloud storage intelligence-configs update` | `--include-locations=[INCLUDE_LOCATIONS,...]` | REQUIRED FLAGS | Comma separated list of locations (https://cloud.google.com/storage/docs/locations#available-locations) to include in storage intelligence filter. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` / `enable` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud storage intelligence-configs disable` (added: `--organization=ORGANIZATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud storage intelligence-configs disable` requires one of 3 alternatives; the example uses the first one listed (`--organization=ORGANIZATION`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/intelligence-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
