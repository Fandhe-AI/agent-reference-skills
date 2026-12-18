---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json
---

# AWS Transfer Family operations (transfer) (part 1/2)

## Signature / Usage

Operations of `transfer` (sdkId `Transfer`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAccess`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: TransferService.CreateAccess
```

## Options / Props

### `CreateAccess`

- Used by administrators to choose which groups in the directory should have access to upload and download files over the enabled protocols using Transfer Family. For example, a Microsoft Active Directory might contain 50,000 users, but only a small fraction might need the ability to transfer files to the server. An administrator can use `CreateAccess` to limit the access to the correct set of users who need this ability.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateAccess`
- CLI: `aws transfer create-access`
- boto3: `create_access` (client `transfer`)
- IAM actions: `transfer:CreateAccess`, `iam:PassRole`

Request (`CreateAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>The following is an `Entry` and `Target` pair example.<br>`[ { "Entry": "/directory1", "Target": "/bucket_name/home/mydirectory" } ]`<br>In most cases, you can use this value instead of the session policy to lock down your user to the designated home directory ("`chroot`"). To do this, you can set `Entry` to `/` and set `Target` to the `HomeDirectory` parameter value.<br>The following is an `Entry` and `Target` pair example for `chroot`.<br>`[ { "Entry": "/", "Target": "/bucket_name/home/mydirectory" } ]` |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`.<br>Note:<br>This policy applies only when the domain of `ServerId` is Amazon S3. Amazon EFS does not use session policies.<br>For session policies, Transfer Family stores the policy as a JSON blob, instead of the Amazon Resource Name (ARN) of the policy. You save the policy as a JSON blob and pass it in the `Policy` argument.<br>For an example of a session policy, see [Example session policy](https://docs.aws.amazon.com/transfer/latest/userguide/session-policy.html).<br>For more information, see [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) in the Security Token Service API Reference. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  |  |
| `Role` | string | yes | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This is the specific server that you added your user to. |
| `ExternalId` | string | yes | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

Response (`CreateAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that the user is attached to. |
| `ExternalId` | string | length 1..256; pattern `^S-1-[\d-]+$` | The external identifier of the group whose users have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateAgreement`

- Creates an agreement. An agreement is a bilateral trading partner agreement, or partnership, between an Transfer Family server and an AS2 process. The agreement defines the file and message transfer relationship between the server and the AS2 process. To define an agreement, Transfer Family combines a server, local profile, partner profile, certificate, and other attributes.<br>The partner is identified with the `PartnerProfileId`, and the AS2 process is identified with the `LocalProfileId`.<br>Note:<br>Specify either `BaseDirectory` or `CustomDirectories`, but not both. Specifying both causes the command to fail.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateAgreement`
- CLI: `aws transfer create-agreement`
- boto3: `create_agreement` (client `transfer`)
- IAM actions: `transfer:CreateAgreement`, `transfer:TagResource`, `iam:PassRole`

Request (`CreateAgreementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | A name or short description to identify the agreement. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This is the specific server that the agreement uses. |
| `LocalProfileId` | string | yes | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the AS2 local profile. |
| `PartnerProfileId` | string | yes | length 19..19; pattern `^p-([0-9a-f]{17})$` | A unique identifier for the partner profile used in the agreement. |
| `BaseDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for files transferred by using the AS2 protocol.<br>A `BaseDirectory` example is `/amzn-s3-demo-bucket/home/mydirectory`. |
| `AccessRole` | string | yes | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `Status` | [AgreementStatusType](shapes-1.md#agreementstatustype) | no |  | The status of the agreement. The agreement can be either `ACTIVE` or `INACTIVE`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for agreements. |
| `PreserveFilename` | [PreserveFilenameType](shapes-1.md#preservefilenametype) | no |  | Determines whether or not Transfer Family appends a unique string of characters to the end of the AS2 message payload filename when saving it.<br>- `ENABLED`: the filename provided by your trading parter is preserved when the file is saved.<br>- `DISABLED` (default value): when Transfer Family saves the file, the filename is adjusted, as described in [File names and locations](https://docs.aws.amazon.com/transfer/latest/userguide/send-as2-messages.html#file-names-as2). |
| `EnforceMessageSigning` | [EnforceMessageSigningType](shapes-1.md#enforcemessagesigningtype) | no |  | Determines whether or not unsigned messages from your trading partners will be accepted.<br>- `ENABLED`: Transfer Family rejects unsigned messages from your trading partner.<br>- `DISABLED` (default value): Transfer Family accepts unsigned messages from your trading partner. |
| `CustomDirectories` | [CustomDirectoriesType](shapes-1.md#customdirectoriestype) | no |  | A `CustomDirectoriesType` structure. This structure specifies custom directories for storing various AS2 message files. You can specify directories for the following types of files.<br>- Failed files<br>- MDN files<br>- Payload files<br>- Status files<br>- Temporary files |

Response (`CreateAgreementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AgreementId` | string | length 19..19; pattern `^a-([0-9a-f]{17})$` | The unique identifier for the agreement. Use this ID for deleting, or updating an agreement, as well as in any other API calls that require that you specify the agreement ID. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateConnector`

- Creates the connector, which captures the parameters for a connection for the AS2 or SFTP protocol. For AS2, the connector is required for sending files to an externally hosted AS2 server. For SFTP, the connector is required when sending files to an SFTP server or receiving files from an SFTP server. For more details about connectors, see [Configure AS2 connectors](https://docs.aws.amazon.com/transfer/latest/userguide/configure-as2-connector.html) and [Create SFTP connectors](https://docs.aws.amazon.com/transfer/latest/userguide/configure-sftp-connector.html).<br>Note:<br>You must specify exactly one configuration object: either for AS2 (`As2Config`) or SFTP (`SftpConfig`).
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateConnector`
- CLI: `aws transfer create-connector`
- boto3: `create_connector` (client `transfer`)
- IAM actions: `transfer:CreateConnector`, `transfer:TagResource`, `iam:PassRole`

Request (`CreateConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 0..255 | The URL of the partner's AS2 or SFTP endpoint.<br>When creating AS2 connectors or service-managed SFTP connectors (connectors without egress configuration), you must provide a URL to specify the remote server endpoint. For VPC Lattice type connectors, the URL must be null. |
| `As2Config` | [As2ConnectorConfig](shapes-1.md#as2connectorconfig) | no |  | A structure that contains the parameters for an AS2 connector object. |
| `AccessRole` | string | yes | length 20..2048; pattern `^arn:.*role/\S+$` | Connectors are used to send files using either the AS2 or SFTP protocol. For the access role, provide the Amazon Resource Name (ARN) of the Identity and Access Management role to use.<br>For AS2 connectors<br>With AS2, you can send files by calling `StartFileTransfer` and specifying the file paths in the request parameter, `SendFilePaths`. We use the file’s parent directory (for example, for `--send-file-paths /bucket/dir/file.txt`, parent directory is `/bucket/dir/`) to temporarily store a processed AS2 message file, store the MDN when we receive them from the partner, and write a final JSON file containing relevant metadata of the transmission. So, the `AccessRole` needs to provide read and write access to the parent directory of the file location used in the `StartFileTransfer` request. Additionally, you need to provide read and write access to the parent directory of the files that you intend to send with `StartFileTransfer`.<br>If you are using Basic authentication for your AS2 connector, the access role requires the `secretsmanager:GetSecretValue` permission for the secret. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key in Secrets Manager, then the role also needs the `kms:Decrypt` permission for that key.<br>For SFTP connectors<br>Make sure that the access role provides read and write access to the parent directory of the file location that's used in the `StartFileTransfer` request. Additionally, make sure that the role provides `secretsmanager:GetSecretValue` permission to Secrets Manager. |
| `LoggingRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a connector to turn on CloudWatch logging for Amazon S3 events. When set, you can view connector activity in your CloudWatch logs. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for connectors. Tags are metadata attached to connectors for any purpose. |
| `SftpConfig` | [SftpConnectorConfig](shapes-1.md#sftpconnectorconfig) | no |  | A structure that contains the parameters for an SFTP connector object. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^TransferSFTPConnectorSecurityPolicy-[A-Za-z0-9-]+$` | Specifies the name of the security policy for the connector. |
| `EgressConfig` | [ConnectorEgressConfig](shapes-1.md#connectoregressconfig) | no |  | Specifies the egress configuration for the connector, which determines how traffic is routed from the connector to the SFTP server. When set to VPC, enables routing through customer VPCs using VPC_LATTICE for private connectivity. |
| `IpAddressType` | [ConnectorsIpAddressType](shapes-1.md#connectorsipaddresstype) | no |  | Specifies the IP address type for the connector's network connections. When set to `IPV4`, the connector uses IPv4 addresses only. When set to `DUALSTACK`, the connector supports both IPv4 and IPv6 addresses, with IPv6 preferred when available. |

Response (`CreateConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectorId` | string | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector, returned after the API call succeeds. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateProfile`

- Creates the local or partner profile to use for AS2 transfers.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateProfile`
- CLI: `aws transfer create-profile`
- boto3: `create_profile` (client `transfer`)
- IAM actions: `transfer:CreateProfile`, `transfer:TagResource`

Request (`CreateProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `As2Id` | string | yes | length 1..128; pattern `^[\u0020-\u007E\s]*$` | The `As2Id` is the AS2-name, as defined in the [RFC 4130](https://datatracker.ietf.org/doc/html/rfc4130). For inbound transfers, this is the `AS2-From` header for the AS2 messages sent from the partner. For outbound connectors, this is the `AS2-To` header for the AS2 messages sent to the partner using the `StartFileTransfer` API operation. This ID cannot include spaces. |
| `ProfileType` | [ProfileType](shapes-1.md#profiletype) | yes |  | Determines the type of profile to create:<br>- Specify `LOCAL` to create a local profile. A local profile represents the AS2-enabled Transfer Family server organization or party.<br>- Specify `PARTNER` to create a partner profile. A partner profile represents a remote organization, external to Transfer Family. |
| `CertificateIds` | list<string> | no |  | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for AS2 profiles. |

Response (`CreateProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProfileId` | string | length 19..19; pattern `^p-([0-9a-f]{17})$` | The unique identifier for the AS2 profile, returned after the API call succeeds. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateServer`

- Instantiates an auto-scaling virtual server based on the selected file transfer protocol in Amazon Web Services. When you make updates to your file transfer protocol-enabled server or when you work with users, use the service-generated `ServerId` property that is assigned to the newly created server.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateServer`
- CLI: `aws transfer create-server`
- boto3: `create_server` (client `transfer`)
- IAM actions: `transfer:CreateServer`, `transfer:TagResource`, `iam:PassRole`

Request (`CreateServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Certificate` | string | no | length 0..1600 | The Amazon Resource Name (ARN) of the Certificate Manager (ACM) certificate. Required when `Protocols` is set to `FTPS`.<br>To request a new public certificate, see [Request a public certificate](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-public.html) in the Certificate Manager User Guide.<br>To import an existing certificate into ACM, see [Importing certificates into ACM](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide.<br>To request a private certificate to use FTPS through private IP addresses, see [Request a private certificate](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-private.html) in the Certificate Manager User Guide.<br>Certificates with the following cryptographic algorithms and key sizes are supported:<br>- 2048-bit RSA (RSA_2048)<br>- 4096-bit RSA (RSA_4096)<br>- Elliptic Prime Curve 256 bit (EC_prime256v1)<br>- Elliptic Prime Curve 384 bit (EC_secp384r1)<br>- Elliptic Prime Curve 521 bit (EC_secp521r1)<br>Note:<br>The certificate must be a valid SSL/TLS X.509 version 3 certificate with FQDN or IP address specified and information about the issuer. |
| `Domain` | [Domain](shapes-1.md#domain) | no |  | The domain of the storage system that is used for file transfers. There are two domains available: Amazon Simple Storage Service (Amazon S3) and Amazon Elastic File System (Amazon EFS). The default value is S3.<br>Note:<br>After the server is created, the domain cannot be changed. |
| `EndpointDetails` | [EndpointDetails](shapes-1.md#endpointdetails) | no |  | The virtual private cloud (VPC) endpoint settings that are configured for your server. When you host your endpoint within your VPC, you can make your endpoint accessible only to resources within your VPC, or you can attach Elastic IP addresses and make your endpoint accessible to clients over the internet. Your VPC's default security groups are automatically assigned to your endpoint. |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | The type of endpoint that you want your server to use. You can choose to make your server's endpoint publicly accessible (PUBLIC) or host it inside your VPC. With an endpoint that is hosted in a VPC, you can restrict access to your server and resources only within your VPC or choose to make it internet facing by attaching Elastic IP addresses directly to it.<br>Note:<br>After May 19, 2021, you won't be able to create a server using `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account if your account hasn't already done so before May 19, 2021. If you have already created servers with `EndpointType=VPC_ENDPOINT` in your Amazon Web Services account on or before May 19, 2021, you will not be affected. After this date, use `EndpointType`=`VPC`.<br>For more information, see https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html#deprecate-vpc-endpoint.<br>It is recommended that you use `VPC` as the `EndpointType`. With this endpoint type, you have the option to directly associate up to three Elastic IPv4 addresses (BYO IP included) with your server's endpoint and use VPC security groups to restrict traffic by the client's public IP address. This is not possible with `EndpointType` set to `VPC_ENDPOINT`. |
| `HostKey` | string | no | length 0..4096; sensitive | The RSA, ECDSA, or ED25519 private key to use for your SFTP-enabled server. You can add multiple host keys, in case you want to rotate keys, or have a set of active keys that use different algorithms.<br>Use the following command to generate an RSA 2048 bit key with no passphrase:<br>`ssh-keygen -t rsa -b 2048 -N "" -m PEM -f my-new-server-key`.<br>Use a minimum value of 2048 for the `-b` option. You can create a stronger key by using 3072 or 4096.<br>Use the following command to generate an ECDSA 256 bit key with no passphrase:<br>`ssh-keygen -t ecdsa -b 256 -N "" -m PEM -f my-new-server-key`.<br>Valid values for the `-b` option for ECDSA are 256, 384, and 521.<br>Use the following command to generate an ED25519 key with no passphrase:<br>`ssh-keygen -t ed25519 -N "" -f my-new-server-key`.<br>For all of these commands, you can replace my-new-server-key with a string of your choice.<br>Important:<br>If you aren't planning to migrate existing users from an existing SFTP-enabled server to a new server, don't update the host key. Accidentally changing a server's host key can be disruptive.<br>For more information, see [Manage host keys for your SFTP-enabled server](https://docs.aws.amazon.com/transfer/latest/userguide/edit-server-config.html#configuring-servers-change-host-key) in the Transfer Family User Guide. |
| `IdentityProviderDetails` | [IdentityProviderDetails](shapes-1.md#identityproviderdetails) | no |  | Required when `IdentityProviderType` is set to `AWS_DIRECTORY_SERVICE`, `Amazon Web Services_LAMBDA` or `API_GATEWAY`. Accepts an array containing all of the information required to use a directory in `AWS_DIRECTORY_SERVICE` or invoke a customer-supplied authentication API, including the API Gateway URL. Cannot be specified when `IdentityProviderType` is set to `SERVICE_MANAGED`. |
| `IdentityProviderType` | [IdentityProviderType](shapes-1.md#identityprovidertype) | no |  | The mode of authentication for a server. The default value is `SERVICE_MANAGED`, which allows you to store and access user credentials within the Transfer Family service.<br>Use `AWS_DIRECTORY_SERVICE` to provide access to Active Directory groups in Directory Service for Microsoft Active Directory or Microsoft Active Directory in your on-premises environment or in Amazon Web Services using AD Connector. This option also requires you to provide a Directory ID by using the `IdentityProviderDetails` parameter.<br>Use the `API_GATEWAY` value to integrate with an identity provider of your choosing. The `API_GATEWAY` setting requires you to provide an Amazon API Gateway endpoint URL to call for authentication by using the `IdentityProviderDetails` parameter.<br>Use the `AWS_LAMBDA` value to directly use an Lambda function as your identity provider. If you choose this value, you must specify the ARN for the Lambda function in the `Function` parameter for the `IdentityProviderDetails` data type. |
| `LoggingRole` | string | no | length 0..2048; pattern `^(\|arn:.*role/\S+)$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that allows a server to turn on Amazon CloudWatch logging for Amazon S3 or Amazon EFS events. When set, you can view user activity in your CloudWatch logs. |
| `PostAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed after the user authenticates.<br>Note:<br>The SFTP protocol does not support post-authentication display banners. |
| `PreAuthenticationLoginBanner` | string | no | length 0..4096; pattern `^[\x09-\x0D\x20-\x7E]*$` | Specifies a string to display when users connect to a server. This string is displayed before the user authenticates. For example, the following banner displays details about using the system:<br>`This system is for the use of authorized users only. Individuals using this computer system without authority, or in excess of their authority, are subject to having all of their activities on this system monitored and recorded by system personnel.` |
| `Protocols` | list<[Protocol](shapes-1.md#protocol)> | no | length 1..4 | Specifies the file transfer protocol or protocols over which your file transfer protocol client can connect to your server's endpoint. The available protocols are:<br>- `SFTP` (Secure Shell (SSH) File Transfer Protocol): File transfer over SSH<br>- `FTPS` (File Transfer Protocol Secure): File transfer with TLS encryption<br>- `FTP` (File Transfer Protocol): Unencrypted file transfer<br>- `AS2` (Applicability Statement 2): used for transporting structured business-to-business data<br>Note:<br>- If you select `FTPS`, you must choose a certificate stored in Certificate Manager (ACM) which is used to identify your server when clients connect to it over FTPS.<br>- If `Protocol` includes either `FTP` or `FTPS`, then the `EndpointType` must be `VPC` and the `IdentityProviderType` must be either `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `FTP`, then `AddressAllocationIds` cannot be associated.<br>- If `Protocol` is set only to `SFTP`, the `EndpointType` can be set to `PUBLIC` and the `IdentityProviderType` can be set any of the supported identity types: `SERVICE_MANAGED`, `AWS_DIRECTORY_SERVICE`, `AWS_LAMBDA`, or `API_GATEWAY`.<br>- If `Protocol` includes `AS2`, then the `EndpointType` must be `VPC`, and domain must be Amazon S3. |
| `ProtocolDetails` | [ProtocolDetails](shapes-1.md#protocoldetails) | no |  | The protocol settings that are configured for your server.<br>Note:<br>Avoid placing Network Load Balancers (NLBs) or NAT gateways in front of Transfer Family servers, as this increases costs and can cause performance issues, including reduced connection limits for FTPS. For more details, see [Avoid placing NLBs and NATs in front of Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/infrastructure-security.html#nlb-considerations).<br>- To indicate passive mode (for FTP and FTPS protocols), use the `PassiveIp` parameter. Enter a single dotted-quad IPv4 address, such as the external IP address of a firewall, router, or load balancer.<br>- To ignore the error that is generated when the client attempts to use the `SETSTAT` command on a file that you are uploading to an Amazon S3 bucket, use the `SetStatOption` parameter. To have the Transfer Family server ignore the `SETSTAT` command and upload files without needing to make any changes to your SFTP client, set the value to `ENABLE_NO_OP`. If you set the `SetStatOption` parameter to `ENABLE_NO_OP`, Transfer Family generates a log entry to Amazon CloudWatch Logs, so that you can determine when the client is making a `SETSTAT` call.<br>- To specify which ports your Transfer Family server listens to, use the `SftpPorts` parameter.<br>- To determine whether your Transfer Family server resumes recent, negotiated sessions through a unique session ID, use the `TlsSessionResumptionMode` parameter.<br>- `As2Transports` indicates the transport method for the AS2 messages. Currently, only HTTP is supported. |
| `SecurityPolicyName` | string | no | length 0..100; pattern `^Transfer[A-Za-z0-9]*SecurityPolicy-[A-Za-z0-9-]+$` | Specifies the name of the security policy for the server. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for servers. |
| `WorkflowDetails` | [WorkflowDetails](shapes-1.md#workflowdetails) | no |  | Specifies the workflow ID for the workflow to assign and the execution role that's used for executing the workflow.<br>In addition to a workflow to execute when a file is uploaded completely, `WorkflowDetails` can also contain a workflow ID (and execution role) for a workflow to execute on partial upload. A partial upload occurs when the server session disconnects while the file is still being uploaded. |
| `StructuredLogDestinations` | list<string> | no | length 0..1 | Specifies the log groups to which your server logs are sent.<br>To specify a log group, you must provide the ARN for an existing log group. In this case, the format of the log group is as follows:<br>`arn:partition:logs:region-name:amazon-account-id:log-group:log-group-name:*`<br>For example, `arn:aws:logs:us-east-1:111122223333:log-group:mytestgroup:*`<br>If you have previously specified a log group for a server, you can clear it, and in effect turn off structured logging, by providing an empty value for this parameter in an `update-server` call. For example:<br>`update-server --server-id s-1234567890abcdef0 --structured-log-destinations` |
| `S3StorageOptions` | [S3StorageOptions](shapes-1.md#s3storageoptions) | no |  | Specifies whether or not performance for your Amazon S3 directories is optimized.<br>- If using the console, this is enabled by default.<br>- If using the API or CLI, this is disabled by default.<br>By default, home directory mappings have a `TYPE` of `DIRECTORY`. If you enable this option, you would then need to explicitly set the `HomeDirectoryMapEntry` `Type` to `FILE` if you want a mapping to have a file target. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | Specifies whether to use IPv4 only, or to use dual-stack (IPv4 and IPv6) for your Transfer Family endpoint. The default value is `IPV4`.<br>Important:<br>The `IpAddressType` parameter has the following limitations:<br>- It cannot be changed while the server is online. You must stop the server before modifying this parameter.<br>- It cannot be updated to `DUALSTACK` if the server has `AddressAllocationIds` specified.<br>Note:<br>When using `DUALSTACK` as the `IpAddressType`, you cannot set the `AddressAllocationIds` parameter for the [EndpointDetails](https://docs.aws.amazon.com/transfer/latest/APIReference/API_EndpointDetails.html) for the server. |
| `HostKeyStorageType` | [HostKeyStorageType](shapes-1.md#hostkeystoragetype) | no |  | Specifies whether the host key is stored by Transfer Family (`SERVICE_MANAGED`) or in Secrets Manager (`SECRETS_MANAGER`). When you specify `SECRETS_MANAGER`, Transfer Family stores the private host key material in an Secrets Manager secret. |

Response (`CreateServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | The service-assigned identifier of the server that is created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateUser`

- Creates a user and associates them with an existing file transfer protocol-enabled server. You can only create and associate users with servers that have the `IdentityProviderType` set to `SERVICE_MANAGED`. Using parameters for `CreateUser`, you can specify the user name, set the home directory, store the user's public key, and assign the user's Identity and Access Management (IAM) role. You can also optionally add a session policy, and assign metadata with tags that can be used to group and search for users.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateUser`
- CLI: `aws transfer create-user`
- boto3: `create_user` (client `transfer`)
- IAM actions: `transfer:CreateUser`, `transfer:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HomeDirectory` | string | no | length 0..1024; pattern `^(\|/.*)$` | The landing directory (folder) for a user when they log in to the server using the client.<br>A `HomeDirectory` example is `/bucket_name/home/mydirectory`.<br>Note:<br>You can use the `HomeDirectory` parameter for `HomeDirectoryType` when it is set to either `PATH` or `LOGICAL`. |
| `HomeDirectoryType` | [HomeDirectoryType](shapes-1.md#homedirectorytype) | no |  | The type of landing directory (folder) that you want your users' home directory to be when they log in to the server. If you set it to `PATH`, the user will see the absolute Amazon S3 bucket or Amazon EFS path as is in their file transfer protocol clients. If you set it to `LOGICAL`, you need to provide mappings in the `HomeDirectoryMappings` for how you want to make Amazon S3 or Amazon EFS paths visible to your users.<br>Note:<br>If `HomeDirectoryType` is `LOGICAL`, you must provide mappings, using the `HomeDirectoryMappings` parameter. If, on the other hand, `HomeDirectoryType` is `PATH`, you provide an absolute path using the `HomeDirectory` parameter. You cannot have both `HomeDirectory` and `HomeDirectoryMappings` in your template. |
| `HomeDirectoryMappings` | list<[HomeDirectoryMapEntry](shapes-1.md#homedirectorymapentry)> | no | length 1..50000 | Logical directory mappings that specify what Amazon S3 or Amazon EFS paths and keys should be visible to your user and how you want to make them visible. You must specify the `Entry` and `Target` pair, where `Entry` shows how the path is made visible and `Target` is the actual Amazon S3 or Amazon EFS path. If you only specify a target, it is displayed as is. You also must ensure that your Identity and Access Management (IAM) role provides access to paths in `Target`. This value can be set only when `HomeDirectoryType` is set to LOGICAL.<br>The following is an `Entry` and `Target` pair example.<br>`[ { "Entry": "/directory1", "Target": "/bucket_name/home/mydirectory" } ]`<br>In most cases, you can use this value instead of the session policy to lock your user down to the designated home directory ("`chroot`"). To do this, you can set `Entry` to `/` and set `Target` to the value the user should see for their home directory when they log in.<br>The following is an `Entry` and `Target` pair example for `chroot`.<br>`[ { "Entry": "/", "Target": "/bucket_name/home/mydirectory" } ]` |
| `Policy` | string | no | length 0..2048 | A session policy for your user so that you can use the same Identity and Access Management (IAM) role across multiple users. This policy scopes down a user's access to portions of their Amazon S3 bucket. Variables that you can use inside this policy include `${Transfer:UserName}`, `${Transfer:HomeDirectory}`, and `${Transfer:HomeBucket}`.<br>Note:<br>This policy applies only when the domain of `ServerId` is Amazon S3. Amazon EFS does not use session policies.<br>For session policies, Transfer Family stores the policy as a JSON blob, instead of the Amazon Resource Name (ARN) of the policy. You save the policy as a JSON blob and pass it in the `Policy` argument.<br>For an example of a session policy, see [Example session policy](https://docs.aws.amazon.com/transfer/latest/userguide/session-policy.html).<br>For more information, see [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) in the Amazon Web Services Security Token Service API Reference. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  | Specifies the full POSIX identity, including user ID (`Uid`), group ID (`Gid`), and any secondary groups IDs (`SecondaryGids`), that controls your users' access to your Amazon EFS file systems. The POSIX permissions that are set on files and directories in Amazon EFS determine the level of access your users get when transferring files into and out of your Amazon EFS file systems. |
| `Role` | string | yes | length 20..2048; pattern `^arn:.*role/\S+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that controls your users' access to your Amazon S3 bucket or Amazon EFS file system. The policies attached to this role determine the level of access that you want to provide your users when transferring files into and out of your Amazon S3 bucket or Amazon EFS file system. The IAM role should also contain a trust relationship that allows the server to access your resources when servicing your users' transfer requests. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance. This is the specific server that you added your user to. |
| `SshPublicKeyBody` | string | no | length 0..2048; pattern `^\s*(ssh\|ecdsa)-[a-z0-9-]+[ \t]+(([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{1,3})?(={0,3})?)(\s*\|[ \t]+[\S \t]*\s*)$` | The public portion of the Secure Shell (SSH) key used to authenticate the user to the server.<br>The three standard SSH public key format elements are `<key type>`, `<body base64>`, and an optional `<comment>`, with spaces between each element.<br>Transfer Family accepts RSA, ECDSA, and ED25519 keys.<br>- For RSA keys, the key type is `ssh-rsa`.<br>- For ED25519 keys, the key type is `ssh-ed25519`.<br>- For ECDSA keys, the key type is either `ecdsa-sha2-nistp256`, `ecdsa-sha2-nistp384`, or `ecdsa-sha2-nistp521`, depending on the size of the key you generated. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for users. Tags are metadata attached to users for any purpose. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a user and is associated with a `ServerId`. This user name must be a minimum of 3 and a maximum of 100 characters long. The following are valid characters: a-z, A-Z, 0-9, underscore '\_', hyphen '-', period '.', and at sign '@'. The user name can't start with a hyphen, period, or at sign. |

Response (`CreateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that the user is attached to. |
| `UserName` | string | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a Transfer Family user. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `CreateWebApp`

- Creates a web app based on specified parameters, and returns the ID for the new web app. You can configure the web app to be publicly accessible or hosted within a VPC.<br>For more information about using VPC endpoints with Transfer Family, see [Create a Transfer Family web app in a VPC](https://docs.aws.amazon.com/transfer/latest/userguide/create-webapp-in-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateWebApp`
- CLI: `aws transfer create-web-app`
- boto3: `create_web_app` (client `transfer`)
- IAM actions: `transfer:CreateWebApp`, `transfer:TagResource`, `iam:PassRole`

Request (`CreateWebAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderDetails` | [WebAppIdentityProviderDetails](shapes-1.md#webappidentityproviderdetails) | yes |  | You can provide a structure that contains the details for the identity provider to use with your web app.<br>For more details about this parameter, see [Configure your identity provider for Transfer Family web apps](https://docs.aws.amazon.com/transfer/latest/userguide/webapp-identity-center.html). |
| `AccessEndpoint` | string | no | length 1..1024 | The `AccessEndpoint` is the URL that you provide to your users for them to interact with the Transfer Family web app. You can specify a custom URL or use the default value.<br>Before you enter a custom URL for this parameter, follow the steps described in [Update your access endpoint with a custom URL](https://docs.aws.amazon.com/transfer/latest/userguide/webapp-customize.html). |
| `WebAppUnits` | [WebAppUnits](shapes-1.md#webappunits) | no |  | A union that contains the value for number of concurrent connections or the user sessions on your web app. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for web apps. |
| `WebAppEndpointPolicy` | [WebAppEndpointPolicy](shapes-1.md#webappendpointpolicy) | no |  | Setting for the type of endpoint policy for the web app. The default value is `STANDARD`.<br>If you are creating the web app in an Amazon Web Services GovCloud (US) Region, you can set this parameter to `FIPS`. |
| `EndpointDetails` | [WebAppEndpointDetails](shapes-1.md#webappendpointdetails) | no |  | The endpoint configuration for the web app. You can specify whether the web app endpoint is publicly accessible or hosted within a VPC. |

Response (`CreateWebAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebAppId` | string | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Returns a unique identifier for the web app. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateWorkflow`

- Allows you to create a workflow with specified steps and step details the workflow invokes after file transfer completes. After creating a workflow, you can associate the workflow created with any transfer servers by specifying the `workflow-details` field in `CreateServer` and `UpdateServer` operations.
- HTTP: `POST /` with `X-Amz-Target: TransferService.CreateWorkflow`
- CLI: `aws transfer create-workflow`
- boto3: `create_workflow` (client `transfer`)
- IAM actions: `transfer:CreateWorkflow`, `transfer:TagResource`

Request (`CreateWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..256; pattern `^[\w- ]*$` | A textual description for the workflow. |
| `Steps` | list<[WorkflowStep](shapes-2.md#workflowstep)> | yes | length 0..8 | Specifies the details for the steps that are in the specified workflow.<br>The `TYPE` specifies which of the following actions is being taken for this step.<br>- `COPY` - Copy the file to another location.<br>- `CUSTOM` - Perform a custom step with an Lambda function target.<br>- `DECRYPT` - Decrypt a file that was encrypted before it was uploaded.<br>- `DELETE` - Delete the file.<br>- `TAG` - Add a tag to the file.<br>Note:<br>Currently, copying and tagging are supported only on S3.<br>For file location, you specify either the Amazon S3 bucket and key, or the Amazon EFS file system ID and path. |
| `OnExceptionSteps` | list<[WorkflowStep](shapes-2.md#workflowstep)> | no | length 0..8 | Specifies the steps (actions) to take if errors are encountered during execution of the workflow.<br>Note:<br>For custom steps, the Lambda function needs to send `FAILURE` to the call back API to kick off the exception steps. Additionally, if the Lambda does not send `SUCCESS` before it times out, the exception steps are executed. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for workflows. Tags are metadata attached to workflows for any purpose. |
| `StructuredLogDestinations` | list<string> | no | length 0..1 | Specifies the log groups to which your workflow logs are sent.<br>To specify a log group, you must provide the ARN for an existing log group. In this case, the format of the log group is as follows:<br>`arn:partition:logs:region-name:amazon-account-id:log-group:log-group-name:*`<br>For example, `arn:aws:logs:us-east-1:111122223333:log-group:mytestgroup:*` |

Response (`CreateWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowId` | string | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteAccess`

- Allows you to delete the access specified in the `ServerID` and `ExternalID` parameters.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteAccess`
- CLI: `aws transfer delete-access`
- boto3: `delete_access` (client `transfer`)
- IAM actions: `transfer:DeleteAccess`

Request (`DeleteAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has this user assigned. |
| `ExternalId` | string | yes | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteAgreement`

- Delete the agreement that's specified in the provided `AgreementId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteAgreement`
- CLI: `aws transfer delete-agreement`
- boto3: `delete_agreement` (client `transfer`)
- IAM actions: `transfer:DeleteAgreement`
- Idempotent

Request (`DeleteAgreementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgreementId` | string | yes | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The server identifier associated with the agreement that you are deleting. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteCertificate`

- Deletes the certificate that's specified in the `CertificateId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteCertificate`
- CLI: `aws transfer delete-certificate`
- boto3: `delete_certificate` (client `transfer`)
- IAM actions: `transfer:DeleteCertificate`
- Idempotent

Request (`DeleteCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateId` | string | yes | length 22..22; pattern `^cert-([0-9a-f]{17})$` | The identifier of the certificate object that you are deleting. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteConnector`

- Deletes the connector that's specified in the provided `ConnectorId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteConnector`
- CLI: `aws transfer delete-connector`
- boto3: `delete_connector` (client `transfer`)
- IAM actions: `transfer:DeleteConnector`
- Idempotent

Request (`DeleteConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteHostKey`

- Deletes the host key that's specified in the `HostKeyId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteHostKey`
- CLI: `aws transfer delete-host-key`
- boto3: `delete_host_key` (client `transfer`)
- IAM actions: `transfer:DeleteHostKey`

Request (`DeleteHostKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that contains the host key that you are deleting. |
| `HostKeyId` | string | yes | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | The identifier of the host key that you are deleting. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteProfile`

- Deletes the profile that's specified in the `ProfileId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteProfile`
- CLI: `aws transfer delete-profile`
- boto3: `delete_profile` (client `transfer`)
- IAM actions: `transfer:DeleteProfile`
- Idempotent

Request (`DeleteProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | yes | length 19..19; pattern `^p-([0-9a-f]{17})$` | The identifier of the profile that you are deleting. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteServer`

- Deletes the file transfer protocol-enabled server that you specify.<br>No response returns from this operation.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteServer`
- CLI: `aws transfer delete-server`
- boto3: `delete_server` (client `transfer`)
- IAM actions: `transfer:DeleteServer`
- Idempotent

Request (`DeleteServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A unique system-assigned identifier for a server instance. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteSshPublicKey`

- Deletes a user's Secure Shell (SSH) public key.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteSshPublicKey`
- CLI: `aws transfer delete-ssh-public-key`
- boto3: `delete_ssh_public_key` (client `transfer`)
- IAM actions: `transfer:DeleteSshPublicKey`

Request (`DeleteSshPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a file transfer protocol-enabled server instance that has the user assigned to it. |
| `SshPublicKeyId` | string | yes | length 21..21; pattern `^key-[0-9a-f]{17}$` | A unique identifier used to reference your user's specific SSH key. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a user whose public key is being deleted. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteUser`

- Deletes the user belonging to a file transfer protocol-enabled server you specify.<br>No response returns from this operation.<br>Note:<br>When you delete a user from a server, the user's information is lost.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteUser`
- CLI: `aws transfer delete-user`
- boto3: `delete_user` (client `transfer`)
- IAM actions: `transfer:DeleteUser`
- Idempotent

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server instance that has the user assigned to it. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A unique string that identifies a user that is being deleted from a server. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteWebApp`

- Deletes the specified web app.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteWebApp`
- CLI: `aws transfer delete-web-app`
- boto3: `delete_web_app` (client `transfer`)
- IAM actions: `transfer:DeleteWebApp`
- Idempotent

Request (`DeleteWebAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the unique identifier for the web app that you are deleting. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteWebAppCustomization`

- Deletes the `WebAppCustomization` object that corresponds to the web app ID specified.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteWebAppCustomization`
- CLI: `aws transfer delete-web-app-customization`
- boto3: `delete_web_app_customization` (client `transfer`)
- IAM actions: `transfer:DeleteWebAppCustomization`
- Idempotent

Request (`DeleteWebAppCustomizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the unique identifier for the web app that contains the customizations that you are deleting. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteWorkflow`

- Deletes the specified workflow.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DeleteWorkflow`
- CLI: `aws transfer delete-workflow`
- boto3: `delete_workflow` (client `transfer`)
- IAM actions: `transfer:DeleteWorkflow`
- Idempotent

Request (`DeleteWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeAccess`

- Describes the access that is assigned to the specific file transfer protocol-enabled server, as identified by its `ServerId` property and its `ExternalId`.<br>The response from this call returns the properties of the access that is associated with the `ServerId` value that was specified.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeAccess`
- CLI: `aws transfer describe-access`
- boto3: `describe_access` (client `transfer`)
- IAM actions: `transfer:DescribeAccess`
- Read-only

Request (`DescribeAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has this access assigned. |
| `ExternalId` | string | yes | length 1..256; pattern `^S-1-[\d-]+$` | A unique identifier that is required to identify specific groups within your directory. The users of the group that you associate have access to your Amazon S3 or Amazon EFS resources over the enabled protocols using Transfer Family. If you know the group name, you can view the SID values by running the following command using Windows PowerShell.<br>`Get-ADGroup -Filter {samAccountName -like "YourGroupName*"} -Properties * \| Select SamAccountName,ObjectSid`<br>In that command, replace YourGroupName with the name of your Active Directory group.<br>The regular expression used to validate this parameter is a string of characters consisting of uppercase and lowercase alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |

Response (`DescribeAccessResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has this access assigned. |
| `Access` | [DescribedAccess](shapes-1.md#describedaccess) |  | The external identifier of the server that the access is attached to. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeAgreement`

- Describes the agreement that's identified by the `AgreementId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeAgreement`
- CLI: `aws transfer describe-agreement`
- boto3: `describe_agreement` (client `transfer`)
- IAM actions: `transfer:DescribeAgreement`
- Read-only

Request (`DescribeAgreementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgreementId` | string | yes | length 19..19; pattern `^a-([0-9a-f]{17})$` | A unique identifier for the agreement. This identifier is returned when you create an agreement. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The server identifier that's associated with the agreement. |

Response (`DescribeAgreementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Agreement` | [DescribedAgreement](shapes-1.md#describedagreement) |  | The details for the specified agreement, returned as a `DescribedAgreement` object. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeCertificate`

- Describes the certificate that's identified by the `CertificateId`.<br>Note:<br>Transfer Family automatically publishes a Amazon CloudWatch metric called `DaysUntilExpiry` for imported certificates. This metric tracks the number of days until the certificate expires based on the `InactiveDate`. The metric is available in the `AWS/Transfer` namespace and includes the `CertificateId` as a dimension.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeCertificate`
- CLI: `aws transfer describe-certificate`
- boto3: `describe_certificate` (client `transfer`)
- IAM actions: `transfer:DescribeCertificate`
- Read-only

Request (`DescribeCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateId` | string | yes | length 22..22; pattern `^cert-([0-9a-f]{17})$` | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |

Response (`DescribeCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [DescribedCertificate](shapes-1.md#describedcertificate) |  | The details for the specified certificate, returned as an object. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeConnector`

- Describes the connector that's identified by the `ConnectorId.`
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeConnector`
- CLI: `aws transfer describe-connector`
- boto3: `describe_connector` (client `transfer`)
- IAM actions: `transfer:DescribeConnector`
- Read-only

Request (`DescribeConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |

Response (`DescribeConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connector` | [DescribedConnector](shapes-1.md#describedconnector) |  | The structure that contains the details of the connector. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeExecution`

- You can use `DescribeExecution` to check the details of the execution of the specified workflow.<br>Note:<br>This API call only returns details for in-progress workflows.<br>If you provide an ID for an execution that is not in progress, or if the execution doesn't match the specified workflow ID, you receive a `ResourceNotFound` exception.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeExecution`
- CLI: `aws transfer describe-execution`
- boto3: `describe_execution` (client `transfer`)
- IAM actions: `transfer:DescribeExecution`
- Read-only

Request (`DescribeExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | A unique identifier for the execution of a workflow. |
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |

Response (`DescribeExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkflowId` | string | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `Execution` | [DescribedExecution](shapes-2.md#describedexecution) |  | The structure that contains the details of the workflow' execution. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeHostKey`

- Returns the details of the host key that's specified by the `HostKeyId` and `ServerId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeHostKey`
- CLI: `aws transfer describe-host-key`
- boto3: `describe_host_key` (client `transfer`)
- IAM actions: `transfer:DescribeHostKey`
- Read-only

Request (`DescribeHostKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that contains the host key that you want described. |
| `HostKeyId` | string | yes | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | The identifier of the host key that you want described. |

Response (`DescribeHostKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HostKey` | [DescribedHostKey](shapes-1.md#describedhostkey) |  | Returns the details for the specified host key. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeProfile`

- Returns the details of the profile that's specified by the `ProfileId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeProfile`
- CLI: `aws transfer describe-profile`
- boto3: `describe_profile` (client `transfer`)
- IAM actions: `transfer:DescribeProfile`
- Read-only

Request (`DescribeProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileId` | string | yes | length 19..19; pattern `^p-([0-9a-f]{17})$` | The identifier of the profile that you want described. |

Response (`DescribeProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Profile` | [DescribedProfile](shapes-1.md#describedprofile) |  | The details of the specified profile, returned as an object. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeSecurityPolicy`

- Describes the security policy that is attached to your server or SFTP connector. The response contains a description of the security policy's properties. For more information about security policies, see [Working with security policies for servers](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html) or [Working with security policies for SFTP connectors](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies-connectors.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeSecurityPolicy`
- CLI: `aws transfer describe-security-policy`
- boto3: `describe_security_policy` (client `transfer`)
- IAM actions: `transfer:DescribeSecurityPolicy`
- Read-only

Request (`DescribeSecurityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityPolicyName` | string | yes | length 0..100; pattern `^Transfer[A-Za-z0-9]*SecurityPolicy-[A-Za-z0-9-]+$` | Specify the text name of the security policy for which you want the details. |

Response (`DescribeSecurityPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityPolicy` | [DescribedSecurityPolicy](shapes-1.md#describedsecuritypolicy) |  | An array containing the properties of the security policy. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeServer`

- Describes a file transfer protocol-enabled server that you specify by passing the `ServerId` parameter.<br>The response contains a description of a server's properties. When you set `EndpointType` to VPC, the response will contain the `EndpointDetails`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeServer`
- CLI: `aws transfer describe-server`
- boto3: `describe_server` (client `transfer`)
- IAM actions: `transfer:DescribeServer`
- Read-only

Request (`DescribeServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server. |

Response (`DescribeServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Server` | [DescribedServer](shapes-1.md#describedserver) |  | An array containing the properties of a server with the `ServerID` you specified. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeUser`

- Describes the user assigned to the specific file transfer protocol-enabled server, as identified by its `ServerId` property.<br>The response from this call returns the properties of the user associated with the `ServerId` value that was specified.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeUser`
- CLI: `aws transfer describe-user`
- boto3: `describe_user` (client `transfer`)
- IAM actions: `transfer:DescribeUser`
- Read-only

Request (`DescribeUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has this user assigned. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | The name of the user assigned to one or more servers. User names are part of the sign-in credentials to use the Transfer Family service and perform file transfer tasks. |

Response (`DescribeUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has this user assigned. |
| `User` | [DescribedUser](shapes-1.md#describeduser) |  | An array containing the properties of the Transfer Family user for the `ServerID` value that you specified. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DescribeWebApp`

- Describes the web app that's identified by `WebAppId`. The response includes endpoint configuration details such as whether the web app is publicly accessible or VPC hosted.<br>For more information about using VPC endpoints with Transfer Family, see [Create a Transfer Family web app in a VPC](https://docs.aws.amazon.com/transfer/latest/userguide/create-webapp-in-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeWebApp`
- CLI: `aws transfer describe-web-app`
- boto3: `describe_web_app` (client `transfer`)
- IAM actions: `transfer:DescribeWebApp`
- Read-only

Request (`DescribeWebAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the unique identifier for the web app. |

Response (`DescribeWebAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebApp` | [DescribedWebApp](shapes-1.md#describedwebapp) |  | Returns a structure that contains the details of the web app. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeWebAppCustomization`

- Describes the web app customization object that's identified by `WebAppId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeWebAppCustomization`
- CLI: `aws transfer describe-web-app-customization`
- boto3: `describe_web_app_customization` (client `transfer`)
- IAM actions: `transfer:DescribeWebAppCustomization`
- Read-only

Request (`DescribeWebAppCustomizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAppId` | string | yes | length 24..24; pattern `^webapp-[0-9a-f]{17}$` | Provide the unique identifier for the web app. |

Response (`DescribeWebAppCustomizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebAppCustomization` | [DescribedWebAppCustomization](shapes-1.md#describedwebappcustomization) |  | Returns a structure that contains the details of the web app customizations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeWorkflow`

- Describes the specified workflow.
- HTTP: `POST /` with `X-Amz-Target: TransferService.DescribeWorkflow`
- CLI: `aws transfer describe-workflow`
- boto3: `describe_workflow` (client `transfer`)
- IAM actions: `transfer:DescribeWorkflow`
- Read-only

Request (`DescribeWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |

Response (`DescribeWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workflow` | [DescribedWorkflow](shapes-2.md#describedworkflow) |  | The structure that contains the details of the workflow. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ImportCertificate`

- Imports the signing and encryption certificates that you need to create local (AS2) profiles and partner profiles.<br>You can import both the certificate and its chain in the `Certificate` parameter.<br>After importing a certificate, Transfer Family automatically creates a Amazon CloudWatch metric called `DaysUntilExpiry` that tracks the number of days until the certificate expires. The metric is based on the `InactiveDate` parameter and is published daily in the `AWS/Transfer` namespace.<br>Important:<br>It can take up to a full day after importing a certificate for Transfer Family to emit the `DaysUntilExpiry` metric to your account.<br>Note:<br>If you use the `Certificate` parameter to upload both the certificate and its chain, don't use the `CertificateChain` parameter.<br>CloudWatch monitoring<br>The `DaysUntilExpiry` metric includes the following specifications:<br>- Units: Count (days)<br>- Dimensions: `CertificateId` (always present), `Description` (if provided during certificate import)<br>- Statistics: Minimum, Maximum, Average<br>- Frequency: Published daily
- HTTP: `POST /` with `X-Amz-Target: TransferService.ImportCertificate`
- CLI: `aws transfer import-certificate`
- boto3: `import_certificate` (client `transfer`)
- IAM actions: `transfer:ImportCertificate`, `transfer:TagResource`

Request (`ImportCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Usage` | [CertificateUsageType](shapes-1.md#certificateusagetype) | yes |  | Specifies how this certificate is used. It can be used in the following ways:<br>- `SIGNING`: For signing AS2 messages<br>- `ENCRYPTION`: For encrypting AS2 messages<br>- `TLS`: For securing AS2 communications sent over HTTPS |
| `Certificate` | string | yes | length 1..16384; pattern `^[\t\n\r\u0020-\u00FF]+$`; sensitive | - For the CLI, provide a file path for a certificate in URI format. For example, `--certificate file://encryption-cert.pem`. Alternatively, you can provide the raw content.<br>- For the SDK, specify the raw content of a certificate file. For example, `` --certificate "`cat encryption-cert.pem`" ``.<br>Note:<br>You can provide both the certificate and its chain in this parameter, without needing to use the `CertificateChain` parameter. If you use this parameter for both the certificate and its chain, do not use the `CertificateChain` parameter. |
| `CertificateChain` | string | no | length 1..2097152; pattern `^[\t\n\r\u0020-\u00FF]+$`; sensitive | An optional list of certificates that make up the chain for the certificate that's being imported. |
| `PrivateKey` | string | no | length 1..16384; pattern `^[\t\n\r\u0020-\u00FF]+$`; sensitive | - For the CLI, provide a file path for a private key in URI format. For example, `--private-key file://encryption-key.pem`. Alternatively, you can provide the raw content of the private key file.<br>- For the SDK, specify the raw content of a private key file. For example, `` --private-key "`cat encryption-key.pem`" `` |
| `ActiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes active. If you do not specify a value, `ActiveDate` takes the same value as `NotBeforeDate`, which is specified by the CA. |
| `InactiveDate` | timestamp | no |  | An optional date that specifies when the certificate becomes inactive. If you do not specify a value, `InactiveDate` takes the same value as `NotAfterDate`, which is specified by the CA. |
| `Description` | string | no | length 1..200; pattern `^[\u0021-\u007E]+$` | A short description that helps identify the certificate. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for certificates. |

Response (`ImportCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateId` | string | length 22..22; pattern `^cert-([0-9a-f]{17})$` | An array of identifiers for the imported certificates. You use this identifier for working with profiles and partner profiles. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ImportHostKey`

- Adds a host key to the server that's specified by the `ServerId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ImportHostKey`
- CLI: `aws transfer import-host-key`
- boto3: `import_host_key` (client `transfer`)
- IAM actions: `transfer:ImportHostKey`, `transfer:TagResource`

Request (`ImportHostKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that contains the host key that you are importing. |
| `HostKeyBody` | string | yes | length 0..4096; sensitive | The private key portion of an SSH key pair.<br>Transfer Family accepts RSA, ECDSA, and ED25519 keys. |
| `Description` | string | no | length 0..200; pattern `^[\p{Print}]*$` | The text description that identifies this host key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for host keys. |
| `StorageType` | [HostKeyStorageType](shapes-1.md#hostkeystoragetype) | no |  | Specifies whether the host key is stored by Transfer Family (`SERVICE_MANAGED`) or in Secrets Manager (`SECRETS_MANAGER`). When you specify `SECRETS_MANAGER`, Transfer Family stores the private host key material in an Secrets Manager secret. |
| `KmsKey` | string | no | length 20..1600; pattern `^arn:\S+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the Secrets Manager secret that stores the host key. If you specify a customer managed key, its key policy must allow the `AWSServiceRoleForTransfer` service-linked role to decrypt the secret. If you don't specify a value, Transfer Family uses the Amazon Web Services managed key for Secrets Manager. |

Response (`ImportHostKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | Returns the server identifier that contains the imported key. |
| `HostKeyId` | string | length 25..25; pattern `^hostkey-[0-9a-f]{17}$` | Returns the host key identifier for the imported key. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ImportSshPublicKey`

- Adds a Secure Shell (SSH) public key to a Transfer Family user identified by a `UserName` value assigned to the specific file transfer protocol-enabled server, identified by `ServerId`.<br>The response returns the `UserName` value, the `ServerId` value, and the name of the `SshPublicKeyId`.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ImportSshPublicKey`
- CLI: `aws transfer import-ssh-public-key`
- boto3: `import_ssh_public_key` (client `transfer`)
- IAM actions: `transfer:ImportSshPublicKey`

Request (`ImportSshPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server. |
| `SshPublicKeyBody` | string | yes | length 0..2048; pattern `^\s*(ssh\|ecdsa)-[a-z0-9-]+[ \t]+(([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{1,3})?(={0,3})?)(\s*\|[ \t]+[\S \t]*\s*)$` | The public key portion of an SSH key pair.<br>Transfer Family accepts RSA, ECDSA, and ED25519 keys. |
| `UserName` | string | yes | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | The name of the Transfer Family user that is assigned to one or more servers. |

Response (`ImportSshPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server. |
| `SshPublicKeyId` | string | length 21..21; pattern `^key-[0-9a-f]{17}$` | The name given to a public key by the system that was imported. |
| `UserName` | string | length 3..100; pattern `^[\w][\w@.-]{2,99}$` | A user name assigned to the `ServerID` value that you specified. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAccesses`

- Lists the details for all the accesses you have on your server.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListAccesses`
- CLI: `aws transfer list-accesses`
- boto3: `list_accesses` (client `transfer`)
- IAM actions: `transfer:ListAccesses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Accesses`, pageSize `MaxResults`
- Read-only

Request (`ListAccessesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When you can get additional results from the `ListAccesses` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional accesses. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has users assigned to it. |

Response (`ListAccessesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | When you can get additional results from the `ListAccesses` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional accesses. |
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has users assigned to it. |
| `Accesses` | list<[ListedAccess](shapes-1.md#listedaccess)> |  | Returns the accesses and their properties for the `ServerId` value that you specify. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListAgreements`

- Returns a list of the agreements for the server that's identified by the `ServerId` that you supply. If you want to limit the results to a certain number, supply a value for the `MaxResults` parameter. If you ran the command previously and received a value for `NextToken`, you can supply that value to continue listing agreements from where you left off.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListAgreements`
- CLI: `aws transfer list-agreements`
- boto3: `list_agreements` (client `transfer`)
- IAM actions: `transfer:ListAgreements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Agreements`, pageSize `MaxResults`
- Read-only

Request (`ListAgreementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When you can get additional results from the `ListAgreements` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional agreements. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server for which you want a list of agreements. |

Response (`ListAgreementsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Returns a token that you can use to call `ListAgreements` again and receive additional results, if there are any. |
| `Agreements` | list<[ListedAgreement](shapes-1.md#listedagreement)> |  | Returns an array, where each item contains the details of an agreement. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListCertificates`

- Returns a list of the current certificates that have been imported into Transfer Family. If you want to limit the results to a certain number, supply a value for the `MaxResults` parameter. If you ran the command previously and received a value for the `NextToken` parameter, you can supply that value to continue listing certificates from where you left off.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListCertificates`
- CLI: `aws transfer list-certificates`
- boto3: `list_certificates` (client `transfer`)
- IAM actions: `transfer:ListCertificates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Certificates`, pageSize `MaxResults`
- Read-only

Request (`ListCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When you can get additional results from the `ListCertificates` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional certificates. |

Response (`ListCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Returns the next token, which you can use to list the next certificate. |
| `Certificates` | list<[ListedCertificate](shapes-1.md#listedcertificate)> |  | Returns an array of the certificates that are specified in the `ListCertificates` call. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListConnectors`

- Lists the connectors for the specified Region.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListConnectors`
- CLI: `aws transfer list-connectors`
- boto3: `list_connectors` (client `transfer`)
- IAM actions: `transfer:ListConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Connectors`, pageSize `MaxResults`
- Read-only

Request (`ListConnectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When you can get additional results from the `ListConnectors` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional connectors. |

Response (`ListConnectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Returns a token that you can use to call `ListConnectors` again and receive additional results, if there are any. |
| `Connectors` | list<[ListedConnector](shapes-1.md#listedconnector)> |  | Returns an array, where each item contains the details of a connector. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListExecutions`

- Lists all in-progress executions for the specified workflow.<br>Note:<br>If the specified workflow ID cannot be found, `ListExecutions` returns a `ResourceNotFound` exception.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListExecutions`
- CLI: `aws transfer list-executions`
- boto3: `list_executions` (client `transfer`)
- IAM actions: `transfer:ListExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Executions`, pageSize `MaxResults`
- Read-only

Request (`ListExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | `ListExecutions` returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional executions.<br>This is useful for pagination, for instance. If you have 100 executions for a workflow, you might only want to list first 10. If so, call the API by specifying the `max-results`:<br>`aws transfer list-executions --workflow-id w-1234567890abcdef0 --max-results 10`<br>This returns details for the first 10 executions, as well as the pointer (`NextToken`) to the eleventh execution. You can now call the API again, supplying the `NextToken` value you received:<br>`aws transfer list-executions --workflow-id w-1234567890abcdef0 --max-results 10 --next-token "${somePointerReturnedFromPreviousListResult}"`<br>This call returns the next 10 executions, the 11th through the 20th. You can then repeat the call until the details for all 100 executions have been returned. |
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |

Response (`ListExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | `ListExecutions` returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional executions. |
| `WorkflowId` | string | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `Executions` | list<[ListedExecution](shapes-1.md#listedexecution)> |  | Returns the details for each execution, in a `ListedExecution` array. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListFileTransferResults`

- Returns real-time updates and detailed information on the status of each individual file being transferred in a specific file transfer operation. You specify the file transfer by providing its `ConnectorId` and its `TransferId`.<br>Note:<br>File transfer results are available up to 7 days after an operation has been requested.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListFileTransferResults`
- CLI: `aws transfer list-file-transfer-results`
- boto3: `list_file_transfer_results` (client `transfer`)
- IAM actions: `transfer:ListFileTransferResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FileTransferResults`, pageSize `MaxResults`

Request (`ListFileTransferResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | A unique identifier for a connector. This value should match the value supplied to the corresponding `StartFileTransfer` call. |
| `TransferId` | string | yes | length 1..512; pattern `^[0-9a-zA-Z./-]+$` | A unique identifier for a file transfer. This value should match the value supplied to the corresponding `StartFileTransfer` call. |
| `NextToken` | string | no | length 1..6144 | If there are more file details than returned in this call, use this value for a subsequent call to `ListFileTransferResults` to retrieve them. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of files to return in a single page. Note that currently you can specify a maximum of 10 file paths in a single [StartFileTransfer](https://docs.aws.amazon.com/transfer/latest/APIReference/API_StartFileTransfer.html) operation. Thus, the maximum number of file transfer results that can be returned in a single page is 10. |

Response (`ListFileTransferResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FileTransferResults` | list<[ConnectorFileTransferResult](shapes-1.md#connectorfiletransferresult)> | length 0..1000 | Returns the details for the files transferred in the transfer identified by the `TransferId` and `ConnectorId` specified.<br>- `FilePath`: the filename and path to where the file was sent to or retrieved from.<br>- `StatusCode`: current status for the transfer. The status returned is one of the following values:`QUEUED`, `IN_PROGRESS`, `COMPLETED`, or `FAILED`<br>- `FailureCode`: for transfers that fail, this parameter contains a code indicating the reason. For example, `RETRIEVE_FILE_NOT_FOUND`<br>- `FailureMessage`: for transfers that fail, this parameter describes the reason for the failure. |
| `NextToken` | string | length 1..6144 | Returns a token that you can use to call `ListFileTransferResults` again and receive additional results, if there are any (against the same `TransferId`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListHostKeys`

- Returns a list of host keys for the server that's specified by the `ServerId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListHostKeys`
- CLI: `aws transfer list-host-keys`
- boto3: `list_host_keys` (client `transfer`)
- IAM actions: `transfer:ListHostKeys`
- Read-only

Request (`ListHostKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When there are additional results that were not returned, a `NextToken` parameter is returned. You can use that value for a subsequent call to `ListHostKeys` to continue listing results. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | The identifier of the server that contains the host keys that you want to view. |

Response (`ListHostKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Returns a token that you can use to call `ListHostKeys` again and receive additional results, if there are any. |
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | Returns the server identifier that contains the listed host keys. |
| `HostKeys` | list<[ListedHostKey](shapes-1.md#listedhostkey)> |  | Returns an array, where each item contains the details of a host key. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListProfiles`

- Returns a list of the profiles for your system. If you want to limit the results to a certain number, supply a value for the `MaxResults` parameter. If you ran the command previously and received a value for `NextToken`, you can supply that value to continue listing profiles from where you left off.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListProfiles`
- CLI: `aws transfer list-profiles`
- boto3: `list_profiles` (client `transfer`)
- IAM actions: `transfer:ListProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Profiles`, pageSize `MaxResults`
- Read-only

Request (`ListProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | When there are additional results that were not returned, a `NextToken` parameter is returned. You can use that value for a subsequent call to `ListProfiles` to continue listing results. |
| `ProfileType` | [ProfileType](shapes-1.md#profiletype) | no |  | Indicates whether to list only `LOCAL` type profiles or only `PARTNER` type profiles. If not supplied in the request, the command lists all types of profiles. |

Response (`ListProfilesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Returns a token that you can use to call `ListProfiles` again and receive additional results, if there are any. |
| `Profiles` | list<[ListedProfile](shapes-1.md#listedprofile)> |  | Returns an array, where each item contains the details of a profile. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListSecurityPolicies`

- Lists the security policies that are attached to your servers and SFTP connectors. For more information about security policies, see [Working with security policies for servers](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html) or [Working with security policies for SFTP connectors](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies-connectors.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListSecurityPolicies`
- CLI: `aws transfer list-security-policies`
- boto3: `list_security_policies` (client `transfer`)
- IAM actions: `transfer:ListSecurityPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityPolicyNames`, pageSize `MaxResults`
- Read-only

Request (`ListSecurityPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Specifies the number of security policies to return as a response to the `ListSecurityPolicies` query. |
| `NextToken` | string | no | length 1..6144 | When additional results are obtained from the `ListSecurityPolicies` command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional security policies. |

Response (`ListSecurityPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | When you can get additional results from the `ListSecurityPolicies` operation, a `NextToken` parameter is returned in the output. In a following command, you can pass in the `NextToken` parameter to continue listing security policies. |
| `SecurityPolicyNames` | list<string> |  | An array of security policies that were listed. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListServers`

- Lists the file transfer protocol-enabled servers that are associated with your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListServers`
- CLI: `aws transfer list-servers`
- boto3: `list_servers` (client `transfer`)
- IAM actions: `transfer:ListServers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Servers`, pageSize `MaxResults`
- Read-only

Request (`ListServersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Specifies the number of servers to return as a response to the `ListServers` query. |
| `NextToken` | string | no | length 1..6144 | When additional results are obtained from the `ListServers` command, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional servers. |

Response (`ListServersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | When you can get additional results from the `ListServers` operation, a `NextToken` parameter is returned in the output. In a following command, you can pass in the `NextToken` parameter to continue listing additional servers. |
| `Servers` | list<[ListedServer](shapes-1.md#listedserver)> |  | An array of servers that were listed. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListTagsForResource`

- Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. The resource can be a user, server, or role.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListTagsForResource`
- CLI: `aws transfer list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `transfer`)
- IAM actions: `transfer:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Requests the tags associated with a particular Amazon Resource Name (ARN). An ARN is an identifier for a specific Amazon Web Services resource, such as a server, user, or role. |
| `MaxResults` | integer | no | range 1..1000 | Specifies the number of tags to return as a response to the `ListTagsForResource` request. |
| `NextToken` | string | no | length 1..6144 | When you request additional results from the `ListTagsForResource` operation, a `NextToken` parameter is returned in the input. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..1600; pattern `^arn:\S+$` | The ARN you specified to list the tags of. |
| `NextToken` | string | length 1..6144 | When you can get additional results from the `ListTagsForResource` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 1..50 | Key-value pairs that are assigned to a resource, usually for the purpose of grouping and searching for items. Tags are metadata that you define. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListUsers`

- Lists the users for a file transfer protocol-enabled server that you specify by passing the `ServerId` parameter.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListUsers`
- CLI: `aws transfer list-users`
- boto3: `list_users` (client `transfer`)
- IAM actions: `transfer:ListUsers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Users`, pageSize `MaxResults`
- Read-only

Request (`ListUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | Specifies the number of users to return as a response to the `ListUsers` request. |
| `NextToken` | string | no | length 1..6144 | If there are additional results from the `ListUsers` call, a `NextToken` parameter is returned in the output. You can then pass the `NextToken` to a subsequent `ListUsers` command, to continue listing additional users. |
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that has users assigned to it. |

Response (`ListUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | When you can get additional results from the `ListUsers` call, a `NextToken` parameter is returned in the output. You can then pass in a subsequent command to the `NextToken` parameter to continue listing additional users. |
| `ServerId` | string | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that the users are assigned to. |
| `Users` | list<[ListedUser](shapes-1.md#listeduser)> |  | Returns the Transfer Family users and their properties for the `ServerId` value that you specify. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `ListWebApps`

- Lists all web apps associated with your Amazon Web Services account for your current region. The response includes the endpoint type for each web app, showing whether it is publicly accessible or VPC hosted.<br>For more information about using VPC endpoints with Transfer Family, see [Create a Transfer Family web app in a VPC](https://docs.aws.amazon.com/transfer/latest/userguide/create-webapp-in-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListWebApps`
- CLI: `aws transfer list-web-apps`
- boto3: `list_web_apps` (client `transfer`)
- IAM actions: `transfer:ListWebApps`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WebApps`, pageSize `MaxResults`
- Read-only

Request (`ListWebAppsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | Returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional web apps. |

Response (`ListWebAppsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | Provide this value for the `NextToken` parameter in a subsequent command to continue listing additional web apps. |
| `WebApps` | list<[ListedWebApp](shapes-1.md#listedwebapp)> |  | Returns, for each listed web app, a structure that contains details for the web app. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListWorkflows`

- Lists all workflows associated with your Amazon Web Services account for your current region.
- HTTP: `POST /` with `X-Amz-Target: TransferService.ListWorkflows`
- CLI: `aws transfer list-workflows`
- boto3: `list_workflows` (client `transfer`)
- IAM actions: `transfer:ListWorkflows`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Workflows`, pageSize `MaxResults`
- Read-only

Request (`ListWorkflowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of items to return. |
| `NextToken` | string | no | length 1..6144 | `ListWorkflows` returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional workflows. |

Response (`ListWorkflowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 1..6144 | `ListWorkflows` returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional workflows. |
| `Workflows` | list<[ListedWorkflow](shapes-1.md#listedworkflow)> |  | Returns the `Arn`, `WorkflowId`, and `Description` for each workflow. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `SendWorkflowStepState`

- Sends a callback for asynchronous custom steps.<br>The `ExecutionId`, `WorkflowId`, and `Token` are passed to the target resource during execution of a custom step of a workflow. You must include those with their callback as well as providing a status.
- HTTP: `POST /` with `X-Amz-Target: TransferService.SendWorkflowStepState`
- CLI: `aws transfer send-workflow-step-state`
- boto3: `send_workflow_step_state` (client `transfer`)
- IAM actions: `transfer:SendWorkflowStepState`

Request (`SendWorkflowStepStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkflowId` | string | yes | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `ExecutionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | A unique identifier for the execution of a workflow. |
| `Token` | string | yes | length 1..64; pattern `^\w+$` | Used to distinguish between multiple callbacks for multiple Lambda steps within the same execution. |
| `Status` | [CustomStepStatus](shapes-1.md#customstepstatus) | yes |  | Indicates whether the specified step succeeded or failed. |

Response (`SendWorkflowStepStateResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartDirectoryListing`

- Retrieves a list of the contents of a directory from a remote SFTP server. You specify the connector ID, the output path, and the remote directory path. You can also specify the optional `MaxItems` value to control the maximum number of items that are listed from the remote directory. This API returns a list of all files and directories in the remote directory (up to the maximum value), but does not return files or folders in sub-directories. That is, it only returns a list of files and directories one-level deep.<br>After you receive the listing file, you can provide the files that you want to transfer to the `RetrieveFilePaths` parameter of the `StartFileTransfer` API call.<br>The naming convention for the output file is `connector-ID-listing-ID.json`. The output file contains the following information:<br>- `filePath`: the complete path of a remote file, relative to the directory of the listing request for your SFTP connector on the remote server.<br>- `modifiedTimestamp`: the last time the file was modified, in UTC time format. This field is optional. If the remote file attributes don't contain a timestamp, it is omitted from the file listing.<br>- `size`: the size of the file, in bytes. This field is optional. If the remote file attributes don't contain a file size, it is omitted from the file listing.<br>- `path`: the complete path of a remote directory, relative to the directory of the listing request for your SFTP connector on the remote server.<br>- `truncated`: a flag indicating whether the list output contains all of the items contained in the remote directory or not. If your `Truncated` output value is true, you can increase the value provided in the optional `max-items` input attribute to be able to list more items (up to the maximum allowed list size of 200,000 items).
- HTTP: `POST /` with `X-Amz-Target: TransferService.StartDirectoryListing`
- CLI: `aws transfer start-directory-listing`
- boto3: `start_directory_listing` (client `transfer`)
- IAM actions: `transfer:StartDirectoryListing`

Request (`StartDirectoryListingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `RemoteDirectoryPath` | string | yes | length 1..1024; pattern `^(.)+$` | Specifies the directory on the remote SFTP server for which you want to list its contents. |
| `MaxItems` | integer | no | range 1.. | An optional parameter where you can specify the maximum number of file/directory names to retrieve. The default value is 1,000. |
| `OutputDirectoryPath` | string | yes | length 1..1024; pattern `^(.)+$` | Specifies the path (bucket and prefix) in Amazon S3 storage to store the results of the directory listing. |

Response (`StartDirectoryListingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ListingId` | string | length 1..512; pattern `^[0-9a-zA-Z./-]+$` | Returns a unique identifier for the directory listing call. |
| `OutputFileName` | string | length 26..537; pattern `^c-([0-9a-f]{17})-[0-9a-zA-Z./-]+.json$` | Returns the file name where the results are stored. This is a combination of the connector ID and the listing ID: `<connector-id>-<listing-id>.json`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartFileTransfer`

- Begins a file transfer between local Amazon Web Services storage and a remote AS2 or SFTP server.<br>- For an AS2 connector, you specify the `ConnectorId` and one or more `SendFilePaths` to identify the files you want to transfer.<br>- For an SFTP connector, the file transfer can be either outbound or inbound. In both cases, you specify the `ConnectorId`. Depending on the direction of the transfer, you also specify the following items:<br>- If you are transferring file from a partner's SFTP server to Amazon Web Services storage, you specify one or more `RetrieveFilePaths` to identify the files you want to transfer, and a `LocalDirectoryPath` to specify the destination folder.<br>- If you are transferring file to a partner's SFTP server from Amazon Web Services storage, you specify one or more `SendFilePaths` to identify the files you want to transfer, and a `RemoteDirectoryPath` to specify the destination folder.
- HTTP: `POST /` with `X-Amz-Target: TransferService.StartFileTransfer`
- CLI: `aws transfer start-file-transfer`
- boto3: `start_file_transfer` (client `transfer`)
- IAM actions: `transfer:StartFileTransfer`

Request (`StartFileTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `SendFilePaths` | list<string> | no | length 1..10 | One or more source paths for the Amazon S3 storage. Each string represents a source file path for one outbound file transfer. For example, `amzn-s3-demo-bucket/myfile.txt`.<br>Note:<br>Replace `amzn-s3-demo-bucket` with one of your actual buckets. |
| `RetrieveFilePaths` | list<string> | no | length 1..10 | One or more source paths for the partner's SFTP server. Each string represents a source file path for one inbound file transfer. |
| `LocalDirectoryPath` | string | no | length 1..1024; pattern `^(.)+$` | For an inbound transfer, the `LocaDirectoryPath` specifies the destination for one or more files that are transferred from the partner's SFTP server. |
| `RemoteDirectoryPath` | string | no | length 1..1024; pattern `^(.)+$` | For an outbound transfer, the `RemoteDirectoryPath` specifies the destination for one or more files that are transferred to the partner's SFTP server. If you don't specify a `RemoteDirectoryPath`, the destination for transferred files is the SFTP user's home directory. |
| `CustomHttpHeaders` | list<[CustomHttpHeader](shapes-1.md#customhttpheader)> | no |  | An array of key-value pairs that represent custom HTTP headers to include in AS2 messages. These headers are added to the AS2 message when sending files to your trading partner. |

Response (`StartFileTransferResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransferId` | string | length 1..512; pattern `^[0-9a-zA-Z./-]+$` | Returns the unique identifier for the file transfer. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartRemoteDelete`

- Deletes a file or directory on the remote SFTP server.
- HTTP: `POST /` with `X-Amz-Target: TransferService.StartRemoteDelete`
- CLI: `aws transfer start-remote-delete`
- boto3: `start_remote_delete` (client `transfer`)
- IAM actions: `transfer:StartRemoteDelete`

Request (`StartRemoteDeleteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `DeletePath` | string | yes | length 1..1024; pattern `^(.)+$` | The absolute path of the file or directory to delete. You can only specify one path per call to this operation. |

Response (`StartRemoteDeleteResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeleteId` | string | length 1..512; pattern `^[0-9a-zA-Z./-]+$` | Returns a unique identifier for the delete operation. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartRemoteMove`

- Moves or renames a file or directory on the remote SFTP server.
- HTTP: `POST /` with `X-Amz-Target: TransferService.StartRemoteMove`
- CLI: `aws transfer start-remote-move`
- boto3: `start_remote_move` (client `transfer`)
- IAM actions: `transfer:StartRemoteMove`

Request (`StartRemoteMoveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |
| `SourcePath` | string | yes | length 1..1024; pattern `^(.)+$` | The absolute path of the file or directory to move or rename. You can only specify one path per call to this operation. |
| `TargetPath` | string | yes | length 1..1024; pattern `^(.)+$` | The absolute path for the target of the move/rename operation. |

Response (`StartRemoteMoveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MoveId` | string | length 1..512; pattern `^[0-9a-zA-Z./-]+$` | Returns a unique identifier for the move/rename operation. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartServer`

- Changes the state of a file transfer protocol-enabled server from `OFFLINE` to `ONLINE`. It has no impact on a server that is already `ONLINE`. An `ONLINE` server can accept and process file transfer jobs.<br>The state of `STARTING` indicates that the server is in an intermediate state, either not fully able to respond, or not fully online. The values of `START_FAILED` can indicate an error condition.<br>No response is returned from this call.
- HTTP: `POST /` with `X-Amz-Target: TransferService.StartServer`
- CLI: `aws transfer start-server`
- boto3: `start_server` (client `transfer`)
- IAM actions: `transfer:StartServer`

Request (`StartServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that you start. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StopServer`

- Changes the state of a file transfer protocol-enabled server from `ONLINE` to `OFFLINE`. An `OFFLINE` server cannot accept and process file transfer jobs. Information tied to your server, such as server and user properties, are not affected by stopping your server.<br>Note:<br>Stopping the server does not reduce or impact your file transfer protocol endpoint billing; you must delete the server to stop being billed.<br>The state of `STOPPING` indicates that the server is in an intermediate state, either not fully able to respond, or not fully offline. The values of `STOP_FAILED` can indicate an error condition.<br>No response is returned from this call.
- HTTP: `POST /` with `X-Amz-Target: TransferService.StopServer`
- CLI: `aws transfer stop-server`
- boto3: `stop_server` (client `transfer`)
- IAM actions: `transfer:StopServer`

Request (`StopServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerId` | string | yes | length 19..19; pattern `^s-([0-9a-f]{17})$` | A system-assigned unique identifier for a server that you stopped. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). Resources are users, servers, roles, and other entities.<br>There is no response returned from this call.
- HTTP: `POST /` with `X-Amz-Target: TransferService.TagResource`
- CLI: `aws transfer tag-resource`
- boto3: `tag_resource` (client `transfer`)
- IAM actions: `transfer:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | An Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a server, user, or role. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..50 | Key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can attach this metadata to resources (servers, users, workflows, and so on) for any purpose. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `TestConnection`

- Tests whether your SFTP connector is set up successfully. We highly recommend that you call this operation to test your ability to transfer files between local Amazon Web Services storage and a trading partner's SFTP server.
- HTTP: `POST /` with `X-Amz-Target: TransferService.TestConnection`
- CLI: `aws transfer test-connection`
- boto3: `test_connection` (client `transfer`)
- IAM actions: `transfer:TestConnection`

Request (`TestConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorId` | string | yes | length 19..19; pattern `^c-([0-9a-f]{17})$` | The unique identifier for the connector. |

Response (`TestConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectorId` | string | length 19..19; pattern `^c-([0-9a-f]{17})$` | Returns the identifier of the connector object that you are testing. |
| `Status` | string |  | Returns `OK` for successful test, or `ERROR` if the test fails. |
| `StatusMessage` | string |  | Returns `Connection succeeded` if the test is successful. Or, returns a descriptive error message if the test fails. The following list provides troubleshooting details, depending on the error message that you receive.<br>- Verify that your secret name aligns with the one in Transfer Role permissions.<br>- Verify the server URL in the connector configuration , and verify that the login credentials work successfully outside of the connector.<br>- Verify that the secret exists and is formatted correctly.<br>- Verify that the trusted host key in the connector configuration matches the `ssh-keyscan` output. |
| `SftpConnectionDetails` | [SftpConnectorConnectionDetails](shapes-1.md#sftpconnectorconnectiondetails) |  | Structure that contains the SFTP connector host key. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/transfer/2018-11-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ListExecutionsRequest.NextToken` says two example commands: `aws transfer list-executions --max-results 10` and the same command followed by `--next-token` and the unquoted token `$somePointerReturnedFromPreviousListResult`; both example commands omit `--workflow-id`, which `aws transfer list-executions` requires (`WorkflowId` is a required member of `ListExecutionsRequest`), and the second passes the pagination token `$somePointerReturnedFromPreviousListResult` unquoted; the table shows both commands with `--workflow-id w-1234567890abcdef0` (a placeholder in the `w-` plus 17 characters format of workflow IDs) and the token quoted as `"${somePointerReturnedFromPreviousListResult}"` so that the shell does not split or expand it (the quoting is an addition for safety and is not in the official docs). The AWS CLI command reference (transfer, list-executions) (https://docs.aws.amazon.com/cli/latest/reference/transfer/list-executions.html, retrieved 2026-12-19) states "`--workflow-id` (string) [required]". The table shows the corrected text "`ListExecutions` returns the `NextToken` parameter in the output. You can then pass the `NextToken` parameter in a subsequent command to continue listing additional executions.<br>This is useful for pagination, for instance. If you have 100 executions for a workflow, you might only want to list first 10. If so, call the API by specifying the `max-results`:<br>`aws transfer list-executions --workflow-id w-1234567890abcdef0 --max-results 10`<br>This returns details for the first 10 executions, as well as the pointer (`NextToken`) to the eleventh execution. You can now call the API again, supplying the `NextToken` value you received:<br>`aws transfer list-executions --workflow-id w-1234567890abcdef0 --max-results 10 --next-token "${somePointerReturnedFromPreviousListResult}"`<br>This call returns the next 10 executions, the 11th through the 20th. You can then repeat the call until the details for all 100 executions have been returned." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/transfer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
