---
source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/connections/update
---

# gcloud developer-connect connections update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud developer-connect connections update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect connections update - update the parameters of a
        single connection

SYNOPSIS
    gcloud developer-connect connections update CONNECTION
        [--[no-]allow-missing] [--async] [--[no-]disabled] [--etag=ETAG]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--[no-]validate-only]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE --clear-bitbucket-cloud-config | --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE --clear-bitbucket-data-center-config | --clear-github-config --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION | --clear-github-enterprise-config --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --clear-github-enterprise-config-private-key-secret-version | --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --clear-github-enterprise-config-webhook-secret-version | --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION | --clear-gitlab-config --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION | --clear-gitlab-enterprise-config --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE | --clear-http-config --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --clear-http-config-bearer-token-authentication-secret-version | --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | --http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME --clear-http-config-basic-authentication-password-secret-version | --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]
        [--clear-crypto-key-config
          [--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING]]
        [--clear-git-proxy-config --[no-]git-proxy-config-enabled]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a connection.

EXAMPLES
    To update the labels of a connection CONNECTION_ID in location us-central1
    run:

        $ gcloud developer-connect connections update CONNECTION_ID \
            --labels=key1=value1 --location=us-central1 \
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
     --[no-]allow-missing
        If set to true, and the connection is not found a new connection will
        be created. In this situation update_mask is ignored. The creation will
        succeed only if the input connection has all the necessary information
        (e.g a github_config with both user_oauth_token and installation_id
        properties). Use --allow-missing to enable and --no-allow-missing to
        disable.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --[no-]disabled
        If disabled is set to true, functionality is disabled for this
        connection. Repository based API methods and webhooks processing for
        repositories in this connection will be disabled. Use --disabled to
        disable and --no-disabled to enable.

     --etag=ETAG
        This checksum is computed by the server based on the value of other
        fields, and may be sent on update and delete requests to ensure the
        client has an up-to-date value before proceeding.

     --location=LOCATION
        For resources [connection,
        bitbucket-cloud-config-authorizer-credential-user-token-secret-version,
        bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-service-directory,
        crypto-key-config-reference,
        github-config-authorizer-credential-oauth-token-secret-version,
        github-enterprise-config-private-key-secret-version,
        github-enterprise-config-service-directory,
        github-enterprise-config-webhook-secret-version,
        gitlab-config-authorizer-credential-user-token-secret-version,
        gitlab-config-read-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-service-directory,
        http-config-basic-authentication-password-secret-version,
        http-config-bearer-token-authentication-secret-version,
        http-config-service-directory], provides fallback value for resource
        location attribute. When the resource's full URI path is not provided,
        location will fallback to this flag value.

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
        bitbucket-data-center-config-authorizer-credential-user-token-secret-version,
        bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version,
        github-config-authorizer-credential-oauth-token-secret-version,
        github-enterprise-config-private-key-secret-version,
        github-enterprise-config-webhook-secret-version,
        gitlab-config-authorizer-credential-user-token-secret-version,
        gitlab-config-read-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-authorizer-credential-user-token-secret-version,
        gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version,
        http-config-basic-authentication-password-secret-version,
        http-config-bearer-token-authentication-secret-version], provides
        fallback value for resource secret attribute. When the resource's full
        URI path is not provided, secret will fallback to this flag value.

     --[no-]validate-only
        If set, validate the request, but do not actually post it. Use
        --validate-only to enable and --no-validate-only to disable.

     Update annotations.

     At most one of these can be specified:

       --annotations=[ANNOTATIONS,...]
          Set annotations to new value. Allows clients to store small amounts
          of arbitrary data.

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

       Or at least one of these can be specified:

         --update-annotations=[UPDATE_ANNOTATIONS,...]
            Update annotations value or add key value pair. Allows clients to
            store small amounts of arbitrary data.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --update-annotations=string=string

            JSON Example:

                --update-annotations='{"string": "string"}'

            File Example:

                --update-annotations=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-annotations
              Clear annotations value and set to empty map.

           --remove-annotations=REMOVE_ANNOTATIONS
              Remove existing value from map annotations. Sets
              remove_annotations value.

              Shorthand Example:

                  --remove-annotations=string,string

              JSON Example:

                  --remove-annotations=["string"]

              File Example:

                  --remove-annotations=path_to_file.(yaml|json)

     Arguments for the connection config.

     At most one of these can be specified:

       Configuration for connections to an instance of Bitbucket Cloud.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --bitbucket-cloud-config-authorizer-credential-user-token-secret-version
            on the command line.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version
            on the command line.

       --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE
          The Bitbucket Cloud Workspace ID to be connected to Google Cloud
          Platform.

       --clear-bitbucket-cloud-config
          Set connection.bitbucketCloudConfig back to default value.

       Configuration for connections to an instance of Bitbucket Data Center.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --bitbucket-data-center-config-authorizer-credential-user-token-secret-version
            on the command line.

       --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI
          The URI of the Bitbucket Data Center host this connection is for.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version
            on the command line.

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

       --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument
            --bitbucket-data-center-config-service-directory on the command
            line.

       --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE
          SSL certificate authority to trust when making requests to Bitbucket
          Data Center.

       --clear-bitbucket-data-center-config
          Set connection.bitbucketDataCenterConfig back to default value.

       Configuration for connections to github.com.

       --clear-github-config
          Set connection.githubConfig back to default value.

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

       --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --github-config-authorizer-credential-oauth-token-secret-version on
            the command line.

       Configuration for connections to an instance of GitHub Enterprise.

       --clear-github-enterprise-config
          Set connection.githubEnterpriseConfig back to default value.

       --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID
          ID of the GitHub App created from the manifest.

       --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID
          ID of the installation of the GitHub App.

       --github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI
          The URI of the GitHub Enterprise host this connection is for.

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

       --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --github-enterprise-config-service-directory
            on the command line.

       --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE
          SSL certificate to use for requests to GitHub Enterprise.

       Update github_enterprise_config_private_key_secret_version.

       At most one of these can be specified:

         --clear-github-enterprise-config-private-key-secret-version
            Clear github_enterprise_config_private_key_secret_version value and
            set to null.

         SecretVersion resource - Set
         github_enterprise_config_private_key_secret_version to new value.

         SecretManager resource containing the private key of the GitHub App,
         formatted as projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --github-enterprise-config-private-key-secret-version on the
            command line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --github-enterprise-config-private-key-secret-version on the
            command line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --github-enterprise-config-private-key-secret-version on the
            command line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --github-enterprise-config-private-key-secret-version on the
              command line.

       Update github_enterprise_config_webhook_secret_version.

       At most one of these can be specified:

         --clear-github-enterprise-config-webhook-secret-version
            Clear github_enterprise_config_webhook_secret_version value and set
            to null.

         SecretVersion resource - Set
         github_enterprise_config_webhook_secret_version to new value.

         SecretManager resource containing the webhook secret of the GitHub
         App, formatted as projects/*/secrets/*/versions/* or
         projects/*/locations/*/secrets/*/versions/* (if regional secrets are
         supported in that location). This represents a Cloud resource. (NOTE)
         Some attributes are not given arguments in this group but can be set
         in other ways.

         To set the project attribute:
          - provide the argument
            --github-enterprise-config-webhook-secret-version on the command
            line with a fully specified name;
          - provide the argument --project on the command line;
          - set the property core/project.

         To set the location attribute:
          - provide the argument
            --github-enterprise-config-webhook-secret-version on the command
            line with a fully specified name;
          - provide the argument --location on the command line.

         To set the secret attribute:
          - provide the argument
            --github-enterprise-config-webhook-secret-version on the command
            line with a fully specified name;
          - provide the argument --secret on the command line. This resource
            can be one of the following types:
            [developerconnect.projects.locations.secrets.versions,
            developerconnect.projects.secrets.versions].

         --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION
            ID of the secretVersion or fully qualified identifier for the
            secretVersion.

            To set the secret_version attribute:
            - provide the argument
              --github-enterprise-config-webhook-secret-version on the command
              line.

       Configuration for connections to gitlab.com.

       --clear-gitlab-config
          Set connection.gitlabConfig back to default value.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --gitlab-config-authorizer-credential-user-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --gitlab-config-authorizer-credential-user-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --gitlab-config-authorizer-credential-user-token-secret-version on
          the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --gitlab-config-authorizer-credential-user-token-secret-version on
            the command line.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --gitlab-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --gitlab-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --gitlab-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --gitlab-config-read-authorizer-credential-user-token-secret-version
            on the command line.

       Configuration for connections to an instance of GitLab Enterprise.

       --clear-gitlab-enterprise-config
          Set connection.gitlabEnterpriseConfig back to default value.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --gitlab-enterprise-config-authorizer-credential-user-token-secret-version
            on the command line.

       --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI
          The URI of the GitLab Enterprise host this connection is for.

       Represents a personal access token that authorized the Connection, and
       associated metadata.

       SecretVersion resource - A SecretManager resource containing the user
       token that authorizes the Developer Connect connection. Format:
       projects/*/secrets/*/versions/* or
       projects/*/locations/*/secrets/*/versions/* (if regional secrets are
       supported in that location). This represents a Cloud resource. (NOTE)
       Some attributes are not given arguments in this group but can be set in
       other ways.

       To set the project attribute:
        + provide the argument
          --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument
          --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --location on the command line.

       To set the secret attribute:
        + provide the argument
          --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line. This resource
          can be one of the following types:
          [developerconnect.projects.locations.secrets.versions,
          developerconnect.projects.secrets.versions].

       --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret_version attribute:
          + provide the argument
            --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version
            on the command line.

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

       --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --gitlab-enterprise-config-service-directory
            on the command line.

       --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE
          SSL Certificate Authority certificate to use for requests to GitLab
          Enterprise instance.

       Defines the configuration for connections to an HTTP service provider.

       --clear-http-config
          Set connection.httpConfig back to default value.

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

       --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument --http-config-service-directory on the
            command line.

       --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE
          The SSL certificate to use for requests to the HTTP service provider.

       Arguments for the authentication.

       At most one of these can be specified:

         Bearer token authentication with a token.

         Arguments for the token.

         Update http_config_bearer_token_authentication_secret_version.

         At most one of these can be specified:

           --clear-http-config-bearer-token-authentication-secret-version
              Clear http_config_bearer_token_authentication_secret_version
              value and set to null.

           SecretVersion resource - Set
           http_config_bearer_token_authentication_secret_version to new value.

           The token SecretManager secret version to authenticate as. This
           represents a Cloud resource. (NOTE) Some attributes are not given
           arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument
              --http-config-bearer-token-authentication-secret-version on the
              command line with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           To set the location attribute:
            o provide the argument
              --http-config-bearer-token-authentication-secret-version on the
              command line with a fully specified name;
            o provide the argument --location on the command line.

           To set the secret attribute:
            o provide the argument
              --http-config-bearer-token-authentication-secret-version on the
              command line with a fully specified name;
            o provide the argument --secret on the command line. This
              resource can be one of the following types:
              [developerconnect.projects.locations.secrets.versions,
              developerconnect.projects.secrets.versions].

           --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --http-config-bearer-token-authentication-secret-version on the
                command line.

         Basic authentication with username and password.

         --http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME
            The username to authenticate as.

         Arguments for the password.

         Update http_config_basic_authentication_password_secret_version.

         At most one of these can be specified:

           --clear-http-config-basic-authentication-password-secret-version
              Clear http_config_basic_authentication_password_secret_version
              value and set to null.

           SecretVersion resource - Set
           http_config_basic_authentication_password_secret_version to new
           value.

           The password SecretManager secret version to authenticate as. This
           represents a Cloud resource. (NOTE) Some attributes are not given
           arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument
              --http-config-basic-authentication-password-secret-version on the
              command line with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           To set the location attribute:
            o provide the argument
              --http-config-basic-authentication-password-secret-version on the
              command line with a fully specified name;
            o provide the argument --location on the command line.

           To set the secret attribute:
            o provide the argument
              --http-config-basic-authentication-password-secret-version on the
              command line with a fully specified name;
            o provide the argument --secret on the command line. This
              resource can be one of the following types:
              [developerconnect.projects.locations.secrets.versions,
              developerconnect.projects.secrets.versions].

           --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION
              ID of the secretVersion or fully qualified identifier for the
              secretVersion.

              To set the secret_version attribute:
              o provide the argument
                --http-config-basic-authentication-password-secret-version on
                the command line.

     The crypto key configuration. This field is used by the Customer-managed
     encryption keys (CMEK) feature.

     --clear-crypto-key-config
        Set connection.cryptoKeyConfig back to default value.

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

     --crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
        ID of the cryptoKey or fully qualified identifier for the cryptoKey.

        To set the crypto-key attribute:
        * provide the argument --crypto-key-config-reference on the command
          line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --key-ring=KEY_RING
        The keyRing id of the cryptoKey resource.

        To set the key-ring attribute:
        * provide the argument --crypto-key-config-reference on the command
          line with a fully specified name;
        * provide the argument --key-ring on the command line.

     The git proxy configuration.

     --clear-git-proxy-config
        Set connection.gitProxyConfig back to default value.

     --[no-]git-proxy-config-enabled
        Setting this to true allows the git proxy to be used for performing git
        operations on the repositories linked in the connection. Use
        --git-proxy-config-enabled to enable and --no-git-proxy-config-enabled
        to disable.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels as key value
            pairs.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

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

        $ gcloud alpha developer-connect connections update

        $ gcloud beta developer-connect connections update
```

### gcloud beta developer-connect connections update

```text
NAME
    gcloud beta developer-connect connections update - update the parameters of
        a single connection

SYNOPSIS
    gcloud beta developer-connect connections update CONNECTION
        [--[no-]allow-missing] [--async] [--[no-]disabled] [--etag=ETAG]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--[no-]validate-only]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE --clear-bitbucket-cloud-config | --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE --clear-bitbucket-data-center-config | --clear-github-config --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION | --clear-github-enterprise-config --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --clear-github-enterprise-config-private-key-secret-version | --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --clear-github-enterprise-config-webhook-secret-version | --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION | --clear-gitlab-config --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION | --clear-gitlab-enterprise-config --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE | --clear-http-config --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --clear-http-config-bearer-token-authentication-secret-version | --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | --http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME --clear-http-config-basic-authentication-password-secret-version | --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]
        [--clear-crypto-key-config
          [--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING]]
        [--clear-git-proxy-config --[no-]git-proxy-config-enabled]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect connections update

```text
NAME
    gcloud alpha developer-connect connections update - update the parameters
        of a single connection

SYNOPSIS
    gcloud alpha developer-connect connections update CONNECTION
        [--[no-]allow-missing] [--async] [--[no-]disabled] [--etag=ETAG]
        [--location=LOCATION] [--namespace=NAMESPACE] [--request-id=REQUEST_ID]
        [--secret=SECRET] [--[no-]validate-only]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE --clear-bitbucket-cloud-config | --bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI --bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY --bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE --clear-bitbucket-data-center-config | --clear-github-config --github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID --github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION | --clear-github-enterprise-config --github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID --github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID --github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI --github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE --clear-github-enterprise-config-private-key-secret-version | --github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION --clear-github-enterprise-config-webhook-secret-version | --github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION | --clear-gitlab-config --gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION | --clear-gitlab-enterprise-config --gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI --gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION --gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY --gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE | --clear-http-config --http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY --http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE --clear-http-config-bearer-token-authentication-secret-version | --http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION | --http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME --clear-http-config-basic-authentication-password-secret-version | --http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION]
        [--clear-crypto-key-config
          [--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE
          : --key-ring=KEY_RING]]
        [--clear-git-proxy-config --[no-]git-proxy-config-enabled]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud developer-connect connections update` | `CONNECTION` | POSITIONAL ARGUMENTS | ID of the connection or fully qualified identifier for the connection. |
| `gcloud developer-connect connections update` | `--[no-]allow-missing` | FLAGS | If set to true, and the connection is not found a new connection will be created. |
| `gcloud developer-connect connections update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud developer-connect connections update` | `--[no-]disabled` | FLAGS | If disabled is set to true, functionality is disabled for this connection. |
| `gcloud developer-connect connections update` | `--etag=ETAG` | FLAGS | This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `gcloud developer-connect connections update` | `--location=LOCATION` | FLAGS | For resources \[connection, bitbucket-cloud-config-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-service-directory, crypto-key-config-reference, github-config-authorizer-credential-oauth-token-secret-version, github-enterprise-config-private-key-secret-version, github-enterprise-config-service-directory, github-enterprise-config-webhook-secret-version, gitlab-config-authorizer-credential-user-token-secret-version, gitlab-config-read-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-service-directory, http-config-basic-authentication-password-secret-version, http-config-bearer-token-authentication-secret-version, http-config-service-directory\], provides fallback value for resource location attribute. |
| `gcloud developer-connect connections update` | `--namespace=NAMESPACE` | FLAGS | For resources \[bitbucket-data-center-config-service-directory, github-enterprise-config-service-directory, gitlab-enterprise-config-service-directory, http-config-service-directory\], provides fallback value for resource namespace attribute. |
| `gcloud developer-connect connections update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud developer-connect connections update` | `--secret=SECRET` | FLAGS | For resources \[bitbucket-cloud-config-authorizer-credential-user-token-secret-version, bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-authorizer-credential-user-token-secret-version, bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version, github-config-authorizer-credential-oauth-token-secret-version, github-enterprise-config-private-key-secret-version, github-enterprise-config-webhook-secret-version, gitlab-config-authorizer-credential-user-token-secret-version, gitlab-config-read-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-authorizer-credential-user-token-secret-version, gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version, http-config-basic-authentication-password-secret-version, http-config-bearer-token-authentication-secret-version\], provides fallback value for resource secret attribute. |
| `gcloud developer-connect connections update` | `--[no-]validate-only` | FLAGS | If set, validate the request, but do not actually post it. |
| `gcloud developer-connect connections update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud developer-connect connections update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud developer-connect connections update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud developer-connect connections update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud developer-connect connections update` | `--bitbucket-cloud-config-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_CLOUD_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--bitbucket-cloud-config-workspace=BITBUCKET_CLOUD_CONFIG_WORKSPACE` | FLAGS | The Bitbucket Cloud Workspace ID to be connected to Google Cloud Platform. |
| `gcloud developer-connect connections update` | `--clear-bitbucket-cloud-config` | FLAGS | Set connection.bitbucketCloudConfig back to default value. |
| `gcloud developer-connect connections update` | `--bitbucket-data-center-config-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--bitbucket-data-center-config-host-uri=BITBUCKET_DATA_CENTER_CONFIG_HOST_URI` | FLAGS | The URI of the Bitbucket Data Center host this connection is for. |
| `gcloud developer-connect connections update` | `--bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version=BITBUCKET_DATA_CENTER_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--bitbucket-data-center-config-service-directory=BITBUCKET_DATA_CENTER_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections update` | `--bitbucket-data-center-config-ssl-ca-certificate=BITBUCKET_DATA_CENTER_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL certificate authority to trust when making requests to Bitbucket Data Center. |
| `gcloud developer-connect connections update` | `--clear-bitbucket-data-center-config` | FLAGS | Set connection.bitbucketDataCenterConfig back to default value. |
| `gcloud developer-connect connections update` | `--clear-github-config` | FLAGS | Set connection.githubConfig back to default value. |
| `gcloud developer-connect connections update` | `--github-config-app-installation-id=GITHUB_CONFIG_APP_INSTALLATION_ID` | FLAGS | GitHub App installation id. |
| `gcloud developer-connect connections update` | `--github-config-authorizer-credential-oauth-token-secret-version=GITHUB_CONFIG_AUTHORIZER_CREDENTIAL_OAUTH_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--clear-github-enterprise-config` | FLAGS | Set connection.githubEnterpriseConfig back to default value. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-app-id=GITHUB_ENTERPRISE_CONFIG_APP_ID` | FLAGS | ID of the GitHub App created from the manifest. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-app-installation-id=GITHUB_ENTERPRISE_CONFIG_APP_INSTALLATION_ID` | FLAGS | ID of the installation of the GitHub App. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-host-uri=GITHUB_ENTERPRISE_CONFIG_HOST_URI` | FLAGS | The URI of the GitHub Enterprise host this connection is for. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-service-directory=GITHUB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-ssl-ca-certificate=GITHUB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL certificate to use for requests to GitHub Enterprise. |
| `gcloud developer-connect connections update` | `--clear-github-enterprise-config-private-key-secret-version` | FLAGS | Clear github\_enterprise\_config\_private\_key\_secret\_version value and set to null. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-private-key-secret-version=GITHUB_ENTERPRISE_CONFIG_PRIVATE_KEY_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--clear-github-enterprise-config-webhook-secret-version` | FLAGS | Clear github\_enterprise\_config\_webhook\_secret\_version value and set to null. |
| `gcloud developer-connect connections update` | `--github-enterprise-config-webhook-secret-version=GITHUB_ENTERPRISE_CONFIG_WEBHOOK_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--clear-gitlab-config` | FLAGS | Set connection.gitlabConfig back to default value. |
| `gcloud developer-connect connections update` | `--gitlab-config-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--gitlab-config-read-authorizer-credential-user-token-secret-version=GITLAB_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--clear-gitlab-enterprise-config` | FLAGS | Set connection.gitlabEnterpriseConfig back to default value. |
| `gcloud developer-connect connections update` | `--gitlab-enterprise-config-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--gitlab-enterprise-config-host-uri=GITLAB_ENTERPRISE_CONFIG_HOST_URI` | FLAGS | The URI of the GitLab Enterprise host this connection is for. |
| `gcloud developer-connect connections update` | `--gitlab-enterprise-config-read-authorizer-credential-user-token-secret-version=GITLAB_ENTERPRISE_CONFIG_READ_AUTHORIZER_CREDENTIAL_USER_TOKEN_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--gitlab-enterprise-config-service-directory=GITLAB_ENTERPRISE_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections update` | `--gitlab-enterprise-config-ssl-ca-certificate=GITLAB_ENTERPRISE_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | SSL Certificate Authority certificate to use for requests to GitLab Enterprise instance. |
| `gcloud developer-connect connections update` | `--clear-http-config` | FLAGS | Set connection.httpConfig back to default value. |
| `gcloud developer-connect connections update` | `--http-config-service-directory=HTTP_CONFIG_SERVICE_DIRECTORY` | FLAGS | ID of the service or fully qualified identifier for the service. |
| `gcloud developer-connect connections update` | `--http-config-ssl-ca-certificate=HTTP_CONFIG_SSL_CA_CERTIFICATE` | FLAGS | The SSL certificate to use for requests to the HTTP service provider. |
| `gcloud developer-connect connections update` | `--clear-http-config-bearer-token-authentication-secret-version` | FLAGS | Clear http\_config\_bearer\_token\_authentication\_secret\_version value and set to null. |
| `gcloud developer-connect connections update` | `--http-config-bearer-token-authentication-secret-version=HTTP_CONFIG_BEARER_TOKEN_AUTHENTICATION_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--http-config-basic-authentication-username=HTTP_CONFIG_BASIC_AUTHENTICATION_USERNAME` | FLAGS | The username to authenticate as. |
| `gcloud developer-connect connections update` | `--clear-http-config-basic-authentication-password-secret-version` | FLAGS | Clear http\_config\_basic\_authentication\_password\_secret\_version value and set to null. |
| `gcloud developer-connect connections update` | `--http-config-basic-authentication-password-secret-version=HTTP_CONFIG_BASIC_AUTHENTICATION_PASSWORD_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud developer-connect connections update` | `--clear-crypto-key-config` | FLAGS | Set connection.cryptoKeyConfig back to default value. |
| `gcloud developer-connect connections update` | `--crypto-key-config-reference=CRYPTO_KEY_CONFIG_REFERENCE` | FLAGS | ID of the cryptoKey or fully qualified identifier for the cryptoKey. |
| `gcloud developer-connect connections update` | `--key-ring=KEY_RING` | FLAGS | The keyRing id of the cryptoKey resource. |
| `gcloud developer-connect connections update` | `--clear-git-proxy-config` | FLAGS | Set connection.gitProxyConfig back to default value. |
| `gcloud developer-connect connections update` | `--[no-]git-proxy-config-enabled` | FLAGS | Setting this to true allows the git proxy to be used for performing git operations on the repositories linked in the connection. |
| `gcloud developer-connect connections update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud developer-connect connections update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud developer-connect connections update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud developer-connect connections update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONNECTION_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/connections/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
