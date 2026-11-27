---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances
---

# gcloud data-fusion instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta data-fusion instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion instances create - create and initialize a Cloud
        Data Fusion instance

SYNOPSIS
    gcloud beta data-fusion instances create (INSTANCE : --location=LOCATION)
        [--async] [--edition=EDITION; default="basic"] [--enable_rbac]
        [--enable_stackdriver_logging] [--enable_stackdriver_monitoring]
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--options=[KEY=VALUE,...]] [--patch_revision=PATCH_REVISION]
        [--tags=[KEY=VALUE,...]] [--version=VERSION] [--zone=ZONE]
        [--maintenance-window-end=MAINTENANCE_WINDOW_END
          --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
          --maintenance-window-start=MAINTENANCE_WINDOW_START]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create instance my-instance in project PROJECT_ID, location in
    my-location, and zone in my-zone run:

        $ gcloud beta data-fusion instances create my-instance \
            --project=PROJECT_ID --location=my-location --zone=my-zone
```

### gcloud beta data-fusion instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion instances delete - deletes a Cloud Data Fusion
        instance

SYNOPSIS
    gcloud beta data-fusion instances delete (INSTANCE : --location=LOCATION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete instance INSTANCE_ID in project PROJECT_ID and location
    my-location, run:

        $ gcloud beta data-fusion instances delete INSTANCE_ID \
            --project=PROJECT_ID --location=my-location
```

### gcloud beta data-fusion instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion instances describe - gets details about a Cloud
        Data Fusion instance

