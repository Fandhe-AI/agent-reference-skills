---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update-from-file
---

# gcloud compute instances update-from-file

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances update-from-file

Adapted (not in the official docs): in this help text, the `update-from-file` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_NAME_ID`); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): do not paste the example in this help text as it is: its angle-bracket placeholders (`<path-to-file>`) are shell redirections. Use the runnable form after the help text, which writes them as `PATH_TO_FILE` (Notes).

```text
NAME
    gcloud compute instances update-from-file - update a Compute Engine virtual
        machine instance using a configuration file

SYNOPSIS
    gcloud compute instances update-from-file INSTANCE_NAME
        [--discard-local-ssd] [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--source=SOURCE] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine virtual machine instance using a configuration
    file. For more information, see
    https://cloud.google.com/compute/docs/instances/update-instance-properties.

EXAMPLES
    A virtual machine instance can be updated by running:

        $ gcloud compute instances update-from-file INSTANCE_NAME_ID \
            --source=<path-to-file> \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to update. For details on valid instance names,
        refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --discard-local-ssd
        If specified, all local SSDs data attached to this instance will be
        discarded. This is only used with most-disruptive-allowed-action set to
        RESTART.

     --minimal-action=MINIMAL_ACTION
        If specified, this action or higher level action is performed on the
        instance irrespective of what action is required for the update to take
        effect. If not specified, then Compute Engine acts based on the minimum
        action required.

     --most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION
        If specified, Compute Engine returns an error if the update requires a
        higher action to be applied to the instance. If not specified, the
        default will be REFRESH.

     --source=SOURCE
        Path to a YAML file containing configuration export data.
        Alternatively, you may omit this flag to read from standard input. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/compute/v1/Instance.yaml.

            Note: $CLOUDSDKROOT represents the Google Cloud CLI's installation directory.

     --zone=ZONE
        Zone of the instance to update. If not specified, you might be prompted
        to select a zone (interactive mode only). gcloud attempts to identify
        the appropriate zone by searching for resources in your currently
        active project. If the zone cannot be determined, gcloud prompts you
        for a selection with all available Google Cloud Platform zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances update-from-file

        $ gcloud beta compute instances update-from-file
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute instances update-from-file INSTANCE_NAME_ID \
    --source=PATH_TO_FILE \
    --project=PROJECT_ID
```

### gcloud beta compute instances update-from-file

```text
NAME
    gcloud beta compute instances update-from-file - update a Compute Engine
        virtual machine instance using a configuration file

SYNOPSIS
    gcloud beta compute instances update-from-file INSTANCE_NAME
        [--discard-local-ssd] [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--source=SOURCE] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances update-from-file

```text
NAME
    gcloud alpha compute instances update-from-file - update a Compute Engine
        virtual machine instance using a configuration file

SYNOPSIS
    gcloud alpha compute instances update-from-file INSTANCE_NAME
        [--clear-secure-tag] [--discard-local-ssd]
        [--minimal-action=MINIMAL_ACTION]
        [--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION]
        [--source=SOURCE] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances update-from-file` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to update. |
| `gcloud compute instances update-from-file` | `--discard-local-ssd` | FLAGS | If specified, all local SSDs data attached to this instance will be discarded. |
| `gcloud compute instances update-from-file` | `--minimal-action=MINIMAL_ACTION` | FLAGS | If specified, this action or higher level action is performed on the instance irrespective of what action is required for the update to take effect. |
| `gcloud compute instances update-from-file` | `--most-disruptive-allowed-action=MOST_DISRUPTIVE_ALLOWED_ACTION` | FLAGS | If specified, Compute Engine returns an error if the update requires a higher action to be applied to the instance. |
| `gcloud compute instances update-from-file` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |
| `gcloud compute instances update-from-file` | `--zone=ZONE` | FLAGS | Zone of the instance to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-from-file` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_NAME_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): angle-bracket placeholders such as `<path-to-file>` are shell redirections when pasted into bash. In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The runnable form writes them as upper-case placeholders (`PATH_TO_FILE`), and a Caution line before the help text points to it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/update-from-file (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
