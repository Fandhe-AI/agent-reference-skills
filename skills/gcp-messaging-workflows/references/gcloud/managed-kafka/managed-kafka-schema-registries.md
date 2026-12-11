---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/managed-kafka/schema-registries
---

# gcloud managed-kafka schema-registries

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta managed-kafka schema-registries create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta managed-kafka schema-registries create - create a Managed
        Service for Apache Kafka schema registry

SYNOPSIS
    gcloud beta managed-kafka schema-registries create
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a schema registry, run the following:

        $ gcloud beta managed-kafka schema-registries create \
            myschemaregistry --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta managed-kafka schema-registries delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta managed-kafka schema-registries delete - delete a Managed
        Service for Apache Kafka schema registry

SYNOPSIS
    gcloud beta managed-kafka schema-registries delete
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a schema registry named myschemaregistry located in us-central1,
    run the following:

        $ gcloud beta managed-kafka schema-registries delete \
            myschemaregistry --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta managed-kafka schema-registries describe

Adapted (not in the official docs): in this help text, the `describe` example passes `SCHEMA_REGISTRY_ID` as the positional argument the SYNOPSIS requires, instead of the `--schema_registry` flag, which the command does not have; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta managed-kafka schema-registries describe - describe a schema
        registry with all of its fields

SYNOPSIS
    gcloud beta managed-kafka schema-registries describe
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Describe the schema registry with all of its fields:

        $ gcloud beta managed-kafka schema-registries describe \
             SCHEMA_REGISTRY_ID --project=PROJECT_ID \
             --location=LOCATION_ID
```

### gcloud beta managed-kafka schema-registries list

```text
NAME
    gcloud beta managed-kafka schema-registries list - list all Managed Service
        for Apache Kafka schema registries in a given location

SYNOPSIS
    gcloud beta managed-kafka schema-registries list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all schema registries in a given location, such as us-central1, run
    the following:

        $ gcloud beta managed-kafka schema-registries list \
            --location=us-central1
```

### gcloud alpha managed-kafka schema-registries create

```text
NAME
    gcloud alpha managed-kafka schema-registries create - create a Managed
        Service for Apache Kafka schema registry

SYNOPSIS
    gcloud alpha managed-kafka schema-registries create
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka schema-registries delete

```text
NAME
    gcloud alpha managed-kafka schema-registries delete - delete a Managed
        Service for Apache Kafka schema registry

SYNOPSIS
    gcloud alpha managed-kafka schema-registries delete
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka schema-registries describe

```text
NAME
    gcloud alpha managed-kafka schema-registries describe - describe a schema
        registry with all of its fields

