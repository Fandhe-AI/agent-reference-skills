---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/lustre/instances/mirrors
---

# gcloud lustre instances mirrors

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha lustre instances mirrors create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha lustre instances mirrors create - creates a Managed Lustre
        mirror

SYNOPSIS
    gcloud alpha lustre instances mirrors create
        (MIRROR : --instance=INSTANCE --location=LOCATION)
        --direction=DIRECTION --gcs-path-uri=GCS_PATH_URI
        --lustre-path=LUSTRE_PATH [--async] [--deleted-files-retained]
        [--description=DESCRIPTION] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a mirror my-mirror for instance INSTANCE_ID in location
    us-central1-a syncing from gs://my-bucket/data/ to /data run:

        $ gcloud alpha lustre instances mirrors create my-mirror \
            --instance=INSTANCE_ID --location=us-central1-a \
            --gcs-path-uri=gs://my-bucket/data/ --lustre-path=/data \
            --direction=from-cloud-storage \
            --project=PROJECT_ID
```

### gcloud alpha lustre instances mirrors delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MIRROR_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha lustre instances mirrors delete - deletes a Managed Lustre
        mirror

SYNOPSIS
    gcloud alpha lustre instances mirrors delete
        (MIRROR : --instance=INSTANCE --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a mirror MIRROR_ID for instance INSTANCE_ID in location
    us-central1-a run:

        $ gcloud alpha lustre instances mirrors delete MIRROR_ID \
            --instance=INSTANCE_ID --location=us-central1-a \
            --project=PROJECT_ID
```

### gcloud alpha lustre instances mirrors describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MIRROR_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha lustre instances mirrors describe - gets details of a single
        Managed Lustre mirror

SYNOPSIS
    gcloud alpha lustre instances mirrors describe
        (MIRROR : --instance=INSTANCE --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of mirror MIRROR_ID for instance INSTANCE_ID in location
    us-central1-a run:

        $ gcloud alpha lustre instances mirrors describe MIRROR_ID \
            --instance=INSTANCE_ID --location=us-central1-a \
            --project=PROJECT_ID
```

### gcloud alpha lustre instances mirrors list

```text
NAME
    gcloud alpha lustre instances mirrors list - list Lustre mirrors

SYNOPSIS
    gcloud alpha lustre instances mirrors list
        (--instance=INSTANCE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all mirrors for instance my-instance in location us-central1-a run:

        $ gcloud alpha lustre instances mirrors list \
            --instance=my-instance --location=us-central1-a
```

### gcloud alpha lustre instances mirrors update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MIRROR_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha lustre instances mirrors update - updates the parameters of a
        single Managed Lustre mirror

SYNOPSIS
    gcloud alpha lustre instances mirrors update
        (MIRROR : --instance=INSTANCE --location=LOCATION) [--async]
        [--[no-]deleted-files-retained] [--description=DESCRIPTION]
        [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of mirror MIRROR_ID for instance INSTANCE_ID in
    location us-central1-a run:

        $ gcloud alpha lustre instances mirrors update MIRROR_ID \
            --instance=INSTANCE_ID --location=us-central1-a \
            --description="<updated description>" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha lustre instances mirrors create` | `MIRROR` | POSITIONAL ARGUMENTS | ID of the mirror or fully qualified identifier for the mirror. |
| `gcloud alpha lustre instances mirrors create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the mirror resource. |
| `gcloud alpha lustre instances mirrors create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mirror resource. |
| `gcloud alpha lustre instances mirrors create` | `--direction=DIRECTION` | REQUIRED FLAGS | Represents the direction of the mirror. |
| `gcloud alpha lustre instances mirrors create` | `--gcs-path-uri=GCS_PATH_URI` | REQUIRED FLAGS | The URI to a Cloud Storage bucket, or a path within a bucket, using the format gs://\<bucket\_name\>/\<optional\_path\_inside\_bucket\>/. |
| `gcloud alpha lustre instances mirrors create` | `--lustre-path=LUSTRE_PATH` | REQUIRED FLAGS | The root directory path to the Managed Lustre file system. |
| `gcloud alpha lustre instances mirrors create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha lustre instances mirrors create` | `--deleted-files-retained` | OPTIONAL FLAGS | If true, files are not deleted from Managed Lustre when the source files are deleted from Cloud Storage. |
| `gcloud alpha lustre instances mirrors create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the mirror. |
| `gcloud alpha lustre instances mirrors create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels to apply to the mirror. |
| `gcloud alpha lustre instances mirrors create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | The unique ID to identify requests. |
| `gcloud alpha lustre instances mirrors delete` | `MIRROR` | POSITIONAL ARGUMENTS | ID of the mirror or fully qualified identifier for the mirror. |
| `gcloud alpha lustre instances mirrors delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the mirror resource. |
| `gcloud alpha lustre instances mirrors delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mirror resource. |
| `gcloud alpha lustre instances mirrors delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha lustre instances mirrors delete` | `--request-id=REQUEST_ID` | FLAGS | The unique ID to identify requests. |
| `gcloud alpha lustre instances mirrors describe` | `MIRROR` | POSITIONAL ARGUMENTS | ID of the mirror or fully qualified identifier for the mirror. |
| `gcloud alpha lustre instances mirrors describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the mirror resource. |
| `gcloud alpha lustre instances mirrors describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mirror resource. |
| `gcloud alpha lustre instances mirrors list` | `--instance=INSTANCE` | REQUIRED FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud alpha lustre instances mirrors list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the instance resource. |
| `gcloud alpha lustre instances mirrors list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha lustre instances mirrors list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha lustre instances mirrors list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha lustre instances mirrors list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha lustre instances mirrors list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha lustre instances mirrors update` | `MIRROR` | POSITIONAL ARGUMENTS | ID of the mirror or fully qualified identifier for the mirror. |
| `gcloud alpha lustre instances mirrors update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance id of the mirror resource. |
| `gcloud alpha lustre instances mirrors update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the mirror resource. |
| `gcloud alpha lustre instances mirrors update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha lustre instances mirrors update` | `--[no-]deleted-files-retained` | FLAGS | If true, files are not deleted from Managed Lustre when the source files are deleted from Cloud Storage. |
| `gcloud alpha lustre instances mirrors update` | `--description=DESCRIPTION` | FLAGS | Description of the mirror. |
| `gcloud alpha lustre instances mirrors update` | `--request-id=REQUEST_ID` | FLAGS | The unique ID to identify requests. |
| `gcloud alpha lustre instances mirrors update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha lustre instances mirrors update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha lustre instances mirrors update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha lustre instances mirrors update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `MIRROR_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/lustre/instances/mirrors (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
