---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/wait-until
---

# gcloud compute instance-groups managed wait-until

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed wait-until

Adapted (not in the official docs): in this help text, the `wait-until` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instance-groups managed wait-until - wait until the managed
        instance group reaches the desired state

SYNOPSIS
    gcloud compute instance-groups managed wait-until NAME
        (--stable | --version-target-reached) [--timeout=TIMEOUT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Wait until the managed instance group reaches the desired state.

EXAMPLES
    To wait until the managed instance group instance-group-1 is stable, run:

        $ gcloud compute instance-groups managed wait-until \
            --stable instance-group-1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the managed instance group to operate on.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --stable
          Wait until the group is stable.

       --version-target-reached
          Wait until version target is reached.

OPTIONAL FLAGS
     --timeout=TIMEOUT
        Waiting time in seconds for the group to reach the desired state.

     At most one of these can be specified:

       --region=REGION
          Region of the managed instance group to operate on. If not specified,
          you might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the managed instance group to operate on. If not specified,
          you might be prompted to select a zone (interactive mode only).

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

        $ gcloud alpha compute instance-groups managed wait-until

        $ gcloud beta compute instance-groups managed wait-until
```

### gcloud beta compute instance-groups managed wait-until

```text
NAME
    gcloud beta compute instance-groups managed wait-until - wait until the
        managed instance group reaches the desired state

SYNOPSIS
    gcloud beta compute instance-groups managed wait-until NAME
        (--all-instances-config-effective | --stable
          | --version-target-reached) [--timeout=TIMEOUT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed wait-until

```text
NAME
    gcloud alpha compute instance-groups managed wait-until - wait until the
        managed instance group reaches the desired state

SYNOPSIS
    gcloud alpha compute instance-groups managed wait-until NAME
        (--all-instances-config-effective | --stable
          | --version-target-reached) [--timeout=TIMEOUT]
        [--region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `wait-until` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/wait-until (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
