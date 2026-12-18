---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json
---

# AWS Transfer Family operations (transfer) (part 2/2)

## Signature / Usage

Operations of `transfer` (sdkId `Transfer`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `TestIdentityProvider`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: TransferService.TestIdentityProvider
```

## Options / Props

### `TestIdentityProvider`

- If the `IdentityProviderType` of a file transfer protocol-enabled server is `AWS_DIRECTORY_SERVICE` or `API_Gateway`, tests whether your identity provider is set up successfully. We highly recommend that you call this operation to test your authentication method as soon as you create your server. By doing so, you can troubleshoot issues with the identity provider integration to ensure that your users can successfully use the service.<br>The `ServerId` and `UserName` parameters are required. The `ServerProtocol`, `SourceIp`, and `UserPassword` are all optional.<br>Note the following:<br>- You cannot use `TestIdentityProvider` if the `IdentityProviderType` of your server is `SERVICE_MANAGED`.<br>- `TestIdentityProvider` does not work with keys: it only accepts passwords.<br>- `TestIdentityProvider` can test the password operation for a custom Identity Provider that handles keys and passwords.<br>- If you provide any incorrect values for any parameters, the `Response` field is empty.<br>- If you provide a server ID for a server that uses service-managed users, you get an error:<br>`An error occurred (InvalidRequestException) when calling the TestIdentityProvider operation: s-server-ID not configured for external auth`<br>- If you enter a Server ID for the `--server-id` parameter that does not identify an actual Transfer server, you receive the following error:<br>`An error occurred (ResourceNotFoundException) when calling the TestIdentityProvider operation: Unknown server`.<br>It is possible your sever is in a different region. You can specify a region by adding the following: `--region region-code`, such as `--region us-east-2` to specify a server in US East (Ohio).
- HTTP: `POST /` with `X-Amz-Target: TransferService.TestIdentityProvider`
- CLI: `aws transfer test-identity-provider`
- boto3: `test_identity_provider` (client `transfer`)
- IAM actions: `transfer:TestIdentityProvider`

Request (`TestIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned identifier for a specific server. That server's user authentication method is tested with a user name and password. |
| `ServerProtocol` | [Protocol](shapes-1.md#protocol) | no |  | The type of file transfer protocol to be tested.<br>The available protocols are:<br>- Secure Shell (SSH) File Transfer Protocol (SFTP)<br>- File Transfer Protocol Secure (FTPS)<br>- File Transfer Protocol (FTP)<br>- Applicability Statement 2 (AS2) |
| `SourceIp` | string | no | length 0..32; pattern `^[0-9a-fA-F\.\:]+$` | The source IP address of the account to be tested. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | The name of the account to be tested. |
| `UserPassword` | string | no | length 0..1024; sensitive | The password of the account to be tested. |

Response (`TestIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Response` | string |  | The response that is returned from your API Gateway or your Lambda function. |
| `StatusCode` | integer | model default `0` | The HTTP status code that is the response from your API Gateway or your Lambda function. |
| `Message` | string |  | A message that indicates whether the test was successful or not.<br>Note:<br>If an empty string is returned, the most likely cause is that the authentication failed due to an incorrect username or password. |
| `Url` | string | length 0..255 | The endpoint of the service used to authenticate a user. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UntagResource`

- Detaches a key-value pair from a resource, as identified by its Amazon Resource Name (ARN). Resources are users, servers, roles, and other entities.<br>No response is returned from this call.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UntagResource`
- CLI: `aws transfer untag-resource`
- boto3: `untag_resource` (client `transfer`)
- IAM actions: `transfer:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | The value of the resource that will have the tag removed. An Amazon Resource Name (ARN) is an identifier for a specific Amazon Web Services resource, such as a server, user, or role. |
| `TagKeys` | list<string> | yes | length 1..50 | TagKeys are key-value pairs assigned to ARNs that can be used to group and search for resources by type. This metadata can be attached to resources for any purpose. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `UpdateAccess`

- Allows you to update parameters for the access specified in the `ServerID` and `ExternalID` parameters.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateAccess`
- CLI: `aws transfer update-access`
- boto3: `update_access` (client `transfer`)
- IAM actions: `transfer:UpdateAccess`, `iam:PassRole`

Request (`UpdateAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>The following is an `Entry` and `Target` pair example.<br>`[ { "Entry": "/directory1", "Target": "/bucket_name/home/mydirectory" } ]`<br>In most cases, you can use this value instead of the session policy to lock down your user to the designated home directory ("`chroot`"). To do this, you can set `Entry` to `/` and set `Target` to the `HomeDirectory` parameter value.<br>The following is an `Entry` and `Target` pair example for `chroot`.<br>`[ { "Entry": "/", "Target": "/bucket_name/home/mydirectory" } ]` |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`.<br>Note:<br>This policy applies only when the domain of `ServerId` is Amazon S3. Amazon EFS does not use session policies.<br>For session policies, Transfer Family stores the policy as a JSON blob, instead of the Amazon Resource Name (ARN) of the policy. You save the policy as a JSON blob and pass it in the `Policy` argument.<br>For an example of a session policy, see [Example session policy](https://docs.aws.amazon.com/transfer/latest/userguide/session-policy.html).<br>For more information, see [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) in the Amazon Web ServicesSecurity Token Service API Reference. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  |  |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This is the specific server that you added your user to. |
| `ExternalId` | string | yes | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

Response (`UpdateAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that the user is attached to. |
| `ExternalId` | string | length 1..256; pattern `^S-1-[\d-]+$` | The external identifier of the group whose users have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Amazon Web ServicesTransfer Family. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateAgreement`

- Updates some of the parameters for an existing agreement. Provide the `AgreementId` and the `ServerId` for the agreement that you want to update, along with the new values for the parameters to update.<br>Note:<br>Specify either `BaseDirectory` or `CustomDirectories`, but not both. Specifying both causes the command to fail.<br>If you update an agreement from using base directory to custom directories, the base directory is no longer used. Similarly, if you change from custom directories to a base directory, the custom directories are no longer used.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateAgreement`
- CLI: `aws transfer update-agreement`
- boto3: `update_agreement` (client `transfer`)
- IAM actions: `transfer:UpdateAgreement`, `iam:PassRole`

Request (`UpdateAgreementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgreementId` | string | yes | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This is the specific server that the agreement uses. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | To replace the existing description, provide a short description for the agreement. |
| `Status` | [AgreementStatusType](shapes-1.md#agreementstatustype) | no |  | You can update the status for the agreement, either activating an inactive agreement or the reverse. |
| `LocalProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the AS2 local profile.<br>To change the local profile identifier, provide a new value here. |
| `PartnerProfileId` | string | no | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the partner profile. To change the partner profile identifier, provide a new value here. |
| `BaseDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | To change the landing directory (folder) for files that are transferred, provide the bucket folder that you want to use; for example, `/amzn-s3-demo-bucket/home/mydirectory`. |
| `AccessRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `PreserveFilename` | [PreserveFilenameType](shapes-1.md#preservefilenametype) | no |  | Determines whether or not Transfer Family appends a unique string of characters to the end of the AS2 message payload filename when saving it.<br>- `ENABLED`: the filename provided by your trading parter is preserved when the file is saved.<br>- `DISABLED` (default value): when Transfer Family saves the file, the filename is adjusted, as described in [File names and locations](https://docs.aws.amazon.com/transfer/latest/userguide/send-as2-messages.html#file-names-as2). |
| `EnforceMessageSigning` | [EnforceMessageSigningType](shapes-1.md#enforcemessagesigningtype) | no |  | Determines whether or not unsigned messages from your trading partners will be accepted.<br>- `ENABLED`: Transfer Family rejects unsigned messages from your trading partner.<br>- `DISABLED` (default value): Transfer Family accepts unsigned messages from your trading partner. |
| `CustomDirectories` | [CustomDirectoriesType](shapes-1.md#customdirectoriestype) | no |  | A `CustomDirectoriesType` structure. This structure specifies custom directories for storing various AS2 message files. You can specify directories for the following types of files.<br>- Failed files<br>- MDN files<br>- Payload files<br>- Status files<br>- Temporary files |

Response (`UpdateAgreementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AgreementId` | string | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateCertificate`

- Updates the active and inactive dates for a certificate.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateCertificate`
- CLI: `aws transfer update-certificate`
- boto3: `update_certificate` (client `transfer`)
- IAM actions: `transfer:UpdateCertificate`

Request (`UpdateCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateId` | string | yes | length 22..22; pattern `^cert-([0-9a-f]{17})$` | The identifier of the certificate object that you are updating. |
| `ActiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes active. If you do not specify a value, `ActiveDate` takes the same value as `NotBeforeDate`, which is specified by the CA. |
| `InactiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes inactive. If you do not specify a value, `InactiveDate` takes the same value as `NotAfterDate`, which is specified by the CA. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | A short description to help identify the certificate. |

Response (`UpdateCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateId` | string | length 22..22; pattern `^cert-([0-9a-f]{17})$` | Returns the identifier of the certificate object that you are updating. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateConnector`

- Updates some of the parameters for an existing connector. Provide the `ConnectorId` for the connector that you want to update, along with the new values for the parameters to update.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateConnector`
- CLI: `aws transfer update-connector`
- boto3: `update_connector` (client `transfer`)
- IAM actions: `transfer:UpdateConnector`, `iam:PassRole`

Request (`UpdateConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `Url` | string | no | length 0..255 | The URL of the partner's AS2 or SFTP endpoint.<br>When creating AS2 connectors or service-managed SFTP connectors (connectors without egress configuration), you must provide a URL to specify the remote server endpoint. For VPC Lattice type connectors, the URL must be null. |
| `As2Config` | [As2ConnectorConfig](shapes-1.md#as2connectorconfig) | no |  | A structure that contains the parameters for an AS2 connector object. |
| `AccessRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `LoggingRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a connector to turn on CloudWatch logging for Amazon S3 events. When set, you can view connector activity in your CloudWatch logs. |
| `SftpConfig` | [SftpConnectorConfig](shapes-1.md#sftpconnectorconfig) | no |  | A structure that contains the parameters for an SFTP connector object. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^TransferSFTPConnectorSecurityPolicy-[A-Za-z0-9-]+$` | Specifies the name of the security policy for the connector. |
| `EgressConfig` | [UpdateConnectorEgressConfig](shapes-1.md#updateconnectoregressconfig) | no |  | Updates the egress configuration for the connector, allowing you to modify how traffic is routed from the connector to the SFTP server. Changes to VPC configuration may require connector restart. |
| `IpAddressType` | [ConnectorsIpAddressType](shapes-1.md#connectorsipaddresstype) | no |  | Specifies the IP address type for the connector's network connections. When set to `IPV4`, the connector uses IPv4 addresses only. When set to `DUALSTACK`, the connector supports both IPv4 and IPv6 addresses, with IPv6 preferred when available. |

Response (`UpdateConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectorId` | string | length 19..19; pattern `^c-([0-9a-f]{17})$` | Returns the identifier of the connector object that you are updating. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateHostKey`

- Updates the host key that's specified by the `ServerId` and `HostKeyId` parameters. You can update the description of the host key, change where the host key is stored by specifying the `StorageType`, and specify the KMS key used to encrypt the host key when it's stored in Secrets Manager.<br>To change a host key's storage type from `SERVICE_MANAGED` to `SECRETS_MANAGER`, you must have the `transfer:ExportHostKey` permission. `transfer:ExportHostKey` is a permission-only action that has no corresponding API operation.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateHostKey`
- CLI: `aws transfer update-host-key`
- boto3: `update_host_key` (client `transfer`)
- IAM actions: `transfer:ExportHostKey`, `transfer:UpdateHostKey`

Request (`UpdateHostKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that contains the host key that you are updating. |
| `HostKeyId` | string | yes | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | The identifier of the host key that you are updating. |
| `Description` | string | no | length 0..200; pattern `^[\p{Print}]*$` | An updated description for the host key. |
| `StorageType` | [HostKeyStorageType](shapes-1.md#hostkeystoragetype) | no |  | Specifies whether the host key is stored by Transfer Family (`SERVICE_MANAGED`) or in Secrets Manager (`SECRETS_MANAGER`). When you specify `SECRETS_MANAGER`, Transfer Family stores the private host key material in an Secrets Manager secret. |
| `KmsKey` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the Secrets Manager secret that stores the host key. If you specify a customer managed key, its key policy must allow the `AWSServiceRoleForTransfer` service-linked role to decrypt the secret. If you don't specify a value, Transfer Family uses the Amazon Web Services managed key for Secrets Manager. |

Response (`UpdateHostKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | Returns the server identifier for the server that contains the updated host key. |
| `HostKeyId` | string | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | Returns the host key identifier for the updated host key. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateProfile`

- Updates some of the parameters for an existing profile. Provide the `ProfileId` for the profile that you want to update, along with the new values for the parameters to update.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateProfile`
- CLI: `aws transfer update-profile`
- boto3: `update_profile` (client `transfer`)
- IAM actions: `transfer:UpdateProfile`

Request (`UpdateProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | yes | length 19..19; pattern `^p-([0-9a-f]{17})$` | The identifier of the profile object that you are updating. |
| `CertificateIds` | list<string> | no |  | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |

Response (`UpdateProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProfileId` | string | length 19..19; pattern `^p-([0-9a-f]{17})$` | Returns the identifier for the profile that's being updated. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateServer`

- Updates the file transfer protocol-enabled server's properties after that server has been created.<br>The `UpdateServer` call returns the `ServerId` of the server you updated.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateServer`
- CLI: `aws transfer update-server`
- boto3: `update_server` (client `transfer`)
- IAM actions: `transfer:UpdateServer`, `iam:PassRole`

Request (`UpdateServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Certificate` | string | no | length 0..1600 | The Amazon Resource Name (ARN) of the Amazon Web ServicesCertificate Manager (ACM) certificate. Required when `Protocols` is set to `FTPS`.<br>To request a new public certificate, see [Request a public certificate](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-public.html) in the Amazon Web ServicesCertificate Manager User Guide.<br>To import an existing certificate into ACM, see [Importing certificates into ACM](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Amazon Web ServicesCertificate Manager User Guide.<br>To request a private certificate to use FTPS through private IP addresses, see [Request a private certificate](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-private.html) in the Amazon Web ServicesCertificate Manager User Guide.<br>Certificates with the following cryptographic algorithms and key sizes are supported:<br>- 2048-bit RSA (RSA_2048)<br>- 4096-bit RSA (RSA_4096)<br>- Elliptic Prime Curve 256 bit (EC_prime256v1)<br>- Elliptic Prime Curve 384 bit (EC_secp384r1)<br>- Elliptic Prime Curve 521 bit (EC_secp521r1)<br>Note:<br>The certificate must be a valid SSL/TLS X.509 version 3 certificate with FQDN or IP address specified and information about the issuer. |
| `ProtocolDetails` | [ProtocolDetails](shapes-1.md#protocoldetails) | no |  | The protocol settings that are configured for your server.<br>Note:<br>Avoid placing Network Load Balancers (NLBs) or NAT gateways in front of Transfer Family servers, as this increases costs and can cause performance issues, including reduced connection limits for FTPS. For more details, see [Avoid placing NLBs and NATs in front of Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/infrastructure-security.html#nlb-considerations).<br>- To indicate passive mode (for FTP and FTPS protocols), use the `PassiveIp` parameter. Enter a single dotted-quad IPv4 address, such as the external IP address of a firewall, router, or load balancer.<br>- To ignore the error that is generated when the client attempts to use the `SETSTAT` command on a file that you are uploading to an Amazon S3 bucket, use the `SetStatOption` parameter. To have the Transfer Family server ignore the `SETSTAT` command and upload files without needing to make any changes to your SFTP client, set the value to `ENABLE_NO_OP`. If you set the `SetStatOption` parameter to `ENABLE_NO_OP`, Transfer Family generates a log entry to Amazon CloudWatch Logs, so that you can determine when the client is making a `SETSTAT` call.<br>- To specify which ports your Transfer Family server listens to, use the `SftpPorts` parameter.<br>- To determine whether your Transfer Family server resumes recent, negotiated sessions through a unique session ID, use the `TlsSessionResumptionMode` parameter.<br>- `As2Transports` indicates the transport method for the AS2 messages. Currently, only HTTP is supported. |
| `EndpointDetails` | [EndpointDetails](shapes-1.md#endpointdetails) | no |  | The virtual private cloud (VPC) endpoint settings that are configured for your server. When you host your endpoint within your VPC, you can make your endpoint accessible only to resources within your VPC, or you can attach Elastic IP addresses and make your endpoint accessible to clients over the internet. Your VPC's default security groups are automatically assigned to your endpoint. |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | The type of endpoint that you want your server to use. You can choose to make your server's endpoint publicly accessible (PUBLIC) or host it inside your VPC. With an endpoint that is hosted in a VPC, you can restrict access to your server and resources only within your VPC or choose to make it internet facing by attaching Elastic IP addresses directly to it.<br>Note:<br>After May 19, 2021, you won't be able to create a server using `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account if your account hasn't already done so before May 19, 2021. If you have already created servers with `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account on or before May 19, 2021, you will not be affected. After this date, use `EndpointType`=`VPC`.<br>For more information, see https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html#deprecate-vpc-endpoint.<br>It is recommended that you use `VPC` as the `EndpointType`. With this endpoint type, you have the option to directly associate up to three Elastic IPv4 addresses (BYO IP included) with your server's endpoint and use VPC security groups to restrict traffic by the client's public IP address. This is not possible with `EndpointType` set to `VPC_ENDPOINT`. |
| `HostKey` | string | no | length 0..4096; sensitive | The RSA, ECDSA, or ED25519 private key to use for your SFTP-enabled server. You can add multiple host keys, in case you want to rotate keys, or have a set of active keys that use different algorithms.<br>Use the following command to generate an RSA 2048 bit key with no passphrase:<br>`ssh-keygen -t rsa -b 2048 -N "" -m PEM -f my-new-server-key`.<br>Use a minimum value of 2048 for the `-b` option. You can create a stronger key by using 3072 or 4096.<br>Use the following command to generate an ECDSA 256 bit key with no passphrase:<br>`ssh-keygen -t ecdsa -b 256 -N "" -m PEM -f my-new-server-key`.<br>Valid values for the `-b` option for ECDSA are 256, 384, and 521.<br>Use the following command to generate an ED25519 key with no passphrase:<br>`ssh-keygen -t ed25519 -N "" -f my-new-server-key`.<br>For all of these commands, you can replace my-new-server-key with a string of your choice.<br>Important:<br>If you aren't planning to migrate existing users from an existing SFTP-enabled server to a new server, don't update the host key. Accidentally changing a server's host key can be disruptive.<br>For more information, see [Manage host keys for your SFTP-enabled server](https://docs.aws.amazon.com/transfer/latest/userguide/edit-server-config.html#configuring-servers-change-host-key) in the Transfer Family User Guide. |
| `IdentityProviderDetails` | [IdentityProviderDetails](shapes-1.md#identityproviderdetails) | no |  | An array containing all of the information required to call a customer's authentication API method. |
| `LoggingRole` | string | no | length 0..2048; pattern `^(\|arn:.*role/\S+)$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a server to turn on Amazon CloudWatch logging for Amazon S3 or Amazon EFS events. When set, you can view user activity in your CloudWatch logs. |
| `PostAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed after the user authenticates.<br>Note:<br>The SFTP protocol does not support post-authentication display banners. |
| `PreAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed before the user authenticates. For example, the following banner displays details about using the system:<br>`This system is for the use of authorized users only. Individuals using this computer system without authority, or in excess of their authority, are subject to having all of their activities on this system monitored and recorded by system personnel.` |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..4 | Specifies the file transfer protocol or protocols over which your file transfer protocol client can connect to your server's endpoint. The available protocols are:<br>- `SFTP` (Secure Shell (SSH) File Transfer Protocol): File transfer over SSH<br>- `FTPS` (File Transfer Protocol Secure): File transfer with TLS encryption<br>- `FTP` (File Transfer Protocol): Unencrypted file transfer<br>- `AS2` (Applicability Statement 2): used for transporting structured business-to-business data<br>Note:<br>- If you select `FTPS`, you must choose a certificate stored in Certificate Manager (ACM) which is used to identify your server when clients connect to it over FTPS.<br>- If `Protocol` includes either `FTP` or `FTPS`, then the `EndpointType` must be `VPC` and the `IdentityProviderType` must be either `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `FTP`, then `AddressAllocationIds` cannot be associated.<br>- If `Protocol` is set only to `SFTP`, the `EndpointType` can be set to `PUBLIC` and the `IdentityProviderType` can be set any of the supported identity types: `SERVICE_MANAGED`, `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `AS2`, then the `EndpointType` must be `VPC`, and domain must be Amazon S3. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^Transfer[A-Za-z0-9]*SecurityPolicy-[A-Za-z0-9-]+$` | Specifies the name of the security policy for the server. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance that the Transfer Family user is assigned to. |
| `WorkflowDetails` | [WorkflowDetails](shapes-1.md#workflowdetails) | no |  | Specifies the workflow ID for the workflow to assign and the execution role that's used for executing the workflow.<br>In addition to a workflow to execute when a file is uploaded completely, `WorkflowDetails` can also contain a workflow ID (and execution role) for a workflow to execute on partial upload. A partial upload occurs when the server session disconnects while the file is still being uploaded.<br>To remove an associated workflow from a server, you can provide an empty `OnUpload` object, as in the following example.<br>`aws transfer update-server --server-id s-01234567890abcdef --workflow-details '{"OnUpload":[]}'` |
| `StructuredLogDestinations` | list<string> | no | length 0..1 | Specifies the log groups to which your server logs are sent.<br>To specify a log group, you must provide the ARN for an existing log group. In this case, the format of the log group is as follows:<br>`arn:partition:logs:region-name:amazon-account-id:log-group:log-group-name:*`<br>For example, `arn:aws:logs:us-east-1:111122223333:log-group:mytestgroup:*`<br>If you have previously specified a log group for a server, you can clear it, and in effect turn off structured logging, by providing an empty value for this parameter in an `update-server` call. For example:<br>`update-server --server-id s-1234567890abcdef0 --structured-log-destinations` |
| `S3StorageOptions` | [S3StorageOptions](shapes-1.md#s3storageoptions) | no |  | Specifies whether or not performance for your Amazon S3 directories is optimized.<br>- If using the console, this is enabled by default.<br>- If using the API or CLI, this is disabled by default.<br>By default, home directory mappings have a `TYPE` of `DIRECTORY`. If you enable this option, you would then need to explicitly set the `HomeDirectoryMapEntry` `Type` to `FILE` if you want a mapping to have a file target. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | Specifies whether to use IPv4 only, or to use dual-stack (IPv4 and IPv6) for your Transfer Family endpoint. The default value is `IPV4`.<br>Important:<br>The `IpAddressType` parameter has the following limitations:<br>- It cannot be changed while the server is online. You must stop the server before modifying this parameter.<br>- It cannot be updated to `DUALSTACK` if the server has `AddressAllocationIds` specified.<br>Note:<br>When using `DUALSTACK` as the `IpAddressType`, you cannot set the `AddressAllocationIds` parameter for the [EndpointDetails](https://docs.aws.amazon.com/transfer/latest/APIReference/API_EndpointDetails.html) for the server. |
| `IdentityProviderType` | [IdentityProviderType](shapes-1.md#identityprovidertype) | no |  | The mode of authentication for a server. The default value is `SERVICE_MANAGED`, which allows you to store and access user credentials within the Transfer Family service.<br>Use `AWS_DIRECTORY_SERVICE` to provide access to Active Directory groups in Directory Service for Microsoft Active Directory or Microsoft Active Directory in your on-premises environment or in Amazon Web Services using AD Connector. This option also requires you to provide a Directory ID by using the `IdentityProviderDetails` parameter.<br>Use the `API_GATEWAY` value to integrate with an identity provider of your choosing. The `API_GATEWAY` setting requires you to provide an Amazon API Gateway endpoint URL to call for authentication by using the `IdentityProviderDetails` parameter.<br>Use the `AWS_LAMBDA` value to directly use an Lambda function as your identity provider. If you choose this value, you must specify the ARN for the Lambda function in the `Function` parameter for the `IdentityProviderDetails` data type. |

Response (`UpdateServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that the Transfer Family user is assigned to. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateUser`

- Assigns new properties to a user. Parameters you pass modify any or all of the following: the home directory, role, and policy for the `UserName` and `ServerId` you specify.<br>The response returns the `ServerId` and the `UserName` for the updated user.<br>In the console, you can select Restricted when you create or update a user. This ensures that the user can't access anything outside of their home directory. The programmatic way to configure this behavior is to update the user. Set their `HomeDirectoryType` to `LOGICAL`, and specify `HomeDirectoryMappings` with `Entry` as root (`/`) and `Target` as their home directory.<br>For example, if the user's home directory is `/test/admin-user`, the following command updates the user so that their configuration in the console shows the Restricted flag as selected.<br>`aws transfer update-user --server-id <server-id> --user-name admin-user --home-directory-type LOGICAL --home-directory-mappings "[{\"Entry\":\"/\", \"Target\":\"/test/admin-user\"}]"`
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateUser`
- CLI: `aws transfer update-user`
- boto3: `update_user` (client `transfer`)
- IAM actions: `transfer:UpdateUser`, `iam:PassRole`

Request (`UpdateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>The following is an `Entry` and `Target` pair example.<br>`[ { "Entry": "/directory1", "Target": "/bucket_name/home/mydirectory" } ]`<br>In most cases, you can use this value instead of the session policy to lock down your user to the designated home directory ("`chroot`"). To do this, you can set `Entry` to '/' and set `Target` to the HomeDirectory parameter value.<br>The following is an `Entry` and `Target` pair example for `chroot`.<br>`[ { "Entry": "/", "Target": "/bucket_name/home/mydirectory" } ]` |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`.<br>Note:<br>This policy applies only when the domain of `ServerId` is Amazon S3. Amazon EFS does not use session policies.<br>For session policies, Transfer Family stores the policy as a JSON blob, instead of the Amazon Resource Name (ARN) of the policy. You save the policy as a JSON blob and pass it in the `Policy` argument.<br>For an example of a session policy, see [Creating a session policy](https://docs.aws.amazon.com/transfer/latest/userguide/session-policy).<br>For more information, see [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) in the Amazon Web Services Security Token Service API Reference. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  | Specifies the full POSIX identity, including user ID (`Uid`), group ID (`Gid`), and any secondary groups IDs (`SecondaryGids`), that controls your users' access to your Amazon Elastic File Systems (Amazon EFS). The POSIX permissions that are set on files and directories in your file system determines the level of access your users get when transferring files into and out of your Amazon EFS file systems. |
| `Role` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a Transfer Family server instance that the user is assigned to. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a user and is associated with a server as specified by the `ServerId`. This user name must be a minimum of 3 and a maximum of 100 characters long. The following are valid characters: a-z, A-Z, 0-9, underscore '\_', hyphen '-', period '.', and at sign '@'. The user name can't start with a hyphen, period, or at sign. |

Response (`UpdateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a Transfer Family server instance that the account is assigned to. |
| `UserName` | string | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | The unique identifier for a user that is assigned to a server instance that was specified in the request. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateWebApp`

- Assigns new properties to a web app. You can modify the access point, identity provider details, endpoint configuration, and the web app units.<br>For more information about using VPC endpoints with Transfer Family, see [Create a Transfer Family web app in a VPC](https://docs.aws.amazon.com/transfer/latest/userguide/create-webapp-in-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateWebApp`
- CLI: `aws transfer update-web-app`
- boto3: `update_web_app` (client `transfer`)
- IAM actions: `transfer:UpdateWebApp`, `iam:PassRole`

Request (`UpdateWebAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the identifier of the web app that you are updating. |
| `IdentityProviderDetails` | [UpdateWebAppIdentityProviderDetails](shapes-1.md#updatewebappidentityproviderdetails) | no |  | Provide updated identity provider values in a `WebAppIdentityProviderDetails` object. |
| `AccessEndpoint` | string | no | length 1..1024 | The `AccessEndpoint` is the URL that you provide to your users for them to interact with the Transfer Family web app. You can specify a custom URL or use the default value. |
| `WebAppUnits` | [WebAppUnits](shapes-1.md#webappunits) | no |  | A union that contains the value for number of concurrent connections or the user sessions on your web app. |
| `EndpointDetails` | [UpdateWebAppEndpointDetails](shapes-1.md#updatewebappendpointdetails) | no |  | The updated endpoint configuration for the web app. You can modify the endpoint type and VPC configuration settings. |

Response (`UpdateWebAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebAppId` | string | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Returns the unique identifier for the web app being updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateWebAppCustomization`

- Assigns new customization properties to a web app. You can modify the icon file, logo file, and title.
- HTTP: `POST /` with `X-Amz-Target: TransferService.UpdateWebAppCustomization`
- CLI: `aws transfer update-web-app-customization`
- boto3: `update_web_app_customization` (client `transfer`)
- IAM actions: `transfer:UpdateWebAppCustomization`

Request (`UpdateWebAppCustomizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the identifier of the web app that you are updating. |
| `Title` | string | no | length 0..100 | Provide an updated title. |
| `LogoFile` | blob | no | length 1..51200; sensitive | Specify logo file data string (in base64 encoding). |
| `FaviconFile` | blob | no | length 1..20960; sensitive | Specify an icon file data string (in base64 encoding). |

Response (`UpdateWebAppCustomizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebAppId` | string | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Returns the unique identifier for the web app being updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/transfer/2018-11-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/transfer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
