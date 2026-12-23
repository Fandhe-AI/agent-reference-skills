---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 4/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L41654-L41667 (shape `NotificationProperty`, lines 41654-41667 of the model file, verbatim):

```json
    "com.amazonaws.glue#NotificationProperty": {
      "type": "structure",
      "members": {
        "NotifyDelayAfter": {
          "target": "com.amazonaws.glue#NotifyDelayAfter",
          "traits": {
            "smithy.api#documentation": "<p>After a job run starts, the number of minutes to wait before\n      sending a job run delay notification.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies configuration properties of a notification.</p>"
      }
    },
```

## Options / Props

### Action

- Kind: structure
- Defines an action to be initiated by a trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a job to be run. |
| `Arguments` | map<string, string> | no |  | The job arguments used when this trigger fires. For this job run, they replace the default arguments set in the job definition itself.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the key-value pairs that Glue consumes to set up your job, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide. |
| `Timeout` | integer | no | range 1.. | The `JobRun` timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status. This overrides the timeout value set in the parent job.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this action. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies configuration properties of a job run notification. |
| `CrawlerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler to be used with this action. |

### AmazonRedshiftNodeData

- Kind: structure
- Specifies an Amazon Redshift node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessType` | string | no | pattern `^[A-Za-z0-9_-]*$` | The access type for the Redshift connection. Can be a direct connection or catalog connections. |
| `SourceType` | string | no | pattern `^[A-Za-z0-9_-]*$` | The source type to specify whether a specific table is the source or a custom query. |
| `Connection` | [Option](shapes-4.md#option) | no |  | The Glue connection to the Redshift cluster. |
| `Schema` | [Option](shapes-4.md#option) | no |  | The Redshift schema name when working with a direct connection. |
| `Table` | [Option](shapes-4.md#option) | no |  | The Redshift table name when working with a direct connection. |
| `CatalogDatabase` | [Option](shapes-4.md#option) | no |  | The name of the Glue Data Catalog database when working with a data catalog. |
| `CatalogTable` | [Option](shapes-4.md#option) | no |  | The Glue Data Catalog table name when working with a data catalog. |
| `CatalogRedshiftSchema` | string | no |  | The Redshift schema name when working with a data catalog. |
| `CatalogRedshiftTable` | string | no |  | The database table to read from. |
| `TempDir` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 path where temporary data can be staged when copying out of the database. |
| `IamRole` | [Option](shapes-4.md#option) | no |  | Optional. The role name use when connection to S3. The IAM role ill default to the role on the job when left blank. |
| `AdvancedOptions` | list<[AmazonRedshiftAdvancedOption](shapes-1.md#amazonredshiftadvancedoption)> | no |  | Optional values when connecting to the Redshift cluster. |
| `SampleQuery` | string | no |  | The SQL used to fetch the data from a Redshift sources when the SourceType is 'query'. |
| `PreAction` | string | no |  | The SQL used before a MERGE or APPEND with upsert is run. |
| `PostAction` | string | no |  | The SQL used before a MERGE or APPEND with upsert is run. |
| `Action` | string | no |  | Specifies how writing to a Redshift cluser will occur. |
| `TablePrefix` | string | no | pattern `^[A-Za-z0-9_-]*$` | Specifies the prefix to a table. |
| `Upsert` | boolean | no | model default `false` | The action used on Redshift sinks when doing an APPEND. |
| `MergeAction` | string | no | pattern `^[A-Za-z0-9_-]*$` | The action used when to detemine how a MERGE in a Redshift sink will be handled. |
| `MergeWhenMatched` | string | no | pattern `^[A-Za-z0-9_-]*$` | The action used when to detemine how a MERGE in a Redshift sink will be handled when an existing record matches a new record. |
| `MergeWhenNotMatched` | string | no | pattern `^[A-Za-z0-9_-]*$` | The action used when to detemine how a MERGE in a Redshift sink will be handled when an existing record doesn't match a new record. |
| `MergeClause` | string | no |  | The SQL used in a custom merge to deal with matching records. |
| `CrawlerConnection` | string | no |  | Specifies the name of the connection that is associated with the catalog table used. |
| `TableSchema` | list<[Option](shapes-4.md#option)> | no |  | The array of schema output for a given node. |
| `StagingTable` | string | no |  | The name of the temporary staging table that is used when doing a MERGE or APPEND with upsert. |
| `SelectedColumns` | list<[Option](shapes-4.md#option)> | no |  | The list of column names used to determine a matching record when doing a MERGE or APPEND with upsert. |

### AmazonRedshiftSource

- Kind: structure
- Specifies an Amazon Redshift source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^([^\r\n])*$` | The name of the Amazon Redshift source. |
| `Data` | [AmazonRedshiftNodeData](shapes-4.md#amazonredshiftnodedata) | no |  | Specifies the data of the Amazon Reshift source node. |

### AmazonRedshiftTarget

- Kind: structure
- Specifies an Amazon Redshift target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^([^\r\n])*$` | The name of the Amazon Redshift target. |
| `Data` | [AmazonRedshiftNodeData](shapes-4.md#amazonredshiftnodedata) | no |  | Specifies the data of the Amazon Redshift target node. |
| `Inputs` | list<string> | no | length 1..1 | The nodes that are inputs to the data target. |

### AuthConfiguration

- Kind: structure
- The authentication configuration for a connection returned by the `DescribeConnectionType` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | [Property](shapes-4.md#property) | yes |  | The type of authentication for a connection. |
| `SecretArn` | [Property](shapes-4.md#property) | no |  | The Amazon Resource Name (ARN) for the Secrets Manager. |
| `OAuth2Properties` | map<string, [Property](shapes-4.md#property)> | no |  | A map of key-value pairs for the OAuth2 properties. Each value is a a `Property` object. |
| `BasicAuthenticationProperties` | map<string, [Property](shapes-4.md#property)> | no |  | A map of key-value pairs for the OAuth2 properties. Each value is a a `Property` object. |
| `CustomAuthenticationProperties` | map<string, [Property](shapes-4.md#property)> | no |  | A map of key-value pairs for the custom authentication properties. Each value is a a `Property` object. |

### AuthenticationConfiguration

- Kind: structure
- A structure containing the authentication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | A structure containing the authentication configuration. |
| `SecretArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:secretsmanager:.*$` | The secret manager ARN to store credentials. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive authentication information. This key is used to protect credentials and other sensitive data stored within the authentication configuration. |
| `CredentialBrokerProperties` | [CredentialBrokerProperties](shapes-4.md#credentialbrokerproperties) | no |  | Credential broker settings used to obtain OAuth tokens for this connection. |
| `OAuth2Properties` | [OAuth2Properties](shapes-4.md#oauth2properties) | no |  | The properties for OAuth2 authentication. |

### AuthenticationConfigurationInput

- Kind: structure
- A structure containing the authentication configuration in the CreateConnection request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | [AuthenticationType](shapes-1.md#authenticationtype) | no |  | A structure containing the authentication configuration in the CreateConnection request. |
| `OAuth2Properties` | [OAuth2PropertiesInput](shapes-4.md#oauth2propertiesinput) | no |  | The properties for OAuth2 authentication in the CreateConnection request. |
| `SecretArn` | string | no | pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:secretsmanager:.*$` | The secret manager ARN to store credentials in the CreateConnection request. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The ARN of the KMS key used to encrypt the connection. Only taken an as input in the request and stored in the Secret Manager. |
| `CredentialBrokerProperties` | [CredentialBrokerProperties](shapes-4.md#credentialbrokerproperties) | no |  | Credential broker settings used to obtain OAuth tokens for this connection. |
| `BasicAuthenticationCredentials` | [BasicAuthenticationCredentials](shapes-1.md#basicauthenticationcredentials) | no |  | The credentials used when the authentication type is basic authentication. |
| `CustomAuthenticationCredentials` | map<string, string> | no | sensitive | The credentials used when the authentication type is custom authentication. |

### BackfillError

- Kind: structure
- A list of errors that can occur when registering partition indexes for an existing table.<br>These errors give the details about why an index registration failed and provide a limited number of partitions in the response, so that you can fix the partitions at fault and try registering the index again. The most common set of errors that can occur are categorized as follows:<br>- EncryptedPartitionError: The partitions are encrypted.<br>- InvalidPartitionTypeDataError: The partition value doesn't match the data type for that partition column.<br>- MissingPartitionValueError: The partitions are encrypted.<br>- UnsupportedPartitionCharacterError: Characters inside the partition value are not supported. For example: U+0000 , U+0001, U+0002.<br>- InternalError: Any error which does not belong to other error codes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [BackfillErrorCode](shapes-1.md#backfillerrorcode) | no |  | The error code for an error that occurred when registering partition indexes for an existing table. |
| `Partitions` | list<[PartitionValueList](shapes-4.md#partitionvaluelist)> | no |  | A list of a limited number of partitions in the response. |

### BasicAuthenticationProperties

- Kind: structure
- Basic authentication configuration that defines the username and password properties for HTTP Basic authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The username property name to use for Basic authentication credentials. |
| `Password` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The password property name to use for Basic authentication credentials. |

### ClientCredentialsProperties

- Kind: structure
- OAuth2 client credentials configuration that defines the properties needed for the Client Credentials grant type flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenUrl` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The token endpoint URL where the client will request access tokens using client credentials. |
| `RequestMethod` | [HTTPMethod](shapes-2.md#httpmethod) | no |  | The HTTP method to use when making token requests, typically POST. |
| `ContentType` | [ContentType](shapes-1.md#contenttype) | no |  | The content type to use for token requests, such as application/x-www-form-urlencoded or application/json. |
| `ClientId` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 client identifier provided by the authorization server. |
| `ClientSecret` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 client secret provided by the authorization server. |
| `Scope` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 scope that defines the level of access requested for the client credentials flow. |
| `TokenUrlParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | no |  | Additional parameters to include in token URL requests as key-value pairs. |

### ComputeEnvironmentConfiguration

- Kind: structure
- An object containing configuration for a compute environment (such as Spark, Python or Athena) returned by the `DescribeConnectionType` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | A name for the compute environment configuration. |
| `Description` | string | yes | length 0..1024 | A description of the compute environment. |
| `ComputeEnvironment` | [ComputeEnvironment](shapes-1.md#computeenvironment) | yes |  | The type of compute environment. |
| `SupportedAuthenticationTypes` | list<[AuthenticationType](shapes-1.md#authenticationtype)> | yes |  | The supported authentication types for the compute environment. |
| `ConnectionOptions` | map<string, [Property](shapes-4.md#property)> | yes |  | The parameters used as connection options for the compute environment. |
| `ConnectionPropertyNameOverrides` | map<string, string> | yes |  | The connection property name overrides for the compute environment. |
| `ConnectionOptionNameOverrides` | map<string, string> | yes |  | The connection option name overrides for the compute environment. |
| `ConnectionPropertiesRequiredOverrides` | list<string> | yes | model default `[]` | The connection properties that are required as overrides for the compute environment. |
| `PhysicalConnectionPropertiesRequired` | boolean | no |  | Indicates whether `PhysicalConnectionProperties` are required for the compute environment. |

### Connection

- Kind: structure
- Defines a connection to a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection definition. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description of the connection. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of the connection. Currently, SFTP is not supported. |
| `MatchCriteria` | list<string> | no | length 0..10 | A list of criteria that can be used in selecting this connection. |
| `ConnectionProperties` | map<[ConnectionPropertyKey](shapes-1.md#connectionpropertykey), string> | no | length 0..100 | These key-value pairs define parameters for the connection when using the version 1 Connection schema:<br>- `HOST` - The host URI: either the fully qualified domain name (FQDN) or the IPv4 address of the database host.<br>- `PORT` - The port number, between 1024 and 65535, of the port on which the database host is listening for database connections.<br>- `USER_NAME` - The name under which to log in to the database. The value string for `USER_NAME` is "`USERNAME`".<br>- `PASSWORD` - A password, if one is used, for the user name.<br>- `ENCRYPTED_PASSWORD` - When you enable connection password protection by setting `ConnectionPasswordEncryption` in the Data Catalog encryption settings, this field stores the encrypted password.<br>- `JDBC_DRIVER_JAR_URI` - The Amazon Simple Storage Service (Amazon S3) path of the JAR file that contains the JDBC driver to use.<br>- `JDBC_DRIVER_CLASS_NAME` - The class name of the JDBC driver to use.<br>- `JDBC_ENGINE` - The name of the JDBC engine to use.<br>- `JDBC_ENGINE_VERSION` - The version of the JDBC engine to use.<br>- `CONFIG_FILES` - (Reserved for future use.)<br>- `INSTANCE_ID` - The instance ID to use.<br>- `JDBC_CONNECTION_URL` - The URL for connecting to a JDBC data source.<br>- `JDBC_ENFORCE_SSL` - A case-insensitive Boolean string (true, false) specifying whether Secure Sockets Layer (SSL) with hostname matching is enforced for the JDBC connection on the client. The default is false.<br>- `CUSTOM_JDBC_CERT` - An Amazon S3 location specifying the customer's root certificate. Glue uses this root certificate to validate the customer’s certificate when connecting to the customer database. Glue only handles X.509 certificates. The certificate provided must be DER-encoded and supplied in Base64 encoding PEM format.<br>- `SKIP_CUSTOM_JDBC_CERT_VALIDATION` - By default, this is `false`. Glue validates the Signature algorithm and Subject Public Key Algorithm for the customer certificate. The only permitted algorithms for the Signature algorithm are SHA256withRSA, SHA384withRSA or SHA512withRSA. For the Subject Public Key Algorithm, the key length must be at least 2048. You can set the value of this property to `true` to skip Glue’s validation of the customer certificate.<br>- `CUSTOM_JDBC_CERT_STRING` - A custom JDBC certificate string which is used for domain match or distinguished name match to prevent a man-in-the-middle attack. In Oracle database, this is used as the `SSL_SERVER_CERT_DN`; in Microsoft SQL Server, this is used as the `hostNameInCertificate`.<br>- `CONNECTION_URL` - The URL for connecting to a general (non-JDBC) data source.<br>- `SECRET_ID` - The secret ID used for the secret manager of credentials.<br>- `CONNECTOR_URL` - The connector URL for a MARKETPLACE or CUSTOM connection.<br>- `CONNECTOR_TYPE` - The connector type for a MARKETPLACE or CUSTOM connection.<br>- `CONNECTOR_CLASS_NAME` - The connector class name for a MARKETPLACE or CUSTOM connection.<br>- `KAFKA_BOOTSTRAP_SERVERS` - A comma-separated list of host and port pairs that are the addresses of the Apache Kafka brokers in a Kafka cluster to which a Kafka client will connect to and bootstrap itself.<br>- `KAFKA_SSL_ENABLED` - Whether to enable or disable SSL on an Apache Kafka connection. Default value is "true".<br>- `KAFKA_CUSTOM_CERT` - The Amazon S3 URL for the private CA cert file (.pem format). The default is an empty string.<br>- `KAFKA_SKIP_CUSTOM_CERT_VALIDATION` - Whether to skip the validation of the CA cert file or not. Glue validates for three algorithms: SHA256withRSA, SHA384withRSA and SHA512withRSA. Default value is "false".<br>- `KAFKA_CLIENT_KEYSTORE` - The Amazon S3 location of the client keystore file for Kafka client side authentication (Optional).<br>- `KAFKA_CLIENT_KEYSTORE_PASSWORD` - The password to access the provided keystore (Optional).<br>- `KAFKA_CLIENT_KEY_PASSWORD` - A keystore can consist of multiple keys, so this is the password to access the client key to be used with the Kafka server side key (Optional).<br>- `ENCRYPTED_KAFKA_CLIENT_KEYSTORE_PASSWORD` - The encrypted version of the Kafka client keystore password (if the user has the Glue encrypt passwords setting selected).<br>- `ENCRYPTED_KAFKA_CLIENT_KEY_PASSWORD` - The encrypted version of the Kafka client key password (if the user has the Glue encrypt passwords setting selected).<br>- `KAFKA_SASL_MECHANISM` - `"SCRAM-SHA-512"`, `"GSSAPI"`, `"AWS_MSK_IAM"`, or `"PLAIN"`. These are the supported [SASL Mechanisms](https://www.iana.org/assignments/sasl-mechanisms/sasl-mechanisms.xhtml).<br>- `KAFKA_SASL_PLAIN_USERNAME` - A plaintext username used to authenticate with the "PLAIN" mechanism.<br>- `KAFKA_SASL_PLAIN_PASSWORD` - A plaintext password used to authenticate with the "PLAIN" mechanism.<br>- `ENCRYPTED_KAFKA_SASL_PLAIN_PASSWORD` - The encrypted version of the Kafka SASL PLAIN password (if the user has the Glue encrypt passwords setting selected).<br>- `KAFKA_SASL_SCRAM_USERNAME` - A plaintext username used to authenticate with the "SCRAM-SHA-512" mechanism.<br>- `KAFKA_SASL_SCRAM_PASSWORD` - A plaintext password used to authenticate with the "SCRAM-SHA-512" mechanism.<br>- `ENCRYPTED_KAFKA_SASL_SCRAM_PASSWORD` - The encrypted version of the Kafka SASL SCRAM password (if the user has the Glue encrypt passwords setting selected).<br>- `KAFKA_SASL_SCRAM_SECRETS_ARN` - The Amazon Resource Name of a secret in Amazon Web Services Secrets Manager.<br>- `KAFKA_SASL_GSSAPI_KEYTAB` - The S3 location of a Kerberos `keytab` file. A keytab stores long-term keys for one or more principals. For more information, see [MIT Kerberos Documentation: Keytab](https://web.mit.edu/kerberos/krb5-latest/doc/basic/keytab_def.html).<br>- `KAFKA_SASL_GSSAPI_KRB5_CONF` - The S3 location of a Kerberos `krb5.conf` file. A krb5.conf stores Kerberos configuration information, such as the location of the KDC server. For more information, see [MIT Kerberos Documentation: krb5.conf](https://web.mit.edu/kerberos/krb5-1.12/doc/admin/conf_files/krb5_conf.html).<br>- `KAFKA_SASL_GSSAPI_SERVICE` - The Kerberos service name, as set with `sasl.kerberos.service.name` in your [Kafka Configuration](https://kafka.apache.org/documentation/#brokerconfigs_sasl.kerberos.service.name).<br>- `KAFKA_SASL_GSSAPI_PRINCIPAL` - The name of the Kerberos princial used by Glue. For more information, see [Kafka Documentation: Configuring Kafka Brokers](https://kafka.apache.org/documentation/#security_sasl_kerberos_clientconfig).<br>- `ROLE_ARN` - The role to be used for running queries.<br>- `REGION` - The Amazon Web Services Region where queries will be run.<br>- `WORKGROUP_NAME` - The name of an Amazon Redshift serverless workgroup or Amazon Athena workgroup in which queries will run.<br>- `CLUSTER_IDENTIFIER` - The cluster identifier of an Amazon Redshift cluster in which queries will run.<br>- `DATABASE` - The Amazon Redshift database that you are connecting to. |
| `SparkProperties` | map<string, string> | no |  | Connection properties specific to the Spark compute environment. |
| `AthenaProperties` | map<string, string> | no |  | Connection properties specific to the Athena compute environment. |
| `PythonProperties` | map<string, string> | no |  | Connection properties specific to the Python compute environment. |
| `PhysicalConnectionRequirements` | [PhysicalConnectionRequirements](shapes-4.md#physicalconnectionrequirements) | no |  | The physical connection requirements, such as virtual private cloud (VPC) and `SecurityGroup`, that are needed to make this connection successfully. |
| `CreationTime` | timestamp | no |  | The timestamp of the time that this connection definition was created. |
| `LastUpdatedTime` | timestamp | no |  | The timestamp of the last time the connection definition was updated. |
| `LastUpdatedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The user, group, or role that last updated this connection definition. |
| `Status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The status of the connection. Can be one of: `READY`, `IN_PROGRESS`, or `FAILED`. |
| `StatusReason` | string | no | length 1..16384 | The reason for the connection status. |
| `LastConnectionValidationTime` | timestamp | no |  | A timestamp of the time this connection was last validated. |
| `AuthenticationConfiguration` | [AuthenticationConfiguration](shapes-4.md#authenticationconfiguration) | no |  | The authentication properties of the connection. |
| `ConnectionSchemaVersion` | integer | no | range 1..2 | The version of the connection schema for this connection. Version 2 supports properties for specific compute environments. |
| `CompatibleComputeEnvironments` | list<[ComputeEnvironment](shapes-1.md#computeenvironment)> | no |  | A list of compute environments compatible with the connection. |

### ConnectionInput

- Kind: structure
- A structure that is used to specify a connection to create or update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the connection. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description of the connection. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | yes |  | The type of the connection. Currently, these types are supported:<br>- `JDBC` - Designates a connection to a database through Java Database Connectivity (JDBC).<br>`JDBC` Connections use the following ConnectionParameters.<br>- Required: All of (`HOST`, `PORT`, `JDBC_ENGINE`) or `JDBC_CONNECTION_URL`.<br>- Required: All of (`USERNAME`, `PASSWORD`) or `SECRET_ID`.<br>- Optional: `JDBC_ENFORCE_SSL`, `CUSTOM_JDBC_CERT`, `CUSTOM_JDBC_CERT_STRING`, `SKIP_CUSTOM_JDBC_CERT_VALIDATION`. These parameters are used to configure SSL with JDBC.<br>- `KAFKA` - Designates a connection to an Apache Kafka streaming platform.<br>`KAFKA` Connections use the following ConnectionParameters.<br>- Required: `KAFKA_BOOTSTRAP_SERVERS`.<br>- Optional: `KAFKA_SSL_ENABLED`, `KAFKA_CUSTOM_CERT`, `KAFKA_SKIP_CUSTOM_CERT_VALIDATION`. These parameters are used to configure SSL with `KAFKA`.<br>- Optional: `KAFKA_CLIENT_KEYSTORE`, `KAFKA_CLIENT_KEYSTORE_PASSWORD`, `KAFKA_CLIENT_KEY_PASSWORD`, `ENCRYPTED_KAFKA_CLIENT_KEYSTORE_PASSWORD`, `ENCRYPTED_KAFKA_CLIENT_KEY_PASSWORD`. These parameters are used to configure TLS client configuration with SSL in `KAFKA`.<br>- Optional: `KAFKA_SASL_MECHANISM`. Can be specified as `SCRAM-SHA-512`, `GSSAPI`, or `AWS_MSK_IAM`.<br>- Optional: `KAFKA_SASL_SCRAM_USERNAME`, `KAFKA_SASL_SCRAM_PASSWORD`, `ENCRYPTED_KAFKA_SASL_SCRAM_PASSWORD`. These parameters are used to configure SASL/SCRAM-SHA-512 authentication with `KAFKA`.<br>- Optional: `KAFKA_SASL_GSSAPI_KEYTAB`, `KAFKA_SASL_GSSAPI_KRB5_CONF`, `KAFKA_SASL_GSSAPI_SERVICE`, `KAFKA_SASL_GSSAPI_PRINCIPAL`. These parameters are used to configure SASL/GSSAPI authentication with `KAFKA`.<br>- `MONGODB` - Designates a connection to a MongoDB document database.<br>`MONGODB` Connections use the following ConnectionParameters.<br>- Required: `CONNECTION_URL`.<br>- Required: All of (`USERNAME`, `PASSWORD`) or `SECRET_ID`.<br>- `VIEW_VALIDATION_REDSHIFT` - Designates a connection used for view validation by Amazon Redshift.<br>- `VIEW_VALIDATION_ATHENA` - Designates a connection used for view validation by Amazon Athena.<br>- `NETWORK` - Designates a network connection to a data source within an Amazon Virtual Private Cloud environment (Amazon VPC).<br>`NETWORK` Connections do not require ConnectionParameters. Instead, provide a PhysicalConnectionRequirements.<br>- `MARKETPLACE` - Uses configuration settings contained in a connector purchased from Amazon Web Services Marketplace to read from and write to data stores that are not natively supported by Glue.<br>`MARKETPLACE` Connections use the following ConnectionParameters.<br>- Required: `CONNECTOR_TYPE`, `CONNECTOR_URL`, `CONNECTOR_CLASS_NAME`, `CONNECTION_URL`.<br>- Required for `JDBC` `CONNECTOR_TYPE` connections: All of (`USERNAME`, `PASSWORD`) or `SECRET_ID`.<br>- `CUSTOM` - Uses configuration settings contained in a custom connector to read from and write to data stores that are not natively supported by Glue.<br>For more information on the connection parameters needed for a particular connector, see the documentation for the connector in [Adding an Glue connection](https://docs.aws.amazon.com/glue/latest/dg/console-connections.html)in the Glue User Guide.<br>`SFTP` is not supported.<br>For more information about how optional ConnectionProperties are used to configure features in Glue, consult [Glue connection properties](https://docs.aws.amazon.com/glue/latest/dg/connection-defining.html).<br>For more information about how optional ConnectionProperties are used to configure features in Glue Studio, consult [Using connectors and connections](https://docs.aws.amazon.com/glue/latest/ug/connectors-chapter.html). |
| `MatchCriteria` | list<string> | no | length 0..10 | A list of criteria that can be used in selecting this connection. |
| `ConnectionProperties` | map<[ConnectionPropertyKey](shapes-1.md#connectionpropertykey), string> | yes | length 0..100 | These key-value pairs define parameters for the connection. |
| `SparkProperties` | map<string, string> | no |  | Connection properties specific to the Spark compute environment. |
| `AthenaProperties` | map<string, string> | no |  | Connection properties specific to the Athena compute environment. |
| `PythonProperties` | map<string, string> | no |  | Connection properties specific to the Python compute environment. |
| `PhysicalConnectionRequirements` | [PhysicalConnectionRequirements](shapes-4.md#physicalconnectionrequirements) | no |  | The physical connection requirements, such as virtual private cloud (VPC) and `SecurityGroup`, that are needed to successfully make this connection. |
| `AuthenticationConfiguration` | [AuthenticationConfigurationInput](shapes-4.md#authenticationconfigurationinput) | no |  | The authentication properties of the connection. |
| `ValidateCredentials` | boolean | no | model default `false` | A flag to validate the credentials during create connection. Default is true. |
| `ValidateForComputeEnvironments` | list<[ComputeEnvironment](shapes-1.md#computeenvironment)> | no |  | The compute environments that the specified connection properties are validated against. |

### ConnectionPropertiesConfiguration

- Kind: structure
- Configuration that defines the base URL and additional request parameters needed during connection creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The base instance URL for the endpoint that this connection type will connect to. |
| `AdditionalRequestParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | no |  | Key-value pairs of additional request parameters that may be needed during connection creation, such as API versions or service-specific configuration options. |

### ConnectorAuthenticationConfiguration

- Kind: structure
- Configuration that defines the supported authentication types and required properties for the connection type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationTypes` | list<[AuthenticationType](shapes-1.md#authenticationtype)> | yes |  | A list of authentication types supported by this connection type, such as Basic, OAuth2, or Custom authentication methods. |
| `OAuth2Properties` | [ConnectorOAuth2Properties](shapes-4.md#connectoroauth2properties) | no |  |  |
| `BasicAuthenticationProperties` | [BasicAuthenticationProperties](shapes-4.md#basicauthenticationproperties) | no |  |  |
| `CustomAuthenticationProperties` | [CustomAuthenticationProperties](shapes-4.md#customauthenticationproperties) | no |  |  |

### ConnectorAuthorizationCodeProperties

- Kind: structure
- OAuth2 authorization code configuration that defines the properties needed for the Authorization Code grant type flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationCodeUrl` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The authorization endpoint URL where users will be redirected to grant authorization. |
| `AuthorizationCode` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The authorization code received from the authorization server after user consent. |
| `RedirectUri` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The redirect URI that must match the URI registered with the authorization server. |
| `TokenUrl` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The token endpoint URL where the authorization code will be exchanged for an access token. |
| `RequestMethod` | [HTTPMethod](shapes-2.md#httpmethod) | no |  | The HTTP method to use when making token exchange requests, typically POST. |
| `ContentType` | [ContentType](shapes-1.md#contenttype) | no |  | The content type to use for token exchange requests, such as application/x-www-form-urlencoded or application/json. |
| `ClientId` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 client identifier provided by the authorization server. |
| `ClientSecret` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 client secret provided by the authorization server. |
| `Scope` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 scope that defines the level of access requested for the authorization code flow. |
| `Prompt` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The OAuth2 prompt parameter that controls the authorization server's behavior during user authentication. |
| `TokenUrlParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | no |  | Additional parameters to include in token URL requests as key-value pairs. |

### ConnectorOAuth2Properties

- Kind: structure
- OAuth2 configuration container that defines the authentication properties and flow-specific configurations for OAuth2-based connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OAuth2GrantType` | [ConnectorOAuth2GrantType](shapes-1.md#connectoroauth2granttype) | yes |  | The OAuth2 grant type to use for authentication, such as CLIENT_CREDENTIALS, JWT_BEARER, or AUTHORIZATION_CODE. |
| `ClientCredentialsProperties` | [ClientCredentialsProperties](shapes-4.md#clientcredentialsproperties) | no |  | Configuration properties specific to the OAuth2 Client Credentials grant type flow. |
| `JWTBearerProperties` | [JWTBearerProperties](shapes-4.md#jwtbearerproperties) | no |  | Configuration properties specific to the OAuth2 JWT Bearer grant type flow. |
| `AuthorizationCodeProperties` | [ConnectorAuthorizationCodeProperties](shapes-4.md#connectorauthorizationcodeproperties) | no |  | Configuration properties specific to the OAuth2 Authorization Code grant type flow. |

### ConnectorProperty

- Kind: structure
- Defines a property configuration for connection types, default values, and where the property should be used in requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the property. |
| `KeyOverride` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | A key name to use when sending this property in API requests, if different from the display name. |
| `Required` | boolean | yes |  | Indicates whether the property is required. |
| `DefaultValue` | string | no |  | The default value for the property. |
| `AllowedValues` | list<string> | no |  | A list of `AllowedValue` objects representing the values allowed for the property. |
| `PropertyLocation` | [PropertyLocation](shapes-4.md#propertylocation) | no |  | Specifies where this property should be included in REST requests, such as in headers, query parameters, or request body. |
| `PropertyType` | [PropertyType](shapes-4.md#propertytype) | yes |  | The data type of this property |
| `Format` | string | no |  | A format template for the property value that defines how the value should be formatted before sending it in API requests. Use `{value}` as a placeholder for the actual property value (for example, `SSWS {value}`). |

### CredentialBrokerProperties

- Kind: structure
- Credential broker settings used to obtain OAuth tokens for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CredentialProviderArn` | string | no | pattern `^arn:aws[a-z0-9-]*:credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}$` | The Amazon Resource Name (ARN) of the credential broker OAuth credential provider used to obtain credentials for this connection. |
| `OAuth2GrantType` | [OAuth2GrantType](shapes-4.md#oauth2granttype) | no |  | The OAuth2 grant type the credential broker uses to obtain tokens. Must be one of `CLIENT_CREDENTIALS`, `TOKEN_EXCHANGE`, `JWT_BEARER`, or `AUTHORIZATION_CODE`. |
| `Scopes` | list<string> | no | length 1..20 | The list of OAuth scopes requested from the credential broker. If omitted, the credential provider's default scopes are used. |

### CursorConfiguration

- Kind: structure
- Cursor-based pagination configuration that defines how to handle pagination using cursor tokens or next page identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextPage` | [ExtractedParameter](shapes-4.md#extractedparameter) | yes |  | The parameter name or JSON path that contains the cursor or token for retrieving the next page of results. |
| `LimitParameter` | [ExtractedParameter](shapes-4.md#extractedparameter) | no |  | The parameter name used to specify the maximum number of results to return per page. |

### CustomAuthenticationProperties

- Kind: structure
- Custom authentication configuration that allows for flexible authentication mechanisms beyond standard Basic and OAuth2 flows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | yes |  | A map of custom authentication parameters that define the specific authentication mechanism and required properties. |

### DataQualityConfigurationV2

- Kind: structure
- The run configuration for a data quality result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservationsEnabled` | [ObservationConfiguration](shapes-4.md#observationconfiguration) | no |  | Whether observations are enabled for the run. Valid values are:<br>- `ALL`<br>- `NONE` |
| `ObservationMode` | [ObservationMode](shapes-4.md#observationmode) | no |  | The observation mode for the run. Valid values are:<br>- `SCHEDULED`<br>- `FIXED` |

### DataQualityEvaluationConfigAdditionalRunOptions

- Kind: structure
- Additional run options for each evaluation of a data quality evaluation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchMetricsEnabled` | boolean | no |  | Specifies whether to enable CloudWatch metrics. |
| `ResultsS3Prefix` | string | no |  | Prefix for Amazon S3 to store results. |
| `CompositeRuleEvaluationMethod` | [DQCompositeRuleEvaluationMethod](shapes-1.md#dqcompositeruleevaluationmethod) | no |  | Set the evaluation method for composite rules in the ruleset to ROW/COLUMN |
| `RowLevelResults` | [RowLevelResultsOptions](shapes-4.md#rowlevelresultsoptions) | no |  | The configuration for writing row-level evaluation results to a Glue Data Catalog table. |
| `ProfilingResults` | [ProfilingResultsOptions](shapes-4.md#profilingresultsoptions) | no |  | The configuration for writing profiling results to a Glue Data Catalog table. |
| `ObservationScope` | [ObservationConfiguration](shapes-4.md#observationconfiguration) | no |  | The scope of the observation for the evaluation run. Specifies whether anomaly detection is enabled or disabled. |
| `ObservationMode` | [ObservationMode](shapes-4.md#observationmode) | no |  | The observation mode for the evaluation run. Specifies how anomaly detection bounds are calculated. |
| `DataQualityRuleResults` | [DataQualityRuleResultsOptions](shapes-2.md#dataqualityruleresultsoptions) | no |  | The configuration for writing rule results to a Glue Data Catalog table. |
| `ObservationResults` | [ObservationResultsOptions](shapes-4.md#observationresultsoptions) | no |  | The configuration for writing observation results to a Glue Data Catalog table. |
| `CustomLogGroupPrefix` | string | no |  | A custom prefix for the CloudWatch log group names. When specified, evaluation run logs are written to `<CustomLogGroupPrefix>/error` and `<CustomLogGroupPrefix>/output` instead of the default `/aws-glue/data-quality/error` and `/aws-glue/data-quality/output` log groups. |

### DataQualityEvaluationRunAdditionalRunOptions

- Kind: structure
- Additional run options you can specify for an evaluation run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchMetricsEnabled` | boolean | no |  | Whether or not to enable CloudWatch metrics. |
| `ResultsS3Prefix` | string | no |  | Prefix for Amazon S3 to store results. |
| `CompositeRuleEvaluationMethod` | [DQCompositeRuleEvaluationMethod](shapes-1.md#dqcompositeruleevaluationmethod) | no |  | Set the evaluation method for composite rules in the ruleset to ROW/COLUMN |
| `CustomLogGroupPrefix` | string | no |  | A custom prefix for the CloudWatch log group names. When specified, evaluation run logs are written to `<CustomLogGroupPrefix>/error` and `<CustomLogGroupPrefix>/output` instead of the default `/aws-glue/data-quality/error` and `/aws-glue/data-quality/output` log groups. |
| `RowLevelResults` | [RowLevelResultsOptions](shapes-4.md#rowlevelresultsoptions) | no |  | The configuration for writing row-level evaluation results to a Glue Data Catalog table. |
| `ProfilingResults` | [ProfilingResultsOptions](shapes-4.md#profilingresultsoptions) | no |  | The configuration for writing profiling results to a Glue Data Catalog table. |
| `ObservationScope` | [ObservationConfiguration](shapes-4.md#observationconfiguration) | no |  | The scope of the observation for the evaluation run. Specifies whether anomaly detection is enabled or disabled. |
| `ObservationMode` | [ObservationMode](shapes-4.md#observationmode) | no |  | The observation mode for the evaluation run. Specifies how anomaly detection bounds are calculated. |
| `DataQualityRuleResults` | [DataQualityRuleResultsOptions](shapes-2.md#dataqualityruleresultsoptions) | no |  | The configuration for writing rule results to a Glue Data Catalog table. |
| `ObservationResults` | [ObservationResultsOptions](shapes-4.md#observationresultsoptions) | no |  | The configuration for writing observation results to a Glue Data Catalog table. |

### Database

- Kind: structure
- The `Database` object represents a logical grouping of tables that might reside in a Hive metastore or an RDBMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database. For Hive compatibility, this is folded to lowercase when it is stored. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the database. |
| `LocationUri` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The location of the database (for example, an HDFS path). |
| `Parameters` | map<string, string> | no |  | These key-value pairs define parameters and properties of the database. |
| `CreateTime` | timestamp | no |  | The time at which the metadata database was created in the catalog. |
| `CreateTableDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | Creates a set of default permissions on the table for principals. Used by Lake Formation. Not used in the normal course of Glue operations. |
| `TargetDatabase` | [DatabaseIdentifier](shapes-2.md#databaseidentifier) | no |  | A `DatabaseIdentifier` structure that describes a target database for resource linking. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog in which the database resides. |
| `FederatedDatabase` | [FederatedDatabase](shapes-2.md#federateddatabase) | no |  | A `FederatedDatabase` structure that references an entity outside the Glue Data Catalog. |

### DatabaseInput

- Kind: structure
- The structure used to create or update a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database. For Hive compatibility, this is folded to lowercase when it is stored. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the database. |
| `LocationUri` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The location of the database (for example, an HDFS path). |
| `Parameters` | map<string, string> | no |  | These key-value pairs define parameters and properties of the database.<br>These key-value pairs define parameters and properties of the database. |
| `CreateTableDefaultPermissions` | list<[PrincipalPermissions](shapes-4.md#principalpermissions)> | no |  | Creates a set of default permissions on the table for principals. Used by Lake Formation. Not used in the normal course of Glue operations. |
| `TargetDatabase` | [DatabaseIdentifier](shapes-2.md#databaseidentifier) | no |  | A `DatabaseIdentifier` structure that describes a target database for resource linking. |
| `FederatedDatabase` | [FederatedDatabase](shapes-2.md#federateddatabase) | no |  | A `FederatedDatabase` structure that references an entity outside the Glue Data Catalog. |

### DropNullFields

- Kind: structure
- Specifies a transform that removes columns from the dataset if all values in the column are 'null'. By default, Glue Studio will recognize null objects, but some values such as empty strings, strings that are "null", -1 integers or other placeholders such as zeros, are not automatically recognized as nulls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `NullCheckBoxList` | [NullCheckBoxList](shapes-4.md#nullcheckboxlist) | no |  | A structure that represents whether certain values are recognized as null values for removal. |
| `NullTextList` | list<[NullValueField](shapes-4.md#nullvaluefield)> | no | length 0..50 | A structure that specifies a list of NullValueField structures that represent a custom null value such as zero or other value being used as a null placeholder unique to the dataset.<br>The `DropNullFields` transform removes custom null values only if both the value of the null placeholder and the datatype match the data. |

### EncryptionConfiguration

- Kind: structure
- Specifies an encryption configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Encryption` | list<[S3Encryption](shapes-4.md#s3encryption)> | no |  | The encryption configuration for Amazon Simple Storage Service (Amazon S3) data. |
| `CloudWatchEncryption` | [CloudWatchEncryption](shapes-1.md#cloudwatchencryption) | no |  | The encryption configuration for Amazon CloudWatch. |
| `JobBookmarksEncryption` | [JobBookmarksEncryption](shapes-3.md#jobbookmarksencryption) | no |  | The encryption configuration for job bookmarks. |
| `DataQualityEncryption` | [DataQualityEncryption](shapes-1.md#dataqualityencryption) | no |  | The encryption configuration for Glue Data Quality assets. |

### ExtractedParameter

- Kind: structure
- Parameter extraction configuration that defines how to extract and map values from API responses to request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The parameter key name that will be used in subsequent requests. |
| `DefaultValue` | string | no | length 1..1024; pattern `[^<>&'"]` | The default value to use if the parameter cannot be extracted from the response. |
| `PropertyLocation` | [PropertyLocation](shapes-4.md#propertylocation) | no |  | Specifies where this extracted parameter should be placed in subsequent requests, such as in headers, query parameters, or request body. |
| `Value` | [ResponseExtractionMapping](shapes-4.md#responseextractionmapping) | no |  | The JSON path or extraction mapping that defines how to extract the parameter value from API responses. |

### JWTBearerProperties

- Kind: structure
- JWT bearer token configuration that defines the properties needed for the JWT Bearer grant type flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenUrl` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The token endpoint URL where the JWT bearer token will be exchanged for an access token. |
| `RequestMethod` | [HTTPMethod](shapes-2.md#httpmethod) | no |  | The HTTP method to use when making JWT bearer token requests, typically POST. |
| `ContentType` | [ContentType](shapes-1.md#contenttype) | no |  | The content type to use for JWT bearer token requests, such as application/x-www-form-urlencoded or application/json. |
| `JwtToken` | [ConnectorProperty](shapes-4.md#connectorproperty) | no |  | The JWT token to be used in the bearer token grant flow for authentication. |
| `TokenUrlParameters` | list<[ConnectorProperty](shapes-4.md#connectorproperty)> | no |  | Additional parameters to include in token URL requests as key-value pairs. |

### MetadataInfo

- Kind: structure
- A structure containing metadata information for a schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataValue` | string | no | length 1..256; pattern `^[a-zA-Z0-9+-=._./@]+$` | The metadata key’s corresponding value. |
| `CreatedTime` | string | no |  | The time at which the entry was created. |
| `OtherMetadataValueList` | list<[OtherMetadataValueListItem](shapes-4.md#othermetadatavaluelistitem)> | no |  | Other metadata belonging to the same metadata key. |

### NoScheduleException

- Kind: structure (error, client)
- There is no applicable schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### NodeType

- Kind: enum

| Value | Description |
|---|---|
| `CRAWLER` |  |
| `JOB` |  |
| `TRIGGER` |  |

### NotificationProperty

- Kind: structure
- Specifies configuration properties of a notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotifyDelayAfter` | integer | no | range 1.. | After a job run starts, the number of minutes to wait before sending a job run delay notification. |

### NullCheckBoxList

- Kind: structure
- Represents whether certain values are recognized as null values for removal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsEmpty` | boolean | no |  | Specifies that an empty string is considered as a null value. |
| `IsNullString` | boolean | no |  | Specifies that a value spelling out the word 'null' is considered as a null value. |
| `IsNegOne` | boolean | no |  | Specifies that an integer value of -1 is considered as a null value. |

### NullValueField

- Kind: structure
- Represents a custom null value such as a zeros or other value being used as a null placeholder unique to the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The value of the null placeholder. |
| `Datatype` | [Datatype](shapes-2.md#datatype) | yes |  | The datatype of the value. |

### OAuth2ClientApplication

- Kind: structure
- The OAuth2 client app used for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserManagedClientApplicationClientId` | string | no | length 0..2048; pattern `^\S+$` | The client application clientID if the ClientAppType is `USER_MANAGED`. |
| `AWSManagedClientApplicationReference` | string | no | length 0..2048; pattern `^\S+$` | The reference to the SaaS-side client app that is Amazon Web Services managed. |

### OAuth2Credentials

- Kind: structure
- The credentials used when the authentication type is OAuth2 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserManagedClientApplicationClientSecret` | string | no | length 0..512; pattern `^[\x20-\x7E]*$`; sensitive | The client application client secret if the client application is user managed. |
| `AccessToken` | string | no | length 0..4096; pattern `^[\x20-\x7E]*$`; sensitive | The access token used when the authentication type is OAuth2. |
| `RefreshToken` | string | no | length 0..4096; pattern `^[\x20-\x7E]*$`; sensitive | The refresh token used when the authentication type is OAuth2. |
| `JwtToken` | string | no | length 0..8000; pattern `^([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_=]+)\.([a-zA-Z0-9_\-\+\/=]*)$`; sensitive | The JSON Web Token (JWT) used when the authentication type is OAuth2. |

### OAuth2GrantType

- Kind: enum

| Value | Description |
|---|---|
| `AUTHORIZATION_CODE` |  |
| `CLIENT_CREDENTIALS` |  |
| `JWT_BEARER` |  |
| `REFRESH_TOKEN` |  |
| `TOKEN_EXCHANGE` |  |

### OAuth2Properties

- Kind: structure
- A structure containing properties for OAuth2 authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OAuth2GrantType` | [OAuth2GrantType](shapes-4.md#oauth2granttype) | no |  | The OAuth2 grant type. For example, `AUTHORIZATION_CODE`, `JWT_BEARER`, `REFRESH_TOKEN`, or `CLIENT_CREDENTIALS`. |
| `OAuth2ClientApplication` | [OAuth2ClientApplication](shapes-4.md#oauth2clientapplication) | no |  | The client application type. For example, AWS_MANAGED or USER_MANAGED. |
| `TokenUrl` | string | no | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The URL of the provider's authentication server, to exchange an authorization code for an access token. |
| `TokenUrlParametersMap` | map<string, string> | no |  | A map of parameters that are added to the token `GET` request. |

### OAuth2PropertiesInput

- Kind: structure
- A structure containing properties for OAuth2 in the CreateConnection request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OAuth2GrantType` | [OAuth2GrantType](shapes-4.md#oauth2granttype) | no |  | The OAuth2 grant type in the CreateConnection request. For example, `AUTHORIZATION_CODE`, `JWT_BEARER`, `REFRESH_TOKEN`, or `CLIENT_CREDENTIALS`. |
| `OAuth2ClientApplication` | [OAuth2ClientApplication](shapes-4.md#oauth2clientapplication) | no |  | The client application type in the CreateConnection request. For example, `AWS_MANAGED` or `USER_MANAGED`. |
| `TokenUrl` | string | no | length 0..256; pattern `^(https?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;]*[-a-zA-Z0-9+&@#/%=~_\|]$` | The URL of the provider's authentication server, to exchange an authorization code for an access token. |
| `TokenUrlParametersMap` | map<string, string> | no |  | A map of parameters that are added to the token `GET` request. |
| `AuthorizationCodeProperties` | [AuthorizationCodeProperties](shapes-1.md#authorizationcodeproperties) | no |  | The set of properties required for the the OAuth2 `AUTHORIZATION_CODE` grant type. |
| `OAuth2Credentials` | [OAuth2Credentials](shapes-4.md#oauth2credentials) | no |  | The credentials used when the authentication type is OAuth2 authentication. |

### ObservationConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |

### ObservationMode

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `FIXED` |  |

### ObservationResultsOptions

- Kind: structure
- The configuration for writing observation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WriteObservationResultsEnabled` | boolean | no |  | Set to true to write observation results. |
| `CatalogTableConfig` | [CatalogTableConfigOptions](shapes-1.md#catalogtableconfigoptions) | no |  | The Glue Data Catalog table configuration for storing the observation results. |

### OffsetConfiguration

- Kind: structure
- Offset-based pagination configuration that defines how to handle pagination using numeric offsets and limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OffsetParameter` | [ExtractedParameter](shapes-4.md#extractedparameter) | yes |  | The parameter name used to specify the starting position or offset for retrieving results. |
| `LimitParameter` | [ExtractedParameter](shapes-4.md#extractedparameter) | yes |  | The parameter name used to specify the maximum number of results to return per page. |

### OpenTableFormatInput

- Kind: structure
- A structure representing an open format table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IcebergInput` | [IcebergInput](shapes-3.md#iceberginput) | no |  | Specifies an `IcebergInput` structure that defines an Apache Iceberg metadata table. |

### OperationNotSupportedException

- Kind: structure (error, client)
- The operation is not available in the region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### OperationTimeoutException

- Kind: structure (error, client)
- The operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### Option

- Kind: structure
- Specifies an option value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the value of the option. |
| `Label` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the label of the option. |
| `Description` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies the description of the option. |

### OracleSQLCatalogSource

- Kind: structure
- Specifies an Oracle data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |

### OracleSQLCatalogTarget

- Kind: structure
- Specifies a target that uses Oracle SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |

### Order

- Kind: structure
- Specifies the sort order of a sorted column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Column` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column. |
| `SortOrder` | integer | yes | range 0..1; model default `0` | Indicates that the column is sorted in ascending order (`== 1`), or in descending order (`==0`). |

### OrphanFileDeletionConfiguration

- Kind: structure
- The configuration for an orphan file deletion optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergConfiguration` | [IcebergOrphanFileDeletionConfiguration](shapes-3.md#icebergorphanfiledeletionconfiguration) | no |  | The configuration for an Iceberg orphan file deletion optimizer. |

### OrphanFileDeletionMetrics

- Kind: structure
- A structure that contains orphan file deletion metrics for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IcebergMetrics` | [IcebergOrphanFileDeletionMetrics](shapes-3.md#icebergorphanfiledeletionmetrics) | no |  | A structure containing the Iceberg orphan file deletion metrics for the optimizer run. |

### OtherMetadataValueListItem

- Kind: structure
- A structure containing other metadata for a schema version belonging to the same metadata key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataValue` | string | no | length 1..256; pattern `^[a-zA-Z0-9+-=._./@]+$` | The metadata key’s corresponding value for the other metadata belonging to the same metadata key. |
| `CreatedTime` | string | no |  | The time at which the entry was created. |

### OverwriteChildResourcePermissionsWithDefaultEnum

- Kind: enum

| Value | Description |
|---|---|
| `Accept` |  |
| `Deny` |  |

### PIIDetection

- Kind: structure
- Specifies a transform that identifies, removes or masks PII data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The node ID inputs to the transform. |
| `PiiType` | [PiiType](shapes-4.md#piitype) | yes |  | Indicates the type of PIIDetection transform. |
| `EntityTypesToDetect` | list<string> | yes |  | Indicates the types of entities the PIIDetection transform will identify as PII data.<br>PII type entities include: PERSON_NAME, DATE, USA_SNN, EMAIL, USA_ITIN, USA_PASSPORT_NUMBER, PHONE_NUMBER, BANK_ACCOUNT, IP_ADDRESS, MAC_ADDRESS, USA_CPT_CODE, USA_HCPCS_CODE, USA_NATIONAL_DRUG_CODE, USA_MEDICARE_BENEFICIARY_IDENTIFIER, USA_HEALTH_INSURANCE_CLAIM_NUMBER,CREDIT_CARD,USA_NATIONAL_PROVIDER_IDENTIFIER,USA_DEA_NUMBER,USA_DRIVING_LICENSE |
| `OutputColumnName` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Indicates the output column name that will contain any entity type detected in that row. |
| `SampleFraction` | double | no | range 0..1 | Indicates the fraction of the data to sample when scanning for PII entities. |
| `ThresholdFraction` | double | no | range 0..1 | Indicates the fraction of the data that must be met in order for a column to be identified as PII data. |
| `MaskValue` | string | no | length 0..256; pattern `^[*A-Za-z0-9_-]*$` | Indicates the value that will replace the detected entity. |
| `RedactText` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Specifies whether to redact the detected PII text. When set to `true`, PII content is replaced with redaction characters. |
| `RedactChar` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The character used to replace detected PII content when redaction is enabled. The default redaction character is `*`. |
| `MatchPattern` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | A regular expression pattern used to identify additional PII content beyond the standard detection algorithms. |
| `NumLeftCharsToExclude` | integer | no | range 0.. | The number of characters to exclude from redaction on the left side of detected PII content. This allows preserving context around the sensitive data. |
| `NumRightCharsToExclude` | integer | no | range 0.. | The number of characters to exclude from redaction on the right side of detected PII content. This allows preserving context around the sensitive data. |
| `DetectionParameters` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | Additional parameters for configuring PII detection behavior and sensitivity settings. |
| `DetectionSensitivity` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The sensitivity level for PII detection. Higher sensitivity levels detect more potential PII but may result in more false positives. |

### PaginationConfiguration

- Kind: structure
- Configuration that defines how to handle paginated responses from REST APIs, supporting different pagination strategies used by various services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CursorConfiguration` | [CursorConfiguration](shapes-4.md#cursorconfiguration) | no |  | Configuration for cursor-based pagination, where the API provides a cursor or token to retrieve the next page of results. |
| `OffsetConfiguration` | [OffsetConfiguration](shapes-4.md#offsetconfiguration) | no |  | Configuration for offset-based pagination, where the API uses numeric offsets and limits to control which results are returned. |

### ParamType

- Kind: enum

| Value | Description |
|---|---|
| `str` |  |
| `int` |  |
| `float` |  |
| `complex` |  |
| `bool` |  |
| `list` |  |
| `null` |  |

### ParquetCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `snappy` |  |
| `lzo` |  |
| `gzip` |  |
| `brotli` |  |
| `lz4` |  |
| `uncompressed` |  |
| `none` |  |

### PartitionError

- Kind: structure
- Contains information about a partition error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionValues` | list<string> | no |  | The values that define the partition. |
| `ErrorDetail` | [ErrorDetail](shapes-2.md#errordetail) | no |  | The details about the partition error. |

### PartitionIndex

- Kind: structure
- A structure for a partition index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keys` | list<string> | yes | length 1.. | The keys for the partition index. |
| `IndexName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition index. |

### PartitionIndexDescriptor

- Kind: structure
- A descriptor for a partition index in a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the partition index. |
| `Keys` | list<[KeySchemaElement](shapes-3.md#keyschemaelement)> | yes | length 1.. | A list of one or more keys, as `KeySchemaElement` structures, for the partition index. |
| `IndexStatus` | [PartitionIndexStatus](shapes-4.md#partitionindexstatus) | yes |  | The status of the partition index.<br>The possible statuses are:<br>- CREATING: The index is being created. When an index is in a CREATING state, the index or its table cannot be deleted.<br>- ACTIVE: The index creation succeeds.<br>- FAILED: The index creation fails.<br>- DELETING: The index is deleted from the list of indexes. |
| `BackfillErrors` | list<[BackfillError](shapes-4.md#backfillerror)> | no |  | A list of errors that can occur when registering partition indexes for an existing table. |

### PartitionIndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### PartitionValueList

- Kind: structure
- Contains a list of values defining partitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes |  | The list of values. |

### Permission

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SELECT` |  |
| `ALTER` |  |
| `DROP` |  |
| `DELETE` |  |
| `INSERT` |  |
| `CREATE_DATABASE` |  |
| `CREATE_TABLE` |  |
| `DATA_LOCATION_ACCESS` |  |

### PermissionType

- Kind: enum

| Value | Description |
|---|---|
| `COLUMN_PERMISSION` |  |
| `CELL_FILTER_PERMISSION` |  |
| `NESTED_PERMISSION` |  |
| `NESTED_CELL_PERMISSION` |  |

### PermissionTypeMismatchException

- Kind: structure (error, client)
- The operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | There is a mismatch between the SupportedPermissionType used in the query request and the permissions defined on the target table. |

### PhysicalConnectionRequirements

- Kind: structure
- The OAuth client app in GetConnection response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The subnet ID used by the connection. |
| `SecurityGroupIdList` | list<string> | no | length 0..50 | The security group ID list used by the connection. |
| `AvailabilityZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The connection's Availability Zone. |

### PiiType

- Kind: enum

| Value | Description |
|---|---|
| `RowAudit` |  |
| `RowHashing` |  |
| `RowMasking` |  |
| `RowPartialMasking` |  |
| `ColumnAudit` |  |
| `ColumnHashing` |  |
| `ColumnMasking` |  |

### PostgreSQLCatalogSource

- Kind: structure
- Specifies a PostgresSQL data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |

### PostgreSQLCatalogTarget

- Kind: structure
- Specifies a target that uses Postgres SQL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data target. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the data target. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to write to. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to write to. |

### Predecessor

- Kind: structure
- A job run that was used in the predicate of a conditional trigger that triggered this job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition used by the predecessor job run. |
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The job-run ID of the predecessor job run. |

### Predicate

- Kind: structure
- Defines the predicate of the trigger, which determines when it fires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Logical` | [Logical](shapes-3.md#logical) | no |  | An optional field if only one condition is listed. If multiple conditions are listed, then this field is required. |
| `Conditions` | list<[Condition](shapes-3.md#condition)> | no | length 0..500 | A list of the conditions that determine when the trigger will fire. |

### PrincipalPermissions

- Kind: structure
- Permissions granted to a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal who is granted permissions. |
| `Permissions` | list<[Permission](shapes-4.md#permission)> | no |  | The permissions that are granted to the principal. |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `ROLE` |  |
| `GROUP` |  |

### ProfileConfiguration

- Kind: structure
- Specifies the job and session values that an admin configures in an Glue usage profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionConfiguration` | map<string, [ConfigurationObject](shapes-1.md#configurationobject)> | no |  | A key-value map of configuration parameters for Glue sessions. |
| `JobConfiguration` | map<string, [ConfigurationObject](shapes-1.md#configurationobject)> | no |  | A key-value map of configuration parameters for Glue jobs. |

### ProfilingResultsOptions

- Kind: structure
- The configuration for writing profiling results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WriteProfilingResultsEnabled` | boolean | no |  | Set to true to write profiling results. |
| `CatalogTableConfig` | [CatalogTableConfigOptions](shapes-1.md#catalogtableconfigoptions) | no |  | The Glue Data Catalog table configuration for storing the profiling results. |
| `DistributionResults` | [DistributionResultsOptions](shapes-2.md#distributionresultsoptions) | no |  | The configuration for writing distribution results. |

### Property

- Kind: structure
- An object that defines a connection type for a compute environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The name of the property. |
| `Description` | string | yes | length 0..1024 | A description of the property. |
| `Required` | boolean | yes |  | Indicates whether the property is required. |
| `DefaultValue` | string | no |  | The default value for the property. |
| `PropertyTypes` | list<[PropertyType](shapes-4.md#propertytype)> | yes | model default `[]` | Describes the type of property. |
| `AllowedValues` | list<[AllowedValue](shapes-1.md#allowedvalue)> | no |  | A list of `AllowedValue` objects representing the values allowed for the property. |
| `DataOperationScopes` | list<[DataOperation](shapes-1.md#dataoperation)> | no |  | Indicates which data operations are applicable to the property. |
| `KeyOverride` | string | no |  | A key name to use when sending this property in API requests, if different from the display name. |
| `PropertyLocation` | [PropertyLocation](shapes-4.md#propertylocation) | no |  | Specifies where this property should be included in REST requests, such as in headers, query parameters, or request body. |

### PropertyLocation

- Kind: enum

| Value | Description |
|---|---|
| `HEADER` |  |
| `BODY` |  |
| `QUERY_PARAM` |  |
| `PATH` |  |

### PropertyPredicate

- Kind: structure
- Defines a property predicate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..1024 | The key of the property. |
| `Value` | string | no | length 1..1024 | The value of the property. |
| `Comparator` | [Comparator](shapes-1.md#comparator) | no |  | The comparator used to compare this property to others. |

### PropertyType

- Kind: enum

| Value | Description |
|---|---|
| `USER_INPUT` |  |
| `SECRET` |  |
| `READ_ONLY` |  |
| `UNUSED` |  |
| `SECRET_OR_USER_INPUT` |  |

### QuerySessionContext

- Kind: structure
- A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context.<br>For more information about how to utilize QuerySessionContext, see [Lake Formation workflow for application integration API operations](https://docs.aws.amazon.com/lake-formation/latest/dg/api-overview.html) in the developer guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier generated by the query engine for the query. |
| `QueryStartTime` | timestamp | no |  | A timestamp provided by the query engine for when the query started. |
| `ClusterId` | string | no |  | An identifier string for the consumer cluster. |
| `QueryAuthorizationId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A cryptographically generated query identifier generated by Glue or Lake Formation. |
| `AdditionalContext` | map<string, string> | no |  | An opaque string-string map passed by the query engine. |

### QuoteChar

- Kind: enum

| Value | Description |
|---|---|
| `quote` |  |
| `quillemet` |  |
| `single_quote` |  |
| `disabled` |  |

### RLSProperties

- Kind: structure
- A structure that describes the default row-level security policy of a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultRLSPolicy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the default row-level security policy applied to the table. |

### Recipe

- Kind: structure
- A Glue Studio node that uses a Glue DataBrew recipe in Glue jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Glue Studio node. |
| `Inputs` | list<string> | yes | length 1..1 | The nodes that are inputs to the recipe node, identified by id. |
| `RecipeReference` | [RecipeReference](shapes-4.md#recipereference) | no |  | A reference to the DataBrew recipe used by the node. |
| `RecipeSteps` | list<[RecipeStep](shapes-4.md#recipestep)> | no |  | Transform steps used in the recipe node. |

### RecipeAction

- Kind: structure
- Actions defined in the Glue Studio data preparation recipe node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | string | yes | length 1..128; pattern `^[A-Z\_]+$` | The operation of the recipe action. |
| `Parameters` | map<string, string> | no |  | The parameters of the recipe action. |

### RecipeReference

- Kind: structure
- A reference to a Glue DataBrew recipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecipeArn` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The ARN of the DataBrew recipe. |
| `RecipeVersion` | string | yes | length 1..16 | The RecipeVersion of the DataBrew recipe. |

### RecipeStep

- Kind: structure
- A recipe step used in a Glue Studio data preparation recipe node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [RecipeAction](shapes-4.md#recipeaction) | yes |  | The transformation action of the recipe step. |
| `ConditionExpressions` | list<[ConditionExpression](shapes-1.md#conditionexpression)> | no |  | The condition expressions for the recipe step. |

### RecommendationMode

- Kind: enum
- Specifies the mode for how Glue Data Quality recommends rules.<br>- `BASIC` uses an Glue job to analyze table data and recommend rules. This value is the default.<br>- `ADVANCED` uses Amazon Athena to analyze table data and Amazon Bedrock to recommend rules.

| Value | Description |
|---|---|
| `BASIC` |  |
| `ADVANCED` |  |

### RecrawlBehavior

- Kind: enum

| Value | Description |
|---|---|
| `CRAWL_EVERYTHING` |  |
| `CRAWL_NEW_FOLDERS_ONLY` |  |
| `CRAWL_EVENT_MODE` |  |

### RecrawlPolicy

- Kind: structure
- When crawling an Amazon S3 data source after the first crawl is complete, specifies whether to crawl the entire dataset again or to crawl only folders that were added since the last crawler run. For more information, see [Incremental Crawls in Glue](https://docs.aws.amazon.com/glue/latest/dg/incremental-crawls.html) in the developer guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecrawlBehavior` | [RecrawlBehavior](shapes-4.md#recrawlbehavior) | no |  | Specifies whether to crawl the entire dataset again or to crawl only folders that were added since the last crawler run.<br>A value of `CRAWL_EVERYTHING` specifies crawling the entire dataset again.<br>A value of `CRAWL_NEW_FOLDERS_ONLY` specifies crawling only folders that were added since the last crawler run.<br>A value of `CRAWL_EVENT_MODE` specifies crawling only the changes identified by Amazon S3 events. |

### RedshiftSource

- Kind: structure
- Specifies an Amazon Redshift data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Amazon Redshift data store. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The database table to read from. |
| `RedshiftTmpDir` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The Amazon S3 path where temporary data can be staged when copying out of the database. |
| `TmpDirIAMRole` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The IAM role with permissions. |

### RegistryId

- Kind: structure
- A wrapper structure that may contain the registry name and Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | Name of the registry. Used only for lookup. One of `RegistryArn` or `RegistryName` has to be provided. |
| `RegistryArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | Arn of the registry to be updated. One of `RegistryArn` or `RegistryName` has to be provided. |

### RegistryListItem

- Kind: structure
- A structure containing the details for a registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryName` | string | no | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `RegistryArn` | string | no | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registry. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the registry. |
| `Status` | [RegistryStatus](shapes-4.md#registrystatus) | no |  | The status of the registry. |
| `CreatedTime` | string | no |  | The data the registry was created. |
| `UpdatedTime` | string | no |  | The date the registry was updated. |

### RegistryStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `DELETING` |  |

### RelationalCatalogSource

- Kind: structure
- Specifies a Relational database data source in the Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |

### RenameField

- Kind: structure
- Specifies a transform that renames a single data property key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the transform node. |
| `Inputs` | list<string> | yes | length 1..1 | The data inputs identified by their node names. |
| `SourcePath` | list<string> | yes |  | A JSON path to a variable in the data structure for the source data. |
| `TargetPath` | list<string> | yes |  | A JSON path to a variable in the data structure for the target data. |

### ResourceAction

- Kind: enum

| Value | Description |
|---|---|
| `UPDATE` |  |
| `CREATE` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ResourceNotReadyException

- Kind: structure (error, client)
- A resource was not ready for a transaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ResourceNumberLimitExceededException

- Kind: structure (error, client)
- A resource numerical limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ResourceShareType

- Kind: enum

| Value | Description |
|---|---|
| `FOREIGN` |  |
| `ALL` |  |
| `FEDERATED` |  |

### ResourceState

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `STOPPED` |  |
| `FAILED` |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `JAR` |  |
| `FILE` |  |
| `ARCHIVE` |  |

### ResourceUri

- Kind: structure
- The URIs for function resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-4.md#resourcetype) | no |  | The type of the resource. |
| `Uri` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The URI for accessing the resource. |
| `LastModified` | timestamp | no |  | The time at which the resource was last modified in Amazon S3. Glue records this value when you create or update a function whose `GovernanceMode` is `LAKE_FORMATION`. Analytics engines use it to verify that the resource hasn't changed. This is an output-only field. |

### ResponseConfiguration

- Kind: structure
- Configuration that defines how to parse JSON responses from REST API calls, including paths to result data and error information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultPath` | string | yes | length 1..512; pattern `^\$(\.[a-zA-Z0-9_.@\[\]\(\)-]+)*$` | The JSON path expression that identifies where the actual result data is located within the API response. |
| `ErrorPath` | string | no | length 1..512; pattern `^\$(\.[a-zA-Z0-9_.@\[\]\(\)-]+)*$` | The JSON path expression that identifies where error information is located within API responses when requests fail. |

### ResponseExtractionMapping

- Kind: structure
- Configuration that defines how to extract values from HTTP response content or headers for use in subsequent requests or parameter mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentPath` | string | no | length 1..512; pattern `^\$(\.[a-zA-Z0-9_.@\[\]\(\)-]+)*$` | A JSON path expression that specifies how to extract a value from the response body content. |
| `HeaderKey` | string | no | length 1..128; pattern `^[a-zA-Z0-9_-]+$` | The name of an HTTP response header from which to extract the value. |

### ResultTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `PASSED_ONLY` |  |
| `FAILED_ONLY` |  |

### RetentionConfiguration

- Kind: structure
- The configuration for a snapshot retention optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `icebergConfiguration` | [IcebergRetentionConfiguration](shapes-3.md#icebergretentionconfiguration) | no |  | The configuration for an Iceberg snapshot retention optimizer. |

### RetentionMetrics

- Kind: structure
- A structure that contains retention metrics for the optimizer run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IcebergMetrics` | [IcebergRetentionMetrics](shapes-3.md#icebergretentionmetrics) | no |  | A structure containing the Iceberg retention metrics for the optimizer run. |

### Route

- Kind: structure
- Specifies a route node that directs data to different output paths based on defined filtering conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the route node. |
| `Inputs` | list<string> | yes | length 1..1 | The input connection for the route node. |
| `GroupFiltersList` | list<[GroupFilters](shapes-2.md#groupfilters)> | yes |  | A list of group filters that define the routing conditions and criteria for directing data to different output paths. |

### RowLevelResultsOptions

- Kind: structure
- The configuration for writing row-level evaluation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRowsToWrite` | integer | no |  | The maximum number of rows to write in the results. |
| `ResultType` | [ResultTypeEnum](shapes-4.md#resulttypeenum) | no |  | The result type to include in the row-level results output. |
| `CatalogTableConfig` | [CatalogTableConfigOptions](shapes-1.md#catalogtableconfigoptions) | no |  | The Glue Data Catalog table configuration for storing the results. |

### RunIdentifier

- Kind: structure
- A run identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Run ID. |
| `JobRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Job Run ID. |

### RunMetrics

- Kind: structure
- Metrics for the optimizer run.<br>This structure is deprecated. See the individual metric members for compaction, retention, and orphan file deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfBytesCompacted` | string | no |  | The number of bytes removed by the compaction job run. |
| `NumberOfFilesCompacted` | string | no |  | The number of files removed by the compaction job run. |
| `NumberOfDpus` | string | no |  | The number of DPUs consumed by the job, rounded up to the nearest whole number. |
| `JobDurationInHour` | string | no |  | The duration of the job in hours. |

### S3CatalogDeltaSource

- Kind: structure
- Specifies a Delta Lake data source that is registered in the Glue Data Catalog. The data source must be stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Delta Lake data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalDeltaOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Delta Lake source. |

### S3CatalogHudiSource

- Kind: structure
- Specifies a Hudi data source that is registered in the Glue Data Catalog. The Hudi data source must be stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Hudi data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalHudiOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Hudi source. |

### S3CatalogIcebergSource

- Kind: structure
- Specifies an Apache Iceberg data source that is registered in the Glue Data Catalog. The Iceberg data source must be stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Iceberg data source. |
| `Database` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the database to read from. |
| `Table` | string | yes | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | The name of the table in the database to read from. |
| `AdditionalIcebergOptions` | map<string, string> | no |  | Specifies additional connection options for the Iceberg data source. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Iceberg source. |

### S3DeltaSource

- Kind: structure
- Specifies a Delta Lake data source stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([^\r\n])*$` | The name of the Delta Lake source. |
| `Paths` | list<string> | yes |  | A list of the Amazon S3 paths to read from. |
| `AdditionalDeltaOptions` | map<string, string> | no |  | Specifies additional connection options. |
| `AdditionalOptions` | [S3DirectSourceAdditionalOptions](shapes-4.md#s3directsourceadditionaloptions) | no |  | Specifies additional options for the connector. |
| `OutputSchemas` | list<[GlueSchema](shapes-2.md#glueschema)> | no |  | Specifies the data schema for the Delta Lake source. |

### S3DirectSourceAdditionalOptions

- Kind: structure
- Specifies additional connection options for the Amazon S3 data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundedSize` | long | no |  | Sets the upper limit for the target size of the dataset in bytes that will be processed. |
| `BoundedFiles` | long | no |  | Sets the upper limit for the target number of files that will be processed. |
| `EnableSamplePath` | boolean | no |  | Sets option to enable a sample path. |
| `SamplePath` | string | no | pattern `^([\u0009\u000B\u000C\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF])*$` | If enabled, specifies the sample path. |

### S3Encryption

- Kind: structure
- Specifies how Amazon Simple Storage Service (Amazon S3) data should be encrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3EncryptionMode` | [S3EncryptionMode](shapes-4.md#s3encryptionmode) | no |  | The encryption mode to use for Amazon S3 data. |
| `KmsKeyArn` | string | no | pattern `^$\|arn:aws[a-z0-9-]*:kms:` | The Amazon Resource Name (ARN) of the KMS key to be used to encrypt the data. |

### S3EncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `SSE-KMS` |  |
| `SSE-S3` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `RunMetrics` says "This structure is deprecated. See the individual metric members for compaction, retention, and orphan file deletion.".

## Related

- [README](README.md)
