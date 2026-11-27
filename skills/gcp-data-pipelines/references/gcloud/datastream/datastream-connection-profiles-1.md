---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/connection-profiles
---

# gcloud datastream connection-profiles (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream connection-profiles create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `create` examples ask for the passwords, the Salesforce security token and the Salesforce OAuth 2.0 client secret with the prompt flags of the same command instead of passing them on the command line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream connection-profiles create - create a Datastream
        connection profile

SYNOPSIS
    gcloud datastream connection-profiles create
        (CONNECTION_PROFILE : --location=LOCATION) --display-name=DISPLAY_NAME
        --type=TYPE [--endpoint-mode=ENDPOINT_MODE] [--force]
        [--labels=[KEY=VALUE,...]]
        [[--bucket=BUCKET : --root-path=ROOT_PATH]
          | [--database-service=DATABASE_SERVICE
          --oracle-hostname=ORACLE_HOSTNAME --oracle-port=ORACLE_PORT
          --oracle-username=ORACLE_USERNAME (--oracle-password=ORACLE_PASSWORD
          | --oracle-prompt-for-password
          | --oracle-secret-manager-stored-password=ORACLE_SECRET_MANAGER_STORED_PASSWORD) : --oracle-ca-certificate=ORACLE_CA_CERTIFICATE --oracle-server-certificate-distinguished-name=ORACLE_SERVER_CERTIFICATE_DISTINGUISHED_NAME] | --dataverse-environment-url=DATAVERSE_ENVIRONMENT_URL --dataverse-oauth-client-id=DATAVERSE_OAUTH_CLIENT_ID --dataverse-tenant-id=DATAVERSE_TENANT_ID (--dataverse-oauth-client-secret=DATAVERSE_OAUTH_CLIENT_SECRET | --dataverse-prompt-for-oauth-client-secret | --dataverse-secret-manager-stored-oauth-client-secret=DATAVERSE_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET) | [--mongodb-host-addresses=IPv4_ADDRESS_OR_HOSTNAME:PORT,
          [...] --mongodb-username=MONGODB_USERNAME
          (--mongodb-password=MONGODB_PASSWORD | --mongodb-prompt-for-password
          | --mongodb-secret-manager-stored-password=MONGODB_SECRET_MANAGER_STORED_PASSWORD) (--mongodb-srv-connection-format | --mongodb-standard-connection-format) : --mongodb-additional-options=[MONGODB_PROFILE_ADDITIONAL_OPTIONS,
          ...] --mongodb-direct-connection
          --mongodb-replica-set=MONGODB_REPLICA_SET
          --mongodb-ca-certificate=MONGODB_CA_CERTIFICATE --mongodb-tls]
          | [--mysql-hostname=MYSQL_HOSTNAME --mysql-port=MYSQL_PORT
          --mysql-username=MYSQL_USERNAME (--mysql-password=MYSQL_PASSWORD
          | --mysql-prompt-for-password
          | --mysql-secret-manager-stored-password=MYSQL_SECRET_MANAGER_STORED_PASSWORD) : --ca-certificate=CA_CERTIFICATE --client-certificate=CLIENT_CERTIFICATE --client-key=CLIENT_KEY] | [--postgresql-database=POSTGRESQL_DATABASE --postgresql-hostname=POSTGRESQL_HOSTNAME --postgresql-port=POSTGRESQL_PORT --postgresql-username=POSTGRESQL_USERNAME (--postgresql-password=POSTGRESQL_PASSWORD | --postgresql-prompt-for-password | --postgresql-secret-manager-stored-password=POSTGRESQL_SECRET_MANAGER_STORED_PASSWORD) : [--postgresql-ca-certificate=POSTGRESQL_CA_CERTIFICATE : --postgresql-server-certificate-hostname=POSTGRESQL_SERVER_CERTIFICATE_HOSTNAME --postgresql-client-certificate=POSTGRESQL_CLIENT_CERTIFICATE --postgresql-client-key=POSTGRESQL_CLIENT_KEY]] | --salesforce-domain=SALESFORCE_DOMAIN (--salesforce-oauth2-client-id=SALESFORCE_OAUTH2_CLIENT_ID (--salesforce-oauth2-client-secret=SALESFORCE_OAUTH2_CLIENT_SECRET | --salesforce-prompt-for-oauth2-client-secret | --salesforce-secret-manager-stored-oauth2-client-secret=SALESFORCE_SECRET_MANAGER_STORED_OAUTH2_CLIENT_SECRET) | --salesforce-username=SALESFORCE_USERNAME (--salesforce-password=SALESFORCE_PASSWORD | --salesforce-prompt-for-password | --salesforce-secret-manager-stored-password=SALESFORCE_SECRET_MANAGER_STORED_PASSWORD) (--salesforce-prompt-for-security-token | --salesforce-secret-manager-stored-security-token=SALESFORCE_SECRET_MANAGER_STORED_SECURITY_TOKEN | --salesforce-security-token=SALESFORCE_SECURITY_TOKEN)) | --salesforce-marketing-cloud-oauth-client-id=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_ID --salesforce-marketing-cloud-subdomain=SALESFORCE_MARKETING_CLOUD_SUBDOMAIN (--salesforce-marketing-cloud-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_SECRET | --salesforce-marketing-cloud-prompt-for-oauth-client-secret | --salesforce-marketing-cloud-secret-manager-stored-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET) | --servicenow-instance=SERVICENOW_INSTANCE (--servicenow-oauth-client-id=SERVICENOW_OAUTH_CLIENT_ID (--servicenow-oauth-client-secret=SERVICENOW_OAUTH_CLIENT_SECRET | --servicenow-prompt-for-oauth-client-secret | --servicenow-secret-manager-stored-oauth-client-secret=SERVICENOW_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET) | --servicenow-username=SERVICENOW_USERNAME (--servicenow-password=SERVICENOW_PASSWORD | --servicenow-prompt-for-password | --servicenow-secret-manager-stored-password=SERVICENOW_SECRET_MANAGER_STORED_PASSWORD)) | [--spanner-database=SPANNER_DATABASE : --spanner-host=SPANNER_HOST] | --sqlserver-database=SQLSERVER_DATABASE --sqlserver-hostname=SQLSERVER_HOSTNAME --sqlserver-port=SQLSERVER_PORT --sqlserver-username=SQLSERVER_USERNAME (--sqlserver-password=SQLSERVER_PASSWORD | --sqlserver-prompt-for-password | --sqlserver-secret-manager-stored-password=SQLSERVER_SECRET_MANAGER_STORED_PASSWORD)]
        [--private-connection=PRIVATE_CONNECTION | --static-ip-connectivity
          | [--forward-ssh-hostname=FORWARD_SSH_HOSTNAME
          --forward-ssh-username=FORWARD_SSH_USERNAME
          (--forward-ssh-password=FORWARD_SSH_PASSWORD
          | --forward-ssh-private-key=FORWARD_SSH_PRIVATE_KEY)
          : --forward-ssh-port=FORWARD_SSH_PORT; default=22]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Datastream connection profile

EXAMPLES
    To create a connection profile for Oracle:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=oracle \
          --oracle-prompt-for-password --oracle-username=fakeuser \
          --display-name=my-profile --oracle-hostname=35.188.150.50 \
          --oracle-port=1521 --database-service=ORCL \
          --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for MySQL:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=mysql \
          --mysql-prompt-for-password --mysql-username=fakeuser \
          --display-name=my-profile --mysql-hostname=35.188.150.50 \
          --mysql-port=3306 --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for PostgreSQL:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=postgresql \
          --postgresql-prompt-for-password \
          --postgresql-username=fakeuser --display-name=my-profile \
          --postgresql-hostname=35.188.150.50 --postgresql-port=5432 \
          --postgresql-database=db --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for SQL Server:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=sqlserver \
          --sqlserver-prompt-for-password \
          --sqlserver-username=fakeuser --display-name=my-profile \
          --sqlserver-hostname=35.188.150.50 --sqlserver-port=1433 \
          --sqlserver-database=db --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for Salesforce using Username, Password and
    Security Token:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=salesforce \
          --salesforce-prompt-for-password \
          --salesforce-username=fakeuser \
          --salesforce-prompt-for-security-token \
          --display-name=my-profile \
          --salesforce-domain=fakecompany.my.salesforce.com \
          --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for Salesforce using OAuth:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=salesforce \
          --salesforce-prompt-for-oauth2-client-secret \
          --salesforce-oauth2-client-id=fake-client-id \
          --display-name=my-profile \
          --salesforce-domain=fakecompany.my.salesforce.com \
          --static-ip-connectivity \
          --project=PROJECT_ID

    To create a connection profile for Spanner:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=spanner \
          --spanner-database=projects/PROJECT_ID/instances/fake-instance/databases/fake-database --display-name=my-profile \
          --project=PROJECT_ID

    To create a connection profile for Google Cloud Storage:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=google-cloud-storage \
          --bucket=fake-bucket --root-path=/root/path \
          --display-name=my-profile \
          --project=PROJECT_ID

    To create a connection profile for BigQuery:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=bigquery --display-name=my-profile \
          --project=PROJECT_ID

    To create a connection profile for MongoDB:

        $ gcloud datastream connection-profiles create CONNECTION_PROFILE \
          --location=us-central1 --type=mongodb \
          --mongodb-prompt-for-password --mongodb-username=fakeuser \
          --display-name=my-profile \
          --mongodb-host-addresses=35.188.150.50:27017 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection profile resource - The connection profile to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument connection_profile on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION_PROFILE
          ID of the connection_profile or fully qualified identifier for the
          connection_profile.

          To set the connection_profile attribute:
          + provide the argument connection_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the connection_profile.

          To set the location attribute:
          + provide the argument connection_profile on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Friendly name for the connection profile.

     --type=TYPE
        Type can be MYSQL, ORACLE, POSTGRESQL, SQLSERVER, SALESFORCE, SPANNER,
        MONGODB, GOOGLE-CLOUD-STORAGE, BIGQUERY, DATAVERSE,
        SALESFORCE-MARKETING-CLOUD or SERVICENOW

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --force
        Create the connection profile without validating it.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --bucket=BUCKET
          The full project and resource path for Cloud Storage bucket including
          the name.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --root-path=ROOT_PATH
          The root path inside the Cloud Storage bucket.

       --database-service=DATABASE_SERVICE
          Database service for the Oracle connection.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oracle-hostname=ORACLE_HOSTNAME
          IP or hostname of the oracle source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oracle-port=ORACLE_PORT
          Network port of the oracle source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oracle-username=ORACLE_USERNAME
          Username Datastream will use to connect to the database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --oracle-password=ORACLE_PASSWORD
            Password for the user that Datastream will be using to connect to
            the database. This field is not returned on request, and the value
            is encrypted when stored in Datastream.

         --oracle-prompt-for-password
            Prompt for the password used to connect to the database.

         --oracle-secret-manager-stored-password=ORACLE_SECRET_MANAGER_STORED_PASSWORD
            Path to secret manager, storing the password for the user used to
            connect to the database.

       --oracle-ca-certificate=ORACLE_CA_CERTIFICATE
          PEM-encoded certificate of the CA that signed the source database
          server's certificate.

       --oracle-server-certificate-distinguished-name=ORACLE_SERVER_CERTIFICATE_DISTINGUISHED_NAME
          The distinguished name (DN) mentioned in the server certificate. This
          corresponds to the SSL_SERVER_CERT_DN sqlnet parameter. If this field
          is not provided, the DN matching is not enforced.

       --dataverse-environment-url=DATAVERSE_ENVIRONMENT_URL
          Environment URL of the Microsoft Dataverse instance. Example:
          'myenv.crm.dynamics.com'

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --dataverse-oauth-client-id=DATAVERSE_OAUTH_CLIENT_ID
          OAuth 2.0 Client ID used to connect to Dataverse.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --dataverse-tenant-id=DATAVERSE_TENANT_ID
          Tenant ID of the Microsoft Dataverse instance.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --dataverse-oauth-client-secret=DATAVERSE_OAUTH_CLIENT_SECRET
            OAuth 2.0 Client secret used to connect to Dataverse.

         --dataverse-prompt-for-oauth-client-secret
            Prompt for the OAuth 2.0 Client secret used to connect to
            Dataverse.

         --dataverse-secret-manager-stored-oauth-client-secret=DATAVERSE_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET
            Path to secret manager, storing the OAuth 2.0 Client secret used to
            connect to Dataverse.

       --mongodb-host-addresses=IPv4_ADDRESS_OR_HOSTNAME:PORT,[...]
          IP or hostname and port of the MongoDB source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mongodb-username=MONGODB_USERNAME
          Username Datastream will use to connect to the database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mongodb-additional-options=[MONGODB_PROFILE_ADDITIONAL_OPTIONS,...]
          Specifies additional options for the MongoDB connection.

       --mongodb-direct-connection
          Connect to the mongodb hosts directly and do not try to resolve any
          of the replicas from the replica set.

       --mongodb-replica-set=MONGODB_REPLICA_SET
          Replica set of the MongoDB source database.

       Exactly one of these must be specified:

         --mongodb-password=MONGODB_PASSWORD
            Password for the user that Datastream will be using to connect to
            the database. This field is not returned on request, and the value
            is encrypted when stored in Datastream.

         --mongodb-prompt-for-password
            Prompt for the password used to connect to the database.

         --mongodb-secret-manager-stored-password=MONGODB_SECRET_MANAGER_STORED_PASSWORD
            Path to secret manager, storing the password for the user used to
            connect to the database.

       Exactly one of these must be specified:

         --mongodb-srv-connection-format
            SRV Connection format for the MongoDB source database.

         --mongodb-standard-connection-format
            Standard connection format for the MongoDB source database.

       --mongodb-ca-certificate=MONGODB_CA_CERTIFICATE
          x509 PEM-encoded certificate of the CA that signed the source
          database server's certificate. The replica will use this certificate
          to verify it's connecting to the right host.

       --mongodb-tls
          Enable Transport Layer Security for the monogodb connection.

       --mysql-hostname=MYSQL_HOSTNAME
          IP or hostname of the MySQL source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mysql-port=MYSQL_PORT
          Network port of the MySQL source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mysql-username=MYSQL_USERNAME
          Username Datastream will use to connect to the database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --mysql-password=MYSQL_PASSWORD
            Password for the user that Datastream will be using to connect to
            the database. This field is not returned on request, and the value
            is encrypted when stored in Datastream.

         --mysql-prompt-for-password
            Prompt for the password used to connect to the database.

         --mysql-secret-manager-stored-password=MYSQL_SECRET_MANAGER_STORED_PASSWORD
            Path to secret manager, storing the password for the user used to
            connect to the database.

       --ca-certificate=CA_CERTIFICATE
          x509 PEM-encoded certificate of the CA that signed the source
          database server's certificate. The replica will use this certificate
          to verify it's connecting to the right host.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --client-certificate=CLIENT_CERTIFICATE
          x509 PEM-encoded certificate that will be used by the replica to
          authenticate against the source database server.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --client-key=CLIENT_KEY
          Unencrypted PKCS#1 or PKCS#8 PEM-encoded private key associated with
          the Client Certificate.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-database=POSTGRESQL_DATABASE
          Database service for the PostgreSQL connection.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-hostname=POSTGRESQL_HOSTNAME
          IP or hostname of the PostgreSQL source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-port=POSTGRESQL_PORT
          Network port of the PostgreSQL source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-username=POSTGRESQL_USERNAME
          Username Datastream will use to connect to the database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --postgresql-password=POSTGRESQL_PASSWORD
            Password for the user that Datastream will be using to connect to
            the database. This field is not returned on request, and the value
            is encrypted when stored in Datastream.

         --postgresql-prompt-for-password
            Prompt for the password used to connect to the database.

         --postgresql-secret-manager-stored-password=POSTGRESQL_SECRET_MANAGER_STORED_PASSWORD
            Path to secret manager, storing the password for the user used to
            connect to the database.

       --postgresql-ca-certificate=POSTGRESQL_CA_CERTIFICATE
          x509 PEM-encoded certificate of the CA that signed the source
          database server's certificate. The replica will use this certificate
          to verify it's connecting to the right host.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-server-certificate-hostname=POSTGRESQL_SERVER_CERTIFICATE_HOSTNAME
          The hostname mentioned in the Subject or SAN extension of the server
          certificate. If this field is not provided, the hostname in the
          server certificate is not validated.

       --postgresql-client-certificate=POSTGRESQL_CLIENT_CERTIFICATE
          x509 PEM-encoded certificate that will be used by the replica to
          authenticate against the source database server.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --postgresql-client-key=POSTGRESQL_CLIENT_KEY
          Unencrypted PKCS#1 or PKCS#8 PEM-encoded private key associated with
          the Client Certificate.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --salesforce-domain=SALESFORCE_DOMAIN
          Domain of the Salesforce organization. For example,
          'myorg.my.salesforce.com'

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --salesforce-oauth2-client-id=SALESFORCE_OAUTH2_CLIENT_ID
            OAuth 2.0 Client ID used to connect to Salesforce.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Exactly one of these must be specified:

           --salesforce-oauth2-client-secret=SALESFORCE_OAUTH2_CLIENT_SECRET
              OAuth 2.0 Client secret used to connect to Salesforce.

           --salesforce-prompt-for-oauth2-client-secret
              Prompt for the OAuth 2.0 Client secret used to connect to
              Salesforce.

           --salesforce-secret-manager-stored-oauth2-client-secret=SALESFORCE_SECRET_MANAGER_STORED_OAUTH2_CLIENT_SECRET
              Path to secret manager, storing the OAuth 2.0 Client secret used
              to connect to Salesforce.

         --salesforce-username=SALESFORCE_USERNAME
            Username Datastream will use to connect to the database.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Exactly one of these must be specified:

           --salesforce-password=SALESFORCE_PASSWORD
              Password for the user that Datastream will be using to connect to
              Salesforce. This field is not returned on request, and the value
              is encrypted when stored in Datastream.

           --salesforce-prompt-for-password
              Prompt for the password used to connect to Salesforce.

           --salesforce-secret-manager-stored-password=SALESFORCE_SECRET_MANAGER_STORED_PASSWORD
              Path to secret manager, storing the password for the user used to
              connect to Salesforce.

         Exactly one of these must be specified:

           --salesforce-prompt-for-security-token
              Prompt for the security token used to connect to Salesforce.

           --salesforce-secret-manager-stored-security-token=SALESFORCE_SECRET_MANAGER_STORED_SECURITY_TOKEN
              Path to secret manager, storing the security token used to
              connect to Salesforce.

           --salesforce-security-token=SALESFORCE_SECURITY_TOKEN
              Security token for the user that Datastream will be using to
              connect to Salesforce.

       --salesforce-marketing-cloud-oauth-client-id=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_ID
          OAuth 2.0 Client ID used to connect to Salesforce Marketing Cloud.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --salesforce-marketing-cloud-subdomain=SALESFORCE_MARKETING_CLOUD_SUBDOMAIN
          Subdomain for the Salesforce Marketing Cloud connection.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --salesforce-marketing-cloud-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_SECRET
            OAuth 2.0 Client secret used to connect to Salesforce Marketing
            Cloud.

         --salesforce-marketing-cloud-prompt-for-oauth-client-secret
            Prompt for the OAuth 2.0 Client secret used to connect to
            Salesforce Marketing Cloud.

         --salesforce-marketing-cloud-secret-manager-stored-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET
            Path to secret manager, storing the OAuth 2.0 Client secret used to
            connect to Salesforce Marketing Cloud.

       --servicenow-instance=SERVICENOW_INSTANCE
          The instance of the ServiceNow account.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --servicenow-oauth-client-id=SERVICENOW_OAUTH_CLIENT_ID
            OAuth 2.0 Client ID used to connect to ServiceNow.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Exactly one of these must be specified:

           --servicenow-oauth-client-secret=SERVICENOW_OAUTH_CLIENT_SECRET
              OAuth 2.0 Client secret used to connect to ServiceNow.

           --servicenow-prompt-for-oauth-client-secret
              Prompt for the OAuth 2.0 Client secret used to connect to
              ServiceNow.

           --servicenow-secret-manager-stored-oauth-client-secret=SERVICENOW_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET
              Path to secret manager, storing the OAuth 2.0 Client secret used
              to connect to ServiceNow.

         --servicenow-username=SERVICENOW_USERNAME
            Username used to connect to ServiceNow.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Exactly one of these must be specified:

           --servicenow-password=SERVICENOW_PASSWORD
              Password used to connect to ServiceNow.

           --servicenow-prompt-for-password
              Prompt for the password used to connect to ServiceNow.

           --servicenow-secret-manager-stored-password=SERVICENOW_SECRET_MANAGER_STORED_PASSWORD
              Path to secret manager, storing the password used to connect to
              ServiceNow.

       --spanner-database=SPANNER_DATABASE
          The full project and resource path for Spanner database. Format:
          projects/{project}/instances/{instance}/databases/{database}.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --spanner-host=SPANNER_HOST
          The regional Spanner endpoint. Format:
          https://spanner.{region}.rep.googleapis.com.

       --sqlserver-database=SQLSERVER_DATABASE
          Database service for the SQL Server connection.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --sqlserver-hostname=SQLSERVER_HOSTNAME
          IP or hostname of the SQL Server source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --sqlserver-port=SQLSERVER_PORT
          Network port of the SQL Server source database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --sqlserver-username=SQLSERVER_USERNAME
          Username Datastream will use to connect to the database.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Exactly one of these must be specified:

         --sqlserver-password=SQLSERVER_PASSWORD
            Password for the user that Datastream will be using to connect to
            the database. This field is not returned on request, and the value
            is encrypted when stored in Datastream.

         --sqlserver-prompt-for-password
            Prompt for the password used to connect to the database.

         --sqlserver-secret-manager-stored-password=SQLSERVER_SECRET_MANAGER_STORED_PASSWORD
            Path to secret manager, storing the password for the user used to
            connect to the database.

     At most one of these can be specified:

         Private connection resource - Resource ID of the private connection.
         This represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
         + provide the argument --private-connection on the command line with
           a fully specified name;
         + provide the argument --project on the command line;
         + set the property core/project.

       To set the location attribute:
        + provide the argument --private-connection on the command line with
          a fully specified name;
        + provide the argument --location on the command line.

         --private-connection=PRIVATE_CONNECTION
            ID of the private_connection or fully qualified identifier for the
            private_connection.

            To set the private_connection attribute:
         + provide the argument --private-connection on the command line.

       --static-ip-connectivity
          use static ip connectivity

       Or at least one of these can be specified:

         --forward-ssh-hostname=FORWARD_SSH_HOSTNAME
            Hostname for the SSH tunnel.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --forward-ssh-username=FORWARD_SSH_USERNAME
            Username for the SSH tunnel.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --forward-ssh-port=FORWARD_SSH_PORT; default=22
            Port for the SSH tunnel, default value is 22.

         Exactly one of these must be specified:

           --forward-ssh-password=FORWARD_SSH_PASSWORD
              SSH password.

           --forward-ssh-private-key=FORWARD_SSH_PRIVATE_KEY
              SSH private key.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream connection-profiles create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud datastream connection-profiles create CONNECTION_PROFILE \
    --location=us-central1 \
    --type=spanner \
    --spanner-database=projects/PROJECT_ID/instances/fake-instance/databases/fake-database \
    --display-name=my-profile \
    --project=PROJECT_ID

gcloud datastream connection-profiles create CONNECTION_PROFILE \
    --location=us-central1 \
    --type=mongodb \
    --mongodb-prompt-for-password \
    --mongodb-username=fakeuser \
    --display-name=my-profile \
    --mongodb-host-addresses=35.188.150.50:27017 \
    --mongodb-standard-connection-format \
    --project=PROJECT_ID
```

### gcloud datastream connection-profiles delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream connection-profiles delete - delete a Datastream
        connection profile

SYNOPSIS
    gcloud datastream connection-profiles delete
        (CONNECTION_PROFILE : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a connection profile.

EXAMPLES
    To delete a connection profile:

        $ gcloud datastream connection-profiles delete CONNECTION_PROFILE \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection profile resource - Connection profile resource - Connection
     profile to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument connection_profile on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION_PROFILE
          ID of the connection_profile or fully qualified identifier for the
          connection_profile.

          To set the connection_profile attribute:
          + provide the argument connection_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument connection_profile on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream connection-profiles delete
```

### gcloud datastream connection-profiles describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_PROFILE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream connection-profiles describe - show details about a
        Datastream connection profile

SYNOPSIS
    gcloud datastream connection-profiles describe
        (CONNECTION_PROFILE : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a connection profile.

EXAMPLES
    To show details about a connection profile, run:

        $ gcloud datastream connection-profiles describe \
            CONNECTION_PROFILE_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connection profile resource - The connection profile you want to get the
     details of. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument connection_profile on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTION_PROFILE
          ID of the connection_profile or fully qualified identifier for the
          connection_profile.

          To set the connection_profile attribute:
          + provide the argument connection_profile on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resources.

          To set the location attribute:
          + provide the argument connection_profile on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream connection-profiles describe
```

### gcloud datastream connection-profiles discover

Adapted (not in the official docs): in this help text, the `discover` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream connection-profiles discover - discover a Datastream
        connection profile

SYNOPSIS
    gcloud datastream connection-profiles discover --location=LOCATION
        (--connection-profile-name=CONNECTION_PROFILE_NAME
          | --connection-profile-object-file=CONNECTION_PROFILE_OBJECT_FILE)
        [--endpoint-mode=ENDPOINT_MODE]
        [--full-hierarchy | --hierarchy-depth=HIERARCHY_DEPTH]
        [--mysql-rdbms-file=MYSQL_RDBMS_FILE
          | --oracle-rdbms-file=ORACLE_RDBMS_FILE
          | --postgresql-rdbms-file=POSTGRESQL_RDBMS_FILE
          | --sqlserver-rdbms-file=SQLSERVER_RDBMS_FILE]
        [--recursive | --recursive-depth=RECURSIVE_DEPTH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Discover data objects accessible from a Datastream connection profile

EXAMPLES
    To discover an existing connection profile:

        $ gcloud datastream connection-profiles discover \
          CONNECTION_PROFILE --location=us-central1 \
          --connection-profile-name=some-cp --recursive=true \
          --project=PROJECT_ID

    To discover a non-existing connection profile:

        $ gcloud datastream connection-profiles discover \
          CONNECTION_PROFILE --location=us-central1 \
          --connection-profile-object-file=path/to/yaml/or/json/file \
          --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The location you want to list the connection profiles
     for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

     Exactly one of these must be specified:

         Connection profile resource - Resource ID of the connection profile.
         This represents a Cloud resource. (NOTE) Some attributes are not given
         arguments in this group but can be set in other ways.

         To set the project attribute:
         + provide the argument --connection-profile-name on the command line
           with a fully specified name;
         + provide the argument --project on the command line;
         + set the property core/project.

       To set the location attribute:
        + provide the argument --connection-profile-name on the command line
          with a fully specified name;
        + provide the argument --location on the command line.

         --connection-profile-name=CONNECTION_PROFILE_NAME
            ID of the connection_profile or fully qualified identifier for the
            connection_profile.

            To set the connection_profile attribute:
         + provide the argument --connection-profile-name on the command
           line.

       --connection-profile-object-file=CONNECTION_PROFILE_OBJECT_FILE
          Path to a YAML (or JSON) file containing the configuration for a
          connection profile object. If you pass - as the value of the flag the
          file content will be read from stdin.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     At most one of these can be specified:

       --full-hierarchy
          Whether to retrieve the full hierarchy of data objects (TRUE) or only
          the current level (FALSE).

       --hierarchy-depth=HIERARCHY_DEPTH
          The number of hierarchy levels below the current level to be
          retrieved.

     At most one of these can be specified:

       --mysql-rdbms-file=MYSQL_RDBMS_FILE
          Path to a YAML (or JSON) file containing the MySQL RDBMS to enrich
          with child data objects and metadata. If you pass - as the value of
          the flag the file content will be read from stdin.

       --oracle-rdbms-file=ORACLE_RDBMS_FILE
          Path to a YAML (or JSON) file containing the Oracle RDBMS to enrich
          with child data objects and metadata. If you pass - as the value of
          the flag the file content will be read from stdin.

       --postgresql-rdbms-file=POSTGRESQL_RDBMS_FILE
          Path to a YAML (or JSON) file containing the PostgreSQL RDBMS to
          enrich with child data objects and metadata. If you pass - as the
          value of the flag the file content will be read from stdin.

       --sqlserver-rdbms-file=SQLSERVER_RDBMS_FILE
          Path to a YAML (or JSON) file containing the SQL Server RDBMS to
          enrich with child data objects and metadata. If you pass - as the
          value of the flag the file content will be read from stdin.

     At most one of these can be specified:

       --recursive
          (DEPRECATED) Whether to retrieve the full hierarchy of data objects
          (TRUE) or only the current level (FALSE).

          The --recursive option is deprecated; use --full-hierarchy instead.

       --recursive-depth=RECURSIVE_DEPTH
          (DEPRECATED) The number of hierarchy levels below the current level
          to be retrieved.

          The --recursive-depth option is deprecated; use --hierarchy-depth
          instead.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream connection-profiles discover
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud datastream connection-profiles discover \
    --location=us-central1 \
    --connection-profile-name=some-cp \
    --full-hierarchy \
    --project=PROJECT_ID

gcloud datastream connection-profiles discover \
    --location=us-central1 \
    --connection-profile-object-file=path/to/yaml/or/json/file \
    --project=PROJECT_ID
```

### gcloud datastream connection-profiles list

```text
NAME
    gcloud datastream connection-profiles list - list Datastream connection
        profiles

SYNOPSIS
    gcloud datastream connection-profiles list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List connection profiles.

EXAMPLES
    To list all connection profiles in a project and location 'us-central1',
    run:

        $ gcloud datastream connection-profiles list --location=us-central1

REQUIRED FLAGS
     Location resource - The location you want to list the connection profiles
     for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream connection-profiles list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream connection-profiles create` | `CONNECTION_PROFILE` | POSITIONAL ARGUMENTS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream connection-profiles create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the connection\_profile. |
| `gcloud datastream connection-profiles create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly name for the connection profile. |
| `gcloud datastream connection-profiles create` | `--type=TYPE` | REQUIRED FLAGS | Type can be MYSQL, ORACLE, POSTGRESQL, SQLSERVER, SALESFORCE, SPANNER, MONGODB, GOOGLE-CLOUD-STORAGE, BIGQUERY, DATAVERSE, SALESFORCE-MARKETING-CLOUD or SERVICENOW |
| `gcloud datastream connection-profiles create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream connection-profiles create` | `--force` | OPTIONAL FLAGS | Create the connection profile without validating it. |
| `gcloud datastream connection-profiles create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud datastream connection-profiles create` | `--bucket=BUCKET` | OPTIONAL FLAGS | The full project and resource path for Cloud Storage bucket including the name. |
| `gcloud datastream connection-profiles create` | `--root-path=ROOT_PATH` | OPTIONAL FLAGS | The root path inside the Cloud Storage bucket. |
| `gcloud datastream connection-profiles create` | `--database-service=DATABASE_SERVICE` | OPTIONAL FLAGS | Database service for the Oracle connection. |
| `gcloud datastream connection-profiles create` | `--oracle-hostname=ORACLE_HOSTNAME` | OPTIONAL FLAGS | IP or hostname of the oracle source database. |
| `gcloud datastream connection-profiles create` | `--oracle-port=ORACLE_PORT` | OPTIONAL FLAGS | Network port of the oracle source database. |
| `gcloud datastream connection-profiles create` | `--oracle-username=ORACLE_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--oracle-password=ORACLE_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to the database. |
| `gcloud datastream connection-profiles create` | `--oracle-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--oracle-secret-manager-stored-password=ORACLE_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--oracle-ca-certificate=ORACLE_CA_CERTIFICATE` | OPTIONAL FLAGS | PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `gcloud datastream connection-profiles create` | `--oracle-server-certificate-distinguished-name=ORACLE_SERVER_CERTIFICATE_DISTINGUISHED_NAME` | OPTIONAL FLAGS | The distinguished name (DN) mentioned in the server certificate. |
| `gcloud datastream connection-profiles create` | `--dataverse-environment-url=DATAVERSE_ENVIRONMENT_URL` | OPTIONAL FLAGS | Environment URL of the Microsoft Dataverse instance. |
| `gcloud datastream connection-profiles create` | `--dataverse-oauth-client-id=DATAVERSE_OAUTH_CLIENT_ID` | OPTIONAL FLAGS | OAuth 2.0 Client ID used to connect to Dataverse. |
| `gcloud datastream connection-profiles create` | `--dataverse-tenant-id=DATAVERSE_TENANT_ID` | OPTIONAL FLAGS | Tenant ID of the Microsoft Dataverse instance. |
| `gcloud datastream connection-profiles create` | `--dataverse-oauth-client-secret=DATAVERSE_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | OAuth 2.0 Client secret used to connect to Dataverse. |
| `gcloud datastream connection-profiles create` | `--dataverse-prompt-for-oauth-client-secret` | OPTIONAL FLAGS | Prompt for the OAuth 2.0 Client secret used to connect to Dataverse. |
| `gcloud datastream connection-profiles create` | `--dataverse-secret-manager-stored-oauth-client-secret=DATAVERSE_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | Path to secret manager, storing the OAuth 2.0 Client secret used to connect to Dataverse. |
| `gcloud datastream connection-profiles create` | `--mongodb-host-addresses=IPv4_ADDRESS_OR_HOSTNAME:PORT,[...]` | OPTIONAL FLAGS | IP or hostname and port of the MongoDB source database. |
| `gcloud datastream connection-profiles create` | `--mongodb-username=MONGODB_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mongodb-additional-options=[MONGODB_PROFILE_ADDITIONAL_OPTIONS,...]` | OPTIONAL FLAGS | Specifies additional options for the MongoDB connection. |
| `gcloud datastream connection-profiles create` | `--mongodb-direct-connection` | OPTIONAL FLAGS | Connect to the mongodb hosts directly and do not try to resolve any of the replicas from the replica set. |
| `gcloud datastream connection-profiles create` | `--mongodb-replica-set=MONGODB_REPLICA_SET` | OPTIONAL FLAGS | Replica set of the MongoDB source database. |
| `gcloud datastream connection-profiles create` | `--mongodb-password=MONGODB_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mongodb-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mongodb-secret-manager-stored-password=MONGODB_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mongodb-srv-connection-format` | OPTIONAL FLAGS | SRV Connection format for the MongoDB source database. |
| `gcloud datastream connection-profiles create` | `--mongodb-standard-connection-format` | OPTIONAL FLAGS | Standard connection format for the MongoDB source database. |
| `gcloud datastream connection-profiles create` | `--mongodb-ca-certificate=MONGODB_CA_CERTIFICATE` | OPTIONAL FLAGS | x509 PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `gcloud datastream connection-profiles create` | `--mongodb-tls` | OPTIONAL FLAGS | Enable Transport Layer Security for the monogodb connection. |
| `gcloud datastream connection-profiles create` | `--mysql-hostname=MYSQL_HOSTNAME` | OPTIONAL FLAGS | IP or hostname of the MySQL source database. |
| `gcloud datastream connection-profiles create` | `--mysql-port=MYSQL_PORT` | OPTIONAL FLAGS | Network port of the MySQL source database. |
| `gcloud datastream connection-profiles create` | `--mysql-username=MYSQL_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mysql-password=MYSQL_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mysql-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--mysql-secret-manager-stored-password=MYSQL_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--ca-certificate=CA_CERTIFICATE` | OPTIONAL FLAGS | x509 PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `gcloud datastream connection-profiles create` | `--client-certificate=CLIENT_CERTIFICATE` | OPTIONAL FLAGS | x509 PEM-encoded certificate that will be used by the replica to authenticate against the source database server. |
| `gcloud datastream connection-profiles create` | `--client-key=CLIENT_KEY` | OPTIONAL FLAGS | Unencrypted PKCS#1 or PKCS#8 PEM-encoded private key associated with the Client Certificate. |
| `gcloud datastream connection-profiles create` | `--postgresql-database=POSTGRESQL_DATABASE` | OPTIONAL FLAGS | Database service for the PostgreSQL connection. |
| `gcloud datastream connection-profiles create` | `--postgresql-hostname=POSTGRESQL_HOSTNAME` | OPTIONAL FLAGS | IP or hostname of the PostgreSQL source database. |
| `gcloud datastream connection-profiles create` | `--postgresql-port=POSTGRESQL_PORT` | OPTIONAL FLAGS | Network port of the PostgreSQL source database. |
| `gcloud datastream connection-profiles create` | `--postgresql-username=POSTGRESQL_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--postgresql-password=POSTGRESQL_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to the database. |
| `gcloud datastream connection-profiles create` | `--postgresql-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--postgresql-secret-manager-stored-password=POSTGRESQL_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--postgresql-ca-certificate=POSTGRESQL_CA_CERTIFICATE` | OPTIONAL FLAGS | x509 PEM-encoded certificate of the CA that signed the source database server's certificate. |
| `gcloud datastream connection-profiles create` | `--postgresql-server-certificate-hostname=POSTGRESQL_SERVER_CERTIFICATE_HOSTNAME` | OPTIONAL FLAGS | The hostname mentioned in the Subject or SAN extension of the server certificate. |
| `gcloud datastream connection-profiles create` | `--postgresql-client-certificate=POSTGRESQL_CLIENT_CERTIFICATE` | OPTIONAL FLAGS | x509 PEM-encoded certificate that will be used by the replica to authenticate against the source database server. |
| `gcloud datastream connection-profiles create` | `--postgresql-client-key=POSTGRESQL_CLIENT_KEY` | OPTIONAL FLAGS | Unencrypted PKCS#1 or PKCS#8 PEM-encoded private key associated with the Client Certificate. |
| `gcloud datastream connection-profiles create` | `--salesforce-domain=SALESFORCE_DOMAIN` | OPTIONAL FLAGS | Domain of the Salesforce organization. |
| `gcloud datastream connection-profiles create` | `--salesforce-oauth2-client-id=SALESFORCE_OAUTH2_CLIENT_ID` | OPTIONAL FLAGS | OAuth 2.0 Client ID used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-oauth2-client-secret=SALESFORCE_OAUTH2_CLIENT_SECRET` | OPTIONAL FLAGS | OAuth 2.0 Client secret used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-prompt-for-oauth2-client-secret` | OPTIONAL FLAGS | Prompt for the OAuth 2.0 Client secret used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-secret-manager-stored-oauth2-client-secret=SALESFORCE_SECRET_MANAGER_STORED_OAUTH2_CLIENT_SECRET` | OPTIONAL FLAGS | Path to secret manager, storing the OAuth 2.0 Client secret used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-username=SALESFORCE_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--salesforce-password=SALESFORCE_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-secret-manager-stored-password=SALESFORCE_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-prompt-for-security-token` | OPTIONAL FLAGS | Prompt for the security token used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-secret-manager-stored-security-token=SALESFORCE_SECRET_MANAGER_STORED_SECURITY_TOKEN` | OPTIONAL FLAGS | Path to secret manager, storing the security token used to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-security-token=SALESFORCE_SECURITY_TOKEN` | OPTIONAL FLAGS | Security token for the user that Datastream will be using to connect to Salesforce. |
| `gcloud datastream connection-profiles create` | `--salesforce-marketing-cloud-oauth-client-id=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_ID` | OPTIONAL FLAGS | OAuth 2.0 Client ID used to connect to Salesforce Marketing Cloud. |
| `gcloud datastream connection-profiles create` | `--salesforce-marketing-cloud-subdomain=SALESFORCE_MARKETING_CLOUD_SUBDOMAIN` | OPTIONAL FLAGS | Subdomain for the Salesforce Marketing Cloud connection. |
| `gcloud datastream connection-profiles create` | `--salesforce-marketing-cloud-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | OAuth 2.0 Client secret used to connect to Salesforce Marketing Cloud. |
| `gcloud datastream connection-profiles create` | `--salesforce-marketing-cloud-prompt-for-oauth-client-secret` | OPTIONAL FLAGS | Prompt for the OAuth 2.0 Client secret used to connect to Salesforce Marketing Cloud. |
| `gcloud datastream connection-profiles create` | `--salesforce-marketing-cloud-secret-manager-stored-oauth-client-secret=SALESFORCE_MARKETING_CLOUD_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | Path to secret manager, storing the OAuth 2.0 Client secret used to connect to Salesforce Marketing Cloud. |
| `gcloud datastream connection-profiles create` | `--servicenow-instance=SERVICENOW_INSTANCE` | OPTIONAL FLAGS | The instance of the ServiceNow account. |
| `gcloud datastream connection-profiles create` | `--servicenow-oauth-client-id=SERVICENOW_OAUTH_CLIENT_ID` | OPTIONAL FLAGS | OAuth 2.0 Client ID used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-oauth-client-secret=SERVICENOW_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | OAuth 2.0 Client secret used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-prompt-for-oauth-client-secret` | OPTIONAL FLAGS | Prompt for the OAuth 2.0 Client secret used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-secret-manager-stored-oauth-client-secret=SERVICENOW_SECRET_MANAGER_STORED_OAUTH_CLIENT_SECRET` | OPTIONAL FLAGS | Path to secret manager, storing the OAuth 2.0 Client secret used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-username=SERVICENOW_USERNAME` | OPTIONAL FLAGS | Username used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-password=SERVICENOW_PASSWORD` | OPTIONAL FLAGS | Password used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--servicenow-secret-manager-stored-password=SERVICENOW_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password used to connect to ServiceNow. |
| `gcloud datastream connection-profiles create` | `--spanner-database=SPANNER_DATABASE` | OPTIONAL FLAGS | The full project and resource path for Spanner database. |
| `gcloud datastream connection-profiles create` | `--spanner-host=SPANNER_HOST` | OPTIONAL FLAGS | The regional Spanner endpoint. |
| `gcloud datastream connection-profiles create` | `--sqlserver-database=SQLSERVER_DATABASE` | OPTIONAL FLAGS | Database service for the SQL Server connection. |
| `gcloud datastream connection-profiles create` | `--sqlserver-hostname=SQLSERVER_HOSTNAME` | OPTIONAL FLAGS | IP or hostname of the SQL Server source database. |
| `gcloud datastream connection-profiles create` | `--sqlserver-port=SQLSERVER_PORT` | OPTIONAL FLAGS | Network port of the SQL Server source database. |
| `gcloud datastream connection-profiles create` | `--sqlserver-username=SQLSERVER_USERNAME` | OPTIONAL FLAGS | Username Datastream will use to connect to the database. |
| `gcloud datastream connection-profiles create` | `--sqlserver-password=SQLSERVER_PASSWORD` | OPTIONAL FLAGS | Password for the user that Datastream will be using to connect to the database. |
| `gcloud datastream connection-profiles create` | `--sqlserver-prompt-for-password` | OPTIONAL FLAGS | Prompt for the password used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--sqlserver-secret-manager-stored-password=SQLSERVER_SECRET_MANAGER_STORED_PASSWORD` | OPTIONAL FLAGS | Path to secret manager, storing the password for the user used to connect to the database. |
| `gcloud datastream connection-profiles create` | `--private-connection=PRIVATE_CONNECTION` | OPTIONAL FLAGS | ID of the private\_connection or fully qualified identifier for the private\_connection. |
| `gcloud datastream connection-profiles create` | `--static-ip-connectivity` | OPTIONAL FLAGS | use static ip connectivity |
| `gcloud datastream connection-profiles create` | `--forward-ssh-hostname=FORWARD_SSH_HOSTNAME` | OPTIONAL FLAGS | Hostname for the SSH tunnel. |
| `gcloud datastream connection-profiles create` | `--forward-ssh-username=FORWARD_SSH_USERNAME` | OPTIONAL FLAGS | Username for the SSH tunnel. |
| `gcloud datastream connection-profiles create` | `--forward-ssh-port=FORWARD_SSH_PORT` | OPTIONAL FLAGS | Port for the SSH tunnel, default value is 22. Default: 22. |
| `gcloud datastream connection-profiles create` | `--forward-ssh-password=FORWARD_SSH_PASSWORD` | OPTIONAL FLAGS | SSH password. |
| `gcloud datastream connection-profiles create` | `--forward-ssh-private-key=FORWARD_SSH_PRIVATE_KEY` | OPTIONAL FLAGS | SSH private key. |
| `gcloud datastream connection-profiles delete` | `CONNECTION_PROFILE` | POSITIONAL ARGUMENTS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream connection-profiles delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream connection-profiles delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream connection-profiles describe` | `CONNECTION_PROFILE` | POSITIONAL ARGUMENTS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream connection-profiles describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream connection-profiles describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream connection-profiles discover` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud datastream connection-profiles discover` | `--connection-profile-name=CONNECTION_PROFILE_NAME` | REQUIRED FLAGS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream connection-profiles discover` | `--connection-profile-object-file=CONNECTION_PROFILE_OBJECT_FILE` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for a connection profile object. |
| `gcloud datastream connection-profiles discover` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream connection-profiles discover` | `--full-hierarchy` | OPTIONAL FLAGS | Whether to retrieve the full hierarchy of data objects (TRUE) or only the current level (FALSE). |
| `gcloud datastream connection-profiles discover` | `--hierarchy-depth=HIERARCHY_DEPTH` | OPTIONAL FLAGS | The number of hierarchy levels below the current level to be retrieved. |
| `gcloud datastream connection-profiles discover` | `--mysql-rdbms-file=MYSQL_RDBMS_FILE` | OPTIONAL FLAGS | Path to a YAML (or JSON) file containing the MySQL RDBMS to enrich with child data objects and metadata. |
| `gcloud datastream connection-profiles discover` | `--oracle-rdbms-file=ORACLE_RDBMS_FILE` | OPTIONAL FLAGS | Path to a YAML (or JSON) file containing the Oracle RDBMS to enrich with child data objects and metadata. |
| `gcloud datastream connection-profiles discover` | `--postgresql-rdbms-file=POSTGRESQL_RDBMS_FILE` | OPTIONAL FLAGS | Path to a YAML (or JSON) file containing the PostgreSQL RDBMS to enrich with child data objects and metadata. |
| `gcloud datastream connection-profiles discover` | `--sqlserver-rdbms-file=SQLSERVER_RDBMS_FILE` | OPTIONAL FLAGS | Path to a YAML (or JSON) file containing the SQL Server RDBMS to enrich with child data objects and metadata. |
| `gcloud datastream connection-profiles discover` | `--recursive` | OPTIONAL FLAGS | (DEPRECATED) Whether to retrieve the full hierarchy of data objects (TRUE) or only the current level (FALSE). |
| `gcloud datastream connection-profiles discover` | `--recursive-depth=RECURSIVE_DEPTH` | OPTIONAL FLAGS | (DEPRECATED) The number of hierarchy levels below the current level to be retrieved. |
| `gcloud datastream connection-profiles list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud datastream connection-profiles list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream connection-profiles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastream connection-profiles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datastream connection-profiles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datastream connection-profiles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastream connection-profiles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `discover` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `create` examples in `gcloud help` pass the passwords, the Salesforce security token and the Salesforce OAuth 2.0 client secret on the command line (`--oracle-password`, `--mysql-password`, `--postgresql-password`, `--sqlserver-password`, `--salesforce-password`, `--salesforce-security-token`, `--salesforce-oauth2-client-secret`, `--mongodb-password`, with the sample values `fakepassword`, `fakesecuritytoken`, `fakesecret`), where a real value stays in the shell history and is visible in the process list; the examples here, and the runnable form where the page has one, use `--oracle-prompt-for-password`, `--mysql-prompt-for-password`, `--postgresql-prompt-for-password`, `--sqlserver-prompt-for-password`, `--salesforce-prompt-for-password`, `--salesforce-prompt-for-security-token`, `--salesforce-prompt-for-oauth2-client-secret`, `--mongodb-prompt-for-password` instead, the alternatives that the SYNOPSIS of the same command lists in the same group (the help describes them as "Prompt for the ..." flags, for example "Prompt for the password used to connect to the database."), so gcloud asks for the value when the command runs. To read the value from Secret Manager instead, use the `--*-secret-manager-stored-*` flag of the same group (see FLAGS).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud datastream connection-profiles discover --recursive`: "The --recursive option is deprecated; use --full-hierarchy instead."; `gcloud datastream connection-profiles discover --recursive-depth`: "The --recursive-depth option is deprecated; use --hierarchy-depth instead.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the MongoDB `create` example omits the connection format, which the SYNOPSIS requires (`(--mongodb-srv-connection-format | --mongodb-standard-connection-format)`; gcloud 593.0.0 rejects the example), so the runnable form adds `--mongodb-standard-connection-format` (the example gives a host and port, not an SRV record).
- Corrected from the official docs (runnable form only; the help text above is verbatim): the `discover` examples pass a `CONNECTION_PROFILE` positional argument, but the SYNOPSIS of `discover` has no positional argument (the profile is named with `--connection-profile-name` or given with `--connection-profile-object-file`; gcloud 593.0.0: "unrecognized arguments: CONNECTION_PROFILE"); the runnable forms drop it.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the first `discover` example passes `--recursive=true`; `--recursive` is a boolean flag that takes no value (gcloud 593.0.0: "argument --recursive: ignored explicit argument 'true'"), and the help marks it as deprecated ("The --recursive option is deprecated; use --full-hierarchy instead."), so the runnable form uses `--full-hierarchy`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/connection-profiles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
