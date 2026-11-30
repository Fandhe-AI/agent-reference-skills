---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/migration/vms/disk-migrations
---

# gcloud migration vms disk-migrations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha migration vms disk-migrations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`), also in its description; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations cancel - cancel a disk migration
        resource process

SYNOPSIS
    gcloud alpha migration vms disk-migrations cancel
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel an ongoing DISK_MIGRATION_ID resource process in us-central1 in
    the AWS source SOURCE_ID in the default project, run:

        $ gcloud alpha migration vms disk-migrations cancel \
            DISK_MIGRATION_ID --location=us-central1 --source=SOURCE_ID \
            --project=PROJECT_ID
```

### gcloud alpha migration vms disk-migrations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SOURCE_ID`, `TARGET_PROJECT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations create - create a disk migration
        resource to migrate a disk to Compute Engine

SYNOPSIS
    gcloud alpha migration vms disk-migrations create
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        --source-volume-id=SOURCE_VOLUME_ID [--disk-id=DISK_ID]
        [--disk-type=DISK_TYPE] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--target-project=TARGET_PROJECT] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a disk migration resource to migrate a volume vol-12345 from an
    AWS source SOURCE_ID to TARGET_PROJECT_ID in us-central1, create the
    my-disk-migration disk migration resource in PROJECT_ID in us-central1,
    run:

        $ gcloud alpha migration vms disk-migrations create \
            my-disk-migration --project=PROJECT_ID --location=us-central1 \
            --source=SOURCE_ID --source-volume-id=vol-12345 \
            --disk-id=gcp-disk1 \
            --target-project=projects/PROJECT_ID/locations/global/targetProjects/TARGET_PROJECT_ID
```

### gcloud alpha migration vms disk-migrations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`), also in its description; the description of the `delete` example names the disk migration that the example deletes (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations delete - delete a disk migration
        resource

SYNOPSIS
    gcloud alpha migration vms disk-migrations delete
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete DISK_MIGRATION_ID resource in us-central1 in the AWS source
    SOURCE_ID in the default project, run:

        $ gcloud alpha migration vms disk-migrations delete \
            DISK_MIGRATION_ID --location=us-central1 --source=SOURCE_ID \
            --project=PROJECT_ID
```

### gcloud alpha migration vms disk-migrations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations describe - describe a disk
        migration resource

SYNOPSIS
    gcloud alpha migration vms disk-migrations describe
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe DISK_MIGRATION_ID resource in us-central1 in the AWS source
    SOURCE_ID in the default project, run:

        $ gcloud alpha migration vms disk-migrations describe \
            DISK_MIGRATION_ID --location=us-central1 --source=SOURCE_ID \
            --project=PROJECT_ID
```

### gcloud alpha migration vms disk-migrations fetch-inventory

```text
NAME
    gcloud alpha migration vms disk-migrations fetch-inventory - lists source
        environment volume inventory

SYNOPSIS
    gcloud alpha migration vms disk-migrations fetch-inventory
        (SOURCE : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the source environment volume resources in us-central1 in the AWS
    source my-aws-source in the default project, run:

        $ gcloud alpha migration vms disk-migrations fetch-inventory \
            my-aws-source --location=us-central1
```

### gcloud alpha migration vms disk-migrations list

```text
NAME
    gcloud alpha migration vms disk-migrations list - list disk migration
        resources

SYNOPSIS
    gcloud alpha migration vms disk-migrations list
        (--source=SOURCE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the disk migration resources in us-central1 in the AWS source
    my-aws-source in the default project, run:

        $ gcloud alpha migration vms disk-migrations list \
            --location=us-central1 --source=my-aws-source
```

### gcloud alpha migration vms disk-migrations run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`), also in its description; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations run - run a disk migration
        resource process

SYNOPSIS
    gcloud alpha migration vms disk-migrations run
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run DISK_MIGRATION_ID resource process in us-central1 in the AWS source
    SOURCE_ID in the default project, run:

        $ gcloud alpha migration vms disk-migrations run DISK_MIGRATION_ID \
            --location=us-central1 --source=SOURCE_ID \
            --project=PROJECT_ID
