---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/installed-apps/update
---

# gcloud iam workforce-pools installed-apps update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools installed-apps update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`INSTALLED_APP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools installed-apps update - update a workforce pool
        installed app

SYNOPSIS
    gcloud iam workforce-pools installed-apps update
        (INSTALLED_APP : --location=LOCATION --workforce-pool=WORKFORCE_POOL)
        [--all-scopes-granted] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a workforce pool installed app.

EXAMPLES
    To update an installed app with ID INSTALLED_APP_ID in the workforce pool
    my-workforce-pool, run:

        $ gcloud iam workforce-pools installed-apps update \
            INSTALLED_APP_ID --workforce-pool="my-workforce-pool" \
            --location="global" \
            --description="My Installed App description" \
            --display-name="My Installed App"

POSITIONAL ARGUMENTS
     Workforce pool installed app resource - The Workforce Pool Installed App
     to update. The arguments in this group can be used to specify the
     attributes of this resource.

     This must be specified.

       INSTALLED_APP
          ID of the workforce pool installed app or fully qualified identifier
          for the workforce pool installed app.

          To set the installed_app attribute:
          + provide the argument installed_app on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument installed_app on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument installed_app on the command line with a
            fully specified name;
          + provide the argument --workforce-pool on the command line.

FLAGS
     --all-scopes-granted
        Whether all scopes supported by Workforce Identity Federation are
        granted for the installed app.

     --description=DESCRIPTION
        Description of the workforce pool installed app. Cannot exceed 256
        characters in length.

     --display-name=DISPLAY_NAME
        Display name for the workforce pool installed app. Cannot exceed 32
        characters in length.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam workforce-pools installed-apps update
```

### gcloud alpha iam workforce-pools installed-apps update

```text
NAME
    gcloud alpha iam workforce-pools installed-apps update - update a workforce
        pool installed app

SYNOPSIS
    gcloud alpha iam workforce-pools installed-apps update
        (INSTALLED_APP : --location=LOCATION --workforce-pool=WORKFORCE_POOL)
        [--all-scopes-granted] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools installed-apps update` | `INSTALLED_APP` | POSITIONAL ARGUMENTS | ID of the workforce pool installed app or fully qualified identifier for the workforce pool installed app. |
| `gcloud iam workforce-pools installed-apps update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools installed-apps update` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools installed-apps update` | `--all-scopes-granted` | FLAGS | Whether all scopes supported by Workforce Identity Federation are granted for the installed app. |
| `gcloud iam workforce-pools installed-apps update` | `--description=DESCRIPTION` | FLAGS | Description of the workforce pool installed app. |
| `gcloud iam workforce-pools installed-apps update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name for the workforce pool installed app. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTALLED_APP_ID`), also in their descriptions; replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/installed-apps/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
