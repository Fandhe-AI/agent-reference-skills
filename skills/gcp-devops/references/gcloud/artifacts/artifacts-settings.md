---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/settings
---

# gcloud artifacts settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts settings describe - list all Artifact Registry project
        settings

SYNOPSIS
    gcloud artifacts settings describe [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Artifact Registry project settings.

EXAMPLES
    To list project settings for project my-project:

        $ gcloud artifacts settings describe --project=PROJECT_ID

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

        $ gcloud alpha artifacts settings describe

        $ gcloud beta artifacts settings describe
```

### gcloud artifacts settings disable-upgrade-redirection

Adapted (not in the official docs): in this help text, the `disable-upgrade-redirection` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts settings disable-upgrade-redirection - disables
        redirection from Container Registry to Artifact Registry

SYNOPSIS
    gcloud artifacts settings disable-upgrade-redirection
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disables redirection from Container Registry to Artifact Registry.

EXAMPLES
    To disable redirection for project PROJECT_ID:

        $ gcloud artifacts settings disable-upgrade-redirection \
           --project=PROJECT_ID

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

        $ gcloud alpha artifacts settings disable-upgrade-redirection

        $ gcloud beta artifacts settings disable-upgrade-redirection
```

### gcloud artifacts settings enable-upgrade-redirection

Adapted (not in the official docs): in this help text, the `enable-upgrade-redirection` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts settings enable-upgrade-redirection - enables redirection
        from Container Registry to Artifact Registry

SYNOPSIS
    gcloud artifacts settings enable-upgrade-redirection [--dry-run]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enables redirection from Container Registry to Artifact Registry.

EXAMPLES
    To enable redirection for project PROJECT_ID:

        $ gcloud artifacts settings enable-upgrade-redirection \
           --project=PROJECT_ID

FLAGS
     --dry-run
        Validate the project setup, but do not enable redirection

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

        $ gcloud alpha artifacts settings enable-upgrade-redirection

        $ gcloud beta artifacts settings enable-upgrade-redirection
```

### gcloud beta artifacts settings describe

```text
NAME
    gcloud beta artifacts settings describe - list all Artifact Registry
        project settings

SYNOPSIS
    gcloud beta artifacts settings describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts settings disable-upgrade-redirection

```text
NAME
    gcloud beta artifacts settings disable-upgrade-redirection - disables
        redirection from Container Registry to Artifact Registry

SYNOPSIS
    gcloud beta artifacts settings disable-upgrade-redirection
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta artifacts settings enable-upgrade-redirection

```text
NAME
    gcloud beta artifacts settings enable-upgrade-redirection - enables
        redirection from Container Registry to Artifact Registry

SYNOPSIS
    gcloud beta artifacts settings enable-upgrade-redirection [--dry-run]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts settings describe

```text
NAME
    gcloud alpha artifacts settings describe - list all Artifact Registry
        project settings

SYNOPSIS
    gcloud alpha artifacts settings describe [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts settings disable-upgrade-redirection

```text
NAME
    gcloud alpha artifacts settings disable-upgrade-redirection - disables
        redirection from Container Registry to Artifact Registry

SYNOPSIS
    gcloud alpha artifacts settings disable-upgrade-redirection
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts settings enable-upgrade-redirection

```text
NAME
    gcloud alpha artifacts settings enable-upgrade-redirection - enables
        redirection from Container Registry to Artifact Registry

SYNOPSIS
    gcloud alpha artifacts settings enable-upgrade-redirection [--dry-run]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts settings enable-upgrade-redirection` | `--dry-run` | FLAGS | Validate the project setup, but do not enable redirection |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable-upgrade-redirection` / `enable-upgrade-redirection` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
