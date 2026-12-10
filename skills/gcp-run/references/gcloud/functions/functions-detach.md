---
source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/detach
---

# gcloud functions detach

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud functions detach

```text
NAME
    gcloud functions detach - detach a Cloud Functions v2 function from its
        existing environment and make it a native Cloud Run function

SYNOPSIS
    gcloud functions detach (NAME : --region=REGION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Detach a Cloud Functions v2 function from its existing environment and make
    it a native Cloud Run function.

POSITIONAL ARGUMENTS
     Function resource - The name of the Cloud Functions v2 function to detach.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the function or fully qualified identifier for the function.

          To set the function attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud region for the function. Overrides the default
          functions/region property value for this command invocation.

          To set the region attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property functions/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha functions detach

        $ gcloud beta functions detach
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud functions detach NAME_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta functions detach

```text
NAME
    gcloud beta functions detach - detach a Cloud Functions v2 function from
        its existing environment and make it a native Cloud Run function

SYNOPSIS
    gcloud beta functions detach (NAME : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha functions detach

```text
NAME
    gcloud alpha functions detach - detach a Cloud Functions v2 function from
        its existing environment and make it a native Cloud Run function

SYNOPSIS
    gcloud alpha functions detach (NAME : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud functions detach` | `NAME` | POSITIONAL ARGUMENTS | ID of the function or fully qualified identifier for the function. |
| `gcloud functions detach` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the function. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud functions detach` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud functions detach`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/detach (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
