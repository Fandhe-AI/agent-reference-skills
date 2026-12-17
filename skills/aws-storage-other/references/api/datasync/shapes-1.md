---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json
---

# AWS DataSync data types (datasync)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `datasync`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json#L238-L248 (shape `AzureBlobType`, lines 238-248 of the model file, verbatim):

```json
    "com.amazonaws.datasync#AzureBlobType": {
      "type": "enum",
      "members": {
        "BLOCK": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BLOCK"
          }
        }
      }
    },
```

## Options / Props

### AgentListEntry

- Kind: structure
- Represents a single entry in a list (or array) of DataSync agents when you call the [ListAgents](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListAgents.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of a DataSync agent. |
| `Name` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The name of an agent. |
| `Status` | [AgentStatus](shapes-1.md#agentstatus) | no |  | The status of an agent.<br>- If the status is `ONLINE`, the agent is configured properly and ready to use.<br>- If the status is `OFFLINE`, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a few reasons. For more information, see [What do I do if my agent is offline?](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-agents.html#troubleshoot-agent-offline) |
| `Platform` | [Platform](shapes-1.md#platform) | no |  | The platform-related details about the agent, such as the version number. |

### AgentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONLINE` |  |
| `OFFLINE` |  |

### Atime

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `BEST_EFFORT` |  |

### AzureAccessTier

- Kind: enum

| Value | Description |
|---|---|
| `HOT` |  |
| `COOL` |  |
| `ARCHIVE` |  |

### AzureBlobAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `SAS` |  |
| `NONE` |  |
| `OIDC` |  |

### AzureBlobSasConfiguration

- Kind: structure
- The shared access signature (SAS) configuration that allows DataSync to access your Microsoft Azure Blob Storage.<br>For more information, see [SAS tokens](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-sas-tokens) for accessing your Azure Blob Storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Token` | string | yes | length 1..255; pattern `^.+$`; sensitive | Specifies a SAS token that provides permissions to access your Azure Blob Storage.<br>The token is part of the SAS URI string that comes after the storage resource URI and a question mark. A token looks something like this:<br>`sp=r&st=2023-12-20T14:54:52Z&se=2023-12-20T22:54:52Z&spr=https&sv=2021-06-08&sr=c&sig=aBBKDWQvyuVcTPH9EBp%2FXTI9E%2F%2Fmq171%2BZU178wcwqU%3D` |

### AzureBlobType

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |

### AzureFederatedIdentityConfig

- Kind: structure
- Specifies federated identity parameters that allow DataSync to obtain an OpenID Connect token for access to customer Azure Blob Storage. The token allows for temporary, short-term access to the storage. DataSync automatically refreshes the token to assure uninterrupted access to the storage.<br>Note:<br>Federated identity parameters are an alternative to the `SasConfiguration` credentials that are expected to be valid long-term (e.g. at least for the duration of DataSync task execution). Do not specify federated identity and the SAS configuration for the same Azure Blob location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsIamRole` | string | no | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies the ARN for an Amazon Web Services role that allows DataSync to invoke STS GetWebIdentityToken API on behalf of the customer account and to obtain Amazon Web Services STS JWT (web token). |
| `AzureOidc` | [AzureOidcConfig](shapes-1.md#azureoidcconfig) | no |  | External identity parameters for Azure Blob Storage. |

### AzureOidcConfig

- Kind: structure
- External identity parameters for Azure Blob Storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Azure tenant ID string. |
| `ClientId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Azure client ID string. |

### CmkSecretConfig

- Kind: structure
- Specifies configuration information for a DataSync-managed secret, such as an authentication token, secret key, password, or Kerberos keytab that DataSync uses to access a specific storage location, with a customer-managed KMS key.<br>Note:<br>You can use either `CmkSecretConfig` or `CustomSecretConfig` to provide credentials for a `CreateLocation` request. Do not provide both parameters for the same request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | length 0..2048; pattern `^(arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):secretsmanager:[a-z\-0-9]+:[0-9]{12}:secret:.*\|)$` | Specifies the ARN for the DataSync-managed Secrets Manager secret that that is used to access a specific storage location. This property is generated by DataSync and is read-only. DataSync encrypts this secret with the KMS key that you specify for `KmsKeyArn`. |
| `KmsKeyArn` | string | no | length 0..2048; pattern `^(arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):kms:[a-z\-0-9]+:[0-9]{12}:key/.*\|)$` | Specifies the ARN for the customer-managed KMS key that DataSync uses to encrypt the DataSync-managed secret stored for `SecretArn`. DataSync provides this key to Secrets Manager. |

### CustomSecretConfig

- Kind: structure
- Specifies configuration information for a customer-managed Secrets Manager secret where a storage location credentials is stored in Secrets Manager as plain text (for authentication token, secret key, or password) or as binary (for Kerberos keytab). This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret.<br>Note:<br>You can use either `CmkSecretConfig` or `CustomSecretConfig` to provide credentials for a `CreateLocation` request. Do not provide both parameters for the same request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | length 0..2048; pattern `^(arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):secretsmanager:[a-z\-0-9]+:[0-9]{12}:secret:.*\|)$` | Specifies the ARN for an Secrets Manager secret. |
| `SecretAccessRoleArn` | string | no | length 0..2048; pattern `^(arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+\|)$` | Specifies the ARN for the Identity and Access Management role that DataSync uses to access the secret specified for `SecretArn`. |

### Ec2Config

- Kind: structure
- The subnet and security groups that DataSync uses to connect to one of your Amazon EFS file system's [mount targets](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):ec2:[a-z\-0-9]*:[0-9]{12}:subnet/subnet-[a-f0-9]+$` | Specifies the ARN of a subnet where DataSync creates the [network interfaces](https://docs.aws.amazon.com/datasync/latest/userguide/datasync-network.html#required-network-interfaces) for managing traffic during your transfer.<br>The subnet must be located:<br>- In the same virtual private cloud (VPC) as the Amazon EFS file system.<br>- In the same Availability Zone as at least one mount target for the Amazon EFS file system.<br>Note:<br>You don't need to specify a subnet that includes a file system mount target. |
| `SecurityGroupArns` | list<string> | yes | length 1..5 | Specifies the Amazon Resource Names (ARNs) of the security groups associated with an Amazon EFS file system's mount target. |

### EfsInTransitEncryption

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `TLS1_2` |  |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE_LINK` |  |
| `FIPS` |  |
| `FIPS_PRIVATE_LINK` |  |

### FilterRule

- Kind: structure
- Specifies which files, folders, and objects to include or exclude when transferring files from source to destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterType` | [FilterType](shapes-1.md#filtertype) | no | length 0..128; pattern `^[A-Z0-9_]+$` | The type of filter rule to apply. DataSync only supports the SIMPLE_PATTERN rule type. |
| `Value` | string | no | length 0..102400; pattern `^[^\x00]+$` | A single filter string that consists of the patterns to include or exclude. The patterns are delimited by "\|" (that is, a pipe), for example: `/folder1\|/folder2` |

### FilterType

- Kind: enum

| Value | Description |
|---|---|
| `SIMPLE_PATTERN` |  |

### FsxProtocol

- Kind: structure
- Specifies the data transfer protocol that DataSync uses to access your Amazon FSx file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NFS` | [FsxProtocolNfs](shapes-1.md#fsxprotocolnfs) | no |  | Specifies the Network File System (NFS) protocol configuration that DataSync uses to access your FSx for OpenZFS file system or FSx for ONTAP file system's storage virtual machine (SVM). |
| `SMB` | [FsxProtocolSmb](shapes-1.md#fsxprotocolsmb) | no |  | Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your FSx for ONTAP file system's SVM. |

### FsxProtocolNfs

- Kind: structure
- Specifies the Network File System (NFS) protocol configuration that DataSync uses to access your FSx for OpenZFS file system or FSx for ONTAP file system's storage virtual machine (SVM).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MountOptions` | [NfsMountOptions](shapes-1.md#nfsmountoptions) | no |  |  |

### FsxProtocolSmb

- Kind: structure
- Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your Amazon FSx for NetApp ONTAP file system's storage virtual machine (SVM). For more information, see [Providing DataSync access to FSx for ONTAP file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-access).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | Specifies the name of the Windows domain that your storage virtual machine (SVM) belongs to.<br>If you have multiple domains in your environment, configuring this setting makes sure that DataSync connects to the right SVM.<br>If you have multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects to the right SVM. |
| `MountOptions` | [SmbMountOptions](shapes-1.md#smbmountoptions) | no |  |  |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; model default `""`; sensitive | Specifies the password of a user who has permission to access your SVM. |
| `User` | string | yes | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies a user that can mount and access the files, folders, and metadata in your SVM.<br>For information about choosing a user with the right level of access for your transfer, see [Using the SMB protocol](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-smb). |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) | no |  | Describes configuration information for a DataSync-managed secret, such as a `Password` that DataSync uses to access a specific storage location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager.<br>Note:<br>Do not provide this for a `CreateLocation` request. `ManagedSecretConfig` is a ReadOnly property and is only be populated in the `DescribeLocation` response. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, which includes the password that DataSync uses to access a specific FSx for ONTAP storage location (using SMB), with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationFsxOntap` request, you provide only the KMS key ARN. DataSync uses this KMS key together with the `Password` you specify for to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `Password`) or `CustomSecretConfig` (without `Password`) to provide credentials for a `CreateLocationFsxOntap` request. Do not provide both parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the password for an FSx for ONTAP storage location (using SMB) is stored in plain text, in Secrets Manager. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `Password`) or `CustomSecretConfig` (without `Password`) to provide credentials for a `CreateLocationFsxOntap` request. Do not provide both parameters for the same request. |

### FsxUpdateProtocol

- Kind: structure
- Specifies the data transfer protocol that DataSync uses to access your Amazon FSx file system.<br>Note:<br>You can't update the Network File System (NFS) protocol configuration for FSx for ONTAP locations. DataSync currently only supports NFS version 3 with this location type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NFS` | [FsxProtocolNfs](shapes-1.md#fsxprotocolnfs) | no |  |  |
| `SMB` | [FsxUpdateProtocolSmb](shapes-1.md#fsxupdateprotocolsmb) | no |  | Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your FSx for ONTAP file system's storage virtual machine (SVM). |

### FsxUpdateProtocolSmb

- Kind: structure
- Specifies the Server Message Block (SMB) protocol configuration that DataSync uses to access your Amazon FSx for NetApp ONTAP file system's storage virtual machine (SVM). For more information, see [Providing DataSync access to FSx for ONTAP file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-access).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no | length 0..253; pattern `^([A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252})?$` | Specifies the name of the Windows domain that your storage virtual machine (SVM) belongs to.<br>If you have multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects to the right SVM. |
| `MountOptions` | [SmbMountOptions](shapes-1.md#smbmountoptions) | no |  |  |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; sensitive | Specifies the password of a user who has permission to access your SVM. |
| `User` | string | no | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies a user that can mount and access the files, folders, and metadata in your SVM.<br>For information about choosing a user with the right level of access for your transfer, see [Using the SMB protocol](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-smb). |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as a `Password` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as a `Password` or set of credentials that DataSync uses to access a specific transfer location. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. |

### Gid

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `INT_VALUE` |  |
| `NAME` |  |
| `BOTH` |  |

### GoogleOidcConfig

- Kind: structure
- External identity parameters for Google Cloud Storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 6..30; pattern `^[a-z][a-z0-9-]{4,28}[a-z0-9]$` | Human-readable project name (e.g. "my-project"). |
| `ProjectNumber` | string | yes | length 1..20; pattern `^[0-9]+$` | Numeric project ID as a string (e.g. "123456789"). |
| `IdentityPoolName` | string | yes | length 4..32; pattern `^(?!gcp-)[a-z][a-z0-9-]{2,30}[a-z0-9]$` | Human-readable pool name (e.g. "my-pool"). |
| `IdentityProviderName` | string | yes | length 4..32; pattern `^(?!gcp-)[a-z][a-z0-9-]{2,30}[a-z0-9]$` | Human-readable provider name (e.g. "my-oidc-provider"). |

### HdfsAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `SIMPLE` |  |
| `KERBEROS` |  |

### HdfsDataTransferProtection

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `AUTHENTICATION` |  |
| `INTEGRITY` |  |
| `PRIVACY` |  |

### HdfsNameNode

- Kind: structure
- The NameNode of the Hadoop Distributed File System (HDFS). The NameNode manages the file system's namespace. The NameNode performs operations such as opening, closing, and renaming files and directories. The NameNode contains the information to map blocks of data to the DataNodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hostname` | string | yes | length 1..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])$` | The hostname of the NameNode in the HDFS cluster. This value is the IP address or Domain Name Service (DNS) name of the NameNode. An agent that's installed on-premises uses this hostname to communicate with the NameNode in the network. |
| `Port` | integer | yes | range 1..65536 | The port that the NameNode uses to listen to client requests. |

### HdfsRpcProtection

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `AUTHENTICATION` |  |
| `INTEGRITY` |  |
| `PRIVACY` |  |

### InternalException

- Kind: structure (error, server)
- This exception is thrown when an error occurs in the DataSync service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- This exception is thrown when the client submits a malformed request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | string | no |  |  |
| `datasyncErrorCode` | string | no |  |  |

### LocationFilter

- Kind: structure
- Narrow down the list of resources returned by `ListLocations`. For example, to see all your Amazon S3 locations, create a filter using `"Name": "LocationType"`, `"Operator": "Equals"`, and `"Values": "S3"`.<br>For more information, see [filtering resources](https://docs.aws.amazon.com/datasync/latest/userguide/query-resources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [LocationFilterName](shapes-1.md#locationfiltername) | yes |  | The name of the filter being used. Each API call supports a list of filters that are available for it (for example, `LocationType` for `ListLocations`). |
| `Values` | list<string> | yes |  | The values that you want to filter for. For example, you might want to display only Amazon S3 locations. |
| `Operator` | [Operator](shapes-1.md#operator) | yes |  | The operator that is used to compare filter values (for example, `Equals` or `Contains`). |

### LocationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `LocationUri` |  |
| `LocationType` |  |
| `CreationTime` |  |

### LocationListEntry

- Kind: structure
- Represents a single entry in a list of locations. `LocationListEntry` returns an array that contains a list of locations when the [ListLocations](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListLocations.html) operation is called.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the location. For Network File System (NFS) or Amazon EFS, the location is the export path. For Amazon S3, the location is the prefix path that you want to mount and use as the root of the location. |
| `LocationUri` | string | no | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | Represents a list of URIs of a location. `LocationUri` returns an array that contains a list of locations when the [ListLocations](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListLocations.html) operation is called.<br>Format: `TYPE://GLOBAL_ID/SUBDIR`.<br>TYPE designates the type of location (for example, `nfs` or `s3`).<br>GLOBAL_ID is the globally unique identifier of the resource that backs the location. An example for EFS is `us-east-2.fs-abcd1234`. An example for Amazon S3 is the bucket name, such as `myBucket`. An example for NFS is a valid IPv4 or IPv6 address or a hostname that is compliant with DNS.<br>SUBDIR is a valid file system path, delimited by forward slashes as is the \*nix convention. For NFS and Amazon EFS, it's the export path to mount the location. For Amazon S3, it's the prefix path that you mount to and treat as the root of the location. |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `OFF` |  |
| `BASIC` |  |
| `TRANSFER` |  |

### ManagedSecretConfig

- Kind: structure
- Specifies configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | length 0..2048; pattern `^(arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):secretsmanager:[a-z\-0-9]+:[0-9]{12}:secret:.*\|)$` | Specifies the ARN for an Secrets Manager secret. |

### ManifestAction

- Kind: enum

| Value | Description |
|---|---|
| `TRANSFER` |  |

### ManifestConfig

- Kind: structure
- Configures a manifest, which is a list of files or objects that you want DataSync to transfer. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ManifestAction](shapes-1.md#manifestaction) | no |  | Specifies what DataSync uses the manifest for. |
| `Format` | [ManifestFormat](shapes-1.md#manifestformat) | no |  | Specifies the file format of your manifest. For more information, see [Creating a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html#transferring-with-manifest-create). |
| `Source` | [SourceManifestConfig](shapes-1.md#sourcemanifestconfig) | no |  | Specifies the manifest that you want DataSync to use and where it's hosted.<br>Note:<br>You must specify this parameter if you're configuring a new manifest on or after February 7, 2024.<br>If you don't, you'll get a 400 status code and `ValidationException` error stating that you're missing the IAM role for DataSync to access the S3 bucket where you're hosting your manifest. For more information, see [Providing DataSync access to your manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html#transferring-with-manifest-access). |

### ManifestFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |

### Mtime

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `PRESERVE` |  |

### NfsMountOptions

- Kind: structure
- Specifies how DataSync can access a location using the NFS protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | [NfsVersion](shapes-1.md#nfsversion) | no |  | Specifies the NFS version that you want DataSync to use when mounting your NFS share. If the server refuses to use the version specified, the task fails.<br>You can specify the following options:<br>- `AUTOMATIC` (default): DataSync chooses NFS version 4.1. For Amazon FSx for OpenZFS locations, DataSync first attempts to use NFS version 4.2, then falls back to version 4.1, and then to earlier versions if needed.<br>- `NFS3`: Stateless protocol version that allows for asynchronous writes on the server.<br>- `NFSv4_0`: Stateful, firewall-friendly protocol version that supports delegations and pseudo file systems.<br>- `NFSv4_1`: Stateful protocol version that supports sessions, directory delegations, and parallel data processing. NFS version 4.1 also includes all features available in version 4.0.<br>- `NFSv4_2`: Stateful protocol version that supports sparse file operations, space reservation, and server-side copy operations, in addition to all features available in version 4.1. Selecting NFS version 4.2 requires an Enhanced mode task.<br>Note:<br>DataSync currently only supports NFS version 3 with Amazon FSx for NetApp ONTAP locations. |

### NfsVersion

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `NFS3` |  |
| `NFS4_0` |  |
| `NFS4_1` |  |
| `NFS4_2` |  |

### ObjectMetadata

- Kind: enum

| Value | Description |
|---|---|
| `PRESERVE` |  |
| `NONE` |  |

### ObjectStorageExternalIdentityConfig

- Kind: structure
- Specifies cloud-provider-specific external identity parameters used when exchanging the Amazon Web Services web token for an OpenID Connect token at the object storage provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GoogleOidc` | [GoogleOidcConfig](shapes-1.md#googleoidcconfig) | no |  | External identity parameters for Google Cloud Storage. |

### ObjectStorageFederatedIdentityConfig

- Kind: structure
- Specifies federated identity parameters that allow DataSync to obtain OpenID Connect token for access to customer object storage. The token allows for temporary, short-term access to the storage. DataSync automatically refreshes the token to assure uninterrupted access to the storage.<br>Note:<br>Federated identity parameters are an alternative to the `AccessKey`/`SecretKey` credentials that are expected to be valid long-term (e.g. at least for the duration of DataSync task execution). Do not specify federated identity and the key parameters for the same object storage location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsIamRole` | string | no | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies the ARN for an Amazon Web Services role that allows DataSync to invoke STS GetWebIdentityToken API on behalf of the customer account and to obtain Amazon Web Services STS JWT (web token). |
| `ExternalIdentity` | [ObjectStorageExternalIdentityConfig](shapes-1.md#objectstorageexternalidentityconfig) | no |  | Specifies cloud-provider-specific external identity parameters used when exchanging the Amazon Web Services web token for an OpenID Connect token at the object storage provider. |

### ObjectStorageServerProtocol

- Kind: enum

| Value | Description |
|---|---|
| `HTTPS` |  |
| `HTTP` |  |

### ObjectTags

- Kind: enum

| Value | Description |
|---|---|
| `PRESERVE` |  |
| `NONE` |  |

### ObjectVersionIds

- Kind: enum

| Value | Description |
|---|---|
| `INCLUDE` |  |
| `NONE` |  |

### OnPremConfig

- Kind: structure
- The DataSync agents that can connect to your Network File System (NFS) file server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentArns` | list<string> | yes | length 1..8 | The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your NFS file server.<br>You can specify more than one agent. For more information, see [Using multiple DataSync agents](https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html#multiple-agents). |

### Operator

- Kind: enum

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `In` |  |
| `LessThanOrEqual` |  |
| `LessThan` |  |
| `GreaterThanOrEqual` |  |
| `GreaterThan` |  |
| `Contains` |  |
| `NotContains` |  |
| `BeginsWith` |  |

### Options

- Kind: structure
- Indicates how your transfer task is configured. These options include how DataSync handles files, objects, and their associated metadata during your transfer. You also can specify how to verify data integrity, set bandwidth limits for your task, among other options.<br>Each option has a default value. Unless you need to, you don't have to configure any option before calling [StartTaskExecution](https://docs.aws.amazon.com/datasync/latest/userguide/API_StartTaskExecution.html).<br>You also can override your task options for each task execution. For example, you might want to adjust the `LogLevel` for an individual execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifyMode` | [VerifyMode](shapes-1.md#verifymode) | no |  | Specifies if and how DataSync checks the integrity of your data at the end of your transfer.<br>- `ONLY_FILES_TRANSFERRED` (recommended) - DataSync calculates the checksum of transferred data (including metadata) at the source location. At the end of the transfer, DataSync then compares this checksum to the checksum calculated on that data at the destination.<br>Note:<br>This is the default option for [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).<br>We recommend this option when transferring to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes. For more information, see [Storage class considerations with Amazon S3 locations](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes).<br>- `POINT_IN_TIME_CONSISTENT` - At the end of the transfer, DataSync checks the entire source and destination to verify that both locations are fully synchronized.<br>Note:<br>The is the default option for [Basic mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html) and isn't currently supported with Enhanced mode tasks.<br>If you use a [manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html), DataSync only scans and verifies what's listed in the manifest.<br>You can't use this option when transferring to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes. For more information, see [Storage class considerations with Amazon S3 locations](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes).<br>- `NONE` - DataSync performs data integrity checks only during your transfer. Unlike other options, there's no additional verification at the end of your transfer. |
| `OverwriteMode` | [OverwriteMode](shapes-1.md#overwritemode) | no |  | Specifies whether DataSync should modify or preserve data at the destination location.<br>- `ALWAYS` (default) - DataSync modifies data in the destination location when source data (including metadata) has changed.<br>If DataSync overwrites objects, you might incur additional charges for certain Amazon S3 storage classes (for example, for retrieval or early deletion). For more information, see [Storage class considerations with Amazon S3 transfers](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes).<br>- `NEVER` - DataSync doesn't overwrite data in the destination location even if the source data has changed. You can use this option to protect against overwriting changes made to files or objects in the destination. |
| `Atime` | [Atime](shapes-1.md#atime) | no |  | Specifies whether to preserve metadata indicating the last time a file was read or written to.<br>Note:<br>The behavior of `Atime` isn't fully standard across platforms, so DataSync can only do this on a best-effort basis.<br>- `BEST_EFFORT` (default) - DataSync attempts to preserve the original `Atime` attribute on all source files (that is, the version before the `PREPARING` steps of the task execution). This option is recommended.<br>- `NONE` - Ignores `Atime`.<br>Note:<br>The following applies only to Basic mode tasks:<br>If `Atime` is set to `BEST_EFFORT`, `Mtime` must be set to `PRESERVE`.<br>If `Atime` is set to `NONE`, `Mtime` must also be `NONE`.<br>Enhanced mode tasks support configuring `Atime` independently of `Mtime`. |
| `Mtime` | [Mtime](shapes-1.md#mtime) | no |  | Specifies whether to preserve metadata indicating the last time that a file was written to before the `PREPARING` step of your task execution. This option is required when you need to run the a task more than once.<br>- `PRESERVE` (default) - Preserves original `Mtime`, which is recommended.<br>- `NONE` - Ignores `Mtime`.<br>Note:<br>The following applies only to Basic mode tasks:<br>If `Mtime` is set to `PRESERVE`, `Atime` must be set to `BEST_EFFORT`.<br>If `Mtime` is set to `NONE`, `Atime` must also be set to `NONE`.<br>Enhanced mode tasks don't support `Mtime` set to `NONE`. |
| `Uid` | [Uid](shapes-1.md#uid) | no |  | Specifies the POSIX user ID (UID) of the file's owner.<br>- `INT_VALUE` (default) - Preserves the integer value of UID and group ID (GID), which is recommended.<br>- `NONE` - Ignores UID and GID.<br>For more information, see [Metadata copied by DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/special-files.html#metadata-copied). |
| `Gid` | [Gid](shapes-1.md#gid) | no |  | Specifies the POSIX group ID (GID) of the file's owners.<br>- `INT_VALUE` (default) - Preserves the integer value of user ID (UID) and GID, which is recommended.<br>- `NONE` - Ignores UID and GID.<br>For more information, see [Understanding how DataSync handles file and object metadata](https://docs.aws.amazon.com/datasync/latest/userguide/metadata-copied.html). |
| `PreserveDeletedFiles` | [PreserveDeletedFiles](shapes-1.md#preservedeletedfiles) | no |  | Specifies whether files in the destination location that don't exist in the source should be preserved. This option can affect your Amazon S3 storage cost. If your task deletes objects, you might incur minimum storage duration charges for certain storage classes. For detailed information, see [Considerations when working with Amazon S3 storage classes in DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes).<br>- `PRESERVE` (default) - Ignores such destination files, which is recommended.<br>- `REMOVE` - Deletes destination files that aren’t present in the source.<br>Note:<br>If you set this parameter to `REMOVE`, you can't set `TransferMode` to `ALL`. When you transfer all data, DataSync doesn't scan your destination location and doesn't know what to delete. |
| `PreserveDevices` | [PreserveDevices](shapes-1.md#preservedevices) | no |  | Specifies whether DataSync should preserve the metadata of block and character devices in the source location and recreate the files with that device name and metadata on the destination. DataSync copies only the name and metadata of such devices.<br>Note:<br>DataSync can't copy the actual contents of these devices because they're nonterminal and don't return an end-of-file (EOF) marker.<br>- `NONE` (default) - Ignores special devices (recommended).<br>- `PRESERVE` - Preserves character and block device metadata. This option currently isn't supported for Amazon EFS. |
| `PosixPermissions` | [PosixPermissions](shapes-1.md#posixpermissions) | no |  | Specifies which users or groups can access a file for a specific purpose such as reading, writing, or execution of the file.<br>For more information, see [Understanding how DataSync handles file and object metadata](https://docs.aws.amazon.com/datasync/latest/userguide/metadata-copied.html).<br>- `PRESERVE` (default) - Preserves POSIX-style permissions, which is recommended.<br>- `NONE` - Ignores POSIX-style permissions.<br>Note:<br>DataSync can preserve extant permissions of a source location. |
| `BytesPerSecond` | long | no | range -1.. | Limits the bandwidth used by a DataSync task. For example, if you want DataSync to use a maximum of 1 MB, set this value to `1048576` (`=1024*1024`). |
| `TaskQueueing` | [TaskQueueing](shapes-1.md#taskqueueing) | no |  | Specifies whether your transfer tasks should be put into a queue during certain scenarios when [running multiple tasks](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#running-multiple-tasks). This is `ENABLED` by default. |
| `LogLevel` | [LogLevel](shapes-1.md#loglevel) | no |  | Specifies the type of logs that DataSync publishes to a Amazon CloudWatch Logs log group. To specify the log group, see [CloudWatchLogGroupArn](https://docs.aws.amazon.com/datasync/latest/userguide/API_CreateTask.html#DataSync-CreateTask-request-CloudWatchLogGroupArn).<br>- `BASIC` - Publishes logs with only basic information (such as transfer errors).<br>- `TRANSFER` - Publishes logs for all files or objects that your DataSync task transfers and performs data-integrity checks on.<br>- `OFF` - No logs are published. |
| `TransferMode` | [TransferMode](shapes-1.md#transfermode) | no |  | Specifies whether DataSync transfers only the data (including metadata) that differs between locations following an initial copy or transfers all data every time you run the task. If you're planning on recurring transfers, you might only want to transfer what's changed since your previous task execution.<br>- `CHANGED` (default) - After your initial full transfer, DataSync copies only the data and metadata that differs between the source and destination location.<br>- `ALL` - DataSync copies everything in the source to the destination without comparing differences between the locations. |
| `SecurityDescriptorCopyFlags` | [SmbSecurityDescriptorCopyFlags](shapes-1.md#smbsecuritydescriptorcopyflags) | no |  | Specifies which components of the SMB security descriptor are copied from source to destination objects.<br>This value is only used for transfers between SMB and Amazon FSx for Windows File Server locations or between two FSx for Windows File Server locations. For more information, see [Understanding how DataSync handles file and object metadata](https://docs.aws.amazon.com/datasync/latest/userguide/metadata-copied.html).<br>- `OWNER_DACL` (default) - For each copied object, DataSync copies the following metadata:<br>- The object owner.<br>- NTFS discretionary access control lists (DACLs), which determine whether to grant access to an object.<br>DataSync won't copy NTFS system access control lists (SACLs) with this option.<br>- `OWNER_DACL_SACL` - For each copied object, DataSync copies the following metadata:<br>- The object owner.<br>- NTFS discretionary access control lists (DACLs), which determine whether to grant access to an object.<br>- SACLs, which are used by administrators to log attempts to access a secured object.<br>Copying SACLs requires granting additional permissions to the Windows user that DataSync uses to access your SMB location. For information about choosing a user with the right permissions, see required permissions for [SMB](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions), [FSx for Windows File Server](https://docs.aws.amazon.com/datasync/latest/userguide/create-fsx-location.html#create-fsx-windows-location-permissions), or [FSx for ONTAP](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-smb) (depending on the type of location in your transfer).<br>- `NONE` - None of the SMB security descriptor components are copied. Destination objects are owned by the user that was provided for accessing the destination location. DACLs and SACLs are set based on the destination server’s configuration. |
| `ObjectTags` | [ObjectTags](shapes-1.md#objecttags) | no |  | Specifies whether you want DataSync to `PRESERVE` object tags (default behavior) when transferring between object storage systems. If you want your DataSync task to ignore object tags, specify the `NONE` value. |
| `ObjectMetadata` | [ObjectMetadata](shapes-1.md#objectmetadata) | no |  | Specifies whether you want DataSync to `PRESERVE` object metadata (default behavior) when transferring between object storage systems. If you want your DataSync task to ignore object metadata, specify the `NONE` value.<br>Note:<br>Even if you specify `NONE`, metadata for the last modified time is still preserved. |

### OverwriteMode

- Kind: enum

| Value | Description |
|---|---|
| `ALWAYS` |  |
| `NEVER` |  |

### PhaseStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESS` |  |
| `ERROR` |  |

### Platform

- Kind: structure
- The platform-related details about the DataSync agent, such as the version number.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | length 1..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The version of the DataSync agent. |

### PosixPermissions

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `PRESERVE` |  |

### PreserveDeletedFiles

- Kind: enum

| Value | Description |
|---|---|
| `PRESERVE` |  |
| `REMOVE` |  |

### PreserveDevices

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `PRESERVE` |  |

### PrivateLinkConfig

- Kind: structure
- Specifies how your DataSync agent connects to Amazon Web Services using a [virtual private cloud (VPC) service endpoint](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html#choose-service-endpoint-vpc). An agent that uses a VPC endpoint isn't accessible over the public internet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{17}$` | Specifies the ID of the VPC service endpoint that's recorded for your agent. The endpoint ID is informational and isn't verified by DataSync. Your agent communicates through the private IP address in `PrivateLinkEndpoint`, which is set when you activate the agent. |
| `PrivateLinkEndpoint` | string | no | length 7..15; pattern `^\A(25[0-5]\|2[0-4]\d\|[0-1]?\d?\d)(\.(25[0-5]\|2[0-4]\d\|[0-1]?\d?\d)){3}\z$` | Specifies the VPC endpoint provided by [Amazon Web Services PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-share-your-services.html) that your agent connects to. |
| `SubnetArns` | list<string> | no | length 1..1 | Specifies the ARN of the subnet where DataSync creates the network interfaces that handle data transfer traffic for your tasks. You can only specify one ARN.<br>The subnet doesn't have to be the subnet that contains your VPC endpoint. |
| `SecurityGroupArns` | list<string> | no | length 1..1 | Specifies the Amazon Resource Names (ARN) of the security group that provides DataSync access to your VPC endpoint. You can only specify one ARN. |

### QopConfiguration

- Kind: structure
- The Quality of Protection (QOP) configuration specifies the Remote Procedure Call (RPC) and data transfer privacy settings configured on the Hadoop Distributed File System (HDFS) cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RpcProtection` | [HdfsRpcProtection](shapes-1.md#hdfsrpcprotection) | no |  | The RPC protection setting configured on the HDFS cluster. This setting corresponds to your `hadoop.rpc.protection` setting in your `core-site.xml` file on your Hadoop cluster. |
| `DataTransferProtection` | [HdfsDataTransferProtection](shapes-1.md#hdfsdatatransferprotection) | no |  | The data transfer protection setting configured on the HDFS cluster. This setting corresponds to your `dfs.data.transfer.protection` setting in the `hdfs-site.xml` file on your Hadoop cluster. |

### ReportDestination

- Kind: structure
- Specifies where DataSync uploads your [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [ReportDestinationS3](shapes-1.md#reportdestinations3) | no |  | Specifies the Amazon S3 bucket where DataSync uploads your task report. |

### ReportDestinationS3

- Kind: structure
- Specifies the Amazon S3 bucket where DataSync uploads your [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies a bucket prefix for your report. |
| `S3BucketArn` | string | yes | length 0..268; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:[a-z\-0-9]*:[0-9]{12}:accesspoint[/:][a-zA-Z0-9\-.]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3-outposts:[a-z\-0-9]+:[0-9]{12}:outpost[/:][a-zA-Z0-9\-]{1,63}[/:]accesspoint[/:][a-zA-Z0-9\-]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:::[a-zA-Z0-9.\-_]{1,255}$` | Specifies the ARN of the S3 bucket where DataSync uploads your report. |
| `BucketAccessRoleArn` | string | yes | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies the Amazon Resource Name (ARN) of the IAM policy that allows DataSync to upload a task report to your S3 bucket. For more information, see [Allowing DataSync to upload a task report to an Amazon S3 bucket](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html). |

### ReportLevel

- Kind: enum

| Value | Description |
|---|---|
| `ERRORS_ONLY` |  |
| `SUCCESSES_AND_ERRORS` |  |

### ReportOutputType

- Kind: enum

| Value | Description |
|---|---|
| `SUMMARY_ONLY` |  |
| `STANDARD` |  |

### ReportOverride

- Kind: structure
- Specifies the level of detail for a particular aspect of your DataSync [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportLevel` | [ReportLevel](shapes-1.md#reportlevel) | no |  | Specifies whether your task report includes errors only or successes and errors.<br>For example, your report might mostly include only what didn't go well in your transfer (`ERRORS_ONLY`). At the same time, you want to verify that your [task filter](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html) is working correctly. In this situation, you can get a list of what files DataSync successfully skipped and if something transferred that you didn't to transfer (`SUCCESSES_AND_ERRORS`). |

### ReportOverrides

- Kind: structure
- The level of detail included in each aspect of your DataSync [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transferred` | [ReportOverride](shapes-1.md#reportoverride) | no |  | Specifies the level of reporting for the files, objects, and directories that DataSync attempted to transfer. |
| `Verified` | [ReportOverride](shapes-1.md#reportoverride) | no |  | Specifies the level of reporting for the files, objects, and directories that DataSync attempted to verify at the end of your transfer. |
| `Deleted` | [ReportOverride](shapes-1.md#reportoverride) | no |  | Specifies the level of reporting for the files, objects, and directories that DataSync attempted to delete in your destination location. This only applies if you [configure your task](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html) to delete data in the destination that isn't in the source. |
| `Skipped` | [ReportOverride](shapes-1.md#reportoverride) | no |  | Specifies the level of reporting for the files, objects, and directories that DataSync attempted to skip during your transfer. |

### ReportResult

- Kind: structure
- Indicates whether DataSync created a complete [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html) for your transfer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [PhaseStatus](shapes-1.md#phasestatus) | no |  | Indicates whether DataSync is still working on your report, created a report, or can't create a complete report. |
| `ErrorCode` | string | no |  | Indicates the code associated with the error if DataSync can't create a complete report. |
| `ErrorDetail` | string | no |  | Provides details about issues creating a report. |

### S3Config

- Kind: structure
- Specifies the Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that DataSync uses to access your S3 bucket.<br>For more information, see [Providing DataSync access to S3 buckets](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#create-s3-location-access).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketAccessRoleArn` | string | yes | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies the ARN of the IAM role that DataSync uses to access your S3 bucket. |

### S3ManifestConfig

- Kind: structure
- Specifies the S3 bucket where you're hosting the manifest that you want DataSync to use. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManifestObjectPath` | string | yes | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies the Amazon S3 object key of your manifest. This can include a prefix (for example, `prefix/my-manifest.csv`). |
| `BucketAccessRoleArn` | string | yes | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies the Identity and Access Management (IAM) role that allows DataSync to access your manifest. For more information, see [Providing DataSync access to your manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html#transferring-with-manifest-access). |
| `S3BucketArn` | string | yes | length 0..268; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:[a-z\-0-9]*:[0-9]{12}:accesspoint[/:][a-zA-Z0-9\-.]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3-outposts:[a-z\-0-9]+:[0-9]{12}:outpost[/:][a-zA-Z0-9\-]{1,63}[/:]accesspoint[/:][a-zA-Z0-9\-]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:::[a-zA-Z0-9.\-_]{1,255}$` | Specifies the Amazon Resource Name (ARN) of the S3 bucket where you're hosting your manifest. |
| `ManifestObjectVersionId` | string | no | length 1..100; pattern `^.+$` | Specifies the object version ID of the manifest that you want DataSync to use. If you don't set this, DataSync uses the latest version of the object. |

### S3StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `STANDARD_IA` |  |
| `ONEZONE_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `GLACIER` |  |
| `DEEP_ARCHIVE` |  |
| `OUTPOSTS` |  |
| `GLACIER_INSTANT_RETRIEVAL` |  |

### ScheduleDisabledBy

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SERVICE` |  |

### ScheduleStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SmbAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `NTLM` |  |
| `KERBEROS` |  |

### SmbMountOptions

- Kind: structure
- Specifies the version of the Server Message Block (SMB) protocol that DataSync uses to access an SMB file server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | [SmbVersion](shapes-1.md#smbversion) | no |  | By default, DataSync automatically chooses an SMB protocol version based on negotiation with your SMB file server. You also can configure DataSync to use a specific SMB version, but we recommend doing this only if DataSync has trouble negotiating with the SMB file server automatically.<br>These are the following options for configuring the SMB version:<br>- `AUTOMATIC` (default): DataSync and the SMB file server negotiate the highest version of SMB that they mutually support between 2.1 and 3.1.1.<br>This is the recommended option. If you instead choose a specific version that your file server doesn't support, you may get an `Operation Not Supported` error.<br>- `SMB3`: Restricts the protocol negotiation to only SMB version 3.0.2.<br>- `SMB2`: Restricts the protocol negotiation to only SMB version 2.1.<br>- `SMB2_0`: Restricts the protocol negotiation to only SMB version 2.0.<br>- `SMB1`: Restricts the protocol negotiation to only SMB version 1.0.<br>Note:<br>The `SMB1` option isn't available when [creating an Amazon FSx for NetApp ONTAP location](https://docs.aws.amazon.com/datasync/latest/userguide/API_CreateLocationFsxOntap.html). |

### SmbSecurityDescriptorCopyFlags

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `OWNER_DACL` |  |
| `OWNER_DACL_SACL` |  |

### SmbVersion

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `SMB2` |  |
| `SMB3` |  |
| `SMB1` |  |
| `SMB2_0` |  |

### SourceManifestConfig

- Kind: structure
- Specifies the manifest that you want DataSync to use and where it's hosted. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3ManifestConfig](shapes-1.md#s3manifestconfig) | yes |  | Specifies the S3 bucket where you're hosting your manifest. |

### TagListEntry

- Kind: structure
- A key-value pair representing a single tag that's been applied to an Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\s+=._:/-]+$` | The key for an Amazon Web Services resource tag. |
| `Value` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The value for an Amazon Web Services resource tag. |

### TaskExecutionFilesFailedDetail

- Kind: structure
- The number of files or objects that DataSync fails to prepare, transfer, verify, and delete during your task execution.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prepare` | long | no | model default `0` | The number of files or objects that DataSync fails to prepare during your task execution. |
| `Transfer` | long | no | model default `0` | The number of files or objects that DataSync fails to transfer during your task execution. |
| `Verify` | long | no | model default `0` | The number of files or objects that DataSync fails to verify during your task execution. |
| `Delete` | long | no | model default `0` | The number of files or objects that DataSync fails to delete during your task execution. |

### TaskExecutionFilesListedDetail

- Kind: structure
- The number of files or objects that DataSync finds at your locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AtSource` | long | no | model default `0` | The number of files or objects that DataSync finds at your source location.<br>- With a [manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html), DataSync lists only what's in your manifest (and not everything at your source location).<br>- With an include [filter](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html), DataSync lists only what matches the filter at your source location.<br>- With an exclude filter, DataSync lists everything at your source location before applying the filter. |
| `AtDestinationForDelete` | long | no | model default `0` | The number of files or objects that DataSync finds at your destination location. This counter is only applicable if you [configure your task](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html#task-option-file-object-handling) to delete data in the destination that isn't in the source. |

### TaskExecutionFoldersFailedDetail

- Kind: structure
- The number of directories that DataSync fails to list, prepare, transfer, verify, and delete during your task execution.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `List` | long | no | model default `0` | The number of directories that DataSync fails to list during your task execution. |
| `Prepare` | long | no | model default `0` | The number of directories that DataSync fails to prepare during your task execution. |
| `Transfer` | long | no | model default `0` | The number of directories that DataSync fails to transfer during your task execution. |
| `Verify` | long | no | model default `0` | The number of directories that DataSync fails to verify during your task execution. |
| `Delete` | long | no | model default `0` | The number of directories that DataSync fails to delete during your task execution. |

### TaskExecutionFoldersListedDetail

- Kind: structure
- The number of directories that DataSync finds at your locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AtSource` | long | no | model default `0` | The number of directories that DataSync finds at your source location.<br>- With a [manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html), DataSync lists only what's in your manifest (and not everything at your source location).<br>- With an include [filter](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html), DataSync lists only what matches the filter at your source location.<br>- With an exclude filter, DataSync lists everything at your source location before applying the filter. |
| `AtDestinationForDelete` | long | no | model default `0` | The number of directories that DataSync finds at your destination location. This counter is only applicable if you [configure your task](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html#task-option-file-object-handling) to delete data in the destination that isn't in the source. |

### TaskExecutionListEntry

- Kind: structure
- Represents a single entry in a list of DataSync task executions that's returned with the [ListTaskExecutions](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListTaskExecutions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskExecutionArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of a task execution. |
| `Status` | [TaskExecutionStatus](shapes-1.md#taskexecutionstatus) | no |  | The status of a task execution. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses). |
| `TaskMode` | [TaskMode](shapes-1.md#taskmode) | no |  | The task mode that you're using. For more information, see [Choosing a task mode for your data transfer](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |

### TaskExecutionResultDetail

- Kind: structure
- Provides detailed information about the result of your DataSync task execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrepareDuration` | long | no | range 0.. | The time in milliseconds that your task execution was in the `PREPARING` step. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses).<br>For Enhanced mode tasks, the value is always `0`. For more information, see [How DataSync prepares your data transfer](https://docs.aws.amazon.com/datasync/latest/userguide/how-datasync-transfer-works.html#how-datasync-prepares). |
| `PrepareStatus` | [PhaseStatus](shapes-1.md#phasestatus) | no |  | The status of the `PREPARING` step for your task execution. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses). |
| `TotalDuration` | long | no | range 0.. | The time in milliseconds that your task execution ran. |
| `TransferDuration` | long | no | range 0.. | The time in milliseconds that your task execution was in the `TRANSFERRING` step. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses).<br>For Enhanced mode tasks, the value is always `0`. For more information, see [How DataSync transfers your data](https://docs.aws.amazon.com/datasync/latest/userguide/how-datasync-transfer-works.html#how-datasync-transfers). |
| `TransferStatus` | [PhaseStatus](shapes-1.md#phasestatus) | no |  | The status of the `TRANSFERRING` step for your task execution. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses). |
| `VerifyDuration` | long | no | range 0.. | The time in milliseconds that your task execution was in the `VERIFYING` step. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses).<br>For Enhanced mode tasks, the value is always `0`. For more information, see [How DataSync verifies your data's integrity](https://docs.aws.amazon.com/datasync/latest/userguide/how-datasync-transfer-works.html#how-verifying-works). |
| `VerifyStatus` | [PhaseStatus](shapes-1.md#phasestatus) | no |  | The status of the `VERIFYING` step for your task execution. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses). |
| `ErrorCode` | string | no |  | An error that DataSync encountered during your task execution. You can use this information to help [troubleshoot issues](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-locations-tasks.html). |
| `ErrorDetail` | string | no |  | The detailed description of an error that DataSync encountered during your task execution. You can use this information to help [troubleshoot issues](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-locations-tasks.html). |

### TaskExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `CANCELLING` |  |
| `LAUNCHING` |  |
| `PREPARING` |  |
| `TRANSFERRING` |  |
| `VERIFYING` |  |
| `SUCCESS` |  |
| `ERROR` |  |

### TaskFilter

- Kind: structure
- You can use API filters to narrow down the list of resources returned by `ListTasks`. For example, to retrieve all tasks on a source location, you can use `ListTasks` with filter name `LocationId` and `Operator Equals` with the ARN for the location.<br>For more information, see [filtering DataSync resources](https://docs.aws.amazon.com/datasync/latest/userguide/query-resources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [TaskFilterName](shapes-1.md#taskfiltername) | yes |  | The name of the filter being used. Each API call supports a list of filters that are available for it. For example, `LocationId` for `ListTasks`. |
| `Values` | list<string> | yes |  | The values that you want to filter for. For example, you might want to display only tasks for a specific destination location. |
| `Operator` | [Operator](shapes-1.md#operator) | yes |  | The operator that is used to compare filter values (for example, `Equals` or `Contains`). |

### TaskFilterName

- Kind: enum

| Value | Description |
|---|---|
| `LocationId` |  |
| `CreationTime` |  |

### TaskListEntry

- Kind: structure
- Represents a single entry in a list of tasks. `TaskListEntry` returns an array that contains a list of tasks when the [ListTasks](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListTasks.html) operation is called. A task includes the source and destination file systems to sync and the options to use for the tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the task. |
| `Status` | [TaskStatus](shapes-1.md#taskstatus) | no |  | The status of the task. |
| `Name` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The name of the task. |
| `TaskMode` | [TaskMode](shapes-1.md#taskmode) | no |  | The task mode that you're using. For more information, see [Choosing a task mode for your data transfer](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |

### TaskMode

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `ENHANCED` |  |

### TaskQueueing

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### TaskReportConfig

- Kind: structure
- Specifies how you want to configure a task report, which provides detailed information about for your DataSync transfer.<br>For more information, see [Task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | [ReportDestination](shapes-1.md#reportdestination) | no |  | Specifies the Amazon S3 bucket where DataSync uploads your task report. For more information, see [Task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html#task-report-access). |
| `OutputType` | [ReportOutputType](shapes-1.md#reportoutputtype) | no |  | Specifies the type of task report that you want:<br>- `SUMMARY_ONLY`: Provides necessary details about your task, including the number of files, objects, and directories transferred and transfer duration.<br>- `STANDARD`: Provides complete details about your task, including a full list of files, objects, and directories that were transferred, skipped, verified, and more. |
| `ReportLevel` | [ReportLevel](shapes-1.md#reportlevel) | no |  | Specifies whether you want your task report to include only what went wrong with your transfer or a list of what succeeded and didn't.<br>- `ERRORS_ONLY`: A report shows what DataSync was unable to transfer, skip, verify, and delete.<br>- `SUCCESSES_AND_ERRORS`: A report shows what DataSync was able and unable to transfer, skip, verify, and delete. |
| `ObjectVersionIds` | [ObjectVersionIds](shapes-1.md#objectversionids) | no |  | Specifies whether your task report includes the new version of each object transferred into an S3 bucket. This only applies if you [enable versioning on your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html). Keep in mind that setting this to `INCLUDE` can increase the duration of your task execution. |
| `Overrides` | [ReportOverrides](shapes-1.md#reportoverrides) | no |  | Customizes the reporting level for aspects of your task report. For example, your report might generally only include errors, but you could specify that you want a list of successes and errors just for the files that DataSync attempted to delete in your destination location. |

### TaskSchedule

- Kind: structure
- Configures your DataSync task to run on a [schedule](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html) (at a minimum interval of 1 hour).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 0..256; pattern `^[a-zA-Z0-9\ \_\*\?\,\\|\^\-\/\#\s\(\)\+]*$` | Specifies your task schedule by using a cron or rate expression.<br>Use cron expressions for task schedules that run on a specific time and day. For example, the following cron expression creates a task schedule that runs at 8 AM on the first Wednesday of every month:<br>`cron(0 8 * * 3#1)`<br>Use rate expressions for task schedules that run on a regular interval. For example, the following rate expression creates a task schedule that runs every 12 hours:<br>`rate(12 hours)`<br>For information about cron and rate expression syntax, see the [Amazon EventBridge User Guide](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-scheduled-rule-pattern.html). |
| `Status` | [ScheduleStatus](shapes-1.md#schedulestatus) | no |  | Specifies whether to enable or disable your task schedule. Your schedule is enabled by default, but there can be situations where you need to disable it. For example, you might need to pause a recurring transfer to fix an issue with your task or perform maintenance on your storage system.<br>DataSync might disable your schedule automatically if your task fails repeatedly with the same error. For more information, see [TaskScheduleDetails](https://docs.aws.amazon.com/datasync/latest/userguide/API_TaskScheduleDetails.html). |

### TaskScheduleDetails

- Kind: structure
- Provides information about your DataSync [task schedule](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusUpdateTime` | timestamp | no |  | Indicates the last time the status of your task schedule changed. For example, if DataSync automatically disables your schedule because of a repeated error, you can see when the schedule was disabled. |
| `DisabledReason` | string | no | length 0..8192; pattern `^[\w\s.,'?!:;\/=\|<>()-]*$` | Provides a reason if the task schedule is disabled.<br>If your schedule is disabled by `USER`, you see a `Manually disabled by user.` message.<br>If your schedule is disabled by `SERVICE`, you see an error message to help you understand why the task keeps failing. For information on resolving DataSync errors, see [Troubleshooting issues with DataSync transfers](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-locations-tasks.html). |
| `DisabledBy` | [ScheduleDisabledBy](shapes-1.md#scheduledisabledby) | no |  | Indicates how your task schedule was disabled.<br>- `USER` - Your schedule was manually disabled by using the [UpdateTask](https://docs.aws.amazon.com/datasync/latest/userguide/API_UpdateTask.html) operation or DataSync console.<br>- `SERVICE` - Your schedule was automatically disabled by DataSync because the task failed repeatedly with the same error. |

### TaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `CREATING` |  |
| `QUEUED` |  |
| `RUNNING` |  |
| `UNAVAILABLE` |  |

### TransferMode

- Kind: enum

| Value | Description |
|---|---|
| `CHANGED` |  |
| `ALL` |  |

### Uid

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `INT_VALUE` |  |
| `NAME` |  |
| `BOTH` |  |

### VerifyMode

- Kind: enum

| Value | Description |
|---|---|
| `POINT_IN_TIME_CONSISTENT` |  |
| `ONLY_FILES_TRANSFERRED` |  |
| `NONE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
