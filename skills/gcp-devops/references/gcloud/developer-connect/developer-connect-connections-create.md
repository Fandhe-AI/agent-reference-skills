---
source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/connections/create
---

# gcloud developer-connect connections create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud developer-connect connections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BITBUCKET_CLOUD_CONFIG_WORKSPACE_ID`, `GITHUB_CONFIG_APP_INSTALLATION_ID`, `GITHUB_ENTERPRISE_CONFIG_APP_ID`, `SECRET_ID`, `SECRET_ID_1`, `SECRET_ID_2`, `SECRET_ID_3`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect connections create - create a connection resource

SYNOPSIS
    gcloud developer-connect connections create CONNECTION
        [--annotations=[ANNOTATIONS,...]] [--async] [--disabled] [--etag=ETAG]
        [--git-proxy-config-enabled] [--labels=[LABELS,...]]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--validate-only]
        [(--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING)]
        [--secure-source-manager-instance-config=SECURE_SOURCE_MANAGER_INSTANCE_CONFIG | --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-webhook-secret-version=BITBUCKET_CLOUD_CONFIG_WEBHOOK_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE | [--bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-webhook-secret-version=BITBUCKET_DATA_CENTER_CONFIG_WEBHOOK_SECRET_VERSION : --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE] | [--github-config-app=GITHUB_CONFIG_APP : --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION] | [--github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI : --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-organization=GITHUB_ENTERPRISE_CONFIG_ORGANIZATION --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION] | --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-webhook-secret-version=GITLAB_CONFIG_WEBHOOK_SECRET_VERSION | [--gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-webhook-secret-version=GITLAB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION : --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE] | [--http-config-host-uri=HTTP_CONFIG_HOST_URI : --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | [--http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME : --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a connection resource.

EXAMPLES
    To create a GitHub connection named my-connection in us-central1 run:

        $ gcloud developer-connect connections create my-connection \
            --github-config-app=developer-connect \
            --github-config-authorizer-credential-oauth-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID/versions/1 \
            --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --location=us-central1 \
            --project=PROJECT_ID

    To create a GitHub Enterprise connection named my-connection in us-central1
    run:

        $ gcloud developer-connect connections create my-connection \
            --github-enterprise-config-host-uri=https://ghe.mycompany.com \
            --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --location=us-central1 \
            --project=PROJECT_ID

    To create a GitLab connection named my-connection in us-central1 run:

        $ gcloud developer-connect connections create my-connection \
            --gitlab-config-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_1/versions/1 \
            --gitlab-config-read-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_2/versions/1 \
            --gitlab-config-webhook-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_3/versions/1 --location=us-central1 \
            --project=PROJECT_ID

    To create a GitLab Enterprise connection named my-connection in us-central1
    run:

        $ gcloud developer-connect connections create my-connection \
            --gitlab-enterprise-config-host-uri=https://gitlab.mycompany.com \
            --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_1/versions/1 \
            --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_2/versions/1 \
            --gitlab-enterprise-config-webhook-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_3/versions/1 \
            --location=us-central1 \
            --project=PROJECT_ID

    To create a Bitbucket Data Center connection named my-connection in
    us-central1 run:

        $ gcloud developer-connect connections create my-connection \
            --bitbucket-data-center-config-host-uri=https://bitbucket.mycompany.com \
            --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_1/versions/1 \
            --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_2/versions/1 \
            --bitbucket-data-center-config-webhook-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_3/versions/1 \
            --location=us-central1 \
            --project=PROJECT_ID

    To create a Bitbucket Cloud connection named my-connection in us-central1
    run:

        $ gcloud developer-connect connections create my-connection \
            --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE_ID \
            --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_1/versions/1 \
            --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_2/versions/1 \
            --bitbucket-cloud-config-webhook-secret-version=projects/PROJECT_ID/secrets/SECRET_ID_3/versions/1 \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection resource - Identifier. The resource name of the connection, in
     the format
     projects/{project}/locations/{location}/connections/{connection_id}. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument connection on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       CONNECTION
          ID of the connection or fully qualified identifier for the
          connection.

          To set the connection attribute:
          + provide the argument connection on the command line.

FLAGS
     --annotations=[ANNOTATIONS,...]
        Allows clients to store small amounts of arbitrary data.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

        Shorthand Example:

            --annotations=string=string

        JSON Example:

            --annotations='{"string": "string"}'

        File Example:

            --annotations=path_to_file.(yaml|json)

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --disabled
        If disabled is set to true, functionality is disabled for this
        connection. Repository based API methods and webhooks processing for
        repositories in this connection will be disabled.

     --etag=ETAG
        This checksum is computed by the server based on the value of other
        fields, and may be sent on update and delete requests to ensure the
        client has an up-to-date value before proceeding.

     The git proxy configuration.

     --git-proxy-config-enabled
        Setting this to true allows the git proxy to be used for performing git
        operations on the repositories linked in the connection.

     --labels=[LABELS,...]
        Labels as key value pairs.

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

     --location=LOCATION
        For resources [connection,
        bitbucket-cloud-config-authorizer-credential-user-token-secret-version,
        bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-cloud-config-webhook-secret-version,
        bitbucket-data-center-config-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-service-directory,
        bitbucket-data-center-config-webhook-secret-version,
        crypto-key-config-reference,
        github-config-authorizer-credential-oauth-token-secret-version,
        github-enterprise-config-private-key-secret-version,
        github-enterprise-config-service-directory,
        github-enterprise-config-webhook-secret-version,
        gitlab-config-authorizer-credential-user-token-secret-version,
        gitlab-config-read-authorizer-credential-user-token-secret-version,
        gitlab-config-webhook-secret-version,
        gitlab-enterprise-config-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-service-directory,
        gitlab-enterprise-config-webhook-secret-version,
        http-config-basic-authentication-password-secret-version,
        http-config-bearer-token-authentication-secret-version,
        http-config-service-directory, secure-source-manager-instance-config],
        provides fallback value for resource location attribute. When the
        resource's full URI path is not provided, location will fallback to
        this flag value.

     --namespace=NAMESPACE
        For resources [bitbucket-data-center-config-service-directory,
        github-enterprise-config-service-directory,
        gitlab-enterprise-config-service-directory,
        http-config-service-directory], provides fallback value for resource
        namespace attribute. When the resource's full URI path is not provided,
        namespace will fallback to this flag value.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --secret=SECRET
        For resources
        [bitbucket-cloud-config-authorizer-credential-user-token-secret-version,
        bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-cloud-config-webhook-secret-version,
        bitbucket-data-center-config-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-webhook-secret-version,
        github-config-authorizer-credential-oauth-token-secret-version,
        github-enterprise-config-private-key-secret-version,
        github-enterprise-config-webhook-secret-version,
        gitlab-config-authorizer-credential-user-token-secret-version,
        gitlab-config-read-authorizer-credential-user-token-secret-version,
        gitlab-config-webhook-secret-version,
        gitlab-enterprise-config-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-webhook-secret-version,
        http-config-basic-authentication-password-secret-version,
        http-config-bearer-token-authentication-secret-version], provides
        fallback value for resource secret attribute. When the resource's full
        URI path is not provided, secret will fallback to this flag value.

     --validate-only
        If set, validate the request, but do not actually post it.

     The crypto key configuration. This field is used by the Customer-managed
     encryption keys (CMEK) feature.

     CryptoKey resource - The name of the key which is used to encrypt/decrypt
     customer data. For key in Cloud KMS, the key should be in the format of
     projects/*/locations/*/keyRings/*/cryptoKeys/*. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --crypto-key-config-reference on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --crypto-key-config-reference on the command
        line with a fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       --crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          ID of the cryptoKey or fully qualified identifier for the cryptoKey.

          To set the crypto-key attribute:
          + provide the argument --crypto-key-config-reference on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --key-ring=KEY_RING
          The keyRing id of the cryptoKey resource.

          To set the key-ring attribute:
          + provide the argument --crypto-key-config-reference on the command
            line with a fully specified name;
          + provide the argument --key-ring on the command line.

     Arguments for the connection config.

     At most one of these can be specified:

       Configuration for connections to Secure Source Manager instance

       Instance resource - Secure Source Manager instance resource, formatted
       as projects/*/locations/*/instances/* This represents a Cloud resource.
       (NOTE) Some attributes are not given arguments in this group but can be
       set in other ways.

       To set the project attribute:
        + provide the argument --secure-source-manager-instance-config on the
          command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --secure-source-manager-instance-config on the
          command line with a fully specified name;
        + provide the argument --location on the command line.

       This must be specified.

         --secure-source-manager-instance-config=SECURE_SOURCE_MANAGER_INSTANCE_CONFIG
            ID of the instance or fully qualified identifier for the instance.

            To set the instance attribute:
            - provide the argument --secure-source-manager-instance-config on
              the command line.

       Configuration for connections to an instance of Bitbucket Cloud.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
                on the command line.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
                on the command line.

       SecretVersion resource - SecretManager resource containing the webhook
       secret used to verify webhook events, formatted as
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This is used to validate and create
       webhooks. This represents a Cloud resource. (NOTE) Some attributes are
       not given arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-cloud-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-cloud-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-cloud-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       This must be specified.

         --bitbucket-cloud-config-webhook-secret-version=BITBUCKET_CLOUD_CONFIG_WEBHOOK_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --bitbucket-cloud-config-webhook-secret-version on the command
              line.

       --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE
          The Bitbucket Cloud Workspace ID to be connected to Google Cloud
          Platform.

       Configuration for connections to an instance of Bitbucket Data Center.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
                on the command line.

       --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI
          The URI of the Bitbucket Data Center host this connection is for.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
                on the command line.

       SecretVersion resource - SecretManager resource containing the webhook
       secret used to verify webhook events, formatted as
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This is used to validate webhooks. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-data-center-config-webhook-secret-version on the command
          line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-data-center-config-webhook-secret-version on the command
          line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-data-center-config-webhook-secret-version on the command
          line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       This must be specified.

         --bitbucket-data-center-config-webhook-secret-version=BITBUCKET_DATA_CENTER_CONFIG_WEBHOOK_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --bitbucket-data-center-config-webhook-secret-version on the
              command line.

       ServiceDirectoryConfig represents Service Directory configuration for a
       connection.

       Service resource - The Service Directory service name. Format:
       projects/{project}/locations/{location}/namespaces/{namespace}/services/{service}.
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-data-center-config-service-directory on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-data-center-config-service-directory on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

       To set the namespace attribute:
        + provide the argument
          --bitbucket-data-center-config-service-directory on the command line
          with a fully specified name;
        + provide the argument --namespace on the command line.

       This must be specified.

         --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY
            ID of the service or fully qualified identifier for the service.

            To set the service attribute:
            - provide the argument
              --bitbucket-data-center-config-service-directory on the command
              line.

       --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE
          SSL certificate authority to trust when making requests to Bitbucket
          Data Center.

       Configuration for connections to github.com.

       --github-config-app=GITHUB_CONFIG_APP
          The GitHub Application that was installed to the GitHub user or
          organization. GITHUB_CONFIG_APP must be one of:

           dataform
              The Dataform GitHub Application.
           developer-connect
              The Developer Connect GitHub Application.
           firebase
              The Firebase GitHub Application.
           gemini-code-assist
              The Gemini Code Assist Application.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID
          GitHub App installation id.

       Represents an OAuth token of the account that authorized the Connection,
       and associated metadata.

       SecretVersion resource - A SecretManager resource containing the OAuth
       token that authorizes the connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --github-config-authorizer-credential-oauth-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --github-config-authorizer-credential-oauth-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --github-config-authorizer-credential-oauth-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       This must be specified.

         --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --github-config-authorizer-credential-oauth-token-secret-version
              on the command line.

       Configuration for connections to an instance of GitHub Enterprise.

       --github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI
          The URI of the GitHub Enterprise host this connection is for.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID
          ID of the GitHub App created from the manifest.

       --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID
          ID of the installation of the GitHub App.

       --github-enterprise-config-organization=GITHUB_ENTERPRISE_CONFIG_ORGANIZATION
          GitHub Enterprise organization in which the GitHub App is created.

       SecretVersion resource - SecretManager resource containing the private
       key of the GitHub App, formatted as projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --github-enterprise-config-private-key-secret-version on the command
          line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --github-enterprise-config-private-key-secret-version on the command
          line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --github-enterprise-config-private-key-secret-version on the command
          line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --github-enterprise-config-private-key-secret-version on the
            command line.

       ServiceDirectoryConfig represents Service Directory configuration for a
       connection.

       Service resource - The Service Directory service name. Format:
       projects/{project}/locations/{location}/namespaces/{namespace}/services/{service}.
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --github-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --github-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the namespace attribute:
        + provide the argument --github-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --namespace on the command line.

       This must be specified.

         --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY
            ID of the service or fully qualified identifier for the service.

            To set the service attribute:
            - provide the argument
              --github-enterprise-config-service-directory on the command line.

       --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE
          SSL certificate to use for requests to GitHub Enterprise.

       SecretVersion resource - SecretManager resource containing the webhook
       secret of the GitHub App, formatted as projects/*/secrets/*/versions/*
       or projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --github-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --github-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --github-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --github-enterprise-config-webhook-secret-version on the command
            line.

       Configuration for connections to gitlab.com.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --gitlab-config-authorizer-credential-user-token-secret-version on
            the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --gitlab-config-authorizer-credential-user-token-secret-version on
            the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --gitlab-config-authorizer-credential-user-token-secret-version on
            the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --gitlab-config-authorizer-credential-user-token-secret-version
                on the command line.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --gitlab-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --gitlab-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --gitlab-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --gitlab-config-read-authorizer-credential-user-token-secret-version
                on the command line.

       SecretVersion resource - SecretManager resource containing the webhook
       secret of a GitLab project, formatted as projects/*/secrets/*/versions/*
       or projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This is used to validate webhooks. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --gitlab-config-webhook-secret-version on the
          command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --gitlab-config-webhook-secret-version on the
          command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument --gitlab-config-webhook-secret-version on the
          command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       This must be specified.

         --gitlab-config-webhook-secret-version=GITLAB_CONFIG_WEBHOOK_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument --gitlab-config-webhook-secret-version on
              the command line.

       Configuration for connections to an instance of GitLab Enterprise.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
                on the command line.

       --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI
          The URI of the GitLab Enterprise host this connection is for.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       This must be specified.

         SecretVersion resource - A SecretManager resource containing the user
         token that authorizes the Developer Connect connection. Format:
         projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
            on the command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         This must be specified.

           --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
                on the command line.

       SecretVersion resource - SecretManager resource containing the webhook
       secret of a GitLab project, formatted as projects/*/secrets/*/versions/*
       or projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This is used to validate webhooks. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument
          --gitlab-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --gitlab-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --gitlab-enterprise-config-webhook-secret-version on the command line
          with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       This must be specified.

         --gitlab-enterprise-config-webhook-secret-version=GITLAB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --gitlab-enterprise-config-webhook-secret-version on the command
              line.

       ServiceDirectoryConfig represents Service Directory configuration for a
       connection.

       Service resource - The Service Directory service name. Format:
       projects/{project}/locations/{location}/namespaces/{namespace}/services/{service}.
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --gitlab-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --gitlab-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the namespace attribute:
        + provide the argument --gitlab-enterprise-config-service-directory
          on the command line with a fully specified name;
        + provide the argument --namespace on the command line.

       This must be specified.

         --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY
            ID of the service or fully qualified identifier for the service.

            To set the service attribute:
            - provide the argument
              --gitlab-enterprise-config-service-directory on the command line.

       --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE
          SSL Certificate Authority certificate to use for requests to GitLab
          Enterprise instance.

       Defines the configuration for connections to an HTTP service provider.

       --http-config-host-uri=HTTP_CONFIG_HOST_URI
          The service provider's https endpoint.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       ServiceDirectoryConfig represents Service Directory configuration for a
       connection.

       Service resource - The Service Directory service name. Format:
       projects/{project}/locations/{location}/namespaces/{namespace}/services/{service}.
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --http-config-service-directory on the command
          line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --http-config-service-directory on the command
          line with a fully specified name;
        + provide the argument --location on the command line.

       To set the namespace attribute:
        + provide the argument --http-config-service-directory on the command
          line with a fully specified name;
        + provide the argument --namespace on the command line.

       This must be specified.

         --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY
            ID of the service or fully qualified identifier for the service.

            To set the service attribute:
            - provide the argument --http-config-service-directory on the
              command line.

       --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE
          The SSL certificate to use for requests to the HTTP service provider.

       Arguments for the authentication.

       At most one of these can be specified:

         Bearer token authentication with a token.

         Arguments for the token.

         SecretVersion resource - The token SecretManager secret version to
         authenticate as. This represents a Cloud resource. (NOTE) Some
         attributes are not given arguments in this group but can be set in
         other ways.

         To set the project attribute:
          - provide the argument
            --http-config-bearer-token-authentication-secret-version on the
            command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --http-config-bearer-token-authentication-secret-version on the
            command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --http-config-bearer-token-authentication-secret-version on the
            command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --http-config-bearer-token-authentication-secret-version on the
              command line.

         Basic authentication with username and password.

         --http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME
            The username to authenticate as.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Arguments for the password.

         SecretVersion resource - The password SecretManager secret version to
         authenticate as. This represents a Cloud resource. (NOTE) Some
         attributes are not given arguments in this group but can be set in
         other ways.

         To set the project attribute:
          - provide the argument
            --http-config-basic-authentication-password-secret-version on the
            command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --http-config-basic-authentication-password-secret-version on the
            command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --http-config-basic-authentication-password-secret-version on the
            command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --http-config-basic-authentication-password-secret-version on the
              command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha developer-connect connections create

        $ gcloud beta developer-connect connections create
```

### gcloud beta developer-connect connections create

```text
NAME
    gcloud beta developer-connect connections create - create a connection
        resource

SYNOPSIS
    gcloud beta developer-connect connections create CONNECTION
        [--annotations=[ANNOTATIONS,...]] [--async] [--disabled] [--etag=ETAG]
        [--git-proxy-config-enabled] [--labels=[LABELS,...]]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--validate-only]
        [(--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING)]
        [--secure-source-manager-instance-config=SECURE_SOURCE_MANAGER_INSTANCE_CONFIG | --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-webhook-secret-version=BITBUCKET_CLOUD_CONFIG_WEBHOOK_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE | [--bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-webhook-secret-version=BITBUCKET_DATA_CENTER_CONFIG_WEBHOOK_SECRET_VERSION : --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE] | [--github-config-app=GITHUB_CONFIG_APP : --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION] | [--github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI : --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-organization=GITHUB_ENTERPRISE_CONFIG_ORGANIZATION --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION] | --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-webhook-secret-version=GITLAB_CONFIG_WEBHOOK_SECRET_VERSION | [--gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-webhook-secret-version=GITLAB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION : --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE] | [--http-config-host-uri=HTTP_CONFIG_HOST_URI : --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | [--http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME : --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect connections create

```text
NAME
    gcloud alpha developer-connect connections create - create a connection
        resource

SYNOPSIS
    gcloud alpha developer-connect connections create CONNECTION
        [--annotations=[ANNOTATIONS,...]] [--async] [--disabled] [--etag=ETAG]
        [--git-proxy-config-enabled] [--labels=[LABELS,...]]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--validate-only]
        [(--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING)]
        [--secure-source-manager-instance-config=SECURE_SOURCE_MANAGER_INSTANCE_CONFIG | --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-webhook-secret-version=BITBUCKET_CLOUD_CONFIG_WEBHOOK_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE | [--bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-webhook-secret-version=BITBUCKET_DATA_CENTER_CONFIG_WEBHOOK_SECRET_VERSION : --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE] | [--github-config-app=GITHUB_CONFIG_APP : --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION] | [--github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI : --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-organization=GITHUB_ENTERPRISE_CONFIG_ORGANIZATION --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION] | --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-webhook-secret-version=GITLAB_CONFIG_WEBHOOK_SECRET_VERSION | [--gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-webhook-secret-version=GITLAB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION : --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE] | [--http-config-host-uri=HTTP_CONFIG_HOST_URI : --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | [--http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME : --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud developer-connect connections create` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud developer-connect connections create` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Allows clients to store small amounts of arbitrary data. |
| `gcloud developer-connect connections create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud developer-connect connections create` | `--disabled` | FLAGS | If disabled is set to true, functionality is disabled for this connection. |
| `gcloud developer-connect connections create` | `--etag=ETAG` | FLAGS | This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `gcloud developer-connect connections create` | `--git-proxy-config-enabled` | FLAGS | Setting this to true allows the git proxy to be used for performing git operations on the repositories linked in the connection. |
| `gcloud developer-connect connections create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud developer-connect connections create` | `--location=LOCATION` | FLAGS | For resources \[connection, bitbucket-cloud-config-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-webhook-secret-version, bitbucket-data-center-config-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-service-directory, bitbucket-data-center-config-webhook-secret-version, crypto-key-config-reference, github-config-authorizer-credential-oauth-token-secret-version, github-enterprise-config-private-key-secret-version, github-enterprise-config-service-directory, github-enterprise-config-webhook-secret-version, gitlab-config-authorizer-credential-user-token-secret-version, gitlab-config-read-authorizer-credential-user-token-secret-version, gitlab-config-webhook-secret-version, gitlab-enterprise-config-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-service-directory, gitlab-enterprise-config-webhook-secret-version, http-config-basic-authentication-password-secret-version, http-config-bearer-token-authentication-secret-version, http-config-service-directory, secure-source-manager-instance-config\], provides fallback value for resource location attribute. |
| `gcloud developer-connect connections create` | `--namespace=NAMESPACE` | FLAGS | For resources \[bitbucket-data-center-config-service-directory, github-enterprise-config-service-directory, gitlab-enterprise-config-service-directory, http-config-service-directory\], provides fallback value for resource namespace attribute. |
| `gcloud developer-connect connections create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud developer-connect connections create` | `--secret=SECRET` | FLAGS | For resources \[bitbucket-cloud-config-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-webhook-secret-version, bitbucket-data-center-config-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-webhook-secret-version, github-config-authorizer-credential-oauth-token-secret-version, github-enterprise-config-private-key-secret-version, github-enterprise-config-webhook-secret-version, gitlab-config-authorizer-credential-user-token-secret-version, gitlab-config-read-authorizer-credential-user-token-secret-version, gitlab-config-webhook-secret-version, gitlab-enterprise-config-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-webhook-secret-version, http-config-basic-authentication-password-secret-version, http-config-bearer-token-authentication-secret-version\], provides fallback value for resource secret attribute. |
| `gcloud developer-connect connections create` | `--validate-only` | FLAGS | If set, validate the request, but do not actually post it. |
| `gcloud developer-connect connections create` | `--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE` | FLAGS | ID of the cryptoKey or fully qualified identifier for the cryptoKey. |
| `gcloud developer-connect connections create` | `--key-ring=KEY_RING` | FLAGS | The keyRing id of the cryptoKey resource. |
| `gcloud developer-connect connections create` | `--secure-source-manager-instance-config=SECURE_SOURCE_MANAGER_INSTANCE_CONFIG` | FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud developer-connect connections create` | `--bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-cloud-config-webhook-secret-version=BITBUCKET_CLOUD_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE` | FLAGS | The Bitbucket Cloud Workspace ID to be connected to Google Cloud Platform. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI` | FLAGS | The URI of the Bitbucket Data Center host this connection is for. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-webhook-secret-version=BITBUCKET_DATA_CENTER_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections create` | `--bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL certificate authority to trust when making requests to Bitbucket Data Center. |
| `gcloud developer-connect connections create` | `--github-config-app=GITHUB_CONFIG_APP` | FLAGS | The GitHub Application that was installed to the GitHub user or organization. |
| `gcloud developer-connect connections create` | `--github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID` | FLAGS | GitHub App installation id. |
| `gcloud developer-connect connections create` | `--github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI` | FLAGS | The URI of the GitHub Enterprise host this connection is for. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID` | FLAGS | ID of the GitHub App created from the manifest. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID` | FLAGS | ID of the installation of the GitHub App. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-organization=GITHUB_ENTERPRISE_CONFIG_ORGANIZATION` | FLAGS | GitHub Enterprise organization in which the GitHub App is created. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL certificate to use for requests to GitHub Enterprise. |
| `gcloud developer-connect connections create` | `--github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-config-webhook-secret-version=GITLAB_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI` | FLAGS | The URI of the GitLab Enterprise host this connection is for. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-webhook-secret-version=GITLAB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections create` | `--gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL Certificate Authority certificate to use for requests to GitLab Enterprise instance. |
| `gcloud developer-connect connections create` | `--http-config-host-uri=HTTP_CONFIG_HOST_URI` | FLAGS | The service provider's https endpoint. |
| `gcloud developer-connect connections create` | `--http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections create` | `--http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | The SSL certificate to use for requests to the HTTP service provider. |
| `gcloud developer-connect connections create` | `--http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections create` | `--http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME` | FLAGS | The username to authenticate as. |
| `gcloud developer-connect connections create` | `--http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BITBUCKET_CLOUD_CONFIG_WORKSPACE_ID`, `GITHUB_CONFIG_APP_INSTALLATION_ID`, `GITHUB_ENTERPRISE_CONFIG_APP_ID`, `SECRET_ID`, `SECRET_ID_1`, `SECRET_ID_2`, `SECRET_ID_3`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/connections/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