SYNOPSIS
    gcloud beta data-fusion instances describe (INSTANCE : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe instance INSTANCE_ID in project PROJECT_ID and location
    my-location, run:

        $ gcloud beta data-fusion instances describe INSTANCE_ID \
            --project=PROJECT_ID --location=my-location
```

### gcloud beta data-fusion instances list

```text
NAME
    gcloud beta data-fusion instances list - lists all Data Fusion instances in
        a project given a location

SYNOPSIS
    gcloud beta data-fusion instances list [--endpoint-mode=ENDPOINT_MODE]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list instances in project my-project and location my-location, run:

        $ gcloud beta data-fusion instances list --project=my-project \
            --location=my-location
```

### gcloud beta data-fusion instances restart

Adapted (not in the official docs): in this help text, the `restart` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion instances restart - restarts a Cloud Data Fusion
        instance

SYNOPSIS
    gcloud beta data-fusion instances restart (INSTANCE : --location=LOCATION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To restart instance INSTANCE_ID in project PROJECT_ID and location
    my-location, run:

        $ gcloud beta data-fusion instances restart INSTANCE_ID \
            --project=PROJECT_ID --location=my-location
```

### gcloud beta data-fusion instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion instances update - updates a Cloud Data Fusion
        instance

SYNOPSIS
    gcloud beta data-fusion instances update (INSTANCE : --location=LOCATION)
        [--async] [--enable_rbac] [--enable_stackdriver_logging]
        [--enable_stackdriver_monitoring] [--endpoint-mode=ENDPOINT_MODE]
        [--labels=[KEY=VALUE,...]] [--options=[KEY=VALUE,...]]
        [--patch_revision=PATCH_REVISION] [--version=VERSION]
        [--clear-maintenance-window
          | --maintenance-window-end=MAINTENANCE_WINDOW_END
          --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
          --maintenance-window-start=MAINTENANCE_WINDOW_START]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update instance 'my-instance' in project 'PROJECT_ID' and location
    'my-location' to version 6.9.2, run:

        $ gcloud beta data-fusion instances update --project=PROJECT_ID \
            --location=my-location --version=6.9.2 my-instance

    To update instance 'my-instance' in project 'PROJECT_ID' and location
    'my-location' to patch revision '6.9.2.1', run:

        $ gcloud beta data-fusion instances update --project=PROJECT_ID \
            --location=my-location --version=6.9.2 \
            --patch_revision=6.9.2.1 my-instance
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta data-fusion instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion instances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion instances create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta data-fusion instances create` | `--edition=EDITION` | FLAGS | Edition of the Data Fusion instance to create. Default: "basic". |
| `gcloud beta data-fusion instances create` | `--enable_rbac` | FLAGS | Enable granular role-based access control for this Data Fusion instance. |
| `gcloud beta data-fusion instances create` | `--enable_stackdriver_logging` | FLAGS | Enable Stackdriver logging for this Data Fusion instance. |
| `gcloud beta data-fusion instances create` | `--enable_stackdriver_monitoring` | FLAGS | Enable Stackdriver monitoring for this Data Fusion instance. |
| `gcloud beta data-fusion instances create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta data-fusion instances create` | `--options=[KEY=VALUE,...]` | FLAGS | Options to use for instance creation, specified as KEY1=VALUE1,KEY2=VALUE2. |
| `gcloud beta data-fusion instances create` | `--patch_revision=PATCH_REVISION` | FLAGS | Patch revision version of Cloud Data Fusion to use when creating the instance.For example: --patch\_revision=6.9.2.1. |
| `gcloud beta data-fusion instances create` | `--tags=[KEY=VALUE,...]` | FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud beta data-fusion instances create` | `--version=VERSION` | FLAGS | The version of Cloud Data Fusion to use when creating the instance. |
| `gcloud beta data-fusion instances create` | `--zone=ZONE` | FLAGS | Compute Engine zone in which the instance will be created. |
| `gcloud beta data-fusion instances create` | `--maintenance-window-end=MAINTENANCE_WINDOW_END` | FLAGS | The end time of the maintenance window. |
| `gcloud beta data-fusion instances create` | `--maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE` | FLAGS | An RFC 5545 RRULE, specifying how the maintenance window will recur. |
| `gcloud beta data-fusion instances create` | `--maintenance-window-start=MAINTENANCE_WINDOW_START` | FLAGS | The start time of the maintenance window. |
| `gcloud beta data-fusion instances delete` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion instances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta data-fusion instances delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion instances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion instances describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta data-fusion instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta data-fusion instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta data-fusion instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta data-fusion instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta data-fusion instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta data-fusion instances restart` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion instances restart` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion instances restart` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta data-fusion instances restart` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion instances update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion instances update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta data-fusion instances update` | `--enable_rbac` | FLAGS | Enable granular role-based access control for this Data Fusion instance. |
| `gcloud beta data-fusion instances update` | `--enable_stackdriver_logging` | FLAGS | Enable Stackdriver logging for this Data Fusion instance. |
| `gcloud beta data-fusion instances update` | `--enable_stackdriver_monitoring` | FLAGS | Enable Stackdriver monitoring for this Data Fusion instance. |
| `gcloud beta data-fusion instances update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion instances update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta data-fusion instances update` | `--options=[KEY=VALUE,...]` | FLAGS | Options to use for instance update, specified as KEY1=VALUE1,KEY2=VALUE2. |
| `gcloud beta data-fusion instances update` | `--patch_revision=PATCH_REVISION` | FLAGS | Patch revision version of Cloud Data Fusion to update to. |
| `gcloud beta data-fusion instances update` | `--version=VERSION` | FLAGS | Version of Datafusion to update to. |
| `gcloud beta data-fusion instances update` | `--clear-maintenance-window` | FLAGS | Clear the maintenance window for this Data Fusion instance. |
| `gcloud beta data-fusion instances update` | `--maintenance-window-end=MAINTENANCE_WINDOW_END` | FLAGS | The end time of the maintenance window. |
| `gcloud beta data-fusion instances update` | `--maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE` | FLAGS | An RFC 5545 RRULE, specifying how the maintenance window will recur. |
| `gcloud beta data-fusion instances update` | `--maintenance-window-start=MAINTENANCE_WINDOW_START` | FLAGS | The start time of the maintenance window. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `restart` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
