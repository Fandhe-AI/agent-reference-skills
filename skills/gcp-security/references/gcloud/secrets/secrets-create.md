---
source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/create
---

# gcloud secrets create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud secrets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets create - create a new secret

SYNOPSIS
    gcloud secrets create SECRET [--data-file=PATH] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--regional-kms-key-name=KMS-KEY-NAME]
        [--secret-type=SECRET-TYPE] [--set-annotations=[KEY=VALUE,...]]
        [--tags=[KEY=VALUE,...]] [--topics=[TOPICS,...]]
        [--version-destroy-ttl=VERSION-DESTROY-TTL]
        [--expire-time=EXPIRE-TIME | --ttl=TTL]
        [--next-rotation-time=NEXT_ROTATION_TIME
          --rotation-period=ROTATION_PERIOD]
        [--replication-policy-file=REPLICATION-POLICY-FILE
          | --kms-key-name=KMS-KEY-NAME
          --locations=[LOCATION,...] --replication-policy=POLICY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a secret with the given name and creates a secret version with the
    given data, if any. If a secret already exists with the given name, this
    command will return an error.

EXAMPLES
    Create a secret with an automatic replication policy without creating any
    versions:

        $ gcloud secrets create my-secret \
            --project=PROJECT_ID

    Create a new secret named 'my-secret' with an automatic replication policy
    and data from a file:

        $ gcloud secrets create my-secret --data-file=/tmp/secret \
            --project=PROJECT_ID

    Create a new secret named 'my-secret' in 'us-central1' with data from a
    file:

        $ gcloud secrets create my-secret --data-file=/tmp/secret \
            --replication-policy=user-managed --locations=us-central1 \
            --project=PROJECT_ID

    Create a new secret named 'my-secret' in 'us-central1' and 'us-east1' with
    the value "s3cr3t":

        $ printf "s3cr3t" | gcloud secrets create my-secret --data-file=- \
            --replication-policy=user-managed \
            --locations=us-central1,us-east1 --project=PROJECT_ID

    Create a new secret named 'my-secret' in 'us-central1' and 'us-east1' with
    the value "s3cr3t" in PowerShell (Note: PowerShell will add a newline to
    the resulting secret):

        $ Write-Output "s3cr3t" | gcloud secrets create my-secret \
            --data-file=- --replication-policy=user-managed \
            --locations=us-central1,us-east1 --project=PROJECT_ID

    Create a secret with an automatic replication policy and a next rotation
    time:

        $ gcloud secrets create my-secret \
            --next-rotation-time="2030-01-01T15:30:00-05:00" \
            --project=PROJECT_ID

    Create a secret with an automatic replication policy and a rotation period:

        $ gcloud secrets create my-secret \
            --next-rotation-time="2030-01-01T15:30:00-05:00" \
            --rotation-period="7200s" \
            --project=PROJECT_ID

    Create a secret with delayed secret version destroy enabled:

        $ gcloud secrets create my-secret --version-destroy-ttl="86400s" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to create. This represents a Cloud resource.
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
     --data-file=PATH
        File path from which to read secret data. Set this to "-" to read the
        secret data from stdin.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Location resource - The location to create secret. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

     --regional-kms-key-name=KMS-KEY-NAME
        Regional KMS key with which to encrypt and decrypt the secret. Only
        valid for regional secrets.

     --secret-type=SECRET-TYPE
        The type of the secret. SECRET-TYPE must be one of: access-key,
        certificate, cloud-sql-db-credentials, other, other-db-credentials,
        secret-type-unspecified.

     Annotations

     --set-annotations=[KEY=VALUE,...]
        List of key-value pairs to set as Annotations. All existing Annotations
        will be removed first.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

     --topics=[TOPICS,...]
        List of Pub/Sub topics to configure on the secret.

     --version-destroy-ttl=VERSION-DESTROY-TTL
        Secret Version Time To Live (TTL) after destruction request. For secret
        with TTL>0, version destruction does not happen immediately on calling
        destroy; instead, the version goes to a disabled state and destruction
        happens after the TTL expires. See $ gcloud topic datetimes for
        information on duration formats.

     Expiration.

     At most one of these can be specified:

       --expire-time=EXPIRE-TIME
          Timestamp at which to automatically delete the secret.

       --ttl=TTL
          Duration of time (in seconds) from the running of the command until
          the secret is automatically deleted.

     Rotation.

     --next-rotation-time=NEXT_ROTATION_TIME
        Timestamp at which to send rotation notification.

     --rotation-period=ROTATION_PERIOD
        Duration of time (in seconds) between rotation notifications.

     Replication policy.

     At most one of these can be specified:

       --replication-policy-file=REPLICATION-POLICY-FILE
          JSON or YAML file to use to read the replication policy. The file
          must conform to
          https://cloud.google.com/secret-manager/docs/reference/rest/v1/projects.secrets#replication.Set
          this to "-" to read from stdin.

       Or at least one of these can be specified:

         Inline replication arguments.

         --kms-key-name=KMS-KEY-NAME
            Global KMS key with which to encrypt and decrypt the secret. Only
            valid for secrets with an automatic replication policy.

         --locations=[LOCATION,...]
            Comma-separated list of locations in which the secret should be
            replicated.

         --replication-policy=POLICY
            The type of replication policy to apply to this secret. Allowed
            values are "automatic" and "user-managed". If user-managed then
            --locations must also be provided.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets create
```

### gcloud beta secrets create

```text
NAME
    gcloud beta secrets create - create a new secret

SYNOPSIS
    gcloud beta secrets create SECRET [--data-file=PATH]
        [--labels=[KEY=VALUE,...]] [--location=LOCATION]
        [--regional-kms-key-name=KMS-KEY-NAME]
        [--set-annotations=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [--topics=[TOPICS,...]] [--version-destroy-ttl=VERSION-DESTROY-TTL]
        [--expire-time=EXPIRE-TIME | --ttl=TTL]
        [--next-rotation-time=NEXT_ROTATION_TIME
          --rotation-period=ROTATION_PERIOD]
        [--replication-policy-file=REPLICATION-POLICY-FILE
          | --kms-key-name=KMS-KEY-NAME
          --locations=[LOCATION,...] --replication-policy=POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud secrets create` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets create` | `--data-file=PATH` | FLAGS | File path from which to read secret data. |
| `gcloud secrets create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud secrets create` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets create` | `--regional-kms-key-name=KMS-KEY-NAME` | FLAGS | Regional KMS key with which to encrypt and decrypt the secret. |
| `gcloud secrets create` | `--secret-type=SECRET-TYPE` | FLAGS | The type of the secret. |
| `gcloud secrets create` | `--set-annotations=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as Annotations. |
| `gcloud secrets create` | `--tags=[KEY=VALUE,...]` | FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud secrets create` | `--topics=[TOPICS,...]` | FLAGS | List of Pub/Sub topics to configure on the secret. |
| `gcloud secrets create` | `--version-destroy-ttl=VERSION-DESTROY-TTL` | FLAGS | Secret Version Time To Live (TTL) after destruction request. |
| `gcloud secrets create` | `--expire-time=EXPIRE-TIME` | FLAGS | Timestamp at which to automatically delete the secret. |
| `gcloud secrets create` | `--ttl=TTL` | FLAGS | Duration of time (in seconds) from the running of the command until the secret is automatically deleted. |
| `gcloud secrets create` | `--next-rotation-time=NEXT_ROTATION_TIME` | FLAGS | Timestamp at which to send rotation notification. |
| `gcloud secrets create` | `--rotation-period=ROTATION_PERIOD` | FLAGS | Duration of time (in seconds) between rotation notifications. |
| `gcloud secrets create` | `--replication-policy-file=REPLICATION-POLICY-FILE` | FLAGS | JSON or YAML file to use to read the replication policy. |
| `gcloud secrets create` | `--kms-key-name=KMS-KEY-NAME` | FLAGS | Global KMS key with which to encrypt and decrypt the secret. |
| `gcloud secrets create` | `--locations=[LOCATION,...]` | FLAGS | Comma-separated list of locations in which the secret should be replicated. |
| `gcloud secrets create` | `--replication-policy=POLICY` | FLAGS | The type of replication policy to apply to this secret. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
