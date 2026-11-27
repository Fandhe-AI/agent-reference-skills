---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/move
---

# gcloud spanner instances move

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner instances move

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner instances move - move the Cloud Spanner instance to the
        specified instance configuration

SYNOPSIS
    gcloud spanner instances move INSTANCE --target-config=TARGET_CONFIG
        [--target-database-move-configs=[^:^database-id=DATABASE_ID:kms-key-names=KEY1,
          KEY2,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Move the Cloud Spanner instance to the specified instance configuration.

EXAMPLES
    To move the Cloud Spanner instance, which has two CMEK-enabled databases
    db1 and db2 and a database db3 with Google-managed encryption keys, to the
    target instance configuration nam3 (us-east4, us-east1, us-central1), run:        $ gcloud spanner instances move my-instance-id \
            --target-config=nam3 \
            --target-database-move-configs=^:^database-id=db1:kms-key-names=projects/myproject/locations/us-east4/keyRings/mykeyring/cryptoKeys/cmek-key,projects/myproject/locations/us-east1/keyRings/mykeyring/cryptoKeys/cmek-key,projects/myproject/locations/us-central1/keyRings/mykeyring/cryptoKeys/cmek-key \
            --target-database-move-configs=^:^database-id=db2:kms-key-names=projects/myproject/locations/us-east4/keyRings/mykeyring/cryptoKeys/cmek-key,projects/myproject/locations/us-east1/keyRings/mykeyring/cryptoKeys/cmek-key,projects/myproject/locations/us-central1/keyRings/mykeyring/cryptoKeys/cmek-key

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud Spanner instance ID.

REQUIRED FLAGS
     --target-config=TARGET_CONFIG
        Target Instance configuration to move the instances.

OPTIONAL FLAGS
     --target-database-move-configs=[^:^database-id=DATABASE_ID:kms-key-names=KEY1,KEY2,...]
        Database level configurations for each database to be moved. Currently
        only used for CMEK-enabled databases to specificy the target database
        KMS keys. Sets target_database_move_configs value.

         database-id
            Required, sets database-id value.

         kms-key-names
            Sets kms-key-names value.

        Shorthand Example:

            --target-database-move-configs=database-id=string,kms-key-names=string --target-database-move-configs=database-id=string,kms-key-names=string

        JSON Example:

            --target-database-move-configs='[{"database-id": "string", "kms-key-names": "string"}]'

        File Example:

            --target-database-move-configs=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner instances move

        $ gcloud beta spanner instances move
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud spanner instances move INSTANCE_ID \
    --target-config=nam3 \
    --target-database-move-configs=^:^database-id=db1:kms-key-names=projects/PROJECT_ID/locations/us-east4/keyRings/mykeyring/cryptoKeys/cmek-key,projects/PROJECT_ID/locations/us-east1/keyRings/mykeyring/cryptoKeys/cmek-key,projects/PROJECT_ID/locations/us-central1/keyRings/mykeyring/cryptoKeys/cmek-key \
    --target-database-move-configs=^:^database-id=db2:kms-key-names=projects/PROJECT_ID/locations/us-east4/keyRings/mykeyring/cryptoKeys/cmek-key,projects/PROJECT_ID/locations/us-east1/keyRings/mykeyring/cryptoKeys/cmek-key,projects/PROJECT_ID/locations/us-central1/keyRings/mykeyring/cryptoKeys/cmek-key \
    --project=PROJECT_ID
```

### gcloud beta spanner instances move

```text
NAME
    gcloud beta spanner instances move - move the Cloud Spanner instance to the
        specified instance configuration

SYNOPSIS
    gcloud beta spanner instances move INSTANCE --target-config=TARGET_CONFIG
        [--target-database-move-configs=[^:^database-id=DATABASE_ID:kms-key-names=KEY1,
          KEY2,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner instances move

```text
NAME
    gcloud alpha spanner instances move - move the Cloud Spanner instance to
        the specified instance configuration

SYNOPSIS
    gcloud alpha spanner instances move INSTANCE --target-config=TARGET_CONFIG
        [--target-database-move-configs=[^:^database-id=DATABASE_ID:kms-key-names=KEY1,
          KEY2,...]] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `move` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example puts `$ gcloud` on the same line as `run:`, and the help wraps the `--target-database-move-configs` values with backslashes inside the KMS key names; the runnable form starts the command on its own line and joins the wrapped key names.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/instances/move (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
