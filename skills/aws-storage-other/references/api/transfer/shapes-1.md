---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json
---

# AWS Transfer Family data types (transfer) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `transfer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json#L252-L262 (shape `As2Transport`, lines 252-262 of the model file, verbatim):

```json
    "com.amazonaws.transfer#As2Transport": {
      "type": "enum",
      "members": {
        "HTTP": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "HTTP"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AgreementStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### As2AsyncMdnConnectorConfig

- Kind: structure
- Contains the configuration details for asynchronous Message Disposition Notification (MDN) responses in AS2 connectors. This configuration specifies where asynchronous MDN responses should be sent and which servers should handle them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 0..255 | The URL endpoint where asynchronous MDN responses should be sent. |
| `ServerIds` | list<string> | no | length 1..10 | A list of server identifiers that can handle asynchronous MDN responses. You can specify between 1 and 10 server IDs. |

### As2ConnectorConfig

- Kind: structure
- Contains the details for an AS2 connector object. The connector object is used for AS2 outbound processes, to connect the Transfer Family customer with the trading partner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the AS2 local profile. |
| `PartnerProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the partner profile for the connector. |
| `MessageSubject` | string | no | length 1..1024; pattern `^[\u0020-\u007E\t]+$`; sensitive | Used as the `Subject` HTTP header attribute in AS2 messages that are being sent with the connector. |
| `Compression` | [CompressionEnum](shapes-1.md#compressionenum) | no |  | Specifies whether the AS2 file is compressed. |
| `EncryptionAlgorithm` | [EncryptionAlg](shapes-1.md#encryptionalg) | no |  | The algorithm that is used to encrypt the file.<br>Note the following:<br>- Do not use the `DES_EDE3_CBC` algorithm unless you must support a legacy client that requires it, as it is a weak encryption algorithm.<br>- You can only specify `NONE` if the URL for your connector uses HTTPS. Using HTTPS ensures that no traffic is sent in clear text. |
| `SigningAlgorithm` | [SigningAlg](shapes-1.md#signingalg) | no |  | The algorithm that is used to sign the AS2 messages sent with the connector. |
| `MdnSigningAlgorithm` | [MdnSigningAlg](shapes-1.md#mdnsigningalg) | no |  | The signing algorithm for the MDN response.<br>Note:<br>If set to DEFAULT (or not set at all), the value for `SigningAlgorithm` is used. |
| `MdnResponse` | [MdnResponse](shapes-1.md#mdnresponse) | no |  | Used for outbound requests (from an Transfer Family connector to a partner AS2 server) to determine whether the partner response for transfers is synchronous or asynchronous. Specify either of the following values:<br>- `ASYNC`: The system expects an asynchronous MDN response, confirming that the file was transferred successfully (or not).<br>- `SYNC`: The system expects a synchronous MDN response, confirming that the file was transferred successfully (or not).<br>- `NONE`: Specifies that no MDN response is required. |
| `BasicAuthSecretId` | string | no | length 0..2048 | Provides Basic authentication support to the AS2 Connectors API. To use Basic authentication, you must provide the name or Amazon Resource Name (ARN) of a secret in Secrets Manager.<br>The default value for this parameter is `null`, which indicates that Basic authentication is not enabled for the connector.<br>If the connector should use Basic authentication, the secret needs to be in the following format:<br>`{ "Username": "user-name", "Password": "user-password" }`<br>Replace `user-name` and `user-password` with the credentials for the actual user that is being authenticated.<br>Note the following:<br>- You are storing these credentials in Secrets Manager, not passing them directly into this API.<br>- If you are using the API, SDKs, or CloudFormation to configure your connector, then you must create the secret before you can enable Basic authentication. However, if you are using the Amazon Web Services management console, you can have the system create the secret for you.<br>If you have previously enabled Basic authentication for a connector, you can disable it by using the `UpdateConnector` API call. For example, if you are using the CLI, you can run the following command to remove Basic authentication:<br>`update-connector --connector-id my-connector-id --as2-config 'BasicAuthSecretId=""'` |
| `PreserveContentType` | [PreserveContentType](shapes-1.md#preservecontenttype) | no |  | Allows you to use the Amazon S3 `Content-Type` that is associated with objects in S3 instead of having the content type mapped based on the file extension. This parameter is enabled by default when you create an AS2 connector from the console, but disabled by default when you create an AS2 connector by calling the API directly. |
| `AsyncMdnConfig` | [As2AsyncMdnConnectorConfig](shapes-1.md#as2asyncmdnconnectorconfig) | no |  | Configuration settings for asynchronous Message Disposition Notification (MDN) responses. This allows you to configure where asynchronous MDN responses should be sent and which servers should handle them. |

### As2Transport

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |

### CertificateStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING_ROTATION` |  |
| `INACTIVE` |  |

### CertificateType

- Kind: enum

| Value | Description |
|---|---|
| `CERTIFICATE` |  |
| `CERTIFICATE_WITH_PRIVATE_KEY` |  |

### CertificateUsageType

- Kind: enum

| Value | Description |
|---|---|
| `SIGNING` |  |
| `ENCRYPTION` |  |
| `TLS` |  |

### CommunicationMode

- Kind: enum

| Value | Description |
|---|---|
| `CLIENT_TALK_FIRST` |  |
| `SERVER_TALK_FIRST` |  |

### CompressionEnum

- Kind: enum

| Value | Description |
|---|---|
| `ZLIB` |  |
| `DISABLED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception is thrown when the `UpdateServer` is called for a file transfer protocol-enabled server that has VPC as the endpoint type and the server's `VpcEndpointID` is not in the available state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ConnectorEgressConfig

- Kind: union
- Configuration structure that defines how traffic is routed from the connector to the SFTP server. Contains VPC Lattice settings when using VPC_LATTICE egress type for private connectivity through customer VPCs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcLattice` | [ConnectorVpcLatticeEgressConfig](shapes-1.md#connectorvpclatticeegressconfig) | no |  | VPC_LATTICE configuration for routing connector traffic through customer VPCs. Enables private connectivity to SFTP servers without requiring public internet access or complex network configurations. |

### ConnectorEgressType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `VPC_LATTICE` |  |

### ConnectorFileTransferResult

- Kind: structure
- A structure that contains the details for files transferred using an SFTP connector, during a single transfer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilePath` | string | yes | length 1..1024; pattern `^(.)+$` | The filename and path to where the file was sent to or retrieved from. |
| `StatusCode` | [TransferTableStatus](shapes-1.md#transfertablestatus) | yes |  | The current status for the transfer. |
| `FailureCode` | string | no |  | For transfers that fail, this parameter contains a code indicating the reason. For example, `RETRIEVE_FILE_NOT_FOUND` |
| `FailureMessage` | string | no |  | For transfers that fail, this parameter describes the reason for the failure. |

### ConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ERRORED` |  |
| `PENDING` |  |

### ConnectorVpcLatticeEgressConfig

- Kind: structure
- VPC_LATTICE egress configuration that specifies the Resource Configuration ARN and port for connecting to SFTP servers through customer VPCs. Requires a valid Resource Configuration with appropriate network access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceConfigurationArn` | string | yes | length 1..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | ARN of the VPC_LATTICE Resource Configuration that defines the target SFTP server location. Must point to a valid Resource Configuration in the customer's VPC with appropriate network connectivity to the SFTP server. |
| `PortNumber` | integer | no | range 1..65535 | Port number for connecting to the SFTP server through VPC_LATTICE. Defaults to 22 if not specified. Must match the port on which the target SFTP server is listening. |

### ConnectorsIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### CopyStepDetails

- Kind: structure
- Each step type has its own `StepDetails` structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..30; pattern `^[\w-]*$` | The name of the step, used as an identifier. |
| `DestinationFileLocation` | [InputFileLocation](shapes-1.md#inputfilelocation) | no |  | Specifies the location for the file being copied. Use `${Transfer:UserName}` or `${Transfer:UploadDate}` in this field to parametrize the destination prefix by username or uploaded date.<br>- Set the value of `DestinationFileLocation` to `${Transfer:UserName}` to copy uploaded files to an Amazon S3 bucket that is prefixed with the name of the Transfer Family user that uploaded the file.<br>- Set the value of `DestinationFileLocation` to `${Transfer:UploadDate}` to copy uploaded files to an Amazon S3 bucket that is prefixed with the date of the upload.<br>Note:<br>The system resolves `UploadDate` to a date format of YYYY-MM-DD, based on the date the file is uploaded in UTC. |
| `OverwriteExisting` | [OverwriteExisting](shapes-1.md#overwriteexisting) | no |  | A flag that indicates whether to overwrite an existing file of the same name. The default is `FALSE`.<br>If the workflow is processing a file that has the same name as an existing file, the behavior is as follows:<br>- If `OverwriteExisting` is `TRUE`, the existing file is replaced with the file being processed.<br>- If `OverwriteExisting` is `FALSE`, nothing happens, and the workflow processing stops. |
| `SourceFileLocation` | string | no | length 0..256; pattern `^\$\{(\w+.)+\w+\}$` | Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.<br>- To use the previous file as the input, enter `${previous.file}`. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.<br>- To use the originally uploaded file location as input for this step, enter `${original.file}`. |

### CustomDirectoriesType

- Kind: structure
- Contains Amazon S3 locations for storing specific types of AS2 message files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailedFilesDirectory` | string | yes | length 0..1024; pattern `^(\|/.*)$` | Specifies a location to store failed AS2 message files. |
| `MdnFilesDirectory` | string | yes | length 0..1024; pattern `^(\|/.*)$` | Specifies a location to store MDN files. |
| `PayloadFilesDirectory` | string | yes | length 0..1024; pattern `^(\|/.*)$` | Specifies a location to store the payload for AS2 message files. |
| `StatusFilesDirectory` | string | yes | length 0..1024; pattern `^(\|/.*)$` | Specifies a location to store AS2 status messages. |
| `TemporaryFilesDirectory` | string | yes | length 0..1024; pattern `^(\|/.*)$` | Specifies a location to store temporary AS2 message files. |

### CustomHttpHeader

- Kind: structure
- Represents a custom HTTP header that can be included in AS2 messages. Each header consists of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$`; sensitive | The name of the custom HTTP header. |
| `Value` | string | no | length 0..256; pattern `^[a-zA-Z0-9 +\-./:=@_]*$`; sensitive | The value of the custom HTTP header. |

### CustomStepDetails

- Kind: structure
- Each step type has its own `StepDetails` structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..30; pattern `^[\w-]*$` | The name of the step, used as an identifier. |
| `Target` | string | no | length 0..170; pattern `^arn:[a-z-]+:lambda:.*$` | The ARN for the Lambda function that is being called. |
| `TimeoutSeconds` | integer | no | range 1..1800 | Timeout, in seconds, for the step. |
| `SourceFileLocation` | string | no | length 0..256; pattern `^\$\{(\w+.)+\w+\}$` | Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.<br>- To use the previous file as the input, enter `${previous.file}`. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.<br>- To use the originally uploaded file location as input for this step, enter `${original.file}`. |

### CustomStepStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILURE` |  |

### DecryptStepDetails

- Kind: structure
- Each step type has its own `StepDetails` structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..30; pattern `^[\w-]*$` | The name of the step, used as an identifier. |
| `Type` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The type of encryption used. Currently, this value must be `PGP`. |
| `SourceFileLocation` | string | no | length 0..256; pattern `^\$\{(\w+.)+\w+\}$` | Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.<br>- To use the previous file as the input, enter `${previous.file}`. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.<br>- To use the originally uploaded file location as input for this step, enter `${original.file}`. |
| `OverwriteExisting` | [OverwriteExisting](shapes-1.md#overwriteexisting) | no |  | A flag that indicates whether to overwrite an existing file of the same name. The default is `FALSE`.<br>If the workflow is processing a file that has the same name as an existing file, the behavior is as follows:<br>- If `OverwriteExisting` is `TRUE`, the existing file is replaced with the file being processed.<br>- If `OverwriteExisting` is `FALSE`, nothing happens, and the workflow processing stops. |
| `DestinationFileLocation` | [InputFileLocation](shapes-1.md#inputfilelocation) | yes |  | Specifies the location for the file being decrypted. Use `${Transfer:UserName}` or `${Transfer:UploadDate}` in this field to parametrize the destination prefix by username or uploaded date.<br>- Set the value of `DestinationFileLocation` to `${Transfer:UserName}` to decrypt uploaded files to an Amazon S3 bucket that is prefixed with the name of the Transfer Family user that uploaded the file.<br>- Set the value of `DestinationFileLocation` to `${Transfer:UploadDate}` to decrypt uploaded files to an Amazon S3 bucket that is prefixed with the date of the upload.<br>Note:<br>The system resolves `UploadDate` to a date format of YYYY-MM-DD, based on the date the file is uploaded in UTC. |

### DeleteStepDetails

- Kind: structure
- The name of the step, used to identify the delete step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..30; pattern `^[\w-]*$` | The name of the step, used as an identifier. |
| `SourceFileLocation` | string | no | length 0..256; pattern `^\$\{(\w+.)+\w+\}$` | Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.<br>- To use the previous file as the input, enter `${previous.file}`. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.<br>- To use the originally uploaded file location as input for this step, enter `${original.file}`. |

### DescribedAccess

- Kind: structure
- Describes the properties of the access that was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>In most cases, you can use this value instead of the session policy to lock down the associated access to the designated home directory ("`chroot`"). To do this, you can set `Entry` to '/' and set `Target` to the `HomeDirectory` parameter value. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  |  |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ExternalId` | string | no | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

### DescribedAgreement

- Kind: structure
- Describes the properties of an agreement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) for the agreement. |
| `AgreementId` | string | no | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | The name or short description that's used to identify the agreement. |
| `Status` | [AgreementStatusType](shapes-1.md#agreementstatustype) | no |  | The current status of the agreement, either `ACTIVE` or `INACTIVE`. |
| `ServerId` | string | no | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This identifier indicates the specific server that the agreement uses. |
| `LocalProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the AS2 local profile. |
| `PartnerProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the partner profile used in the agreement. |
| `BaseDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for files that are transferred by using the AS2 protocol. |
| `AccessRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for agreements. |
| `PreserveFilename` | [PreserveFilenameType](shapes-1.md#preservefilenametype) | no |  | Determines whether or not Transfer Family appends a unique string of characters to the end of the AS2 message payload filename when saving it.<br>- `ENABLED`: the filename provided by your trading parter is preserved when the file is saved.<br>- `DISABLED` (default value): when Transfer Family saves the file, the filename is adjusted, as described in [File names and locations](https://docs.aws.amazon.com/transfer/latest/userguide/send-as2-messages.html#file-names-as2). |
| `EnforceMessageSigning` | [EnforceMessageSigningType](shapes-1.md#enforcemessagesigningtype) | no |  | Determines whether or not unsigned messages from your trading partners will be accepted.<br>- `ENABLED`: Transfer Family rejects unsigned messages from your trading partner.<br>- `DISABLED` (default value): Transfer Family accepts unsigned messages from your trading partner. |
| `CustomDirectories` | [CustomDirectoriesType](shapes-1.md#customdirectoriestype) | no |  | A `CustomDirectoriesType` structure. This structure specifies custom directories for storing various AS2 message files. You can specify directories for the following types of files.<br>- Failed files<br>- MDN files<br>- Payload files<br>- Status files<br>- Temporary files |

### DescribedCertificate

- Kind: structure
- Describes the properties of a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) for the certificate. |
| `CertificateId` | string | no | length 22..22; pattern `^cert-([0-9a-f]{17})$` | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |
| `Usage` | [CertificateUsageType](shapes-1.md#certificateusagetype) | no |  | Specifies how this certificate is used. It can be used in the following ways:<br>- `SIGNING`: For signing AS2 messages<br>- `ENCRYPTION`: For encrypting AS2 messages<br>- `TLS`: For securing AS2 communications sent over HTTPS |
| `Status` | [CertificateStatusType](shapes-1.md#certificatestatustype) | no |  | A certificate's status can be either `ACTIVE` or `INACTIVE`.<br>You can set `ActiveDate` and `InactiveDate` in the `UpdateCertificate` call. If you set values for these parameters, those values are used to determine whether the certificate has a status of `ACTIVE` or `INACTIVE`.<br>If you don't set values for `ActiveDate` and `InactiveDate`, we use the `NotBefore` and `NotAfter` date as specified on the X509 certificate to determine when a certificate is active and when it is inactive. |
| `Certificate` | string | no | length 1..16384; pattern `^[\t\n\r\u0020-\u00FF]+$`; sensitive | The file name for the certificate. |
| `CertificateChain` | string | no | length 1..2097152; pattern `^[\t\n\r\u0020-\u00FF]+$`; sensitive | The list of certificates that make up the chain for the certificate. |
| `ActiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes active. If you do not specify a value, `ActiveDate` takes the same value as `NotBeforeDate`, which is specified by the CA. |
| `InactiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes inactive. If you do not specify a value, `InactiveDate` takes the same value as `NotAfterDate`, which is specified by the CA. |
| `Serial` | string | no | length 0..48; pattern `^[0-9a-fA-F{}:?]*$` | The serial number for the certificate. |
| `NotBeforeDate` | timestamp | no |  | The earliest date that the certificate is valid. |
| `NotAfterDate` | timestamp | no |  | The final date that the certificate is valid. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | If a private key has been specified for the certificate, its type is `CERTIFICATE_WITH_PRIVATE_KEY`. If there is no private key, the type is `CERTIFICATE`. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | The name or description that's used to identity the certificate. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for certificates. |

### DescribedConnector

- Kind: structure
- Describes the parameters for the connector, as identified by the `ConnectorId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) for the connector. |
| `ConnectorId` | string | no | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `Url` | string | no | length 0..255 | The URL of the partner's AS2 or SFTP endpoint.<br>When creating AS2 connectors or service-managed SFTP connectors (connectors without egress configuration), you must provide a URL to specify the remote server endpoint. For VPC Lattice type connectors, the URL must be null. |
| `As2Config` | [As2ConnectorConfig](shapes-1.md#as2connectorconfig) | no |  | A structure that contains the parameters for an AS2 connector object. |
| `AccessRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `LoggingRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a connector to turn on CloudWatch logging for Amazon S3 events. When set, you can view connector activity in your CloudWatch logs. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for connectors. |
| `SftpConfig` | [SftpConnectorConfig](shapes-1.md#sftpconnectorconfig) | no |  | A structure that contains the parameters for an SFTP connector object. |
| `ServiceManagedEgressIpAddresses` | list<string> | no |  | The list of egress IP addresses of this connector. These IP addresses are assigned automatically when you create the connector. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^TransferSFTPConnectorSecurityPolicy-[A-Za-z0-9-]+$` | The text name of the security policy for the specified connector. |
| `EgressConfig` | [DescribedConnectorEgressConfig](shapes-1.md#describedconnectoregressconfig) | no |  | Current egress configuration of the connector, showing how traffic is routed to the SFTP server. Contains VPC Lattice settings when using VPC_LATTICE egress type.<br>When using the VPC_LATTICE egress type, Transfer Family uses a managed Service Network to simplify the resource sharing process. |
| `EgressType` | [ConnectorEgressType](shapes-1.md#connectoregresstype) | yes | model default `"SERVICE_MANAGED"` | Type of egress configuration for the connector. SERVICE_MANAGED uses Transfer Family managed NAT gateways, while VPC_LATTICE routes traffic through customer VPCs using VPC Lattice. |
| `ErrorMessage` | string | no |  | Error message providing details when the connector is in ERRORED status. Contains information to help troubleshoot connector creation or operation failures. |
| `Status` | [ConnectorStatus](shapes-1.md#connectorstatus) | yes | model default `"ACTIVE"` | Current status of the connector. PENDING indicates creation/update in progress, ACTIVE means ready for operations, and ERRORED indicates a failure requiring attention. |
| `IpAddressType` | [ConnectorsIpAddressType](shapes-1.md#connectorsipaddresstype) | no |  | IP address type for the connector's network connections. When set to `IPV4`, the connector uses IPv4 addresses only. When set to `DUALSTACK`, the connector supports both IPv4 and IPv6 addresses, with IPv6 preferred when available. |

### DescribedConnectorEgressConfig

- Kind: union
- Response structure containing the current egress configuration details for the connector. Shows how traffic is currently routed from the connector to the SFTP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcLattice` | [DescribedConnectorVpcLatticeEgressConfig](shapes-1.md#describedconnectorvpclatticeegressconfig) | no |  | VPC_LATTICE configuration details in the response, showing the current Resource Configuration ARN and port settings for VPC-based connectivity. |

### DescribedConnectorVpcLatticeEgressConfig

- Kind: structure
- VPC_LATTICE egress configuration details in the response, containing the Resource Configuration ARN and port number currently configured for the connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceConfigurationArn` | string | yes | length 1..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | ARN of the VPC_LATTICE Resource Configuration currently used by the connector. This Resource Configuration defines the network path to the SFTP server through the customer's VPC. |
| `PortNumber` | integer | no | range 1..65535 | Port number currently configured for SFTP connections through VPC_LATTICE. Shows the port on which the connector attempts to connect to the target SFTP server. |

### DescribedHostKey

- Kind: structure
- The details for a server host key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) for the host key. |
| `HostKeyId` | string | no | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | A unique identifier for the host key. |
| `HostKeyFingerprint` | string | no |  | The public key fingerprint, which is a short sequence of bytes used to identify the longer public key. |
| `Description` | string | no | length 0..200; pattern `^[\p{Print}]*$` | The text description for this host key. |
| `Type` | string | no |  | The encryption algorithm that is used for the host key. The `Type` parameter is specified by using one of the following values:<br>- `ssh-rsa`<br>- `ssh-ed25519`<br>- `ecdsa-sha2-nistp256`<br>- `ecdsa-sha2-nistp384`<br>- `ecdsa-sha2-nistp521` |
| `DateImported` | timestamp | no |  | The date on which the host key was added to the server. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for host keys. |
| `StorageType` | [HostKeyStorageType](shapes-1.md#hostkeystoragetype) | no |  | Specifies whether the host key is stored by Transfer Family (`SERVICE_MANAGED`) or in Secrets Manager (`SECRETS_MANAGER`). |
| `SecretId` | string | no | length 1..2048 | The ARN of the Secrets Manager secret that stores the host key material, when `StorageType` is `SECRETS_MANAGER`. |

### DescribedIdentityCenterConfig

- Kind: structure
- A structure that contains the details of the IAM Identity Center used for your web app. Returned during a call to `DescribeWebApp`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no | length 10..1224; pattern `^arn:[\w-]+:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) for the IAM Identity Center application: this value is set automatically when you create your web app. |
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:[\w-]+:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) for the IAM Identity Center used for the web app. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The IAM role in IAM Identity Center used for the web app. |

### DescribedProfile

- Kind: structure
- The details for a local or partner AS2 profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) for the profile. |
| `ProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the local or partner AS2 profile. |
| `ProfileType` | [ProfileType](shapes-1.md#profiletype) | no |  | Indicates whether to list only `LOCAL` type profiles or only `PARTNER` type profiles. If not supplied in the request, the command lists all types of profiles. |
| `As2Id` | string | no | length 1..128; pattern `^[\u0020-\u007E\s]*$` | The `As2Id` is the AS2-name, as defined in the [RFC 4130](https://datatracker.ietf.org/doc/html/rfc4130). For inbound transfers, this is the `AS2-From` header for the AS2 messages sent from the partner. For outbound connectors, this is the `AS2-To` header for the AS2 messages sent to the partner using the `StartFileTransfer` API operation. This ID cannot include spaces. |
| `CertificateIds` | list<string> | no |  | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for profiles. |

### DescribedSecurityPolicy

- Kind: structure
- Describes the properties of a security policy that you specify. For more information about security policies, see [Working with security policies for servers](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html) or [Working with security policies for SFTP connectors](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies-connectors.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Fips` | boolean | no |  | Specifies whether this policy enables Federal Information Processing Standards (FIPS). This parameter applies to both server and connector security policies. |
| `SecurityPolicyName` | string | yes | length 0..100; pattern `^Transfer[A-Za-z0-9]*SecurityPolicy-[A-Za-z0-9-]+$` | The text name of the specified security policy. |
| `SshCiphers` | list<string> | no |  | Lists the enabled Secure Shell (SSH) cipher encryption algorithms in the security policy that is attached to the server or connector. This parameter applies to both server and connector security policies. |
| `SshKexs` | list<string> | no |  | Lists the enabled SSH key exchange (KEX) encryption algorithms in the security policy that is attached to the server or connector. This parameter applies to both server and connector security policies. |
| `SshMacs` | list<string> | no |  | Lists the enabled SSH message authentication code (MAC) encryption algorithms in the security policy that is attached to the server or connector. This parameter applies to both server and connector security policies. |
| `TlsCiphers` | list<string> | no |  | Lists the enabled Transport Layer Security (TLS) cipher encryption algorithms in the security policy that is attached to the server.<br>Note:<br>This parameter only applies to security policies for servers. |
| `SshHostKeyAlgorithms` | list<string> | no |  | Lists the host key algorithms for the security policy.<br>Note:<br>This parameter only applies to security policies for connectors. |
| `Type` | [SecurityPolicyResourceType](shapes-1.md#securitypolicyresourcetype) | no |  | The resource type to which the security policy applies, either server or connector. |
| `Protocols` | list<[SecurityPolicyProtocol](shapes-1.md#securitypolicyprotocol)> | no | length 1..5 | Lists the file transfer protocols that the security policy applies to. |

### DescribedServer

- Kind: structure
- Describes the properties of a file transfer protocol-enabled server that was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Specifies the unique Amazon Resource Name (ARN) of the server. |
| `Certificate` | string | no | length 0..1600 | Specifies the ARN of the Amazon Web ServicesCertificate Manager (ACM) certificate. Required when `Protocols` is set to `FTPS`. |
| `ProtocolDetails` | [ProtocolDetails](shapes-1.md#protocoldetails) | no |  | The protocol settings that are configured for your server.<br>Note:<br>Avoid placing Network Load Balancers (NLBs) or NAT gateways in front of Transfer Family servers, as this increases costs and can cause performance issues, including reduced connection limits for FTPS. For more details, see [Avoid placing NLBs and NATs in front of Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/infrastructure-security.html#nlb-considerations).<br>- To indicate passive mode (for FTP and FTPS protocols), use the `PassiveIp` parameter. Enter a single dotted-quad IPv4 address, such as the external IP address of a firewall, router, or load balancer.<br>- To ignore the error that is generated when the client attempts to use the `SETSTAT` command on a file that you are uploading to an Amazon S3 bucket, use the `SetStatOption` parameter. To have the Transfer Family server ignore the `SETSTAT` command and upload files without needing to make any changes to your SFTP client, set the value to `ENABLE_NO_OP`. If you set the `SetStatOption` parameter to `ENABLE_NO_OP`, Transfer Family generates a log entry to Amazon CloudWatch Logs, so that you can determine when the client is making a `SETSTAT` call.<br>- To specify which ports your Transfer Family server listens to, use the `SftpPorts` parameter.<br>- To determine whether your Transfer Family server resumes recent, negotiated sessions through a unique session ID, use the `TlsSessionResumptionMode` parameter.<br>- `As2Transports` indicates the transport method for the AS2 messages. Currently, only HTTP is supported. |
| `Domain` | [Domain](shapes-1.md#domain) | no |  | Specifies the domain of the storage system that is used for file transfers. There are two domains available: Amazon Simple Storage Service (Amazon S3) and Amazon Elastic File System (Amazon EFS). The default value is S3. |
| `EndpointDetails` | [EndpointDetails](shapes-1.md#endpointdetails) | no |  | The virtual private cloud (VPC) endpoint settings that are configured for your server. When you host your endpoint within your VPC, you can make your endpoint accessible only to resources within your VPC, or you can attach Elastic IP addresses and make your endpoint accessible to clients over the internet. Your VPC's default security groups are automatically assigned to your endpoint. |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | Defines the type of endpoint that your server is connected to. If your server is connected to a VPC endpoint, your server isn't accessible over the public internet. |
| `HostKeyFingerprint` | string | no |  | Specifies the Base64-encoded SHA256 fingerprint of the server's host key. This value is equivalent to the output of the `ssh-keygen -l -f my-new-server-key` command. |
| `IdentityProviderDetails` | [IdentityProviderDetails](shapes-1.md#identityproviderdetails) | no |  | Specifies information to call a customer-supplied authentication API. This field is not populated when the `IdentityProviderType` of a server is `AWS_DIRECTORY_SERVICE` or `SERVICE_MANAGED`. |
| `IdentityProviderType` | [IdentityProviderType](shapes-1.md#identityprovidertype) | no |  | The mode of authentication for a server. The default value is `SERVICE_MANAGED`, which allows you to store and access user credentials within the Transfer Family service.<br>Use `AWS_DIRECTORY_SERVICE` to provide access to Active Directory groups in Directory Service for Microsoft Active Directory or Microsoft Active Directory in your on-premises environment or in Amazon Web Services using AD Connector. This option also requires you to provide a Directory ID by using the `IdentityProviderDetails` parameter.<br>Use the `API_GATEWAY` value to integrate with an identity provider of your choosing. The `API_GATEWAY` setting requires you to provide an Amazon API Gateway endpoint URL to call for authentication by using the `IdentityProviderDetails` parameter.<br>Use the `AWS_LAMBDA` value to directly use an Lambda function as your identity provider. If you choose this value, you must specify the ARN for the Lambda function in the `Function` parameter for the `IdentityProviderDetails` data type. |
| `LoggingRole` | string | no | length 0..2048; pattern `^(\|arn:.*role/\S+)$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a server to turn on Amazon CloudWatch logging for Amazon S3 or Amazon EFS events. When set, you can view user activity in your CloudWatch logs. |
| `PostAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed after the user authenticates.<br>Note:<br>The SFTP protocol does not support post-authentication display banners. |
| `PreAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed before the user authenticates. For example, the following banner displays details about using the system:<br>`This system is for the use of authorized users only. Individuals using this computer system without authority, or in excess of their authority, are subject to having all of their activities on this system monitored and recorded by system personnel.` |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..4 | Specifies the file transfer protocol or protocols over which your file transfer protocol client can connect to your server's endpoint. The available protocols are:<br>- `SFTP` (Secure Shell (SSH) File Transfer Protocol): File transfer over SSH<br>- `FTPS` (File Transfer Protocol Secure): File transfer with TLS encryption<br>- `FTP` (File Transfer Protocol): Unencrypted file transfer<br>- `AS2` (Applicability Statement 2): used for transporting structured business-to-business data<br>Note:<br>- If you select `FTPS`, you must choose a certificate stored in Certificate Manager (ACM) which is used to identify your server when clients connect to it over FTPS.<br>- If `Protocol` includes either `FTP` or `FTPS`, then the `EndpointType` must be `VPC` and the `IdentityProviderType` must be either `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `FTP`, then `AddressAllocationIds` cannot be associated.<br>- If `Protocol` is set only to `SFTP`, the `EndpointType` can be set to `PUBLIC` and the `IdentityProviderType` can be set any of the supported identity types: `SERVICE_MANAGED`, `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `AS2`, then the `EndpointType` must be `VPC`, and domain must be Amazon S3. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^Transfer[A-Za-z0-9]*SecurityPolicy-[A-Za-z0-9-]+$` | Specifies the name of the security policy for the server. |
| `ServerId` | string | no | length 19..19; pattern `^s-([0-9a-f]{17})$` | Specifies the unique system-assigned identifier for a server that you instantiate. |
| `State` | [State](shapes-1.md#state) | no |  | The condition of the server that was described. A value of `ONLINE` indicates that the server can accept jobs and transfer files. A `State` value of `OFFLINE` means that the server cannot perform file transfer operations.<br>The states of `STARTING` and `STOPPING` indicate that the server is in an intermediate state, either not fully able to respond, or not fully offline. The values of `START_FAILED` or `STOP_FAILED` can indicate an error condition. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Specifies the key-value pairs that you can use to search for and group servers that were assigned to the server that was described. |
| `UserCount` | integer | no |  | Specifies the number of users that are assigned to a server you specified with the `ServerId`. |
| `WorkflowDetails` | [WorkflowDetails](shapes-1.md#workflowdetails) | no |  | Specifies the workflow ID for the workflow to assign and the execution role that's used for executing the workflow.<br>In addition to a workflow to execute when a file is uploaded completely, `WorkflowDetails` can also contain a workflow ID (and execution role) for a workflow to execute on partial upload. A partial upload occurs when the server session disconnects while the file is still being uploaded. |
| `StructuredLogDestinations` | list<string> | no | length 0..1 | Specifies the log groups to which your server logs are sent.<br>To specify a log group, you must provide the ARN for an existing log group. In this case, the format of the log group is as follows:<br>`arn:partition:logs:region-name:amazon-account-id:log-group:log-group-name:*`<br>For example, `arn:aws:logs:us-east-1:111122223333:log-group:mytestgroup:*`<br>If you have previously specified a log group for a server, you can clear it, and in effect turn off structured logging, by providing an empty value for this parameter in an `update-server` call. For example:<br>`update-server --server-id s-1234567890abcdef0 --structured-log-destinations` |
| `S3StorageOptions` | [S3StorageOptions](shapes-1.md#s3storageoptions) | no |  | Specifies whether or not performance for your Amazon S3 directories is optimized.<br>- If using the console, this is enabled by default.<br>- If using the API or CLI, this is disabled by default.<br>By default, home directory mappings have a `TYPE` of `DIRECTORY`. If you enable this option, you would then need to explicitly set the `HomeDirectoryMapEntry` `Type` to `FILE` if you want a mapping to have a file target. |
| `As2ServiceManagedEgressIpAddresses` | list<string> | no |  | The list of egress IP addresses of this server. These IP addresses are only relevant for servers that use the AS2 protocol. They are used for sending asynchronous MDNs.<br>These IP addresses are assigned automatically when you create an AS2 server. Additionally, if you update an existing server and add the AS2 protocol, static IP addresses are assigned as well. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | Specifies whether to use IPv4 only, or to use dual-stack (IPv4 and IPv6) for your Transfer Family endpoint. The default value is `IPV4`.<br>Important:<br>The `IpAddressType` parameter has the following limitations:<br>- It cannot be changed while the server is online. You must stop the server before modifying this parameter.<br>- It cannot be updated to `DUALSTACK` if the server has `AddressAllocationIds` specified.<br>Note:<br>When using `DUALSTACK` as the `IpAddressType`, you cannot set the `AddressAllocationIds` parameter for the [EndpointDetails](https://docs.aws.amazon.com/transfer/latest/APIReference/API_EndpointDetails.html) for the server. |

### DescribedUser

- Kind: structure
- Describes the properties of a user that was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Specifies the unique Amazon Resource Name (ARN) for the user that was requested to be described. |
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>In most cases, you can use this value instead of the session policy to lock your user down to the designated home directory ("`chroot`"). To do this, you can set `Entry` to '/' and set `Target` to the HomeDirectory parameter value. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  | Specifies the full POSIX identity, including user ID (`Uid`), group ID (`Gid`), and any secondary groups IDs (`SecondaryGids`), that controls your users' access to your Amazon Elastic File System (Amazon EFS) file systems. The POSIX permissions that are set on files and directories in your file system determine the level of access your users get when transferring files into and out of your Amazon EFS file systems. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `SshPublicKeys` | list<[SshPublicKey](shapes-1.md#sshpublickey)> | no | length 0..5 | Specifies the public key portion of the Secure Shell (SSH) keys stored for the described user.<br>Note:<br>To delete the public key body, set its value to zero keys, as shown here:<br>`SshPublicKeys: []` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Specifies the key-value pairs for the user requested. Tag can be used to search for and group users for a variety of purposes. |
| `UserName` | string | no | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | Specifies the name of the user that was requested to be described. User names are used for authentication purposes. This is the string that will be used by your user when they log in to your server. |

### DescribedWebApp

- Kind: structure
- A structure that describes the parameters for the web app, as identified by the `WebAppId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the web app. |
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | The unique identifier for the web app. |
| `DescribedIdentityProviderDetails` | [DescribedWebAppIdentityProviderDetails](shapes-1.md#describedwebappidentityproviderdetails) | no |  | A structure that contains the details for the identity provider used by the web app. |
| `AccessEndpoint` | string | no | length 1..1024 | The `AccessEndpoint` is the URL that you provide to your users for them to interact with the Transfer Family web app. You can specify a custom URL or use the default value. |
| `WebAppEndpoint` | string | no | length 1..1024 | The `WebAppEndpoint` is the unique URL for your Transfer Family web app. This is the value that you use when you configure Origins on CloudFront. |
| `WebAppUnits` | [WebAppUnits](shapes-1.md#webappunits) | no |  | A union that contains the value for number of concurrent connections or the user sessions on your web app. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for web apps. Tags are metadata attached to web apps for any purpose. |
| `WebAppEndpointPolicy` | [WebAppEndpointPolicy](shapes-1.md#webappendpointpolicy) | no |  | Setting for the type of endpoint policy for the web app. The default value is `STANDARD`.<br>If your web app was created in an Amazon Web Services GovCloud (US) Region, the value of this parameter can be `FIPS`, which indicates the web app endpoint is FIPS-compliant. |
| `EndpointType` | [WebAppEndpointType](shapes-1.md#webappendpointtype) | no |  | The type of endpoint hosting the web app. Valid values are `PUBLIC` for publicly accessible endpoints and `VPC` for VPC-hosted endpoints that provide network isolation. |
| `DescribedEndpointDetails` | [DescribedWebAppEndpointDetails](shapes-1.md#describedwebappendpointdetails) | no |  | The endpoint configuration details for the web app, including VPC settings if the endpoint is hosted within a VPC. |

### DescribedWebAppCustomization

- Kind: structure
- A structure that contains the customization fields for the web app. You can provide a title, logo, and icon to customize the appearance of your web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Returns the Amazon Resource Name (ARN) for the web app. |
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Returns the unique identifier for your web app. |
| `Title` | string | no | length 0..100 | Returns the page title that you defined for your web app. |
| `LogoFile` | blob | no | length 1..51200; sensitive | Returns a logo file data string (in base64 encoding). |
| `FaviconFile` | blob | no | length 1..20960; sensitive | Returns an icon file data string (in base64 encoding). |

### DescribedWebAppEndpointDetails

- Kind: union
- Contains the endpoint configuration details for a web app, including VPC configuration when the endpoint is hosted within a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Vpc` | [DescribedWebAppVpcConfig](shapes-1.md#describedwebappvpcconfig) | no |  | The VPC configuration details when the web app endpoint is hosted within a VPC. This includes the VPC ID, subnet IDs, and VPC endpoint ID. |

### DescribedWebAppIdentityProviderDetails

- Kind: union
- Returns a structure that contains the identity provider details for your web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityCenterConfig` | [DescribedIdentityCenterConfig](shapes-1.md#describedidentitycenterconfig) | no |  | Returns a structure for your identity provider details. This structure contains the instance ARN and role being used for the web app. |

### DescribedWebAppVpcConfig

- Kind: structure
- Contains the VPC configuration details for a web app endpoint, including the VPC identifier, subnet IDs, and VPC endpoint ID used for hosting the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The list of subnet IDs within the VPC where the web app endpoint is deployed. These subnets must be in the same VPC and provide network connectivity for the endpoint. |
| `VpcId` | string | no |  | The identifier of the VPC where the web app endpoint is hosted. |
| `VpcEndpointId` | string | no | length 22..22; pattern `^vpce-[0-9a-f]{17}$` | The identifier of the VPC endpoint created for the web app. |

### DirectoryListingOptimization

- Kind: enum
- Indicates whether optimization to directory listing on S3 servers is used. Disabled by default for compatibility.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Domain

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `EFS` |  |

### EfsFileLocation

- Kind: structure
- Specifies the details for the file location for the file that's being used in the workflow. Only applicable if you are using Amazon Elastic File Systems (Amazon EFS) for storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:(access-point/fsap\|file-system/fs)-[0-9a-f]{8,40}\|fs(ap)?-[0-9a-f]{8,40})$` | The identifier of the file system, assigned by Amazon EFS. |
| `Path` | string | no | length 1..65536; pattern `^[^\x00]+$` | The pathname for the folder being used by a workflow. |

### EncryptionAlg

- Kind: enum

| Value | Description |
|---|---|
| `AES128_CBC` |  |
| `AES192_CBC` |  |
| `AES256_CBC` |  |
| `DES_EDE3_CBC` |  |
| `NONE` |  |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `PGP` |  |

### EndpointDetails

- Kind: structure
- The virtual private cloud (VPC) endpoint settings that are configured for your file transfer protocol-enabled server. With a VPC endpoint, you can restrict access to your server and resources only within your VPC. To control incoming internet traffic, invoke the `UpdateServer` API and attach an Elastic IP address to your server's endpoint.<br>Note:<br>After May 19, 2021, you won't be able to create a server using `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account if your account hasn't already done so before May 19, 2021. If you have already created servers with `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account on or before May 19, 2021, you will not be affected. After this date, use `EndpointType`=`VPC`.<br>For more information, see https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html#deprecate-vpc-endpoint.<br>It is recommended that you use `VPC` as the `EndpointType`. With this endpoint type, you have the option to directly associate up to three Elastic IPv4 addresses (BYO IP included) with your server's endpoint and use VPC security groups to restrict traffic by the client's public IP address. This is not possible with `EndpointType` set to `VPC_ENDPOINT`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressAllocationIds` | list<string> | no |  | A list of address allocation IDs that are required to attach an Elastic IP address to your server's endpoint.<br>An address allocation ID corresponds to the allocation ID of an Elastic IP address. This value can be retrieved from the `allocationId` field from the Amazon EC2 [Address](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Address.html) data type. One way to retrieve this value is by calling the EC2 [DescribeAddresses](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeAddresses.html) API.<br>This parameter is optional. Set this parameter if you want to make your VPC endpoint public-facing. For details, see [Create an internet-facing endpoint for your server](https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html#create-internet-facing-endpoint).<br>Note:<br>This property can only be set as follows:<br>- `EndpointType` must be set to `VPC`<br>- The Transfer Family server must be offline.<br>- You cannot set this parameter for Transfer Family servers that use the FTP protocol.<br>- The server must already have `SubnetIds` populated (`SubnetIds` and `AddressAllocationIds` cannot be updated simultaneously).<br>- `AddressAllocationIds` can't contain duplicates, and must be equal in length to `SubnetIds`. For example, if you have three subnet IDs, you must also specify three address allocation IDs.<br>- Call the `UpdateServer` API to set or change this parameter.<br>- You can't set address allocation IDs for servers that have an `IpAddressType` set to `DUALSTACK` You can only set this property if `IpAddressType` is set to `IPV4`. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs that are required to host your server endpoint in your VPC.<br>Note:<br>This property can only be set when `EndpointType` is set to `VPC`. |
| `VpcEndpointId` | string | no | length 22..22; pattern `^vpce-[0-9a-f]{17}$` | The identifier of the VPC endpoint.<br>Note:<br>This property can only be set when `EndpointType` is set to `VPC_ENDPOINT`.<br>For more information, see https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html#deprecate-vpc-endpoint. |
| `VpcId` | string | no |  | The VPC identifier of the VPC in which a server's endpoint will be hosted.<br>Note:<br>This property can only be set when `EndpointType` is set to `VPC`. |
| `SecurityGroupIds` | list<string> | no |  | A list of security groups IDs that are available to attach to your server's endpoint.<br>Note:<br>While `SecurityGroupIds` appears in the response syntax for consistency with `CreateServer` and `UpdateServer` operations, this field is not populated in `DescribeServer` responses. Security groups are managed at the VPC endpoint level and can be modified outside of the Transfer Family service. To retrieve current security group information, use the EC2 `DescribeVpcEndpoints` API with the `VpcEndpointId` returned in the response.<br>This property can only be set when `EndpointType` is set to `VPC`.<br>You can edit the `SecurityGroupIds` property in the [UpdateServer](https://docs.aws.amazon.com/transfer/latest/userguide/API_UpdateServer.html) API only if you are changing the `EndpointType` from `PUBLIC` or `VPC_ENDPOINT` to `VPC`. To change security groups associated with your server's VPC endpoint after creation, use the Amazon EC2 [ModifyVpcEndpoint](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyVpcEndpoint.html) API. |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `VPC` |  |
| `VPC_ENDPOINT` |  |

### EnforceMessageSigningType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ExecutionError

- Kind: structure
- Specifies the error message and type, for an error that occurs during the execution of the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ExecutionErrorType](shapes-1.md#executionerrortype) | yes |  | Specifies the error type.<br>- `ALREADY_EXISTS`: occurs for a copy step, if the overwrite option is not selected and a file with the same name already exists in the target location.<br>- `BAD_REQUEST`: a general bad request: for example, a step that attempts to tag an EFS file returns `BAD_REQUEST`, as only S3 files can be tagged.<br>- `CUSTOM_STEP_FAILED`: occurs when the custom step provided a callback that indicates failure.<br>- `INTERNAL_SERVER_ERROR`: a catch-all error that can occur for a variety of reasons.<br>- `NOT_FOUND`: occurs when a requested entity, for example a source file for a copy step, does not exist.<br>- `PERMISSION_DENIED`: occurs if your policy does not contain the correct permissions to complete one or more of the steps in the workflow.<br>- `TIMEOUT`: occurs when the execution times out.<br>Note:<br>You can set the `TimeoutSeconds` for a custom step, anywhere from 1 second to 1800 seconds (30 minutes).<br>- `THROTTLED`: occurs if you exceed the new execution refill rate of one workflow per second. |
| `Message` | string | yes |  | Specifies the descriptive message that corresponds to the `ErrorType`. |

### ExecutionErrorType

- Kind: enum

| Value | Description |
|---|---|
| `PERMISSION_DENIED` |  |
| `CUSTOM_STEP_FAILED` |  |
| `THROTTLED` |  |
| `ALREADY_EXISTS` |  |
| `NOT_FOUND` |  |
| `BAD_REQUEST` |  |
| `TIMEOUT` |  |
| `INTERNAL_SERVER_ERROR` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `EXCEPTION` |  |
| `HANDLING_EXCEPTION` |  |

### FileLocation

- Kind: structure
- Specifies the Amazon S3 or EFS file details to be used in the step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3FileLocation` | [S3FileLocation](shapes-1.md#s3filelocation) | no |  | Specifies the S3 details for the file being used, such as bucket, ETag, and so forth. |
| `EfsFileLocation` | [EfsFileLocation](shapes-1.md#efsfilelocation) | no |  | Specifies the Amazon EFS identifier and the path for the file being used. |

### HomeDirectoryMapEntry

- Kind: structure
- Represents an object that contains entries and targets for `HomeDirectoryMappings`.<br>The following is an `Entry` and `Target` pair example for `chroot`.<br>`[ { "Entry": "/", "Target": "/bucket_name/home/mydirectory" } ]`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entry` | string | yes | length 0..1024; pattern `^/.*$` | Represents an entry for `HomeDirectoryMappings`. |
| `Target` | string | yes | length 0..1024; pattern `^/.*$` | Represents the map target that is used in a `HomeDirectoryMapEntry`. |
| `Type` | [MapType](shapes-1.md#maptype) | no |  | Specifies the type of mapping. Set the type to `FILE` if you want the mapping to point to a file, or `DIRECTORY` for the directory to point to a directory.<br>Note:<br>By default, home directory mappings have a `Type` of `DIRECTORY` when you create a Transfer Family server. You would need to explicitly set `Type` to `FILE` if you want a mapping to have a file target. |

### HomeDirectoryType

- Kind: enum

| Value | Description |
|---|---|
| `PATH` |  |
| `LOGICAL` |  |

### HostKeyStorageType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `SECRETS_MANAGER` |  |

### IdentityCenterConfig

- Kind: structure
- A structure that describes the values to use for the IAM Identity Center settings when you create or update a web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | length 10..1224; pattern `^arn:[\w-]+:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) for the IAM Identity Center used for the web app. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The IAM role in IAM Identity Center used for the web app. |

### IdentityProviderDetails

- Kind: structure
- Returns information related to the type of user authentication that is in use for a file transfer protocol-enabled server's users. A server can have only one method of authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 0..255 | Provides the location of the service endpoint used to authenticate users. |
| `InvocationRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | This parameter is only applicable if your `IdentityProviderType` is `API_GATEWAY`. Provides the type of `InvocationRole` used to authenticate the user account. |
| `DirectoryId` | string | no | length 12..12; pattern `^d-[0-9a-f]{10}$` | The identifier of the Directory Service directory that you want to use as your identity provider. |
| `Function` | string | no | length 1..170; pattern `^arn:[a-z-]+:lambda:.*$` | The ARN for a Lambda function to use for the Identity provider. |
| `SftpAuthenticationMethods` | [SftpAuthenticationMethods](shapes-1.md#sftpauthenticationmethods) | no |  | For SFTP-enabled servers, and for custom identity providers only, you can specify whether to authenticate using a password, SSH key pair, or both.<br>- `PASSWORD` - users must provide their password to connect.<br>- `PUBLIC_KEY` - users must provide their private key to connect.<br>- `PUBLIC_KEY_OR_PASSWORD` - users can authenticate with either their password or their key. This is the default value.<br>- `PUBLIC_KEY_AND_PASSWORD` - users must provide both their private key and their password to connect. The server checks the key first, and then if the key is valid, the system prompts for a password. If the private key provided does not match the public key that is stored, authentication fails. |

### IdentityProviderType

- Kind: enum
- The mode of authentication for a server. The default value is `SERVICE_MANAGED`, which allows you to store and access user credentials within the Transfer Family service.<br>Use `AWS_DIRECTORY_SERVICE` to provide access to Active Directory groups in Directory Service for Microsoft Active Directory or Microsoft Active Directory in your on-premises environment or in Amazon Web Services using AD Connector. This option also requires you to provide a Directory ID by using the `IdentityProviderDetails` parameter.<br>Use the `API_GATEWAY` value to integrate with an identity provider of your choosing. The `API_GATEWAY` setting requires you to provide an Amazon API Gateway endpoint URL to call for authentication by using the `IdentityProviderDetails` parameter.<br>Use the `AWS_LAMBDA` value to directly use an Lambda function as your identity provider. If you choose this value, you must specify the ARN for the Lambda function in the `Function` parameter for the `IdentityProviderDetails` data type.

| Value | Description |
|---|---|
| `SERVICE_MANAGED` |  |
| `API_GATEWAY` |  |
| `AWS_DIRECTORY_SERVICE` |  |
| `AWS_LAMBDA` |  |

### InputFileLocation

- Kind: structure
- Specifies the location for the file that's being processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3FileLocation` | [S3InputFileLocation](shapes-1.md#s3inputfilelocation) | no |  | Specifies the details for the Amazon S3 file that's being copied or decrypted. |
| `EfsFileLocation` | [EfsFileLocation](shapes-1.md#efsfilelocation) | no |  | Specifies the details for the Amazon Elastic File System (Amazon EFS) file that's being decrypted. |

### InternalServiceError

- Kind: structure (error, server, HTTP 503)
- This exception is thrown when an error occurs in the Transfer Family service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The `NextToken` parameter that was passed is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the client submits a malformed request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### ListedAccess

- Kind: structure
- Lists the properties for one or more specified associated accesses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ExternalId` | string | no | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

### ListedAgreement

- Kind: structure
- Describes the properties of an agreement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the specified agreement. |
| `AgreementId` | string | no | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | The current description for the agreement. You can change it by calling the `UpdateAgreement` operation and providing a new description. |
| `Status` | [AgreementStatusType](shapes-1.md#agreementstatustype) | no |  | The agreement can be either `ACTIVE` or `INACTIVE`. |
| `ServerId` | string | no | length 19..19; pattern `^s-([0-9a-f]{17})$` | The unique identifier for the agreement. |
| `LocalProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the AS2 local profile. |
| `PartnerProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the partner profile. |

### ListedCertificate

- Kind: structure
- Describes the properties of a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the specified certificate. |
| `CertificateId` | string | no | length 22..22; pattern `^cert-([0-9a-f]{17})$` | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |
| `Usage` | [CertificateUsageType](shapes-1.md#certificateusagetype) | no |  | Specifies how this certificate is used. It can be used in the following ways:<br>- `SIGNING`: For signing AS2 messages<br>- `ENCRYPTION`: For encrypting AS2 messages<br>- `TLS`: For securing AS2 communications sent over HTTPS |
| `Status` | [CertificateStatusType](shapes-1.md#certificatestatustype) | no |  | The certificate can be either `ACTIVE`, `PENDING_ROTATION`, or `INACTIVE`. `PENDING_ROTATION` means that this certificate will replace the current certificate when it expires. |
| `ActiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes active. If you do not specify a value, `ActiveDate` takes the same value as `NotBeforeDate`, which is specified by the CA. |
| `InactiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes inactive. If you do not specify a value, `InactiveDate` takes the same value as `NotAfterDate`, which is specified by the CA. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The type for the certificate. If a private key has been specified for the certificate, its type is `CERTIFICATE_WITH_PRIVATE_KEY`. If there is no private key, the type is `CERTIFICATE`. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | The name or short description that's used to identify the certificate. |

### ListedConnector

- Kind: structure
- Returns details of the connector that is specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the specified connector. |
| `ConnectorId` | string | no | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `Url` | string | no | length 0..255 | The URL of the partner's AS2 or SFTP endpoint.<br>When creating AS2 connectors or service-managed SFTP connectors (connectors without egress configuration), you must provide a URL to specify the remote server endpoint. For VPC Lattice type connectors, the URL must be null. |

### ListedExecution

- Kind: structure
- Returns properties of the execution that is specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | A unique identifier for the execution of a workflow. |
| `InitialFileLocation` | [FileLocation](shapes-1.md#filelocation) | no |  | A structure that describes the Amazon S3 or EFS file location. This is the file location when the execution begins: if the file is being copied, this is the initial (as opposed to destination) file location. |
| `ServiceMetadata` | [ServiceMetadata](shapes-1.md#servicemetadata) | no |  | A container object for the session details that are associated with a workflow. |
| `Status` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | The status is one of the execution. Can be in progress, completed, exception encountered, or handling the exception. |

### ListedHostKey

- Kind: structure
- Returns properties of the host key that's specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The unique Amazon Resource Name (ARN) of the host key. |
| `HostKeyId` | string | no | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | A unique identifier for the host key. |
| `Fingerprint` | string | no |  | The public key fingerprint, which is a short sequence of bytes used to identify the longer public key. |
| `Description` | string | no | length 0..200; pattern `^[\p{Print}]*$` | The current description for the host key. You can change it by calling the `UpdateHostKey` operation and providing a new description. |
| `Type` | string | no |  | The encryption algorithm that is used for the host key. The `Type` parameter is specified by using one of the following values:<br>- `ssh-rsa`<br>- `ssh-ed25519`<br>- `ecdsa-sha2-nistp256`<br>- `ecdsa-sha2-nistp384`<br>- `ecdsa-sha2-nistp521` |
| `DateImported` | timestamp | no |  | The date on which the host key was added to the server. |
| `StorageType` | [HostKeyStorageType](shapes-1.md#hostkeystoragetype) | no |  | Specifies whether the host key is stored by Transfer Family (`SERVICE_MANAGED`) or in Secrets Manager (`SECRETS_MANAGER`). |
| `SecretId` | string | no | length 1..2048 | The ARN of the Secrets Manager secret that stores the host key material, when `StorageType` is `SECRETS_MANAGER`. |

### ListedProfile

- Kind: structure
- Returns the properties of the profile that was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the specified profile. |
| `ProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the local or partner AS2 profile. |
| `As2Id` | string | no | length 1..128; pattern `^[\u0020-\u007E\s]*$` | The `As2Id` is the AS2-name, as defined in the [RFC 4130](https://datatracker.ietf.org/doc/html/rfc4130). For inbound transfers, this is the `AS2-From` header for the AS2 messages sent from the partner. For outbound connectors, this is the `AS2-To` header for the AS2 messages sent to the partner using the `StartFileTransfer` API operation. This ID cannot include spaces. |
| `ProfileType` | [ProfileType](shapes-1.md#profiletype) | no |  | Indicates whether to list only `LOCAL` type profiles or only `PARTNER` type profiles. If not supplied in the request, the command lists all types of profiles. |

### ListedServer

- Kind: structure
- Returns properties of a file transfer protocol-enabled server that was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Specifies the unique Amazon Resource Name (ARN) for a server to be listed. |
| `Domain` | [Domain](shapes-1.md#domain) | no |  | Specifies the domain of the storage system that is used for file transfers. There are two domains available: Amazon Simple Storage Service (Amazon S3) and Amazon Elastic File System (Amazon EFS). The default value is S3. |
| `IdentityProviderType` | [IdentityProviderType](shapes-1.md#identityprovidertype) | no |  | The mode of authentication for a server. The default value is `SERVICE_MANAGED`, which allows you to store and access user credentials within the Transfer Family service.<br>Use `AWS_DIRECTORY_SERVICE` to provide access to Active Directory groups in Directory Service for Microsoft Active Directory or Microsoft Active Directory in your on-premises environment or in Amazon Web Services using AD Connector. This option also requires you to provide a Directory ID by using the `IdentityProviderDetails` parameter.<br>Use the `API_GATEWAY` value to integrate with an identity provider of your choosing. The `API_GATEWAY` setting requires you to provide an Amazon API Gateway endpoint URL to call for authentication by using the `IdentityProviderDetails` parameter.<br>Use the `AWS_LAMBDA` value to directly use an Lambda function as your identity provider. If you choose this value, you must specify the ARN for the Lambda function in the `Function` parameter for the `IdentityProviderDetails` data type. |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | Specifies the type of VPC endpoint that your server is connected to. If your server is connected to a VPC endpoint, your server isn't accessible over the public internet. |
| `LoggingRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a server to turn on Amazon CloudWatch logging for Amazon S3 or Amazon EFS events. When set, you can view user activity in your CloudWatch logs. |
| `ServerId` | string | no | length 19..19; pattern `^s-([0-9a-f]{17})$` | Specifies the unique system assigned identifier for the servers that were listed. |
| `State` | [State](shapes-1.md#state) | no |  | The condition of the server that was described. A value of `ONLINE` indicates that the server can accept jobs and transfer files. A `State` value of `OFFLINE` means that the server cannot perform file transfer operations.<br>The states of `STARTING` and `STOPPING` indicate that the server is in an intermediate state, either not fully able to respond, or not fully offline. The values of `START_FAILED` or `STOP_FAILED` can indicate an error condition. |
| `UserCount` | integer | no |  | Specifies the number of users that are assigned to a server you specified with the `ServerId`. |

### ListedUser

- Kind: structure
- Returns properties of the user that you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Provides the unique Amazon Resource Name (ARN) for the user that you want to learn about. |
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests.<br>Note:<br>The IAM role that controls your users' access to your Amazon S3 bucket for servers with `Domain=S3`, or your EFS file system for servers with `Domain=EFS`.<br>The policies attached to this role determine the level of access you want to provide your users when transferring files into and out of your S3 buckets or EFS file systems. |
| `SshPublicKeyCount` | integer | no |  | Specifies the number of SSH public keys stored for the user you specified. |
| `UserName` | string | no | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | Specifies the name of the user whose ARN was specified. User names are used for authentication purposes. |

### ListedWebApp

- Kind: structure
- a structure that contains details for the web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) for the web app. |
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | The unique identifier for the web app. |
| `AccessEndpoint` | string | no | length 1..1024 | The `AccessEndpoint` is the URL that you provide to your users for them to interact with the Transfer Family web app. You can specify a custom URL or use the default value. |
| `WebAppEndpoint` | string | no | length 1..1024 | The `WebAppEndpoint` is the unique URL for your Transfer Family web app. This is the value that you use when you configure Origins on CloudFront. |
| `EndpointType` | [WebAppEndpointType](shapes-1.md#webappendpointtype) | no |  | The type of endpoint hosting the web app. Valid values are `PUBLIC` for publicly accessible endpoints and `VPC` for VPC-hosted endpoints. |

### ListedWorkflow

- Kind: structure
- Contains the identifier, text description, and Amazon Resource Name (ARN) for the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowId` | string | no | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `Description` | string | no | length 0..256; pattern `^[\w- ]*$` | Specifies the text description for the workflow. |
| `Arn` | string | no | length 20..1600; pattern `^arn:\S+$` | Specifies the unique Amazon Resource Name (ARN) for the workflow. |

### LoggingConfiguration

- Kind: structure
- Consists of the logging role and the log group name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoggingRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a server to turn on Amazon CloudWatch logging for Amazon S3 or Amazon EFS events. When set, you can view user activity in your CloudWatch logs. |
| `LogGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]*$` | The name of the CloudWatch logging group for the Transfer Family server to which this workflow belongs. |

### MapType

- Kind: enum

| Value | Description |
|---|---|
| `FILE` |  |
| `DIRECTORY` |  |

### MdnResponse

- Kind: enum

| Value | Description |
|---|---|
| `SYNC` |  |
| `NONE` |  |
| `ASYNC` |  |

### MdnSigningAlg

- Kind: enum

| Value | Description |
|---|---|
| `SHA256` |  |
| `SHA384` |  |
| `SHA512` |  |
| `SHA1` |  |
| `NONE` |  |
| `DEFAULT` |  |

### OverwriteExisting

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |

### PosixProfile

- Kind: structure
- The full POSIX identity, including user ID (`Uid`), group ID (`Gid`), and any secondary groups IDs (`SecondaryGids`), that controls your users' access to your Amazon EFS file systems. The POSIX permissions that are set on files and directories in your file system determine the level of access your users get when transferring files into and out of your Amazon EFS file systems.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | long | yes | range 0..4294967295 | The POSIX user ID used for all EFS operations by this user. |
| `Gid` | long | yes | range 0..4294967295 | The POSIX group ID used for all EFS operations by this user. |
| `SecondaryGids` | list<long> | no | length 0..16 | The secondary POSIX group IDs used for all EFS operations by this user. |

### PreserveContentType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PreserveFilenameType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ProfileType

- Kind: enum

| Value | Description |
|---|---|
| `LOCAL` |  |
| `PARTNER` |  |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `SFTP` |  |
| `FTP` |  |
| `FTPS` |  |
| `AS2` |  |

### ProtocolDetails

- Kind: structure
- The protocol settings that are configured for your server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PassiveIp` | string | no | length 0..15 | Indicates passive mode, for FTP and FTPS protocols. Enter a single IPv4 address, such as the public IP address of a firewall, router, or load balancer. For example:<br>`aws transfer update-server --protocol-details PassiveIp=0.0.0.0`<br>Replace `0.0.0.0` in the example above with the actual IP address you want to use.<br>Note:<br>If you change the `PassiveIp` value, you must stop and then restart your Transfer Family server for the change to take effect. For details on using passive mode (PASV) in a NAT environment, see [Configuring your FTPS server behind a firewall or NAT with Transfer Family](http://aws.amazon.com/blogs/storage/configuring-your-ftps-server-behind-a-firewall-or-nat-with-aws-transfer-family/).<br>Additionally, avoid placing Network Load Balancers (NLBs) or NAT gateways in front of Transfer Family servers. This configuration increases costs and can cause performance issues. When NLBs or NATs are in the communication path, Transfer Family cannot accurately recognize client IP addresses, which impacts connection sharding and limits FTPS servers to only 300 simultaneous connections instead of 10,000. If you must use an NLB, use port 21 for health checks and enable TLS session resumption by setting `TlsSessionResumptionMode = ENFORCED`. For optimal performance, migrate to VPC endpoints with Elastic IP addresses instead of using NLBs. For more details, see [Avoid placing NLBs and NATs in front of Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/infrastructure-security.html#nlb-considerations).<br>Special values<br>The `AUTO` and `0.0.0.0` are special values for the `PassiveIp` parameter. The value `PassiveIp=AUTO` is assigned by default to FTP and FTPS type servers. In this case, the server automatically responds with one of the endpoint IPs within the PASV response. `PassiveIp=0.0.0.0` has a more unique application for its usage. For example, if you have a High Availability (HA) Network Load Balancer (NLB) environment, where you have 3 subnets, you can only specify a single IP address using the `PassiveIp` parameter. This reduces the effectiveness of having High Availability. In this case, you can specify `PassiveIp=0.0.0.0`. This tells the client to use the same IP address as the Control connection and utilize all AZs for their connections. Note, however, that not all FTP clients support the `PassiveIp=0.0.0.0` response. FileZilla and WinSCP do support it. If you are using other clients, check to see if your client supports the `PassiveIp=0.0.0.0` response. |
| `TlsSessionResumptionMode` | [TlsSessionResumptionMode](shapes-1.md#tlssessionresumptionmode) | no |  | A property used with Transfer Family servers that use the FTPS protocol. TLS Session Resumption provides a mechanism to resume or share a negotiated secret key between the control and data connection for an FTPS session. `TlsSessionResumptionMode` determines whether or not the server resumes recent, negotiated sessions through a unique session ID. This property is available during `CreateServer` and `UpdateServer` calls. If a `TlsSessionResumptionMode` value is not specified during `CreateServer`, it is set to `ENFORCED` by default.<br>- `DISABLED`: the server does not process TLS session resumption client requests and creates a new TLS session for each request.<br>- `ENABLED`: the server processes and accepts clients that are performing TLS session resumption. The server doesn't reject client data connections that do not perform the TLS session resumption client processing.<br>- `ENFORCED`: the server processes and accepts clients that are performing TLS session resumption. The server rejects client data connections that do not perform the TLS session resumption client processing. Before you set the value to `ENFORCED`, test your clients.<br>Note:<br>Not all FTPS clients perform TLS session resumption. So, if you choose to enforce TLS session resumption, you prevent any connections from FTPS clients that don't perform the protocol negotiation. To determine whether or not you can use the `ENFORCED` value, you need to test your clients. |
| `SetStatOption` | [SetStatOption](shapes-1.md#setstatoption) | no |  | Use the `SetStatOption` to ignore the error that is generated when the client attempts to use `SETSTAT` on a file you are uploading to an S3 bucket.<br>Some SFTP file transfer clients can attempt to change the attributes of remote files, including timestamp and permissions, using commands, such as `SETSTAT` when uploading the file. However, these commands are not compatible with object storage systems, such as Amazon S3. Due to this incompatibility, file uploads from these clients can result in errors even when the file is otherwise successfully uploaded.<br>Set the value to `ENABLE_NO_OP` to have the Transfer Family server ignore the `SETSTAT` command, and upload files without needing to make any changes to your SFTP client. While the `SetStatOption` `ENABLE_NO_OP` setting ignores the error, it does generate a log entry in Amazon CloudWatch Logs, so you can determine when the client is making a `SETSTAT` call.<br>Note:<br>If you want to preserve the original timestamp for your file, and modify other file attributes using `SETSTAT`, you can use Amazon EFS as backend storage with Transfer Family. |
| `SftpPorts` | list<[SftpPortWithOptions](shapes-1.md#sftpportwithoptions)> | no | length 0..3 | A property used with Transfer Family servers that use the SFTP protocol and have `PUBLIC` endpoints. This property accepts a list of up to three port configurations that the service opens on the server endpoint.<br>Each entry in the list consists of two parameters, the `SftpPort` and the `CommunicationMode`. The `SftpPort` takes any integer from 2000 to 65535, or 22. `CommunicationMode` can be one of the following options:<br>- `SERVER_TALK_FIRST`: The server responds to initial TCP connections first. Many older clients expect that an SFTP server responds with its server string before starting SSH negotiations.<br>- `CLIENT_TALK_FIRST`: The server responds to the initial TCP connection only after receiving a data packet. Most modern clients support this behavior and send their client string along with the initial data packets for SSH negotiation. Additionally, this mode is more resilient to TCP retransmissions that can occur during the initial TCP connection.<br>The following is an `SftpPorts` example for port 2222 with `CLIENT_TALK_FIRST`.<br>`[ { "SftpPort": 2222, "CommunicationMode": "CLIENT_TALK_FIRST" } ]`<br>If you don't specify any configurations during `CreateServer`, the service uses port 22 with `SERVER_TALK_FIRST` by default. |
| `As2Transports` | list<[As2Transport](shapes-1.md#as2transport)> | no | length 1..1 | Indicates the transport method for the AS2 messages. Currently, only HTTP is supported. |
| `ProxyConfig` | [ProxyConfig](shapes-1.md#proxyconfig) | no |  | The configuration for PROXY protocol version 2 (PPv2) support on the Transfer Family server. For more information, see [Working with Network Load Balancers](https://docs.aws.amazon.com/transfer/latest/userguide/working-with-nlb.html). |

### ProxyConfig

- Kind: structure
- Contains configuration for PROXY protocol version 2 (PPv2) support on an Transfer Family server. When enabled, Transfer Family reads the added PPv2 header from incoming connections to extract the client's source IP address. This address is then available in Amazon CloudWatch Logs entries and is passed to custom identity providers during authentication, enabling IP-based access policies. For more information, see [Working with Network Load Balancers](https://docs.aws.amazon.com/transfer/latest/userguide/working-with-nlb.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SftpMode` | [ProxyMode](shapes-1.md#proxymode) | no |  | Specifies whether the Transfer Family server requires or ignores a PPv2 header containing the client's source IP address on incoming SFTP connections. If you don't specify a value, the default is `NONE`<br>- `NONE`: the server reads and ignores any PPv2 header on incoming SFTP connections. This is the default value. Use this value when your SFTP server is not behind an NLB, or when you do not need to preserve the client's source IP address through an NLB.<br>- `PROXY_PROTOCOL_V2_ENFORCED`: the server requires a valid PPv2 header on every incoming SFTP connection. When a valid header is present, the server applies it and uses the source IP address from the header. If a connection arrives without a PPv2 header, the server refuses the connection and logs an error to Amazon CloudWatch Logs indicating that the expected PPv2 header was missing. Use this value when your SFTP server is behind an NLB with PPv2 enabled on the target group.<br>Important:<br>With `PROXY_PROTOCOL_V2_ENFORCED` you must restrict the server's VPC endpoint security group to allow inbound traffic only via the trusted NLB. For more information, see [Working with Network Load Balancers](https://docs.aws.amazon.com/transfer/latest/userguide/working-with-nlb.html). |

### ProxyMode

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `PROXY_PROTOCOL_V2_ENFORCED` |  |

### ResourceExistsException

- Kind: structure (error, client, HTTP 409)
- The requested resource does not exist, or exists in a region other than the one specified for the command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Resource` | string | yes |  |  |
| `ResourceType` | string | yes |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when a resource is not found by the Amazon Web ServicesTransfer Family service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Resource` | string | yes |  |  |
| `ResourceType` | string | yes |  |  |

### S3FileLocation

- Kind: structure
- Specifies the details for the file location for the file that's being used in the workflow. Only applicable if you are using S3 storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Specifies the S3 bucket that contains the file being used. |
| `Key` | string | no | length 0..1024; pattern `^[\P{M}\p{M}]*$` | The name assigned to the file when it was created in Amazon S3. You use the object key to retrieve the object. |
| `VersionId` | string | no | length 1..1024; pattern `^.+$` | Specifies the file version. |
| `Etag` | string | no | length 1..65536; pattern `^.+$` | The entity tag is a hash of the object. The ETag reflects changes only to the contents of an object, not its metadata. |

### S3InputFileLocation

- Kind: structure
- Specifies the customer input Amazon S3 file location. If it is used inside `copyStepDetails.DestinationFileLocation`, it should be the S3 copy destination.<br>You need to provide the bucket and key. The key can represent either a path or a file. This is determined by whether or not you end the key value with the forward slash (/) character. If the final character is "/", then your file is copied to the folder, and its name does not change. If, rather, the final character is alphanumeric, your uploaded file is renamed to the path value. In this case, if a file with that name already exists, it is overwritten.<br>For example, if your path is `shared-files/bob/`, your uploaded files are copied to the `shared-files/bob/`, folder. If your path is `shared-files/today`, each uploaded file is copied to the `shared-files` folder and named `today`: each upload overwrites the previous version of the bob file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Specifies the S3 bucket for the customer input file. |
| `Key` | string | no | length 0..1024; pattern `^[\P{M}\p{M}]*$` | The name assigned to the file when it was created in Amazon S3. You use the object key to retrieve the object. |

### S3StorageOptions

- Kind: structure
- The Amazon S3 storage options that are configured for your server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryListingOptimization` | [DirectoryListingOptimization](shapes-1.md#directorylistingoptimization) | no |  | Specifies whether or not performance for your Amazon S3 directories is optimized.<br>- If using the console, this is enabled by default.<br>- If using the API or CLI, this is disabled by default.<br>By default, home directory mappings have a `TYPE` of `DIRECTORY`. If you enable this option, you would then need to explicitly set the `HomeDirectoryMapEntry` `Type` to `FILE` if you want a mapping to have a file target. |

### S3Tag

- Kind: structure
- Specifies the key-value pair that are assigned to a file during the execution of a Tagging step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name assigned to the tag that you create. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value that corresponds to the key. |

### SecurityPolicyProtocol

- Kind: enum

| Value | Description |
|---|---|
| `SFTP` |  |
| `FTPS` |  |

### SecurityPolicyResourceType

- Kind: enum

| Value | Description |
|---|---|
| `SERVER` |  |
| `CONNECTOR` |  |

### ServiceMetadata

- Kind: structure
- A container object for the session details that are associated with a workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserDetails` | [UserDetails](shapes-1.md#userdetails) | yes |  | The Server ID (`ServerId`), Session ID (`SessionId`) and user (`UserName`) make up the `UserDetails`. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request has failed because the Amazon Web ServicesTransfer Family service is not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SetStatOption

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `ENABLE_NO_OP` |  |

### SftpAuthenticationMethods

- Kind: enum

| Value | Description |
|---|---|
| `PASSWORD` |  |
| `PUBLIC_KEY` |  |
| `PUBLIC_KEY_OR_PASSWORD` |  |
| `PUBLIC_KEY_AND_PASSWORD` |  |

### SftpConnectorConfig

- Kind: structure
- Contains the details for an SFTP connector object. The connector object is used for transferring files to and from a partner's SFTP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserSecretId` | string | no | length 1..2048 | The identifier for the secret (in Amazon Web Services Secrets Manager) that contains the SFTP user's private key, password, or both. The identifier must be the Amazon Resource Name (ARN) of the secret.<br>Note:<br>- Required when creating an SFTP connector<br>- Optional when updating an existing SFTP connector |
| `TrustedHostKeys` | list<string> | no | length 0..10 | The public portion of the host key, or keys, that are used to identify the external server to which you are connecting. You can use the `ssh-keyscan` command against the SFTP server to retrieve the necessary key.<br>Note:<br>`TrustedHostKeys` is optional for `CreateConnector`. If not provided, you can use `TestConnection` to retrieve the server host key during the initial connection attempt, and subsequently update the connector with the observed host key.<br>When creating connectors with egress config (VPC_LATTICE type connectors), since host name is not something we can verify, the only accepted trusted host key format is `key-type key-body` without the host name. For example: `ssh-rsa AAAAB3Nza...<long-string-for-public-key>`<br>The three standard SSH public key format elements are `<key type>`, `<body base64>`, and an optional `<comment>`, with spaces between each element. Specify only the `<key type>` and `<body base64>`: do not enter the `<comment>` portion of the key.<br>For the trusted host key, Transfer Family accepts RSA and ECDSA keys.<br>- For RSA keys, the `<key type>` string is `ssh-rsa`.<br>- For ECDSA keys, the `<key type>` string is either `ecdsa-sha2-nistp256`, `ecdsa-sha2-nistp384`, or `ecdsa-sha2-nistp521`, depending on the size of the key you generated.<br>Run this command to retrieve the SFTP server host key, where your SFTP server name is `ftp.host.com`.<br>`ssh-keyscan ftp.host.com`<br>This prints the public host key to standard output.<br>`ftp.host.com ssh-rsa AAAAB3Nza...<long-string-for-public-key>`<br>Copy and paste this string into the `TrustedHostKeys` field for the `create-connector` command or into the Trusted host keys field in the console.<br>For VPC Lattice type connectors (VPC_LATTICE), remove the hostname from the key and use only the `key-type key-body` format. In this example, it should be: `ssh-rsa AAAAB3Nza...<long-string-for-public-key>` |
| `MaxConcurrentConnections` | integer | no | range 1..; model default `1` | Specify the number of concurrent connections that your connector creates to the remote server. The default value is `1`. The maximum values is `5`.<br>Note:<br>If you are using the Amazon Web Services Management Console, the default value is `5`.<br>This parameter specifies the number of active connections that your connector can establish with the remote server at the same time. Increasing this value can enhance connector performance when transferring large file batches by enabling parallel operations. |
| `OrderedUserSecretVersionStages` | list<string> | no | length 1..2 | An ordered list of Amazon Web Services Secrets Manager version stages (staging labels, such as `AWSCURRENT` and `AWSPREVIOUS`) for the secret identified by `UserSecretId`. When establishing a connection, the connector attempts to retrieve the SFTP user's credentials from each version stage in the order listed, and uses the first version it can successfully retrieve. This lets you rotate the user secret without interrupting connector operations. |

### SftpConnectorConnectionDetails

- Kind: structure
- Contains the details for an SFTP connector connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostKey` | string | no | length 1..2048 | The SSH public key of the remote SFTP server. This is returned during the initial connection attempt when you call `TestConnection`. It allows you to retrieve the valid server host key to update the connector when you are unable to obtain it in advance. |

### SftpPortWithOptions

- Kind: structure
- Specifies the configuration for a single SFTP port on a Transfer Family server that uses the SFTP protocol and has a `PUBLIC` endpoint. Each entry in the `SftpPorts` list is an `SftpPortWithOptions` object that pairs a port number with a communication mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SftpPort` | integer | yes | range 1..65535 | The port on which the Transfer Family server listens for SFTP connections. Specify any integer from 2000 to 65535, or 22. This value is required for each entry in the `SftpPorts` list. |
| `CommunicationMode` | [CommunicationMode](shapes-1.md#communicationmode) | no |  | Determines whether the server or the client sends data first when a client establishes an SFTP connection on this port. Valid values are `SERVER_TALK_FIRST` and `CLIENT_TALK_FIRST`. For a description of each mode, see the `SftpPorts` property. This value is optional. |

### SigningAlg

- Kind: enum

| Value | Description |
|---|---|
| `SHA256` |  |
| `SHA384` |  |
| `SHA512` |  |
| `SHA1` |  |
| `NONE` |  |

### SshPublicKey

- Kind: structure
- Provides information about the public Secure Shell (SSH) key that is associated with a Transfer Family user for the specific file transfer protocol-enabled server (as identified by `ServerId`). The information returned includes the date the key was imported, the public key contents, and the public key ID. A user can store more than one SSH public key associated with their user name on a specific server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DateImported` | timestamp | yes |  | Specifies the date that the public key was added to the Transfer Family user. |
| `SshPublicKeyBody` | string | yes | length 0..2048; pattern `^\s*(ssh\|ecdsa)-[a-z0-9-]+[ \t]+(([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{1,3})?(={0,3})?)(\s*\|[ \t]+[\S \t]*\s*)$` | Specifies the content of the SSH public key as specified by the `PublicKeyId`.<br>Transfer Family accepts RSA, ECDSA, and ED25519 keys. |
| `SshPublicKeyId` | string | yes | length 21..21; pattern `^key-[0-9a-f]{17}$` | Specifies the `SshPublicKeyId` parameter contains the identifier of the public key. |

### State

- Kind: enum
- Describes the condition of a file transfer protocol-enabled server with respect to its ability to perform file operations. There are six possible states: `OFFLINE`, `ONLINE`, `STARTING`, `STOPPING`, `START_FAILED`, and `STOP_FAILED`.<br>`OFFLINE` indicates that the server exists, but that it is not available for file operations. `ONLINE` indicates that the server is available to perform file operations. `STARTING` indicates that the server's was instantiated, but the server is not yet available to perform file operations. Under normal conditions, it can take a couple of minutes for the server to be completely operational. Both `START_FAILED` and `STOP_FAILED` are error conditions.

| Value | Description |
|---|---|
| `OFFLINE` |  |
| `ONLINE` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `START_FAILED` |  |
| `STOP_FAILED` |  |

### Tag

- Kind: structure
- Creates a key-value pair for a specific resource. Tags are metadata that you can use to search for and group a resource for various purposes. You can apply tags to servers, users, and roles. A tag key can take more than one value. For example, to group servers for accounting purposes, you might create a tag called `Group` and assign the values `Research` and `Accounting` to that group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 0..128 | The name assigned to the tag that you create. |
| `Value` | string | yes | length 0..256 | Contains one or more values that you assigned to the key name you create. |

### TagStepDetails

- Kind: structure
- Each step type has its own `StepDetails` structure.<br>The key/value pairs used to tag a file during the execution of a workflow step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..30; pattern `^[\w-]*$` | The name of the step, used as an identifier. |
| `Tags` | list<[S3Tag](shapes-1.md#s3tag)> | no | length 1..10 | Array that contains from 1 to 10 key/value pairs. |
| `SourceFileLocation` | string | no | length 0..256; pattern `^\$\{(\w+.)+\w+\}$` | Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.<br>- To use the previous file as the input, enter `${previous.file}`. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.<br>- To use the originally uploaded file location as input for this step, enter `${original.file}`. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetryAfterSeconds` | string | no |  |  |

### TlsSessionResumptionMode

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |
| `ENFORCED` |  |

### TransferTableStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### UpdateConnectorEgressConfig

- Kind: union
- Structure for updating the egress configuration of an existing connector. Allows modification of how traffic is routed from the connector to the SFTP server, including VPC_LATTICE settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcLattice` | [UpdateConnectorVpcLatticeEgressConfig](shapes-1.md#updateconnectorvpclatticeegressconfig) | no |  | VPC_LATTICE configuration updates for the connector. Use this to modify the Resource Configuration ARN or port number for VPC-based connectivity. |

### UpdateConnectorVpcLatticeEgressConfig

- Kind: structure
- VPC_LATTICE egress configuration updates for modifying how the connector routes traffic through customer VPCs. Changes to these settings may require connector restart to take effect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceConfigurationArn` | string | no | length 1..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | Updated ARN of the VPC_LATTICE Resource Configuration. Use this to change the target SFTP server location or modify the network path through the customer's VPC infrastructure. |
| `PortNumber` | integer | no | range 1..65535 | Updated port number for SFTP connections through VPC_LATTICE. Change this if the target SFTP server port has been modified or if connecting to a different server endpoint. |

### UpdateWebAppEndpointDetails

- Kind: union
- Contains the endpoint configuration details for updating a web app, including VPC settings for endpoints hosted within a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Vpc` | [UpdateWebAppVpcConfig](shapes-1.md#updatewebappvpcconfig) | no |  | The VPC configuration details for updating a web app endpoint hosted within a VPC. This includes the subnet IDs for endpoint deployment. |

### UpdateWebAppIdentityCenterConfig

- Kind: structure
- A structure that describes the values to use for the IAM Identity Center settings when you update a web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The IAM role used to access IAM Identity Center. |

### UpdateWebAppIdentityProviderDetails

- Kind: union
- A union that contains the `UpdateWebAppIdentityCenterConfig` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityCenterConfig` | [UpdateWebAppIdentityCenterConfig](shapes-1.md#updatewebappidentitycenterconfig) | no |  | A structure that describes the values to use for the IAM Identity Center settings when you update a web app. |

### UpdateWebAppVpcConfig

- Kind: structure
- Contains the VPC configuration settings for updating a web app endpoint, including the subnet IDs where the endpoint should be deployed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The list of subnet IDs within the VPC where the web app endpoint should be deployed during the update operation. |
| `IpAddressType` | [WebAppVpcEndpointIpAddressType](shapes-1.md#webappvpcendpointipaddresstype) | no |  | The IP address type for the web app's VPC endpoint. This determines whether the endpoint is accessible over IPv4 only, or over both IPv4 and IPv6. |

### UserDetails

- Kind: structure
- Specifies the user name, server ID, and session ID for a workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a Transfer Family user associated with a server. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The system-assigned unique identifier for a Transfer server instance. |
| `SessionId` | string | no | length 3..32; pattern `^[\w-]*$` | The system-assigned unique identifier for a session that corresponds to the workflow. |

### WebAppEndpointDetails

- Kind: union
- Contains the endpoint configuration for a web app, including VPC settings when the endpoint is hosted within a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Vpc` | [WebAppVpcConfig](shapes-1.md#webappvpcconfig) | no |  | The VPC configuration for hosting the web app endpoint within a VPC. |

### WebAppEndpointPolicy

- Kind: enum

| Value | Description |
|---|---|
| `FIPS` |  |
| `STANDARD` |  |

### WebAppEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `VPC` |  |

### WebAppIdentityProviderDetails

- Kind: union
- A union that contains the `IdentityCenterConfig` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityCenterConfig` | [IdentityCenterConfig](shapes-1.md#identitycenterconfig) | no |  | A structure that describes the values to use for the IAM Identity Center settings when you create a web app. |

### WebAppUnits

- Kind: union
- Contains an integer value that represents the value for number of concurrent connections or the user sessions on your web app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Provisioned` | integer | no | range 1.. | An integer that represents the number of units for your desired number of concurrent connections, or the number of user sessions on your web app at the same time.<br>Each increment allows an additional 250 concurrent sessions: a value of `1` sets the number of concurrent sessions to 250; `2` sets a value of 500, and so on. |

### WebAppVpcConfig

- Kind: structure
- Contains the VPC configuration settings for hosting a web app endpoint, including the VPC ID, subnet IDs, and security group IDs for access control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The list of subnet IDs within the VPC where the web app endpoint will be deployed. These subnets must be in the same VPC specified in the VpcId parameter. |
| `VpcId` | string | no |  | The identifier of the VPC where the web app endpoint will be hosted. |
| `SecurityGroupIds` | list<string> | no |  | The list of security group IDs that control access to the web app endpoint. These security groups determine which sources can access the endpoint based on IP addresses and port configurations. |
| `IpAddressType` | [WebAppVpcEndpointIpAddressType](shapes-1.md#webappvpcendpointipaddresstype) | no |  | The IP address type for the web app's VPC endpoint. This determines whether the endpoint is accessible over IPv4 only, or over both IPv4 and IPv6. |

### WebAppVpcEndpointIpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### WorkflowDetail

- Kind: structure
- Specifies the workflow ID for the workflow to assign and the execution role that's used for executing the workflow.<br>In addition to a workflow to execute when a file is uploaded completely, `WorkflowDetails` can also contain a workflow ID (and execution role) for a workflow to execute on partial upload. A partial upload occurs when the server session disconnects while the file is still being uploaded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `ExecutionRole` | string | yes | length 20..2048; pattern `^arn:.*role/\S+$` | Includes the necessary permissions for S3, EFS, and Lambda operations that Transfer can assume, so that all workflow steps can operate on the required resources |

### WorkflowDetails

- Kind: structure
- Container for the `WorkflowDetail` data type. It is used by actions that trigger a workflow to begin execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnUpload` | list<[WorkflowDetail](shapes-1.md#workflowdetail)> | no | length 0..1 | A trigger that starts a workflow: the workflow begins to execute after a file is uploaded.<br>To remove an associated workflow from a server, you can provide an empty `OnUpload` object, as in the following example.<br>`aws transfer update-server --server-id s-01234567890abcdef --workflow-details '{"OnUpload":[]}'`<br>Note:<br>`OnUpload` can contain a maximum of one `WorkflowDetail` object. |
| `OnPartialUpload` | list<[WorkflowDetail](shapes-1.md#workflowdetail)> | no | length 0..1 | A trigger that starts a workflow if a file is only partially uploaded. You can attach a workflow to a server that executes whenever there is a partial upload.<br>A partial upload occurs when a file is open when the session disconnects.<br>Note:<br>`OnPartialUpload` can contain a maximum of one `WorkflowDetail` object. |

### WorkflowStepType

- Kind: enum

| Value | Description |
|---|---|
| `COPY` |  |
| `CUSTOM` |  |
| `TAG` |  |
| `DELETE` |  |
| `DECRYPT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
