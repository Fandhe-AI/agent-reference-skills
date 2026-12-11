---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/update
---

# gcloud spanner databases update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`), and adds `--instance=INSTANCE`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases update - update a Cloud Spanner database

SYNOPSIS
    gcloud spanner databases update (DATABASE : --instance=INSTANCE) [--async]
        [--clear-kms-keys | --[no-]enable-drop-protection
          | --kms-keys=KMS_KEY,[KMS_KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Spanner database.

EXAMPLES
    To enable database deletion protection on a Cloud Spanner database
    'DATABASE_ID', run:

        $ gcloud spanner databases update DATABASE_ID \
            --enable-drop-protection \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To disable database deletion protection on a Cloud Spanner database
    'DATABASE_ID', run:

        $ gcloud spanner databases update DATABASE_ID \
            --no-enable-drop-protection \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To update KMS key references for a Cloud Spanner database 'DATABASE_ID',
    run:

        $ gcloud spanner databases update DATABASE_ID --kms-keys="KEY1,KEY2" \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To remove all KMS key references and revert a Cloud Spanner database
    'DATABASE_ID' to Google-managed encryption, run:

        $ gcloud spanner databases update DATABASE_ID --clear-kms-keys \
            --project=PROJECT_ID \
            --instance=INSTANCE

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     At most one of these can be specified:

       --clear-kms-keys
          Removes all KMS key references and reverts the database to
          Google-managed encryption.

       --[no-]enable-drop-protection
          Enable database deletion protection on this database. Use
          --enable-drop-protection to enable and --no-enable-drop-protection to
          disable.

       --kms-keys=KMS_KEY,[KMS_KEY,...]
          Update KMS key references for this database. Users should always
          provide the full set of required KMS key references.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    When updating encryption with --kms-keys or --clear-kms-keys, the update
    operation completes after the new encryption configuration is recorded.
    Existing data is then re-encrypted in the background, which can take
    several hours. Do not disable or destroy the previous KMS key(s) until
    re-encryption finishes.

    Backups are not re-encrypted. Each backup keeps using the KMS key it was
    created with; keep that key until those backups are deleted or expire, or
    they can't be restored.

    To wait until background re-encryption finishes, run:

        $ gcloud alpha spanner databases wait-for-reencryption DATABASE \
            --instance=INSTANCE (--kms-keys="KEY1,KEY2" | --clear-kms-keys)

    Or check progress manually with:

        $ gcloud spanner databases describe DATABASE --instance=INSTANCE \
            --format="value(encryptionConfig,encryptionInfo)"

    and wait until encryptionInfo lists only the target encryption key(s) (or
    only GOOGLE_DEFAULT_ENCRYPTION for --clear-kms-keys). When transitioning
    from Google-managed encryption to CMEK, both checks report completion after
    the new key(s) are in use, which may be before all existing data has been
    re-encrypted.

    These variants are also available:

        $ gcloud alpha spanner databases update

        $ gcloud beta spanner databases update
```

### gcloud beta spanner databases update

```text
NAME
    gcloud beta spanner databases update - update a Cloud Spanner database

SYNOPSIS
    gcloud beta spanner databases update (DATABASE : --instance=INSTANCE)
        [--async]
        [--clear-kms-keys | --[no-]enable-drop-protection
          | --kms-keys=KMS_KEY,[KMS_KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases update

```text
NAME
    gcloud alpha spanner databases update - update a Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner databases update (DATABASE : --instance=INSTANCE)
        [--async]
        [--clear-kms-keys | --[no-]enable-drop-protection
          | --kms-keys=KMS_KEY,[KMS_KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner databases update` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud spanner databases update` | `--clear-kms-keys` | FLAGS | Removes all KMS key references and reverts the database to Google-managed encryption. |
| `gcloud spanner databases update` | `--[no-]enable-drop-protection` | FLAGS | Enable database deletion protection on this database. |
| `gcloud spanner databases update` | `--kms-keys=KMS_KEY,[KMS_KEY,...]` | FLAGS | Update KMS key references for this database. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`), also in their descriptions. Examples that omit the `--instance` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--instance=INSTANCE`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
