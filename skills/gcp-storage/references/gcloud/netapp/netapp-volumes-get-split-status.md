---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/get-split-status
---

# gcloud netapp volumes get-split-status

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes get-split-status

```text
NAME
    gcloud netapp volumes get-split-status - retrieves the split status of a
        Cloud NetApp clone volume

SYNOPSIS
    gcloud netapp volumes get-split-status (VOLUME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves the current split clone status for a Cloud NetApp clone volume.

EXAMPLES
    The following command retrieves split status for a Volume named my-clone in
    location us-central1:

        $ gcloud netapp volumes get-split-status `my-clone` \
          --location=`us-central1`

POSITIONAL ARGUMENTS
     Volume resource - The Volume to retrieve split status for. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VOLUME
          ID of the volume or fully qualified identifier for the volume.

          To set the volume attribute:
          + provide the argument volume on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the volume.

          To set the location attribute:
          + provide the argument volume on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes get-split-status

        $ gcloud beta netapp volumes get-split-status
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud netapp volumes get-split-status my-clone \
    --location=us-central1
```

### gcloud beta netapp volumes get-split-status

```text
NAME
    gcloud beta netapp volumes get-split-status - retrieves the split status of
        a Cloud NetApp clone volume

SYNOPSIS
    gcloud beta netapp volumes get-split-status (VOLUME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes get-split-status

```text
NAME
    gcloud alpha netapp volumes get-split-status - retrieves the split status
        of a Cloud NetApp clone volume

SYNOPSIS
    gcloud alpha netapp volumes get-split-status (VOLUME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes get-split-status` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes get-split-status` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the volume. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example wraps the values in backticks (`` `my-clone` ``, `` `us-central1` ``), which the shell runs as command substitutions; the runnable form passes `my-clone` and `--location=us-central1` without them.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/get-split-status (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
