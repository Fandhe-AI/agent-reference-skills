---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/export
---

# gcloud compute instances export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): do not paste the example in this help text as it is: its angle-bracket placeholders (`<path-to-file>`) are shell redirections. Use the runnable form after the help text, which writes them as `PATH_TO_FILE` (Notes).

```text
NAME
    gcloud compute instances export - export a Compute Engine virtual machine
        instance's configuration to a file

SYNOPSIS
    gcloud compute instances export (INSTANCE : --zone=ZONE)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a Compute Engine virtual machine instance's configuration to a file.

EXAMPLES
    A virtual machine can be exported by running:

        $ gcloud compute instances export INSTANCE_ID \
            --destination=<path-to-file> \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Instance resource - Name of the instance to export. For details on valid
     instance names, refer to the criteria documented under the field 'name'
     at: https://cloud.google.com/compute/docs/reference/rest/v1/instances The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute instances export

        $ gcloud beta compute instances export
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute instances export INSTANCE_ID \
    --destination=PATH_TO_FILE \
    --project=PROJECT_ID \
    --zone=ZONE
```

### gcloud beta compute instances export

```text
NAME
    gcloud beta compute instances export - export a Compute Engine virtual
        machine instance's configuration to a file

SYNOPSIS
    gcloud beta compute instances export (INSTANCE : --zone=ZONE)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances export

```text
NAME
    gcloud alpha compute instances export - export a Compute Engine virtual
        machine instance's configuration to a file

SYNOPSIS
    gcloud alpha compute instances export (INSTANCE : --zone=ZONE)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances export` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud compute instances export` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute instances export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): angle-bracket placeholders such as `<path-to-file>` are shell redirections when pasted into bash. In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The runnable form writes them as upper-case placeholders (`PATH_TO_FILE`), and a Caution line before the help text points to it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
