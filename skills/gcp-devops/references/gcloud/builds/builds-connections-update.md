---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/connections/update
---

# gcloud builds connections update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds connections update bitbucket-cloud

Adapted (not in the official docs): in this help text, the `bitbucket-cloud` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds connections update bitbucket-cloud - update a Cloud Build
        Connection of type Bitbucket Cloud

SYNOPSIS
    gcloud builds connections update bitbucket-cloud
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [--workspace=WORKSPACE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Build Connection of type Bitbucket Cloud.

EXAMPLES
    To update the workspace, provide the connection name and the workspace
    name:

        $ gcloud builds connections update bitbucket-cloud CONNECTION_ID \
            --region=us-west1 --workspace=my-workspace \
            --project=PROJECT_ID

    To update the authorization token, provide the connection name and the new
    authorization token        secret version.

        $ gcloud builds connections update bitbucket-cloud CONNECTION_ID \
            --region=us-west1 \
            --authorizer-token-secret-version=projects/PROJECT_ID/secrets/admin-pat/versions/1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Connection to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Google Cloud region.

          To set the region attribute:
          + provide the argument connection on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the repository_read,repository_admin,
        pullrequest_read, webhook access token. It can be a repository, project
        or workspace access token.

     --read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the repository_read access token. It can be a
        repository, project or workspace access token.

     --webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION
        Secret containing the webhook secret string for validating webhook
        events sent by Bitbucket Cloud.

     --workspace=WORKSPACE
        Workspace of the Bitbucket Cloud instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbuild/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/cloud-build/docs/

NOTES
    These variants are also available:

        $ gcloud alpha builds connections update bitbucket-cloud

        $ gcloud beta builds connections update bitbucket-cloud
```

### gcloud builds connections update bitbucket-data-center

Adapted (not in the official docs): in this help text, the `bitbucket-data-center` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds connections update bitbucket-data-center - update a Cloud
        Build Connection of type Bitbucket Data Center

SYNOPSIS
    gcloud builds connections update bitbucket-data-center
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Build Connection of type Bitbucket Data Center.

EXAMPLES
    To update the ssl_ca, provide the connection name and the ssl_ca file:

        $ gcloud builds connections update bitbucket-data-center \
            CONNECTION_ID --region=us-west1 --ssl-ca-file=mycertificate.crt \
            --project=PROJECT_ID

    To update the authorization token, provide the connection name and the new
    authorization token secret version name.

        $ gcloud builds connections update bitbucket-data-center \
            CONNECTION_ID --region=us-west1 \
            --authorizer-token-secret-version=projects/PROJECT_ID/secrets/admin-pat/versions/1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Connection to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Google Cloud region.

          To set the region attribute:
          + provide the argument connection on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the REPO_ADMIN personal access token.

     --host-uri=HOST_URI
        URI of the Bitbucket Data Center instance.

     --read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the REPO_READ personal access token.

     --service-directory-service=SERVICE_DIRECTORY_SERVICE
        Service Directory service resource to use for accessing the Bitbucket
        Data Center. Necessary only if the server has no public access from the
        internet.

     --ssl-ca-file=SSL_CA_FILE
        File containing the SSL_CA to be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbuild/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/cloud-build/docs/

NOTES
    These variants are also available:

        $ gcloud alpha builds connections update bitbucket-data-center

        $ gcloud beta builds connections update bitbucket-data-center
```

### gcloud builds connections update github

Adapted (not in the official docs): in this help text, the `github` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APP_INSTALLATION_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds connections update github - update a Cloud Build Connection
        of type GitHub

SYNOPSIS
    gcloud builds connections update github (CONNECTION : --region=REGION)
        [--app-installation-id=APP_INSTALLATION_ID] [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Build Connection of type GitHub (for github.com).

EXAMPLES
    To update the authorizer token, provide the connection name and the
    authorizer token secret:

        $ gcloud builds connections update github myconn \
            --region=us-central1 \
            --authorizer-token-secret-version=projects/PROJECT_ID/secrets/mytoken/versions/1 \
            --project=PROJECT_ID

    To update the installation id, provide the connection name and the
    installation id of the Cloud Build GitHub app.

        $ gcloud builds connections update github myconn \
            --region=us-central1 --app-installation-id=APP_INSTALLATION_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Connection to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Google Cloud region.

          To set the region attribute:
          + provide the argument connection on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --app-installation-id=APP_INSTALLATION_ID
        Installation ID of the Cloud Build GitHub App.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the authorizer user's token.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbuild/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/cloud-build/docs/

NOTES
    These variants are also available:

        $ gcloud alpha builds connections update github

        $ gcloud beta builds connections update github
```

### gcloud builds connections update github-enterprise

Adapted (not in the official docs): in this help text, the `github-enterprise` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APP_INSTALLATION_ID`, `CONNECTION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds connections update github-enterprise - update a Cloud Build
        Connection of type GitHub Enterprise

SYNOPSIS
    gcloud builds connections update github-enterprise
        (CONNECTION : --region=REGION) [--app-id=APP_ID]
        [--app-installation-id=APP_INSTALLATION_ID] [--app-slug=APP_SLUG]
        [--async] [--host-uri=HOST_URI]
        [--private-key-secret-version=PRIVATE_KEY_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Build Connection of type GitHub Enterprise.

EXAMPLES
    To update the ssl_ca, provide the connection name and the ssl_ca file:

        $ gcloud builds connections update github-enterprise CONNECTION_ID \
            --region=us-west1 --ssl-ca-file=mycertificate.crt \
            --project=PROJECT_ID

    To update the installation id, provide the connection name and the
    installation id of the Cloud Build GitHub app.

        $ gcloud builds connections update github-enterprise CONNECTION_ID \
            --region=us-west1 --app-installation-id=APP_INSTALLATION_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Connection to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Google Cloud region.

          To set the region attribute:
          + provide the argument connection on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --app-id=APP_ID
        App ID of the GitHub App in the GitHub Enterprise server.

     --app-installation-id=APP_INSTALLATION_ID
        Installation ID of the Cloud Build GitHub App.

     --app-slug=APP_SLUG
        App slug (url-friendly name) of the GitHub App. When seeing the
        configuration page of the App (e.g. in
        https://my-ghe-server.net/settings/apps/my-app), the app-slug is the
        last component of the URL path ("my-app" in that example).

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --host-uri=HOST_URI
        URI of the GitHub Enterprise server.

     --private-key-secret-version=PRIVATE_KEY_SECRET_VERSION
        Secret containing the private key of the GitHub App.

     --service-directory-service=SERVICE_DIRECTORY_SERVICE
        Service Directory service resource to use for accessing the GitHub
        Enterprise Server. Necessary only if the server has no public access
        from the internet.

     --ssl-ca-file=SSL_CA_FILE
        File containing the SSL_CA to be used.

     --webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION
        Secret containing the webhook secret string for validating webhook
        events generated by the GitHub App.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbuild/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/cloud-build/docs/

NOTES
    These variants are also available:

        $ gcloud alpha builds connections update github-enterprise

        $ gcloud beta builds connections update github-enterprise
```

### gcloud builds connections update gitlab

Adapted (not in the official docs): in this help text, the `gitlab` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds connections update gitlab - update a Cloud Build Connection
        of type gitlab.com or GitLab Enterprise

SYNOPSIS
    gcloud builds connections update gitlab (CONNECTION : --region=REGION)
        [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Build Connection of type gitlab.com or GitLab Enterprise.

EXAMPLES
    To update the ssl_ca, provide the connection name and the ssl_ca file:

        $ gcloud builds connections update gitlab CONNECTION_ID \
            --region=us-west1 --ssl-ca-file=mycertificate.crt \
            --project=PROJECT_ID

    To update the authorization token, provide the connection name and the new
    authorization token        secret version.

        $ gcloud builds connections update gitlab CONNECTION_ID \
            --region=us-west1 \
            --authorizer-token-secret-version=projects/PROJECT_ID/secrets/api-pat/versions/1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Connection to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Google Cloud region.

          To set the region attribute:
          + provide the argument connection on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the api personal access token.

     --host-uri=HOST_URI
        URI of the GitLab instance.

     --read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION
        Secret containing the read_repository personal access token. Required
        for GitLab Enterprise versions older than 13.10.

     --service-directory-service=SERVICE_DIRECTORY_SERVICE
        Service Directory service resource to use for accessing the GitLab
        Enterprise Server. Necessary only if the server has no public access
        from the internet.

     --ssl-ca-file=SSL_CA_FILE
        File containing the SSL_CA to be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbuild/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/cloud-build/docs/

NOTES
    These variants are also available:

        $ gcloud alpha builds connections update gitlab

        $ gcloud beta builds connections update gitlab
```

### gcloud beta builds connections update bitbucket-cloud

```text
NAME
    gcloud beta builds connections update bitbucket-cloud - update a Cloud
        Build Connection of type Bitbucket Cloud

SYNOPSIS
    gcloud beta builds connections update bitbucket-cloud
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [--workspace=WORKSPACE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds connections update bitbucket-data-center

```text
NAME
    gcloud beta builds connections update bitbucket-data-center - update a
        Cloud Build Connection of type Bitbucket Data Center

SYNOPSIS
    gcloud beta builds connections update bitbucket-data-center
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds connections update github

```text
NAME
    gcloud beta builds connections update github - update a Cloud Build
        Connection of type GitHub

SYNOPSIS
    gcloud beta builds connections update github (CONNECTION : --region=REGION)
        [--app-installation-id=APP_INSTALLATION_ID] [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds connections update github-enterprise

```text
NAME
    gcloud beta builds connections update github-enterprise - update a Cloud
        Build Connection of type GitHub Enterprise

SYNOPSIS
    gcloud beta builds connections update github-enterprise
        (CONNECTION : --region=REGION) [--app-id=APP_ID]
        [--app-installation-id=APP_INSTALLATION_ID] [--app-slug=APP_SLUG]
        [--async] [--host-uri=HOST_URI]
        [--private-key-secret-version=PRIVATE_KEY_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds connections update gitlab

```text
NAME
    gcloud beta builds connections update gitlab - update a Cloud Build
        Connection of type gitlab.com or GitLab Enterprise

SYNOPSIS
    gcloud beta builds connections update gitlab (CONNECTION : --region=REGION)
        [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds connections update bitbucket-cloud

```text
NAME
    gcloud alpha builds connections update bitbucket-cloud - update a Cloud
        Build Connection of type Bitbucket Cloud

SYNOPSIS
    gcloud alpha builds connections update bitbucket-cloud
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--[no-]disabled]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [--workspace=WORKSPACE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds connections update bitbucket-data-center

```text
NAME
    gcloud alpha builds connections update bitbucket-data-center - update a
        Cloud Build Connection of type Bitbucket Data Center

SYNOPSIS
    gcloud alpha builds connections update bitbucket-data-center
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--[no-]disabled] [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds connections update github

```text
NAME
    gcloud alpha builds connections update github - update a Cloud Build
        Connection of type GitHub

SYNOPSIS
    gcloud alpha builds connections update github
        (CONNECTION : --region=REGION)
        [--app-installation-id=APP_INSTALLATION_ID] [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--[no-]disabled] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds connections update github-enterprise

```text
NAME
    gcloud alpha builds connections update github-enterprise - update a Cloud
        Build Connection of type GitHub Enterprise

SYNOPSIS
    gcloud alpha builds connections update github-enterprise
        (CONNECTION : --region=REGION) [--app-id=APP_ID]
        [--app-installation-id=APP_INSTALLATION_ID] [--app-slug=APP_SLUG]
        [--async] [--[no-]disabled] [--host-uri=HOST_URI]
        [--private-key-secret-version=PRIVATE_KEY_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE]
        [--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds connections update gitlab

```text
NAME
    gcloud alpha builds connections update gitlab - update a Cloud Build
        Connection of type gitlab.com or GitLab Enterprise

SYNOPSIS
    gcloud alpha builds connections update gitlab
        (CONNECTION : --region=REGION) [--async]
        [--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION]
        [--[no-]disabled] [--host-uri=HOST_URI]
        [--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION]
        [--service-directory-service=SERVICE_DIRECTORY_SERVICE]
        [--ssl-ca-file=SSL_CA_FILE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds connections update bitbucket-cloud` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud builds connections update bitbucket-cloud` | `--region=REGION` | POSITIONAL ARGUMENTS | The Google Cloud region. |
| `gcloud builds connections update bitbucket-cloud` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud builds connections update bitbucket-cloud` | `--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the repository\_read,repository\_admin, pullrequest\_read, webhook access token. |
| `gcloud builds connections update bitbucket-cloud` | `--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the repository\_read access token. |
| `gcloud builds connections update bitbucket-cloud` | `--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION` | FLAGS | Secret containing the webhook secret string for validating webhook events sent by Bitbucket Cloud. |
| `gcloud builds connections update bitbucket-cloud` | `--workspace=WORKSPACE` | FLAGS | Workspace of the Bitbucket Cloud instance. |
| `gcloud builds connections update bitbucket-data-center` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud builds connections update bitbucket-data-center` | `--region=REGION` | POSITIONAL ARGUMENTS | The Google Cloud region. |
| `gcloud builds connections update bitbucket-data-center` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud builds connections update bitbucket-data-center` | `--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the REPO\_ADMIN personal access token. |
| `gcloud builds connections update bitbucket-data-center` | `--host-uri=HOST_URI` | FLAGS | URI of the Bitbucket Data Center instance. |
| `gcloud builds connections update bitbucket-data-center` | `--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the REPO\_READ personal access token. |
| `gcloud builds connections update bitbucket-data-center` | `--service-directory-service=SERVICE_DIRECTORY_SERVICE` | FLAGS | Service Directory service resource to use for accessing the Bitbucket Data Center. |
| `gcloud builds connections update bitbucket-data-center` | `--ssl-ca-file=SSL_CA_FILE` | FLAGS | File containing the SSL\_CA to be used. |
| `gcloud builds connections update github` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud builds connections update github` | `--region=REGION` | POSITIONAL ARGUMENTS | The Google Cloud region. |
| `gcloud builds connections update github` | `--app-installation-id=APP_INSTALLATION_ID` | FLAGS | Installation ID of the Cloud Build GitHub App. |
| `gcloud builds connections update github` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud builds connections update github` | `--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the authorizer user's token. |
| `gcloud builds connections update github-enterprise` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud builds connections update github-enterprise` | `--region=REGION` | POSITIONAL ARGUMENTS | The Google Cloud region. |
| `gcloud builds connections update github-enterprise` | `--app-id=APP_ID` | FLAGS | App ID of the GitHub App in the GitHub Enterprise server. |
| `gcloud builds connections update github-enterprise` | `--app-installation-id=APP_INSTALLATION_ID` | FLAGS | Installation ID of the Cloud Build GitHub App. |
| `gcloud builds connections update github-enterprise` | `--app-slug=APP_SLUG` | FLAGS | App slug (url-friendly name) of the GitHub App. |
| `gcloud builds connections update github-enterprise` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud builds connections update github-enterprise` | `--host-uri=HOST_URI` | FLAGS | URI of the GitHub Enterprise server. |
| `gcloud builds connections update github-enterprise` | `--private-key-secret-version=PRIVATE_KEY_SECRET_VERSION` | FLAGS | Secret containing the private key of the GitHub App. |
| `gcloud builds connections update github-enterprise` | `--service-directory-service=SERVICE_DIRECTORY_SERVICE` | FLAGS | Service Directory service resource to use for accessing the GitHub Enterprise Server. |
| `gcloud builds connections update github-enterprise` | `--ssl-ca-file=SSL_CA_FILE` | FLAGS | File containing the SSL\_CA to be used. |
| `gcloud builds connections update github-enterprise` | `--webhook-secret-secret-version=WEBHOOK_SECRET_SECRET_VERSION` | FLAGS | Secret containing the webhook secret string for validating webhook events generated by the GitHub App. |
| `gcloud builds connections update gitlab` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud builds connections update gitlab` | `--region=REGION` | POSITIONAL ARGUMENTS | The Google Cloud region. |
| `gcloud builds connections update gitlab` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud builds connections update gitlab` | `--authorizer-token-secret-version=AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the api personal access token. |
| `gcloud builds connections update gitlab` | `--host-uri=HOST_URI` | FLAGS | URI of the GitLab instance. |
| `gcloud builds connections update gitlab` | `--read-authorizer-token-secret-version=READ_AUTHORIZER_TOKEN_SECRET_VERSION` | FLAGS | Secret containing the read\_repository personal access token. |
| `gcloud builds connections update gitlab` | `--service-directory-service=SERVICE_DIRECTORY_SERVICE` | FLAGS | Service Directory service resource to use for accessing the GitLab Enterprise Server. |
| `gcloud builds connections update gitlab` | `--ssl-ca-file=SSL_CA_FILE` | FLAGS | File containing the SSL\_CA to be used. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `bitbucket-cloud` / `bitbucket-data-center` / `github` / `github-enterprise` / `gitlab` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APP_INSTALLATION_ID`, `CONNECTION_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/connections/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
