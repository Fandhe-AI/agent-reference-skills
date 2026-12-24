---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/stop-group-async-replication
---

# gcloud compute disks stop-group-async-replication

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute disks stop-group-async-replication

Adapted (not in the official docs): in this help text, the `stop-group-async-replication` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_CONSISTENCY_GROUP_POLICY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the resource path in the `DISK_CONSISTENCY_GROUP_POLICY` description names the project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute disks stop-group-async-replication - consistently stops a
        group of asynchronously replicating disks

SYNOPSIS
    gcloud compute disks stop-group-async-replication
        DISK_CONSISTENCY_GROUP_POLICY [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute disks stop-group-async-replication consistently stops a
    group of asynchronously replicating disks. This command can be invoked in
    either in the primary or secondary scope of the replicating disks.

EXAMPLES
    To stop group replication in the primary scope, include the zone or region
    of the primary disks. The URL of the disk consistency group resource policy
    always uses the region of the primary disks:

        $ gcloud compute disks stop-group-async-replication \
            projects/PROJECT_ID/regions/us-west1/resourcePolicies/DISK_CONSISTENCY_GROUP_POLICY_ID --zone=us-west1-a

    Alternatively, you can stop replication in the secondary scope. Include the
    region or zone of the secondary disks. The URL of the disk consistency
    group resource policy always uses the region of the primary disks:

        $ gcloud compute disks stop-group-async-replication \
            projects/PROJECT_ID/regions/us-west1/resourcePolicies/DISK_CONSISTENCY_GROUP_POLICY_ID --zone=us-west2-a

POSITIONAL ARGUMENTS
     DISK_CONSISTENCY_GROUP_POLICY
        URL or relative resource name of the disk consistency group resource
        policy. The resource policy is always in the region of the primary
        disks. This value can be formatted as a fully-qualified URL or a
        partial URI (for example,
        projects/PROJECT_ID/regions/us-central1/resourcePolicies/my-cg-policy).

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the consistency group's primary or secondary disks. If not
          specified, you might be prompted to select a region (interactive mode
          only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

       --zone=ZONE
          Zone of the consistency group's primary or secondary disks. If not
          specified and the compute/zone property isn't set, you might be
          prompted to select a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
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

        $ gcloud alpha compute disks stop-group-async-replication

        $ gcloud beta compute disks stop-group-async-replication
```

### gcloud beta compute disks stop-group-async-replication

```text
NAME
    gcloud beta compute disks stop-group-async-replication - consistently stops
        a group of asynchronously replicating disks

SYNOPSIS
    gcloud beta compute disks stop-group-async-replication
        DISK_CONSISTENCY_GROUP_POLICY [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disks stop-group-async-replication

```text
NAME
    gcloud alpha compute disks stop-group-async-replication - consistently
        stops a group of asynchronously replicating disks

SYNOPSIS
    gcloud alpha compute disks stop-group-async-replication
        DISK_CONSISTENCY_GROUP_POLICY [--region=REGION | --zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute disks stop-group-async-replication` | `DISK_CONSISTENCY_GROUP_POLICY` | POSITIONAL ARGUMENTS | URL or relative resource name of the disk consistency group resource policy. |
| `gcloud compute disks stop-group-async-replication` | `--region=REGION` | FLAGS | Region of the consistency group's primary or secondary disks. |
| `gcloud compute disks stop-group-async-replication` | `--zone=ZONE` | FLAGS | Zone of the consistency group's primary or secondary disks. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `stop-group-async-replication` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `stop-group-async-replication` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DISK_CONSISTENCY_GROUP_POLICY_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs: resource paths in the flag descriptions name the project `my-project`; this page writes `PROJECT_ID` there (Adapted). Replace it with your project ID.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/disks/stop-group-async-replication (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