```

### gcloud alpha migration vms disk-migrations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha migration vms disk-migrations update - update a disk migration
        resource target details

SYNOPSIS
    gcloud alpha migration vms disk-migrations update
        (DISK_MIGRATION : --location=LOCATION --source=SOURCE)
        [--disk-id=DISK_ID] [--disk-type=DISK_TYPE] [--kms-key=KMS_KEY]
        [--labels=[KEY=VALUE,...]] [--target-project=TARGET_PROJECT]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a disk migration resource DISK_MIGRATION_ID from AWS source
    SOURCE_ID disk type to pd-ssd, run:

        $ gcloud alpha migration vms disk-migrations update \
            DISK_MIGRATION_ID --project=PROJECT_ID --location=us-central1 \
            --source=SOURCE_ID --disk-type=COMPUTE_ENGINE_DISK_TYPE_SSD
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha migration vms disk-migrations cancel` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations cancel` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations create` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations create` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations create` | `--source-volume-id=SOURCE_VOLUME_ID` | REQUIRED FLAGS | The ID of the source volume that you want to migrate to Compute Engine. |
| `gcloud alpha migration vms disk-migrations create` | `--disk-id=DISK_ID` | OPTIONAL FLAGS | The ID of the disk that will be migrated to Compute Engine. |
| `gcloud alpha migration vms disk-migrations create` | `--disk-type=DISK_TYPE` | OPTIONAL FLAGS | The Compute Engine disk type to use for the migrated disk. |
| `gcloud alpha migration vms disk-migrations create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Fully qualified identifier for the Cloud KMS (Key Management Service) cryptokey that will be used to protect the disk. |
| `gcloud alpha migration vms disk-migrations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | A map of labels to associate with the disk. |
| `gcloud alpha migration vms disk-migrations create` | `--target-project=TARGET_PROJECT` | OPTIONAL FLAGS | The target project resource path to which the disk will be migrated. |
| `gcloud alpha migration vms disk-migrations create` | `--zone=ZONE` | OPTIONAL FLAGS | The zone in which to create the disk. |
| `gcloud alpha migration vms disk-migrations delete` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations delete` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations describe` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations describe` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `SOURCE` | POSITIONAL ARGUMENTS | ID of the source or fully qualified identifier for the source. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha migration vms disk-migrations fetch-inventory` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha migration vms disk-migrations list` | `--source=SOURCE` | REQUIRED FLAGS | ID of the source or fully qualified identifier for the source. |
| `gcloud alpha migration vms disk-migrations list` | `--location=LOCATION` | REQUIRED FLAGS | Resource location. |
| `gcloud alpha migration vms disk-migrations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha migration vms disk-migrations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha migration vms disk-migrations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha migration vms disk-migrations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha migration vms disk-migrations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha migration vms disk-migrations run` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations run` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations run` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations update` | `DISK_MIGRATION` | POSITIONAL ARGUMENTS | ID of the disk\_migration or fully qualified identifier for the disk\_migration. |
| `gcloud alpha migration vms disk-migrations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Resource location. |
| `gcloud alpha migration vms disk-migrations update` | `--source=SOURCE` | POSITIONAL ARGUMENTS | The client source environment object. |
| `gcloud alpha migration vms disk-migrations update` | `--disk-id=DISK_ID` | FLAGS | The ID of the disk that will be migrated to Compute Engine. |
| `gcloud alpha migration vms disk-migrations update` | `--disk-type=DISK_TYPE` | FLAGS | The Compute Engine disk type to use for the migrated disk. |
| `gcloud alpha migration vms disk-migrations update` | `--kms-key=KMS_KEY` | FLAGS | Fully qualified identifier for the Cloud KMS (Key Management Service) cryptokey that will be used to protect the disk. |
| `gcloud alpha migration vms disk-migrations update` | `--labels=[KEY=VALUE,...]` | FLAGS | A map of labels to associate with the disk. |
| `gcloud alpha migration vms disk-migrations update` | `--target-project=TARGET_PROJECT` | FLAGS | The target project resource path to which the disk will be migrated. |
| `gcloud alpha migration vms disk-migrations update` | `--zone=ZONE` | FLAGS | The zone in which to create the disk. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` / `delete` / `run` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DISK_MIGRATION_ID`, `SOURCE_ID`, `TARGET_PROJECT_ID`), also in their descriptions.
- Corrected from the official docs: the `delete` example of `gcloud alpha migration vms disk-migrations delete` in `gcloud help` passes `my-image-import` (the name used for image imports on the `image-imports` pages) although its description says "To delete my-disk-migration resource in us-central1 in the AWS source my-aws-source in the default project". This page names the disk migration with the `DISK_MIGRATION_ID` placeholder in both the example and its description (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud alpha migration vms disk-migrations cancel` example on the same line as the sentence before it ("... run:        $ gcloud alpha migration vms disk-migrations cancel ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud alpha migration vms disk-migrations run` example on the same line as the sentence before it ("... run:        $ gcloud alpha migration vms disk-migrations run ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/migration/vms/disk-migrations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
