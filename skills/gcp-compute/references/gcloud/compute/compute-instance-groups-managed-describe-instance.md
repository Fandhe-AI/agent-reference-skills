---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/describe-instance
---

# gcloud compute instance-groups managed describe-instance

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed describe-instance

Adapted (not in the official docs): in this help text, the `describe-instance` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the `Example:` in the `--instance` flag description also uses `--project=PROJECT_ID` and placeholders for the existing resources; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed describe-instance - describe an
        instance in a managed instance group

SYNOPSIS
    gcloud compute instance-groups managed describe-instance NAME
        --instance=INSTANCE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups managed describe-instance describes an
    instance in a managed instance group, listing all its attributes in YAML
    format.

EXAMPLES
    To describe an instance instance-1 in NAME_ID (in region europe-west4),
    run:

        $ gcloud compute instance-groups managed describe-instance \
          NAME_ID --instance=instance-1 --region=europe-west4 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to describe an instance in.

REQUIRED FLAGS
     --instance=INSTANCE
        Name of the managed instance to describe. The specified value must be a
        string that resolves to an existing compute instance currently
        belonging to the target managed instance group.

        Example:

            $ gcloud compute instance-groups managed describe-instance \
                INSTANCE_GROUP --instance=INSTANCE_NAME \
                --zone=us-central1-a \
                --project=PROJECT_ID

OPTIONAL FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to describe an instance in. If
          not specified, you might be prompted to select a region (interactive
          mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to describe an instance in. If not
          specified, you might be prompted to select a zone (interactive mode
          only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups managed describe-instance

        $ gcloud beta compute instance-groups managed describe-instance
```

### gcloud beta compute instance-groups managed describe-instance

```text
NAME
    gcloud beta compute instance-groups managed describe-instance - describe an
        instance in a managed instance group

SYNOPSIS
    gcloud beta compute instance-groups managed describe-instance NAME
        --instance=INSTANCE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed describe-instance

```text
NAME
    gcloud alpha compute instance-groups managed describe-instance - describe
        an instance in a managed instance group

SYNOPSIS
    gcloud alpha compute instance-groups managed describe-instance NAME
        --instance=INSTANCE [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed describe-instance` | `NAME` | POSITIONAL ARGUMENTS | Name of the managed instance group to describe an instance in. |
| `gcloud compute instance-groups managed describe-instance` | `--instance=INSTANCE` | REQUIRED FLAGS | Name of the managed instance to describe. |
| `gcloud compute instance-groups managed describe-instance` | `--region=REGION` | OPTIONAL FLAGS | Region of the managed instance group to describe an instance in. |
| `gcloud compute instance-groups managed describe-instance` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the managed instance group to describe an instance in. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe-instance` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted: the `Example:` command inside the `--instance` description is part of the official `gcloud help` text; only `--project=PROJECT_ID` and the placeholders for existing resources are added here (not in the official docs), so replace them with your values.
- The flag descriptions on this page are the `gcloud help` text of 596.0.1, whose wording differs in many places from the previous release, including what it says about required and mutually exclusive flags; example values in them such as `my-project` are the help's own, so replace them with yours.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/describe-instance (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
