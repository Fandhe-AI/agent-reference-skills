---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/builds/enterprise-config
---

# gcloud builds enterprise-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha builds enterprise-config bitbucketserver create

```text
NAME
    gcloud alpha builds enterprise-config bitbucketserver create - create a
        Bitbucket Server config for use by Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config bitbucketserver create
        --admin-access-token-secret-version=ADMIN_ACCESS_TOKEN_SECRET_VERSION
        --api-key=API_KEY --host-uri=HOST_URI --name=NAME
        --read-access-token-secret-version=READ_ACCESS_TOKEN_SECRET_VERSION
        --user-name=USER_NAME
        --webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION
        [--region=REGION] [--ssl-ca-file=PATH_TO_FILE]
        [--peered-network=PEERED_NETWORK
          --peered-network-ip-range=PEERED_NETWORK_IP_RANGE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config bitbucketserver delete

```text
NAME
    gcloud alpha builds enterprise-config bitbucketserver delete - delete a
        Bitbucket Server config from Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config bitbucketserver delete CONFIG
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config bitbucketserver describe

```text
NAME
    gcloud alpha builds enterprise-config bitbucketserver describe - describe a
        Bitbucket Server config in a Google Cloud project

SYNOPSIS
    gcloud alpha builds enterprise-config bitbucketserver describe CONFIG
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config bitbucketserver list

```text
NAME
    gcloud alpha builds enterprise-config bitbucketserver list - list all
        Bitbucket Server configs in a Google Cloud project

SYNOPSIS
    gcloud alpha builds enterprise-config bitbucketserver list
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config bitbucketserver update

