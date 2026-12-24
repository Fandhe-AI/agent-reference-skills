---
source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/update
---

# gcloud assured workloads update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud assured workloads update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`FRAMEWORK_MAJOR_REVISION_ID`, `ORGANIZATION_ID`, `WORKLOAD_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud assured workloads update - update Assured Workloads environments

SYNOPSIS
    gcloud assured workloads update
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--etag=ETAG] [--version=VERSION; default="v1"]
        [--display-name=DISPLAY_NAME --labels=[KEY=VALUE,...]
          --violation-notifications-enabled=VIOLATION_NOTIFICATIONS_ENABLED]
        [--framework-major-revision=FRAMEWORK_MAJOR_REVISION
          --kaj-enrollment-type=KAJ_ENROLLMENT_TYPE
          --cloud-control-config=[PROPERTY=VALUE,...]
          | --cloud-control-configs-from-file=CLOUD_CONTROL_CONFIGS_FROM_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a given Assured Workloads environment.

EXAMPLES
    To update the display name and labels of a V1 Assured Workload using a full
    resource name:

        $ gcloud assured workloads update \
            organizations/ORGANIZATION_ID/locations/us-central1/workloads/WORKLOAD_ID \
            --display-name=Test-Workload-2 --labels=dept=sec,env=prod \
            --etag=789

    To update a V1 Assured Workload using discrete resource flags:

        $ gcloud assured workloads update WORKLOAD_ID --organization=ORGANIZATION_ID \
            --location=us-central1 --display-name=Test-Workload-2 --etag=789

    To update the major revision and cloud control configurations of a V2
    Assured Workload using a full resource name:

        $ gcloud assured workloads update \
            organizations/ORGANIZATION_ID/locations/us-central1/workloads/WORKLOAD_ID \
            --framework-major-revision=FRAMEWORK_MAJOR_REVISION_ID \
            --cloud-control-configs-from-file=/path/to/controls.yaml \
            --version=v2

    To update the major revision and cloud control configurations of a V2
    Assured Workload using discrete resource flags:

        $ gcloud assured workloads update WORKLOAD_ID --organization=ORGANIZATION_ID \
            --location=us-central1 --framework-major-revision=FRAMEWORK_MAJOR_REVISION_ID \
            --cloud-control-configs-from-file=/path/to/controls.yaml \
            --version=v2

    To update cloud control configurations from a file for a V2 Assured
    Workload:

        $ gcloud assured workloads update WORKLOAD_ID --organization=ORGANIZATION_ID \
            --location=us-central1 \
            --cloud-control-configs-from-file=/path/to/controls.yaml \
            --version=v2

    To update the Key Access Transparency (KAT) enrollment type of a V2 Assured
    Workload:

        $ gcloud assured workloads update WORKLOAD_ID --organization=ORGANIZATION_ID \
            --location=us-central1 \
            --kaj-enrollment-type=key-access-transparency-disabled \
            --version=v2

    To update a V2 Assured Workload asynchronously:

        $ gcloud assured workloads update WORKLOAD_ID --organization=ORGANIZATION_ID \
            --location=us-central1 --framework-major-revision=FRAMEWORK_MAJOR_REVISION_ID \
            --cloud-control-configs-from-file=/path/to/controls.yaml \
            --async --version=v2

POSITIONAL ARGUMENTS
     Workload resource - The Assured Workloads environment resource to update.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       WORKLOAD
          ID of the workload or fully qualified identifier for the workload.

          To set the workload attribute:
          + provide the argument workload on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workload.

          To set the location attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The parent organization for the workload.

          To set the organization attribute:
          + provide the argument workload on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        The etag acquired by reading the Assured Workloads environment before
        updating.

     --version=VERSION; default="v1"
        Assured Workloads API version to use. Options are v1 and v2. Defaults
        to v1. VERSION must be one of: v1, v2.

V1 UPDATE FLAGS
     Settings that can be updated on the Assured Workloads environment.

     --display-name=DISPLAY_NAME
        The new display name of the Assured Workloads environment (V1).

     --labels=[KEY=VALUE,...]
        The new labels of the Assured Workloads environment, for example,
        LabelKey1=LabelValue1,LabelKey2=LabelValue2 (V1).

     --violation-notifications-enabled=VIOLATION_NOTIFICATIONS_ENABLED
        The notification setting of the Assured Workloads environment (V1).

V2 UPDATE FLAGS
     --framework-major-revision=FRAMEWORK_MAJOR_REVISION
        Updated major revision ID for the workload (V2).

     --kaj-enrollment-type=KAJ_ENROLLMENT_TYPE
        Updated Key Access Transparency (KAT) enrollment type for the workload
        (V2). At least one cloud control must use PREVENTIVE enforcement mode.
        KAJ_ENROLLMENT_TYPE must be one of: key-access-transparency-disabled,
        key-access-transparency-enabled.

     At most one of these can be specified:

       --cloud-control-config=[PROPERTY=VALUE,...]
          Updated repeated inline control configuration (V2).

       --cloud-control-configs-from-file=CLOUD_CONTROL_CONFIGS_FROM_FILE
          Path to JSON/YAML file specifying updated control configurations
          (V2).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha assured workloads update

        $ gcloud beta assured workloads update
```

### gcloud beta assured workloads update

```text
NAME
    gcloud beta assured workloads update - update Assured Workloads
        environments

SYNOPSIS
    gcloud beta assured workloads update
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--etag=ETAG] [--version=VERSION; default="v1"]
        [--display-name=DISPLAY_NAME --labels=[KEY=VALUE,...]
          --violation-notifications-enabled=VIOLATION_NOTIFICATIONS_ENABLED]
        [--framework-major-revision=FRAMEWORK_MAJOR_REVISION
          --kaj-enrollment-type=KAJ_ENROLLMENT_TYPE
          --cloud-control-config=[PROPERTY=VALUE,...]
          | --cloud-control-configs-from-file=CLOUD_CONTROL_CONFIGS_FROM_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha assured workloads update

```text
NAME
    gcloud alpha assured workloads update - update Assured Workloads
        environments

SYNOPSIS
    gcloud alpha assured workloads update
        (WORKLOAD : --location=LOCATION --organization=ORGANIZATION) [--async]
        [--etag=ETAG] [--version=VERSION; default="v1"]
        [--display-name=DISPLAY_NAME --labels=[KEY=VALUE,...]
          --violation-notifications-enabled=VIOLATION_NOTIFICATIONS_ENABLED]
        [--framework-major-revision=FRAMEWORK_MAJOR_REVISION
          --kaj-enrollment-type=KAJ_ENROLLMENT_TYPE
          --cloud-control-config=[PROPERTY=VALUE,...]
          | --cloud-control-configs-from-file=CLOUD_CONTROL_CONFIGS_FROM_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud assured workloads update` | `WORKLOAD` | POSITIONAL ARGUMENTS | ID of the workload or fully qualified identifier for the workload. |
| `gcloud assured workloads update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workload. |
| `gcloud assured workloads update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The parent organization for the workload. |
| `gcloud assured workloads update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud assured workloads update` | `--etag=ETAG` | FLAGS | The etag acquired by reading the Assured Workloads environment before updating. |
| `gcloud assured workloads update` | `--version=VERSION` | FLAGS | Assured Workloads API version to use. Default: "v1". |
| `gcloud assured workloads update` | `--display-name=DISPLAY_NAME` | FLAGS | The new display name of the Assured Workloads environment (V1). |
| `gcloud assured workloads update` | `--labels=[KEY=VALUE,...]` | FLAGS | The new labels of the Assured Workloads environment, for example, LabelKey1=LabelValue1,LabelKey2=LabelValue2 (V1). |
| `gcloud assured workloads update` | `--violation-notifications-enabled=VIOLATION_NOTIFICATIONS_ENABLED` | FLAGS | The notification setting of the Assured Workloads environment (V1). |
| `gcloud assured workloads update` | `--framework-major-revision=FRAMEWORK_MAJOR_REVISION` | FLAGS | Updated major revision ID for the workload (V2). |
| `gcloud assured workloads update` | `--kaj-enrollment-type=KAJ_ENROLLMENT_TYPE` | FLAGS | Updated Key Access Transparency (KAT) enrollment type for the workload (V2). |
| `gcloud assured workloads update` | `--cloud-control-config=[PROPERTY=VALUE,...]` | FLAGS | Updated repeated inline control configuration (V2). |
| `gcloud assured workloads update` | `--cloud-control-configs-from-file=CLOUD_CONTROL_CONFIGS_FROM_FILE` | FLAGS | Path to JSON/YAML file specifying updated control configurations (V2). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name existing resources with fixed IDs. Assured Workloads commands take their target from the full resource name or from `--organization`, `--location` and the workload ID, not from `--project`, so the examples here do not add `--project`. Replace the placeholders in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same organization, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FRAMEWORK_MAJOR_REVISION_ID`, `ORGANIZATION_ID`, `WORKLOAD_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