SYNOPSIS
    gcloud alpha managed-kafka schema-registries describe
        (SCHEMA_REGISTRY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka schema-registries list

```text
NAME
    gcloud alpha managed-kafka schema-registries list - list all Managed
        Service for Apache Kafka schema registries in a given location

SYNOPSIS
    gcloud alpha managed-kafka schema-registries list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka schema-registries subjects describe

Adapted (not in the official docs): in this help text, the `subjects describe` example adds the `SUBJECT` positional argument that the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha managed-kafka schema-registries subjects describe - describe a
        subject in a schema registry with all of its fields

SYNOPSIS
    gcloud alpha managed-kafka schema-registries subjects describe
        (SUBJECT : --location=LOCATION --registry=REGISTRY) [--context=CONTEXT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Describe the subject in a schema registry with all of its fields:

        $ gcloud alpha managed-kafka schema-registries subjects describe \
             SUBJECT --project=PROJECT_ID --location=LOCATION_ID \
             --registry=SCHEMA_REGISTRY_ID
```

### gcloud alpha managed-kafka schema-registries subjects update

Adapted (not in the official docs): in this help text, the `subjects update` examples add the `SUBJECT` positional argument that the SYNOPSIS requires and use the `BACKWARD` compatibility value instead of `BACKWARDS`, which is not a defined value; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha managed-kafka schema-registries subjects update - update the
        mode and compatibility of a subject

SYNOPSIS
    gcloud alpha managed-kafka schema-registries subjects update
        (SUBJECT : --location=LOCATION --registry=REGISTRY)
        (--compatibility=COMPATIBILITY | --delete-config | --delete-mode
          | --mode=MODE) [--context=CONTEXT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Modify the mode of the subject to READONLY:

        $ gcloud alpha managed-kafka schema-registries subjects update \
            SUBJECT --registry=SCHEMA_REGISTRY --context=CONTEXT \
            --project=PROJECT_ID --location=LOCATION_ID --mode=READONLY

    Modify the compatibility of the subject to BACKWARD:

        $ gcloud alpha managed-kafka schema-registries subjects update \
            SUBJECT --registry=SCHEMA_REGISTRY --context=CONTEXT \
            --project=PROJECT_ID --location=LOCATION_ID \
            --compatibility=BACKWARD
```

### gcloud alpha managed-kafka schema-registries update

Adapted (not in the official docs): in this help text, the `update` examples name the target project with the `PROJECT_ID` placeholder, add the `SCHEMA_REGISTRY` positional argument and `--location` that the SYNOPSIS requires, and use the `BACKWARD` compatibility value instead of `BACKWARDS`, which is not a defined value; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha managed-kafka schema-registries update - update the mode and
        compatibility of a schema registry

SYNOPSIS
    gcloud alpha managed-kafka schema-registries update
        (SCHEMA_REGISTRY : --location=LOCATION)
        (--compatibility=COMPATIBILITY | --mode=MODE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Modify the mode of the schema registry to READONLY:

        $ gcloud alpha managed-kafka schema-registries update \
            SCHEMA_REGISTRY --mode=READONLY \
            --project=PROJECT_ID --location=LOCATION_ID

    Modify the compatibility of the schema registry to BACKWARD:

        $ gcloud alpha managed-kafka schema-registries update \
            SCHEMA_REGISTRY --compatibility=BACKWARD \
            --project=PROJECT_ID --location=LOCATION_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta managed-kafka schema-registries create` | `SCHEMA_REGISTRY` | POSITIONAL ARGUMENTS | ID of the schema\_registry or fully qualified identifier for the schema\_registry. |
| `gcloud beta managed-kafka schema-registries create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud beta managed-kafka schema-registries delete` | `SCHEMA_REGISTRY` | POSITIONAL ARGUMENTS | ID of the schema\_registry or fully qualified identifier for the schema\_registry. |
| `gcloud beta managed-kafka schema-registries delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud beta managed-kafka schema-registries describe` | `SCHEMA_REGISTRY` | POSITIONAL ARGUMENTS | ID of the schema\_registry or fully qualified identifier for the schema\_registry. |
| `gcloud beta managed-kafka schema-registries describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud beta managed-kafka schema-registries list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta managed-kafka schema-registries list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta managed-kafka schema-registries list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta managed-kafka schema-registries list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta managed-kafka schema-registries list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha managed-kafka schema-registries subjects describe` | `SUBJECT` | POSITIONAL ARGUMENTS | ID of the subject or fully qualified identifier for the subject. |
| `gcloud alpha managed-kafka schema-registries subjects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud alpha managed-kafka schema-registries subjects describe` | `--registry=REGISTRY` | POSITIONAL ARGUMENTS | The schema registry name. |
| `gcloud alpha managed-kafka schema-registries subjects describe` | `--context=CONTEXT` | FLAGS | The context of the subject. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `SUBJECT` | POSITIONAL ARGUMENTS | ID of the subject or fully qualified identifier for the subject. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--registry=REGISTRY` | POSITIONAL ARGUMENTS | The schema registry name. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--compatibility=COMPATIBILITY` | REQUIRED FLAGS | The compatibility of the subject to update. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--delete-config` | REQUIRED FLAGS | Delete the config of the subject. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--delete-mode` | REQUIRED FLAGS | Delete the mode of the subject. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--mode=MODE` | REQUIRED FLAGS | The mode of the subject to update. |
| `gcloud alpha managed-kafka schema-registries subjects update` | `--context=CONTEXT` | OPTIONAL FLAGS | The context of the subject. |
| `gcloud alpha managed-kafka schema-registries update` | `SCHEMA_REGISTRY` | POSITIONAL ARGUMENTS | ID of the schema\_registry or fully qualified identifier for the schema\_registry. |
| `gcloud alpha managed-kafka schema-registries update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud alpha managed-kafka schema-registries update` | `--compatibility=COMPATIBILITY` | REQUIRED FLAGS | The compatibility of the schema registry to update. |
| `gcloud alpha managed-kafka schema-registries update` | `--mode=MODE` | REQUIRED FLAGS | The mode of the schema registry to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Adapted: the `describe`, `subjects describe`, `subjects update` and `update` examples add the positional arguments and `--location` that the SYNOPSIS requires, the `describe` example uses the positional `SCHEMA_REGISTRY_ID` instead of a `--schema_registry` flag the command does not have, and the compatibility examples use `BACKWARD` (the `SchemaConfig.compatibility` values are `NONE`, `BACKWARD`, `BACKWARD_TRANSITIVE`, ...; see https://docs.cloud.google.com/managed-service-for-apache-kafka/docs/reference/rest/v1/SchemaConfig, retrieved 2026-12-11).
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/managed-kafka/schema-registries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