```text
NAME
    gcloud alpha builds enterprise-config bitbucketserver update - update a
        Bitbucket Server config for use by Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config bitbucketserver update CONFIG
        [--admin-access-token-secret-version=ADMIN_ACCESS_TOKEN_SECRET_VERSION]
        [--api-key=API_KEY] [--host-uri=HOST_URI]
        [--read-access-token-secret-version=READ_ACCESS_TOKEN_SECRET_VERSION]
        [--region=REGION] [--ssl-ca-file=PATH_TO_FILE] [--user-name=USER_NAME]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config github create

```text
NAME
    gcloud alpha builds enterprise-config github create - create a GitHub
        Enterprise Config for use by Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config github create --app-id=APP_ID
        --host-uri=HOST_URI
        ([--gcs-bucket=GCS_BUCKET --gcs-object=GCS_OBJECT
          : --generation=GENERATION]
          | [--oauth-client-id-name=OAUTH_CLIENT_ID_NAME
          --oauth-secret-name=OAUTH_SECRET_NAME
          --private-key-name=PRIVATE_KEY_NAME
          --webhook-secret-name=WEBHOOK_SECRET_NAME
          : --oauth-client-id-version-name=OAUTH_CLIENT_ID_VERSION_NAME
          --oauth-secret-version-name=OAUTH_SECRET_VERSION_NAME
          --private-key-version-name=PRIVATE_KEY_VERSION_NAME
          --webhook-secret-version-name=WEBHOOK_SECRET_VERSION_NAME])
        [--peered-network=PEERED_NETWORK] [--webhook-key=WEBHOOK_KEY]
        [--name=NAME --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config github delete

```text
NAME
    gcloud alpha builds enterprise-config github delete - delete a github
        enterprise config from Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config github delete CONFIG
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config github describe

```text
NAME
    gcloud alpha builds enterprise-config github describe - describe a github
        enterprise config used by Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config github describe CONFIG
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config github list

```text
NAME
    gcloud alpha builds enterprise-config github list - list all github
        enterprise configs in a Google Cloud project

SYNOPSIS
    gcloud alpha builds enterprise-config github list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds enterprise-config github update

```text
NAME
    gcloud alpha builds enterprise-config github update - update github
        enterprise config used by Cloud Build

SYNOPSIS
    gcloud alpha builds enterprise-config github update CONFIG
        [--app-id=APP_ID] [--host-uri=HOST_URI] [--region=REGION]
        [--webhook-key=WEBHOOK_KEY]
        [[--gcs-bucket=GCS_BUCKET --gcs-object=GCS_OBJECT
          : --generation=GENERATION]
          | [--oauth-client-id-name=OAUTH_CLIENT_ID_NAME
          --oauth-secret-name=OAUTH_SECRET_NAME
          --private-key-name=PRIVATE_KEY_NAME
          --webhook-secret-name=WEBHOOK_SECRET_NAME
          : --oauth-client-id-version-name=OAUTH_CLIENT_ID_VERSION_NAME
          --oauth-secret-version-name=OAUTH_SECRET_VERSION_NAME
          --private-key-version-name=PRIVATE_KEY_VERSION_NAME
          --webhook-secret-version-name=WEBHOOK_SECRET_VERSION_NAME]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--admin-access-token-secret-version=ADMIN_ACCESS_TOKEN_SECRET_VERSION` | REQUIRED FLAGS | Secret Manager resource containing the admin access token. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--api-key=API_KEY` | REQUIRED FLAGS | The Cloud Build API key that should be associated with this config. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--host-uri=HOST_URI` | REQUIRED FLAGS | The host uri of the Bitbucket Server instance. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--name=NAME` | REQUIRED FLAGS | The config name of the Bitbucket Server connection. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--read-access-token-secret-version=READ_ACCESS_TOKEN_SECRET_VERSION` | REQUIRED FLAGS | Secret Manager resource containing the read access token. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--user-name=USER_NAME` | REQUIRED FLAGS | The Bitbucket Server user name that should be associated with this config. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION` | REQUIRED FLAGS | Secret Manager resource containing the webhook secret. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--region=REGION` | OPTIONAL FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--ssl-ca-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local file that contains SSL certificate to use for requests to Bitbucket Server. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--peered-network=PEERED_NETWORK` | OPTIONAL FLAGS | VPC network that should be used when making calls to the Bitbucket Server instance. |
| `gcloud alpha builds enterprise-config bitbucketserver create` | `--peered-network-ip-range=PEERED_NETWORK_IP_RANGE` | OPTIONAL FLAGS | IP range within the peered network. |
| `gcloud alpha builds enterprise-config bitbucketserver delete` | `CONFIG` | POSITIONAL ARGUMENTS | The id of the Bitbucket Server Config |
| `gcloud alpha builds enterprise-config bitbucketserver delete` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config bitbucketserver describe` | `CONFIG` | POSITIONAL ARGUMENTS | The id of the Bitbucket Server Config |
| `gcloud alpha builds enterprise-config bitbucketserver describe` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha builds enterprise-config bitbucketserver list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `CONFIG` | POSITIONAL ARGUMENTS | The unique identifier of the Bitbucket Server Config to be updated. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--admin-access-token-secret-version=ADMIN_ACCESS_TOKEN_SECRET_VERSION` | FLAGS | Secret Manager resource containing the admin access token. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--api-key=API_KEY` | FLAGS | The Cloud Build API key that should be associated with this config. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--host-uri=HOST_URI` | FLAGS | The host uri of the Bitbucket Server instance. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--read-access-token-secret-version=READ_ACCESS_TOKEN_SECRET_VERSION` | FLAGS | Secret Manager resource containing the read access token. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--ssl-ca-file=PATH_TO_FILE` | FLAGS | Path to a local file that contains SSL certificate to use for requests to Bitbucket Server. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--user-name=USER_NAME` | FLAGS | The Bitbucket Server user name that should be associated with this config. |
| `gcloud alpha builds enterprise-config bitbucketserver update` | `--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION` | FLAGS | Secret Manager resource containing the webhook secret. |
| `gcloud alpha builds enterprise-config github create` | `--app-id=APP_ID` | REQUIRED FLAGS | The app id of the GitHub app that should be associated with this config. |
| `gcloud alpha builds enterprise-config github create` | `--host-uri=HOST_URI` | REQUIRED FLAGS | The host uri of the GitHub Enterprise Server. |
| `gcloud alpha builds enterprise-config github create` | `--gcs-bucket=GCS_BUCKET` | REQUIRED FLAGS | The Cloud Storage bucket containing the credential payload. |
| `gcloud alpha builds enterprise-config github create` | `--gcs-object=GCS_OBJECT` | REQUIRED FLAGS | The Cloud Storage object containing the credential payload. |
| `gcloud alpha builds enterprise-config github create` | `--generation=GENERATION` | REQUIRED FLAGS | The object generation to read the credential payload from. |
| `gcloud alpha builds enterprise-config github create` | `--oauth-client-id-name=OAUTH_CLIENT_ID_NAME` | REQUIRED FLAGS | Secret Manager resource containing the oauth client id. |
| `gcloud alpha builds enterprise-config github create` | `--oauth-secret-name=OAUTH_SECRET_NAME` | REQUIRED FLAGS | Secret Manager resource containing the oauth secret. |
| `gcloud alpha builds enterprise-config github create` | `--private-key-name=PRIVATE_KEY_NAME` | REQUIRED FLAGS | Secret Manager resource containing the private key. |
| `gcloud alpha builds enterprise-config github create` | `--webhook-secret-name=WEBHOOK_SECRET_NAME` | REQUIRED FLAGS | Secret Manager resource containing the webhook key. |
| `gcloud alpha builds enterprise-config github create` | `--oauth-client-id-version-name=OAUTH_CLIENT_ID_VERSION_NAME` | REQUIRED FLAGS | Secret Manager SecretVersion resource containing the oauth client id. |
| `gcloud alpha builds enterprise-config github create` | `--oauth-secret-version-name=OAUTH_SECRET_VERSION_NAME` | REQUIRED FLAGS | Secret Manager SecretVersion resource containing the oauth secret. |
| `gcloud alpha builds enterprise-config github create` | `--private-key-version-name=PRIVATE_KEY_VERSION_NAME` | REQUIRED FLAGS | Secret Manager SecretVersion resource containing the private key. |
| `gcloud alpha builds enterprise-config github create` | `--webhook-secret-version-name=WEBHOOK_SECRET_VERSION_NAME` | REQUIRED FLAGS | Secret Manager SecretVersion resource containing the webhook key. |
| `gcloud alpha builds enterprise-config github create` | `--peered-network=PEERED_NETWORK` | OPTIONAL FLAGS | VPC network that should be used when making calls to the GitHub Enterprise Server. |
| `gcloud alpha builds enterprise-config github create` | `--webhook-key=WEBHOOK_KEY` | OPTIONAL FLAGS | The unique identifier that Cloud Build expects to be set as the value for the query field webhook\_key on incoming webhook requests. |
| `gcloud alpha builds enterprise-config github create` | `--name=NAME` | OPTIONAL FLAGS | The name of the GitHub Enterprise config. |
| `gcloud alpha builds enterprise-config github create` | `--region=REGION` | OPTIONAL FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config github delete` | `CONFIG` | POSITIONAL ARGUMENTS | The id of the GitHub Enterprise Config |
| `gcloud alpha builds enterprise-config github delete` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config github describe` | `CONFIG` | POSITIONAL ARGUMENTS | The id of the GitHub Enterprise Config |
| `gcloud alpha builds enterprise-config github describe` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config github list` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config github list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha builds enterprise-config github list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha builds enterprise-config github list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha builds enterprise-config github list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha builds enterprise-config github list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha builds enterprise-config github update` | `CONFIG` | POSITIONAL ARGUMENTS | The unique identifier of the GitHub Enterprise Config to be updated. |
| `gcloud alpha builds enterprise-config github update` | `--app-id=APP_ID` | FLAGS | The app id of the GitHub app that should be associated with this config. |
| `gcloud alpha builds enterprise-config github update` | `--host-uri=HOST_URI` | FLAGS | The host uri of the GitHub Enterprise Server. |
| `gcloud alpha builds enterprise-config github update` | `--region=REGION` | FLAGS | The region of the Cloud Build Service to use. |
| `gcloud alpha builds enterprise-config github update` | `--webhook-key=WEBHOOK_KEY` | FLAGS | The unique identifier that Cloud Build expects to be set as the value for the query field webhook\_key on incoming webhook requests. |
| `gcloud alpha builds enterprise-config github update` | `--gcs-bucket=GCS_BUCKET` | FLAGS | The Cloud Storage bucket containing the credential payload. |
| `gcloud alpha builds enterprise-config github update` | `--gcs-object=GCS_OBJECT` | FLAGS | The Cloud Storage object containing the credential payload. |
| `gcloud alpha builds enterprise-config github update` | `--generation=GENERATION` | FLAGS | The object generation to read the credential payload from. |
| `gcloud alpha builds enterprise-config github update` | `--oauth-client-id-name=OAUTH_CLIENT_ID_NAME` | FLAGS | Secret Manager resource containing the oauth client id. |
| `gcloud alpha builds enterprise-config github update` | `--oauth-secret-name=OAUTH_SECRET_NAME` | FLAGS | Secret Manager resource containing the oauth secret. |
| `gcloud alpha builds enterprise-config github update` | `--private-key-name=PRIVATE_KEY_NAME` | FLAGS | Secret Manager resource containing the private key. |
| `gcloud alpha builds enterprise-config github update` | `--webhook-secret-name=WEBHOOK_SECRET_NAME` | FLAGS | Secret Manager resource containing the webhook key. |
| `gcloud alpha builds enterprise-config github update` | `--oauth-client-id-version-name=OAUTH_CLIENT_ID_VERSION_NAME` | FLAGS | Secret Manager SecretVersion resource containing the oauth client id. |
| `gcloud alpha builds enterprise-config github update` | `--oauth-secret-version-name=OAUTH_SECRET_VERSION_NAME` | FLAGS | Secret Manager SecretVersion resource containing the oauth secret. |
| `gcloud alpha builds enterprise-config github update` | `--private-key-version-name=PRIVATE_KEY_VERSION_NAME` | FLAGS | Secret Manager SecretVersion resource containing the private key. |
| `gcloud alpha builds enterprise-config github update` | `--webhook-secret-version-name=WEBHOOK_SECRET_VERSION_NAME` | FLAGS | Secret Manager SecretVersion resource containing the webhook key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The help of `gcloud alpha builds enterprise-config bitbucketserver create` / `delete` / `describe` / `list` / `update` and `github create` / `delete` / `describe` / `list` / `update` has no EXAMPLES in any release track on this page, and this page adds none: follow the SYNOPSIS above. Before running a command that changes resources or sends a request, check the target with the `describe` command of the same group, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/builds/enterprise-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
