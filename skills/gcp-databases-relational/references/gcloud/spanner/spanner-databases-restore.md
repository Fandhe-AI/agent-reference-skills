---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/restore
---

# gcloud spanner databases restore

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases restore - restore a Cloud Spanner database

SYNOPSIS
    gcloud spanner databases restore
        (--destination-database=DESTINATION_DATABASE
          : --destination-instance=DESTINATION_INSTANCE)
        (--source-backup=SOURCE_BACKUP : --source-instance=SOURCE_INSTANCE)
        [--async]
        [--encryption-type=ENCRYPTION_TYPE --kms-keys=[KMS_KEYS,...]
          | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restores from a backup to a new Cloud Spanner database.

EXAMPLES
    To restore a backup, run:

        $ gcloud spanner databases restore --source-backup=BACKUP_ID \
            --source-instance=SOURCE_INSTANCE \
            --destination-database=DATABASE \
            --destination-instance=INSTANCE_NAME \
            --project=PROJECT_ID

    To restore a backup using relative names, run:

        $ gcloud spanner databases restore \
            --source-backup=projects/PROJECT_ID/instances/SOURCE_INSTANCE_ID/backups/BACKUP_ID \
            --destination-database=projects/PROJECT_ID/instances/SOURCE_INSTANCE_ID/databases/DATABASE_ID \
            --project=PROJECT_ID

REQUIRED FLAGS
     Database resource - TEXT The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --destination-database on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --destination-database=DESTINATION_DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument --destination-database on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-instance=DESTINATION_INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument --destination-database on the command line
            with a fully specified name;
          + provide the argument --destination-instance on the command line;
          + set the property spanner/instance.

     Backup resource - TEXT The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --source-backup on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --source-backup=SOURCE_BACKUP
          ID of the backup or fully qualified identifier for the backup.

          To set the backup attribute:
          + provide the argument --source-backup on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --source-instance=SOURCE_INSTANCE
          The Cloud Spanner instance for the backup.

          To set the instance attribute:
          + provide the argument --source-backup on the command line with a
            fully specified name;
          + provide the argument --source-instance on the command line;
          + set the property spanner/instance.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --encryption-type=ENCRYPTION_TYPE
        The encryption type of the restored database. ENCRYPTION_TYPE must be
        one of:

         customer-managed-encryption
            Use the provided Cloud KMS key for encryption. If this option is
            selected, kms-key must be set.
         google-default-encryption
            Use Google default encryption.
         use-config-default-or-backup-encryption
            Use the default encryption configuration if one exists, otherwise
            use the same encryption configuration as the backup.

     KMS key name group

     At most one of these can be specified:

       Key resource - Cloud KMS key(s) to be used to restore the Cloud Spanner
       database. This represents a Cloud resource. (NOTE) Some attributes are
       not given arguments in this group but can be set in other ways.

       To set the kms-project attribute:
        + provide the argument --kms-keys on the command line with a fully
          specified name.

       To set the kms-location attribute:
        + provide the argument --kms-keys on the command line with a fully
          specified name.

       To set the kms-keyring attribute:
        + provide the argument --kms-keys on the command line with a fully
          specified name.

       --kms-keys=[KMS_KEYS,...]
          IDs of the keys or fully qualified identifiers for the keys.

          To set the kms-key attribute:
          + provide the argument --kms-keys on the command line.

       Key resource - Cloud KMS key to be used to restore the Cloud Spanner
       database. The arguments in this group can be used to specify the
       attributes of this resource.

       --kms-key=KMS_KEY
          ID of the key or fully qualified identifier for the key.

          To set the kms-key attribute:
          + provide the argument --kms-key on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --kms-keyring=KMS_KEYRING
          KMS keyring id of the key.

          To set the kms-keyring attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-keyring on the command line.

       --kms-location=KMS_LOCATION
          Cloud location for the key.

          To set the kms-location attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-location on the command line.

       --kms-project=KMS_PROJECT
          Cloud project id for the key.

          To set the kms-project attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-project on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases restore

        $ gcloud beta spanner databases restore
```

### gcloud beta spanner databases restore

```text
NAME
    gcloud beta spanner databases restore - restore a Cloud Spanner database

SYNOPSIS
    gcloud beta spanner databases restore
        (--destination-database=DESTINATION_DATABASE
          : --destination-instance=DESTINATION_INSTANCE)
        (--source-backup=SOURCE_BACKUP : --source-instance=SOURCE_INSTANCE)
        [--async]
        [--encryption-type=ENCRYPTION_TYPE --kms-keys=[KMS_KEYS,...]
          | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases restore

```text
NAME
    gcloud alpha spanner databases restore - restore a Cloud Spanner database

SYNOPSIS
    gcloud alpha spanner databases restore
        (--destination-database=DESTINATION_DATABASE
          : --destination-instance=DESTINATION_INSTANCE)
        (--source-backup=SOURCE_BACKUP : --source-instance=SOURCE_INSTANCE)
        [--async]
        [--encryption-type=ENCRYPTION_TYPE --kms-keys=[KMS_KEYS,...]
          | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner databases restore` | `--destination-database=DESTINATION_DATABASE` | REQUIRED FLAGS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases restore` | `--destination-instance=DESTINATION_INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases restore` | `--source-backup=SOURCE_BACKUP` | REQUIRED FLAGS | ID of the backup or fully qualified identifier for the backup. |
| `gcloud spanner databases restore` | `--source-instance=SOURCE_INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the backup. |
| `gcloud spanner databases restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud spanner databases restore` | `--encryption-type=ENCRYPTION_TYPE` | OPTIONAL FLAGS | The encryption type of the restored database. |
| `gcloud spanner databases restore` | `--kms-keys=[KMS_KEYS,...]` | OPTIONAL FLAGS | IDs of the keys or fully qualified identifiers for the keys. |
| `gcloud spanner databases restore` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud spanner databases restore` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | KMS keyring id of the key. |
| `gcloud spanner databases restore` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | Cloud location for the key. |
| `gcloud spanner databases restore` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | Cloud project id for the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `restore` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/restore (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
