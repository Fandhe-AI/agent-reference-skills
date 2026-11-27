---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataproc/sessions
---

# gcloud dataproc sessions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta dataproc sessions create spark

Adapted (not in the official docs): in this help text, the `spark` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SESSION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc sessions create spark - create a Spark session

SYNOPSIS
    gcloud beta dataproc sessions create spark (SESSION : --location=LOCATION)
        [--async] [--container-image=CONTAINER_IMAGE]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER] [--kernel=KERNEL]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]] [--max-idle=MAX_IDLE]
        [--metastore-service=METASTORE_SERVICE]
        [--property=[PROPERTY=VALUE,...]] [--request-id=REQUEST_ID]
        [--resource-manager-tag=KEY=VALUE] [--service-account=SERVICE_ACCOUNT]
        [--session_template=SESSION_TEMPLATE] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a Spark session, to:

        $ gcloud beta dataproc sessions create spark SESSION_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta dataproc sessions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SESSION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc sessions delete - delete a session

SYNOPSIS
    gcloud beta dataproc sessions delete (SESSION : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a "my-session" session in the "us-central1" location, run:

        $ gcloud beta dataproc sessions delete SESSION_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta dataproc sessions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc sessions describe - describe a session

SYNOPSIS
    gcloud beta dataproc sessions describe (SESSION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a session, run:

        $ gcloud beta dataproc sessions describe EXAMPLE-SESSION \
            --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta dataproc sessions list

```text
NAME
    gcloud beta dataproc sessions list - list sessions in a project

SYNOPSIS
    gcloud beta dataproc sessions list [--location=LOCATION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List sessions in the "us-central1" location:

        $ gcloud beta dataproc sessions list --location="us-central1"
```

### gcloud beta dataproc sessions terminate

Adapted (not in the official docs): in this help text, the `terminate` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SESSION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta dataproc sessions terminate - terminate an active session

SYNOPSIS
    gcloud beta dataproc sessions terminate (SESSION : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To terminate a session "my-session" in the "us-central1" location, run:

        $ gcloud beta dataproc sessions terminate SESSION_ID \
            --location=us-central1 \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta dataproc sessions create spark` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta dataproc sessions create spark` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session. |
| `gcloud beta dataproc sessions create spark` | `--async` | FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud beta dataproc sessions create spark` | `--container-image=CONTAINER_IMAGE` | FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud beta dataproc sessions create spark` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud beta dataproc sessions create spark` | `--kernel=KERNEL` | FLAGS | Jupyter kernel type. |
| `gcloud beta dataproc sessions create spark` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key to use for encryption. |
| `gcloud beta dataproc sessions create spark` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta dataproc sessions create spark` | `--max-idle=MAX_IDLE` | FLAGS | The duration after which an idle session will be automatically terminated, for example, "20m" or "2h". |
| `gcloud beta dataproc sessions create spark` | `--metastore-service=METASTORE_SERVICE` | FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud beta dataproc sessions create spark` | `--property=[PROPERTY=VALUE,...]` | FLAGS | Specifies configuration properties. |
| `gcloud beta dataproc sessions create spark` | `--request-id=REQUEST_ID` | FLAGS | A unique ID that identifies the request. |
| `gcloud beta dataproc sessions create spark` | `--resource-manager-tag=KEY=VALUE` | FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud beta dataproc sessions create spark` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud beta dataproc sessions create spark` | `--session_template=SESSION_TEMPLATE` | FLAGS | The session template to use for creating the session. |
| `gcloud beta dataproc sessions create spark` | `--staging-bucket=STAGING_BUCKET` | FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud beta dataproc sessions create spark` | `--tags=[TAGS,...]` | FLAGS | Network tags for traffic control. |
| `gcloud beta dataproc sessions create spark` | `--ttl=TTL` | FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud beta dataproc sessions create spark` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud beta dataproc sessions create spark` | `--version=VERSION` | FLAGS | Optional runtime version. |
| `gcloud beta dataproc sessions create spark` | `--network=NETWORK` | FLAGS | Network URI to connect network to. |
| `gcloud beta dataproc sessions create spark` | `--subnet=SUBNET` | FLAGS | Subnetwork URI to connect network to. |
| `gcloud beta dataproc sessions delete` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta dataproc sessions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session. |
| `gcloud beta dataproc sessions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta dataproc sessions describe` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta dataproc sessions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session. |
| `gcloud beta dataproc sessions list` | `--location=LOCATION` | FLAGS | Dataproc location to use. |
| `gcloud beta dataproc sessions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta dataproc sessions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud beta dataproc sessions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta dataproc sessions terminate` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud beta dataproc sessions terminate` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Dataproc location for the session. |
| `gcloud beta dataproc sessions terminate` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `spark` / `terminate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SESSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/dataproc/sessions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
