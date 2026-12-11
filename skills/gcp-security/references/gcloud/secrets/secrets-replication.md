---
source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/replication
---

# gcloud secrets replication

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud secrets replication get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets replication get - describe a secret's replication

SYNOPSIS
    gcloud secrets replication get SECRET [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a secret's replication

EXAMPLES
    To describe the replication of a secret named 'SECRET_ID', run:

        $ gcloud secrets replication get SECRET_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets replication get
```

### gcloud secrets replication set

Adapted (not in the official docs): in this help text, the `set` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets replication set - set a secret's replication

SYNOPSIS
    gcloud secrets replication set SECRET
        --replication-policy-file=REPLICATION-POLICY-FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the replication policy for the given secret as defined in a JSON or
    YAML file. The locations that a Secret is replicated to cannot be changed.

EXAMPLES
    To set the replication of a secret named 'SECRET_ID' to the contents of
    my-file.json, run:

        $ gcloud secrets replication set SECRET_ID \
            --replication-policy-file=my-file.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to update. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

REQUIRED FLAGS
     --replication-policy-file=REPLICATION-POLICY-FILE
        JSON or YAML file to use to read the replication policy. The file must
        conform to
        https://cloud.google.com/secret-manager/docs/reference/rest/v1/projects.secrets#replication.Set
        this to "-" to read from stdin.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets replication set
```

### gcloud secrets replication update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`, `SECRET_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets replication update - update a secret replica's metadata

SYNOPSIS
    gcloud secrets replication update SECRET
        [--remove-cmek | --location=REPLICA-LOCATION --set-kms-key=SET-KMS-KEY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a secret replica's metadata (e.g. cmek policy). This command will
    return an error if given a secret that does not exist or if given a
    location that the given secret doesn't exist in.

    The --remove-kms-key flag is only valid for Secrets that have an automatic
    replication policy or exist in a single location. To remove keys from a
    Secret with multiple user managed replicas, please use the set-replication
    command.

EXAMPLES
    To remove CMEK from a secret called 'SECRET_ID', run:

        $ gcloud secrets replication update SECRET_ID --remove-cmek \
            --project=PROJECT_ID

    To set the CMEK key on an automatic secret called SECRET_ID to a specified
    KMS key, run:

        $ gcloud secrets replication update SECRET_ID \
            --set-kms-key=projects/PROJECT_ID/locations/global/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

    To set the CMEK key on a secret called SECRET_ID to a specified KMS key in
    a specified location in its replication, run:

        $ gcloud secrets replication update SECRET_ID \
            --set-kms-key=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to update. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

FLAGS
     Replication update.

     At most one of these can be specified:

       --remove-cmek
          Remove customer managed encryption key so that future versions will
          be encrypted by a Google managed encryption key.

       Or at least one of these can be specified:

         CMEK Update.

         --location=REPLICA-LOCATION
            Location of replica to update. For secrets with automatic
            replication policies, this can be omitted.

         --set-kms-key=SET-KMS-KEY
            New KMS key with which to encrypt and decrypt future secret
            versions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets replication update
```

### gcloud beta secrets replication get

```text
NAME
    gcloud beta secrets replication get - describe a secret's replication

SYNOPSIS
    gcloud beta secrets replication get SECRET [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets replication set

```text
NAME
    gcloud beta secrets replication set - set a secret's replication

SYNOPSIS
    gcloud beta secrets replication set SECRET
        --replication-policy-file=REPLICATION-POLICY-FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets replication update

```text
NAME
    gcloud beta secrets replication update - update a secret replica's metadata

SYNOPSIS
    gcloud beta secrets replication update SECRET
        [--remove-cmek | --location=REPLICA-LOCATION --set-kms-key=SET-KMS-KEY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud secrets replication get` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets replication set` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets replication set` | `--replication-policy-file=REPLICATION-POLICY-FILE` | REQUIRED FLAGS | JSON or YAML file to use to read the replication policy. |
| `gcloud secrets replication update` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets replication update` | `--remove-cmek` | FLAGS | Remove customer managed encryption key so that future versions will be encrypted by a Google managed encryption key. |
| `gcloud secrets replication update` | `--location=REPLICA-LOCATION` | FLAGS | Location of replica to update. |
| `gcloud secrets replication update` | `--set-kms-key=SET-KMS-KEY` | FLAGS | New KMS key with which to encrypt and decrypt future secret versions. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `get` / `set` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`, `SECRET_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs (the help text above differs only where marked Adapted): the `update` description says "The --remove-kms-key flag is only valid for Secrets that have an automatic replication policy ...", but `update` has no `--remove-kms-key` flag (gcloud 593.0.0: "unrecognized arguments: --remove-kms-key (did you mean '--set-kms-key'?)"); the SYNOPSIS flag that removes the key is `--remove-cmek` ("Remove customer managed encryption key so that future versions will be encrypted by a Google managed encryption key.").
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/replication (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
