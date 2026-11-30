---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/api-hub-instances
---

# gcloud apihub api-hub-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub api-hub-instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create` example passes the required `API_HUB_INSTANCE` and `--config-encryption-type=gmek` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub api-hub-instances create - create an Api Hub Instance

SYNOPSIS
    gcloud apihub api-hub-instances create
        (API_HUB_INSTANCE : --location=LOCATION)
        (--config-cmek-key-name=CONFIG_CMEK_KEY_NAME --config-disable-search
          --config-encryption-type=CONFIG_ENCRYPTION_TYPE
          --config-vertex-location=CONFIG_VERTEX_LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an api hub instance

EXAMPLES
    To create an API Hub instance, run:

        $ gcloud apihub api-hub-instances create API_HUB_INSTANCE_ID \
            --config-encryption-type=gmek --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     ApiHubInstance resource - Identifier. Format:
     projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_hub_instance on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       API_HUB_INSTANCE
          ID of the apiHubInstance or fully qualified identifier for the
          apiHubInstance.

          To set the api_hub_instance attribute:
          + provide the argument api_hub_instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the apiHubInstance resource.

          To set the location attribute:
          + provide the argument api_hub_instance on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Available configurations to provision an ApiHub Instance.

     At least one of these must be specified:

       --config-cmek-key-name=CONFIG_CMEK_KEY_NAME
          The Customer Managed Encryption Key (CMEK) used for data encryption.
          The CMEK name should follow the format of
          projects/([^/]+)/locations/([^/]+)/keyRings/([^/]+)/cryptoKeys/([^/]+),
          where the location must match the instance location. If the CMEK is
          not provided, a GMEK will be created for the instance.

       --config-disable-search
          If true, the search will be disabled for the instance. The default
          value is false.

       --config-encryption-type=CONFIG_ENCRYPTION_TYPE
          Encryption type for the region. If the encryption type is CMEK, the
          cmek_key_name must be provided. If no encryption type is provided,
          GMEK will be used. CONFIG_ENCRYPTION_TYPE must be one of:

           cmek
              Encryption using customer managed encryption key.
           gmek
              Default encryption using Google managed encryption key.

       --config-vertex-location=CONFIG_VERTEX_LOCATION
          The name of the Vertex AI location where the data store is stored.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the ApiHub instance.

     --labels=[LABELS,...]
        Instance labels to represent user-provided metadata. Refer to cloud
        documentation on labels for more details.
        https://cloud.google.com/compute/docs/labeling-resources.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub api-hub-instances create
```

### gcloud apihub api-hub-instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `delete` and `describe` examples pass the required `API_HUB_INSTANCE` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub api-hub-instances delete - delete an Api Hub Instance

SYNOPSIS
    gcloud apihub api-hub-instances delete
        (API_HUB_INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an api hub instance

EXAMPLES
    To delete the API Hub instance in project PROJECT_ID and location
    us-central1, run:

        $ gcloud apihub api-hub-instances delete API_HUB_INSTANCE_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     ApiHubInstance resource - The name of the Api Hub instance to delete.
     Format:
     projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_hub_instance on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       API_HUB_INSTANCE
          ID of the apiHubInstance or fully qualified identifier for the
          apiHubInstance.

          To set the api_hub_instance attribute:
          + provide the argument api_hub_instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the apiHubInstance resource.

          To set the location attribute:
          + provide the argument api_hub_instance on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub api-hub-instances delete
```

### gcloud apihub api-hub-instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub api-hub-instances describe - describe an Api Hub Instance

SYNOPSIS
    gcloud apihub api-hub-instances describe
        (API_HUB_INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an api hub instance

EXAMPLES
    To describe the API Hub instance in project PROJECT_ID and location
    us-central1, run:

        $ gcloud apihub api-hub-instances describe API_HUB_INSTANCE_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     ApiHubInstance resource - The name of the Api Hub instance to retrieve.
     Format:
     projects/{project}/locations/{location}/apiHubInstances/{apiHubInstance}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_hub_instance on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       API_HUB_INSTANCE
          ID of the apiHubInstance or fully qualified identifier for the
          apiHubInstance.

          To set the api_hub_instance attribute:
          + provide the argument api_hub_instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the apiHubInstance resource.

          To set the location attribute:
          + provide the argument api_hub_instance on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub api-hub-instances describe
```

### gcloud apihub api-hub-instances lookup

Adapted (not in the official docs): in this help text, the `gcloud apihub api-hub-instances lookup` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub api-hub-instances lookup - lookup apiHubInstances

SYNOPSIS
    gcloud apihub api-hub-instances lookup --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    lookup apiHubInstances

EXAMPLES
    To lookup all apiHubInstances, run:

        $ gcloud apihub api-hub-instances lookup --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - There will always be only one Api Hub instance for a
     Google Cloud project across all locations. The parent resource for the Api
     Hub instance resource. Format: projects/{project}/locations/{location}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub api-hub-instances lookup
```

### gcloud alpha apihub api-hub-instances create

```text
NAME
    gcloud alpha apihub api-hub-instances create - create an Api Hub Instance

SYNOPSIS
    gcloud alpha apihub api-hub-instances create
        (API_HUB_INSTANCE : --location=LOCATION)
        (--config-cmek-key-name=CONFIG_CMEK_KEY_NAME --config-disable-search
          --config-encryption-type=CONFIG_ENCRYPTION_TYPE
          --config-vertex-location=CONFIG_VERTEX_LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[LABELS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub api-hub-instances delete

```text
NAME
    gcloud alpha apihub api-hub-instances delete - delete an Api Hub Instance

SYNOPSIS
    gcloud alpha apihub api-hub-instances delete
        (API_HUB_INSTANCE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub api-hub-instances describe

```text
NAME
    gcloud alpha apihub api-hub-instances describe - describe an Api Hub
        Instance

SYNOPSIS
    gcloud alpha apihub api-hub-instances describe
        (API_HUB_INSTANCE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub api-hub-instances lookup

```text
NAME
    gcloud alpha apihub api-hub-instances lookup - lookup apiHubInstances

SYNOPSIS
    gcloud alpha apihub api-hub-instances lookup --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub api-hub-instances create` | `API_HUB_INSTANCE` | POSITIONAL ARGUMENTS | ID of the apiHubInstance or fully qualified identifier for the apiHubInstance. |
| `gcloud apihub api-hub-instances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the apiHubInstance resource. |
| `gcloud apihub api-hub-instances create` | `--config-cmek-key-name=CONFIG_CMEK_KEY_NAME` | REQUIRED FLAGS | The Customer Managed Encryption Key (CMEK) used for data encryption. |
| `gcloud apihub api-hub-instances create` | `--config-disable-search` | REQUIRED FLAGS | If true, the search will be disabled for the instance. |
| `gcloud apihub api-hub-instances create` | `--config-encryption-type=CONFIG_ENCRYPTION_TYPE` | REQUIRED FLAGS | Encryption type for the region. |
| `gcloud apihub api-hub-instances create` | `--config-vertex-location=CONFIG_VERTEX_LOCATION` | REQUIRED FLAGS | The name of the Vertex AI location where the data store is stored. |
| `gcloud apihub api-hub-instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apihub api-hub-instances create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the ApiHub instance. |
| `gcloud apihub api-hub-instances create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Instance labels to represent user-provided metadata. |
| `gcloud apihub api-hub-instances delete` | `API_HUB_INSTANCE` | POSITIONAL ARGUMENTS | ID of the apiHubInstance or fully qualified identifier for the apiHubInstance. |
| `gcloud apihub api-hub-instances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the apiHubInstance resource. |
| `gcloud apihub api-hub-instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apihub api-hub-instances describe` | `API_HUB_INSTANCE` | POSITIONAL ARGUMENTS | ID of the apiHubInstance or fully qualified identifier for the apiHubInstance. |
| `gcloud apihub api-hub-instances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the apiHubInstance resource. |
| `gcloud apihub api-hub-instances lookup` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud apihub api-hub-instances lookup` (added: `--location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `create` example of `gcloud apihub api-hub-instances` in `gcloud help` passes only `--project` and `--location`, but the SYNOPSIS requires the positional `API_HUB_INSTANCE` and at least one of `--config-cmek-key-name`, `--config-disable-search`, `--config-encryption-type` and `--config-vertex-location`, and gcloud 593.0.0 rejects the example ("argument --location: API_HUB_INSTANCE must be specified."). This page adds the `API_HUB_INSTANCE_ID` placeholder for the new instance ID and `--config-encryption-type=gmek`, the value that the `--config-encryption-type` description gives as the default ("If no encryption type is provided, GMEK will be used."; "gmek: Default encryption using Google managed encryption key."). For a customer-managed key, pass `--config-encryption-type=cmek` with `--config-cmek-key-name` instead (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs: the `delete` and `describe` examples of `gcloud apihub api-hub-instances` in `gcloud help` pass only `--project` and `--location`, but the SYNOPSIS requires the positional `API_HUB_INSTANCE`, and gcloud 593.0.0 rejects them ("argument --location: API_HUB_INSTANCE must be specified."). This page adds the `API_HUB_INSTANCE_ID` placeholder (Adapted; replace it with the ID of the API hub instance).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/api-hub-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
