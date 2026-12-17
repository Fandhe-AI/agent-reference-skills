---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json
---

# AWS DataSync operations (datasync) (part 1/2)

## Signature / Usage

Operations of `datasync` (sdkId `DataSync`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelTaskExecution`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: FmrsService.CancelTaskExecution
```

## Options / Props

### `CancelTaskExecution`

- Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted. File contents that're transferred to the destination might be incomplete or inconsistent with the source files.<br>However, if you start a new task execution using the same task and allow it to finish, file content on the destination will be complete and consistent. This applies to other unexpected failures that interrupt a task execution. In all of these cases, DataSync successfully completes the transfer when you start the next task execution.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CancelTaskExecution`
- CLI: `aws datasync cancel-task-execution`
- boto3: `cancel_task_execution` (client `datasync`)
- IAM actions: `datasync:CancelTaskExecution`

Request (`CancelTaskExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskExecutionArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the task execution to stop. |

Response (`CancelTaskExecutionResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateAgent`

- Activates an DataSync agent that you deploy in your storage environment. The activation process associates the agent with your Amazon Web Services account.<br>If you haven't deployed an agent yet, see [Do I need a DataSync agent?](https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html)
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateAgent`
- CLI: `aws datasync create-agent`
- boto3: `create_agent` (client `datasync`)
- IAM actions: `datasync:CreateAgent`, `datasync:TagResource`

Request (`CreateAgentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationKey` | string | yes | length 0..29; pattern `^[A-Z0-9]{5}(-[A-Z0-9]{5}){4}$` | Specifies your DataSync agent's activation key. If you don't have an activation key, see [Activating your agent](https://docs.aws.amazon.com/datasync/latest/userguide/activate-agent.html). |
| `AgentName` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | Specifies a name for your agent. We recommend specifying a name that you can remember. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least one tag for your agent. |
| `VpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{17}$` | Specifies the ID of the [VPC service endpoint](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html#datasync-in-vpc) that you're using. For example, a VPC endpoint ID looks like `vpce-01234d5aff67890e1`.<br>Important:<br>The VPC service endpoint you use must include the DataSync service name (for example, `com.amazonaws.us-east-2.datasync`).<br>The endpoint ID is informational. DataSync doesn't verify it or use it to connect to your agent. For more information, see [Using a single VPC service endpoint across multiple subnets](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html#vpc-endpoint-multiple-subnets). |
| `SubnetArns` | list<string> | no | length 1..1 | Specifies the ARN of the subnet where DataSync creates the [network interfaces](https://docs.aws.amazon.com/datasync/latest/userguide/required-network-interfaces.html) that handle data transfer traffic for your tasks. You can only specify one ARN.<br>The subnet doesn't have to be the subnet that contains your VPC service endpoint. The subnet can be one that another Amazon Web Services account shared with you through [RAM](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html), in which case the ARN must specify the account that owns the subnet. For more information, see [Using a single VPC service endpoint across multiple subnets](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html#vpc-endpoint-multiple-subnets). |
| `SecurityGroupArns` | list<string> | no | length 1..1 | Specifies the Amazon Resource Name (ARN) of the security group that allows traffic between your agent and VPC service endpoint. You can only specify one ARN.<br>The ARN must specify your own account, even when the security group was shared with you from the account that owns the VPC. The security group must belong to the same VPC as the subnet that you specify in `SubnetArns`. |

Response (`CreateAgentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AgentArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | The ARN of the agent that you just activated. Use the [ListAgents](https://docs.aws.amazon.com/datasync/latest/userguide/API_ListAgents.html) operation to return a list of agents in your Amazon Web Services account and Amazon Web Services Region. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationAzureBlob`

- Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a transfer source or destination. You can make transfers with or without a [DataSync agent](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-creating-agent) that connects to your container.<br>Before you begin, make sure you know [how DataSync accesses Azure Blob Storage](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-access) and works with [access tiers](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-access-tiers) and [blob types](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#blob-types).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationAzureBlob`
- CLI: `aws datasync create-location-azure-blob`
- boto3: `create_location_azure_blob` (client `datasync`)
- IAM actions: `datasync:CreateLocationAzureBlob`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationAzureBlobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerUrl` | string | yes | length 0..325; pattern `^https:\/\/[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}\/[a-z0-9](-?[a-z0-9]){2,62}$` | Specifies the URL of the Azure Blob Storage container involved in your transfer. |
| `AuthenticationType` | [AzureBlobAuthenticationType](shapes-1.md#azureblobauthenticationtype) | yes |  | Specifies the authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob storage using a shared access signature (SAS) or an OpenID Connect (OIDC) token. |
| `SasConfiguration` | [AzureBlobSasConfiguration](shapes-1.md#azureblobsasconfiguration) | no |  | Specifies the SAS configuration that allows DataSync to access your Azure Blob Storage.<br>Note:<br>If you provide an authentication token using `SasConfiguration`, but do not provide secret configuration details using `CmkSecretConfig` or `CustomSecretConfig`, then DataSync stores the token using your Amazon Web Services account's secrets manager secret. |
| `FederatedIdentity` | [AzureFederatedIdentityConfig](shapes-1.md#azurefederatedidentityconfig) | no |  | Specifies the federated identity configuration that allows DataSync to access your Azure Blob Storage using an OpenID Connect (OIDC) token instead of a shared access signature (SAS). Provide either `FederatedIdentity` or `SasConfiguration`, but not both. |
| `BlobType` | [AzureBlobType](shapes-1.md#azureblobtype) | no |  | Specifies the type of blob that you want your objects or files to be when transferring them into Azure Blob Storage. Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information on blob types, see the [Azure Blob Storage documentation](https://learn.microsoft.com/en-us/rest/api/storageservices/understanding-block-blobs--append-blobs--and-page-blobs). |
| `AccessTier` | [AzureAccessTier](shapes-1.md#azureaccesstier) | no |  | Specifies the access tier that you want your objects or files transferred into. This only applies when using the location as a transfer destination. For more information, see [Access tiers](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-access-tiers). |
| `Subdirectory` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}\p{C}]*$` | Specifies path segments if you want to limit your transfer to a virtual directory in your container (for example, `/my/images`). |
| `AgentArns` | list<string> | no | length 1..8 | (Optional) Specifies the Amazon Resource Name (ARN) of the DataSync agent that can connect with your Azure Blob Storage container. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for this parameter.<br>You can specify more than one agent. For more information, see [Using multiple agents for your transfer](https://docs.aws.amazon.com/datasync/latest/userguide/multiple-agents.html).<br>Note:<br>Make sure you configure this parameter correctly when you first create your storage location. You cannot add or remove agents from a storage location after you create it. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your transfer location. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, which includes the authentication token that DataSync uses to access a specific AzureBlob storage location, with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationAzureBlob` request, you provide only the KMS key ARN. DataSync uses this KMS key together with the authentication token you specify for `SasConfiguration` to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `SasConfiguration`) or `CustomSecretConfig` (without `SasConfiguration`) to provide credentials for a `CreateLocationAzureBlob` request. Do not provide both parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the authentication token for an AzureBlob storage location is stored in plain text, in Secrets Manager. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `SasConfiguration`) or `CustomSecretConfig` (without `SasConfiguration`) to provide credentials for a `CreateLocationAzureBlob` request. Do not provide both parameters for the same request. |

Response (`CreateLocationAzureBlobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the Azure Blob Storage transfer location that you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationEfs`

- Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses Amazon EFS file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-access).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationEfs`
- CLI: `aws datasync create-location-efs`
- boto3: `create_location_efs` (client `datasync`)
- IAM actions: `datasync:CreateLocationEfs`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationEfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies a mount path for your Amazon EFS file system. This is where DataSync reads or writes data on your file system (depending on if this is a source or destination location).<br>By default, DataSync uses the root directory (or [access point](https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html) if you provide one by using `AccessPointArn`). You can also include subdirectories using forward slashes (for example, `/path/to/folder`). |
| `EfsFilesystemArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):elasticfilesystem:[a-z\-0-9]+:[0-9]{12}:file-system/fs-[0-9a-f]{8,40}$` | Specifies the ARN for your Amazon EFS file system. |
| `Ec2Config` | [Ec2Config](shapes-1.md#ec2config) | yes |  | Specifies the subnet and security groups DataSync uses to connect to one of your Amazon EFS file system's [mount targets](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html). |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies the key-value pair that represents a tag that you want to add to the resource. The value can be an empty string. This value helps you manage, filter, and search for your resources. We recommend that you create a name tag for your location. |
| `AccessPointArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):elasticfilesystem:[a-z\-0-9]+:[0-9]{12}:access-point/fsap-[0-9a-f]{8,40}$` | Specifies the Amazon Resource Name (ARN) of the access point that DataSync uses to mount your Amazon EFS file system.<br>For more information, see [Accessing restricted file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam). |
| `FileSystemAccessRoleArn` | string | no | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | Specifies an Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file system.<br>For information on creating this role, see [Creating a DataSync IAM role for file system access](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam-role). |
| `InTransitEncryption` | [EfsInTransitEncryption](shapes-1.md#efsintransitencryption) | no |  | Specifies whether you want DataSync to use Transport Layer Security (TLS) 1.2 encryption when it transfers data to or from your Amazon EFS file system.<br>If you specify an access point using `AccessPointArn` or an IAM role using `FileSystemAccessRoleArn`, you must set this parameter to `TLS1_2`. |

Response (`CreateLocationEfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the Amazon EFS file system location that you create. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationFsxLustre`

- Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses FSx for Lustre file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-lustre-location.html#create-lustre-location-access).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationFsxLustre`
- CLI: `aws datasync create-location-fsx-lustre`
- boto3: `create_location_fsx_lustre` (client `datasync`)
- IAM actions: `datasync:CreateLocationFsxLustre`, `datasync:TagResource`

Request (`CreateLocationFsxLustreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FsxFilesystemArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:file-system/fs-[0-9a-f]+$` | Specifies the Amazon Resource Name (ARN) of the FSx for Lustre file system. |
| `SecurityGroupArns` | list<string> | yes | length 1..5 | Specifies the Amazon Resource Names (ARNs) of up to five security groups that provide access to your FSx for Lustre file system.<br>The security groups must be able to access the file system's ports. The file system must also allow access from the security groups. For information about file system access, see the [Amazon FSx for Lustre User Guide](https://docs.aws.amazon.com/fsx/latest/LustreGuide/limit-access-security-groups.html). |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies a mount path for your FSx for Lustre file system. The path can include subdirectories.<br>When the location is used as a source, DataSync reads data from the mount path. When the location is used as a destination, DataSync writes data to the mount path. If you don't include this parameter, DataSync uses the file system's root directory (`/`). |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your location. |

Response (`CreateLocationFsxLustreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the FSx for Lustre file system location that you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationFsxOntap`

- Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses FSx for ONTAP file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html#create-ontap-location-access).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationFsxOntap`
- CLI: `aws datasync create-location-fsx-ontap`
- boto3: `create_location_fsx_ontap` (client `datasync`)
- IAM actions: `datasync:CreateLocationFsxOntap`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationFsxOntapRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [FsxProtocol](shapes-1.md#fsxprotocol) | yes |  |  |
| `SecurityGroupArns` | list<string> | yes | length 1..5 | Specifies the Amazon EC2 security groups that provide access to your file system's preferred subnet.<br>The security groups must allow outbound traffic on the following ports (depending on the protocol you use):<br>- Network File System (NFS): TCP ports 111, 635, and 2049<br>- Server Message Block (SMB): TCP port 445<br>Your file system's security groups must also allow inbound traffic on the same ports. |
| `StorageVirtualMachineArn` | string | yes | length 0..162; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:storage-virtual-machine/fs-[0-9a-f]+/svm-[0-9a-f]{17,}$` | Specifies the ARN of the storage virtual machine (SVM) in your file system where you want to copy data to or from. |
| `Subdirectory` | string | no | length 0..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies a path to the file share in the SVM where you want to transfer data to or from.<br>You can specify a junction path (also known as a mount point), qtree path (for NFS file shares), or share name (for SMB file shares). For example, your mount path might be `/vol1`, `/vol1/tree1`, or `/share1`.<br>Note:<br>Don't specify a junction path in the SVM's root volume. For more information, see [Managing FSx for ONTAP storage virtual machines](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-svms.html) in the Amazon FSx for NetApp ONTAP User Guide. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your location. |

Response (`CreateLocationFsxOntapResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the FSx for ONTAP file system location that you create. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationFsxOpenZfs`

- Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses FSx for OpenZFS file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-openzfs-location.html#create-openzfs-access).<br>Note:<br>Request parameters related to `SMB` aren't supported with the `CreateLocationFsxOpenZfs` operation.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationFsxOpenZfs`
- CLI: `aws datasync create-location-fsx-open-zfs`
- boto3: `create_location_fsx_open_zfs` (client `datasync`)
- IAM actions: `datasync:CreateLocationFsxOpenZfs`, `datasync:TagResource`

Request (`CreateLocationFsxOpenZfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FsxFilesystemArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:file-system/fs-[0-9a-f]+$` | The Amazon Resource Name (ARN) of the FSx for OpenZFS file system. |
| `Protocol` | [FsxProtocol](shapes-1.md#fsxprotocol) | yes |  | The type of protocol that DataSync uses to access your file system. |
| `SecurityGroupArns` | list<string> | yes | length 1..5 | The ARNs of the security groups that are used to configure the FSx for OpenZFS file system. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,4096}$` | A subdirectory in the location's path that must begin with `/fsx`. DataSync uses this subdirectory to read or write data (depending on whether the file system is a source or destination location). |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | The key-value pair that represents a tag that you want to add to the resource. The value can be an empty string. This value helps you manage, filter, and search for your resources. We recommend that you create a name tag for your location. |

Response (`CreateLocationFsxOpenZfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the FSx for OpenZFS file system location that you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationFsxWindows`

- Creates a transfer location for an Amazon FSx for Windows File Server file system. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses FSx for Windows File Server file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-fsx-location.html#create-fsx-location-access).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationFsxWindows`
- CLI: `aws datasync create-location-fsx-windows`
- boto3: `create_location_fsx_windows` (client `datasync`)
- IAM actions: `datasync:CreateLocationFsxWindows`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationFsxWindowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies a mount path for your file system using forward slashes. This is where DataSync reads or writes data (depending on if this is a source or destination location). |
| `FsxFilesystemArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:file-system/fs-[0-9a-f]+$` | Specifies the Amazon Resource Name (ARN) for the FSx for Windows File Server file system. |
| `SecurityGroupArns` | list<string> | yes | length 1..5 | Specifies the ARNs of the Amazon EC2 security groups that provide access to your file system's preferred subnet.<br>The security groups that you specify must be able to communicate with your file system's security groups. For information about configuring security groups for file system access, see the [Amazon FSx for Windows File Server User Guide](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/limit-access-security-groups.html).<br>Note:<br>If you choose a security group that doesn't allow connections from within itself, do one of the following:<br>- Configure the security group to allow it to communicate within itself.<br>- Choose a different security group that can communicate with the mount target's security group. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your location. |
| `User` | string | yes | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies the user with the permissions to mount and access the files, folders, and file metadata in your FSx for Windows File Server file system.<br>For information about choosing a user with the right level of access for your transfer, see [required permissions](https://docs.aws.amazon.com/datasync/latest/userguide/create-fsx-location.html#create-fsx-windows-location-permissions) for FSx for Windows File Server locations. |
| `Domain` | string | no | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | Specifies the name of the Windows domain that the FSx for Windows File Server file system belongs to.<br>If you have multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects to the right file system. |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; sensitive | Specifies the password of the user with the permissions to mount and access the files, folders, and file metadata in your FSx for Windows File Server file system. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, which includes the password that DataSync uses to access a specific FSx Windows storage location, with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationFsxWindows` request, you provide only the KMS key ARN. DataSync uses this KMS key together with the `Password` you specify for to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `Password`) or `CustomSecretConfig` (without `Password`) to provide credentials for a `CreateLocationFsxWindows` request. Do not provide both parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the password for an FSx for Windows File Server storage location is stored in plain text, in Secrets Manager. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `Password`) or `CustomSecretConfig` (without `Password`) to provide credentials for a `CreateLocationFsxWindows` request. Do not provide both parameters for the same request. |

Response (`CreateLocationFsxWindowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the FSx for Windows File Server file system location you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationHdfs`

- Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses HDFS clusters](https://docs.aws.amazon.com/datasync/latest/userguide/create-hdfs-location.html#accessing-hdfs).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationHdfs`
- CLI: `aws datasync create-location-hdfs`
- boto3: `create_location_hdfs` (client `datasync`)
- IAM actions: `datasync:CreateLocationHdfs`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationHdfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | A subdirectory in the HDFS cluster. This subdirectory is used to read data from or write data to the HDFS cluster. If the subdirectory isn't specified, it will default to `/`. |
| `NameNodes` | list<[HdfsNameNode](shapes-1.md#hdfsnamenode)> | yes | length 1.. | The NameNode that manages the HDFS namespace. The NameNode performs operations such as opening, closing, and renaming files and directories. The NameNode contains the information to map blocks of data to the DataNodes.<br>The number of NameNodes you can specify depends on the task mode:<br>- Enhanced mode – You can specify multiple NameNodes for HDFS High Availability (HA) configurations.<br>- Basic mode – You can specify only one NameNode. |
| `BlockSize` | integer | no | range 1048576..1073741824 | The size of data blocks to write into the HDFS cluster. The block size must be a multiple of 512 bytes. The default block size is 128 mebibytes (MiB). |
| `ReplicationFactor` | integer | no | range 1..512 | The number of DataNodes to replicate the data to when writing to the HDFS cluster. By default, data is replicated to three DataNodes. |
| `KmsKeyProviderUri` | string | no | length 1..255; pattern `^kms:\/\/http[s]?@(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])(;(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9]))*:[0-9]{1,5}\/kms$` | The URI of the HDFS cluster's Key Management Server (KMS). |
| `QopConfiguration` | [QopConfiguration](shapes-1.md#qopconfiguration) | no |  | The Quality of Protection (QOP) configuration specifies the Remote Procedure Call (RPC) and data transfer protection settings configured on the Hadoop Distributed File System (HDFS) cluster. If `QopConfiguration` isn't specified, `RpcProtection` and `DataTransferProtection` default to `PRIVACY`. If you set `RpcProtection` or `DataTransferProtection`, the other parameter assumes the same value. |
| `AuthenticationType` | [HdfsAuthenticationType](shapes-1.md#hdfsauthenticationtype) | yes |  | The type of authentication used to determine the identity of the user. |
| `SimpleUser` | string | no | length 1..256; pattern `^[_.A-Za-z0-9][-_.A-Za-z0-9]*$` | The user name used to identify the client on the host operating system.<br>Note:<br>If `SIMPLE` is specified for `AuthenticationType`, this parameter is required. |
| `KerberosPrincipal` | string | no | length 1..256; pattern `^.+$` | The Kerberos principal with access to the files and folders on the HDFS cluster.<br>Note:<br>If `KERBEROS` is specified for `AuthenticationType`, this parameter is required. |
| `KerberosKeytab` | blob | no | length 0..65536 | The Kerberos key table (keytab) that contains mappings between the defined Kerberos principal and the encrypted keys. You can load the keytab from a file by providing the file's address.<br>Note:<br>If `KERBEROS` is specified for `AuthenticationType`, this parameter is required. |
| `KerberosKrb5Conf` | blob | no | length 0..131072 | The `krb5.conf` file that contains the Kerberos configuration information. You can load the `krb5.conf` file by providing the file's address. If you're using the CLI, it performs the base64 encoding for you. Otherwise, provide the base64-encoded text.<br>Note:<br>If `KERBEROS` is specified for `AuthenticationType`, this parameter is required. |
| `AgentArns` | list<string> | yes | length 1..8 | The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your HDFS cluster. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | The key-value pair that represents the tag that you want to add to the location. The value can be an empty string. We recommend using tags to name your resources. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, which includes the Kerberos keytab that DataSync uses to access a specific Hadoop Distributed File System (HDFS) storage location, with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationHdfs` request, you provide only the KMS key ARN. DataSync uses this KMS key together with the `KerberosKeytab` you specify for to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `KerberosKeytab`) or `CustomSecretConfig` (without `KerberosKeytab`) to provide credentials for a `CreateLocationHdfs` request. Do not provide both parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the Kerberos keytab for the HDFS storage location is stored in binary, in Secrets Manager. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `KerberosKeytab`) or `CustomSecretConfig` (without `KerberosKeytab`) to provide credentials for a `CreateLocationHdfs` request. Do not provide both parameters for the same request. |

Response (`CreateLocationHdfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the source HDFS cluster location that you create. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationNfs`

- Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync [accesses NFS file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-nfs-location.html#accessing-nfs).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationNfs`
- CLI: `aws datasync create-location-nfs`
- boto3: `create_location_nfs` (client `datasync`)
- IAM actions: `datasync:CreateLocationNfs`, `datasync:TagResource`

Request (`CreateLocationNfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | yes | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]+$` | Specifies the export path in your NFS file server that you want DataSync to mount.<br>This path (or a subdirectory of the path) is where DataSync transfers data to or from. For information on configuring an export for DataSync, see [Accessing NFS file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-nfs-location.html#accessing-nfs). |
| `ServerHostname` | string | yes | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the DNS name or IP address (IPv4 or IPv6) of the NFS file server that your DataSync agent connects to. |
| `OnPremConfig` | [OnPremConfig](shapes-1.md#onpremconfig) | yes |  | Specifies the Amazon Resource Name (ARN) of the DataSync agent that can connect to your NFS file server.<br>You can specify more than one agent. For more information, see [Using multiple DataSync agents](https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html#multiple-agents). |
| `MountOptions` | [NfsMountOptions](shapes-1.md#nfsmountoptions) | no |  | Specifies the options that DataSync can use to mount your NFS file server. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your location. |

Response (`CreateLocationNfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the transfer location that you created for your NFS file server. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationObjectStorage`

- Creates a transfer location for an object storage system. DataSync can use this location as a source or destination for transferring data. You can make transfers with or without a [DataSync agent](https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html#when-agent-required).<br>Before you begin, make sure that you understand the [prerequisites](https://docs.aws.amazon.com/datasync/latest/userguide/create-object-location.html#create-object-location-prerequisites) for DataSync to work with object storage systems.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationObjectStorage`
- CLI: `aws datasync create-location-object-storage`
- boto3: `create_location_object_storage` (client `datasync`)
- IAM actions: `datasync:CreateLocationObjectStorage`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationObjectStorageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerHostname` | string | yes | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the domain name or IP address (IPv4 or IPv6) of the object storage server that your DataSync agent connects to. |
| `ServerPort` | integer | no | range 1..65536 | Specifies the port that your object storage server accepts inbound network traffic on (for example, port 443). |
| `ServerProtocol` | [ObjectStorageServerProtocol](shapes-1.md#objectstorageserverprotocol) | no |  | Specifies the protocol that your object storage server uses to communicate. If not specified, the default value is `HTTPS`. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies the object prefix for your object storage server. If this is a source location, DataSync only copies objects with this prefix. If this is a destination location, DataSync writes all objects with this prefix. |
| `BucketName` | string | yes | length 3..63; pattern `^[a-zA-Z0-9_\-\+\.\(\)\$\p{Zs}]+$` | Specifies the name of the object storage bucket involved in the transfer. |
| `AccessKey` | string | no | length 0..200; pattern `^.*$` | Specifies the access key (for example, a user name) if credentials are required to authenticate with the object storage server. |
| `SecretKey` | string | no | length 0..200; pattern `^.*$`; sensitive | Specifies the secret key (for example, a password) if credentials are required to authenticate with the object storage server.<br>Note:<br>If you provide a secret using `SecretKey`, but do not provide secret configuration details using `CmkSecretConfig` or `CustomSecretConfig`, then DataSync stores the token using your Amazon Web Services account's Secrets Manager secret. |
| `FederatedIdentity` | [ObjectStorageFederatedIdentityConfig](shapes-1.md#objectstoragefederatedidentityconfig) | no |  | Specifies the federated identity configuration that allows DataSync to access your object storage using an OpenID Connect (OIDC) token instead of a long-term access key and secret key. Provide either `FederatedIdentity` or the `AccessKey`/`SecretKey` credentials, but not both. |
| `AgentArns` | list<string> | no | length 1..8 | (Optional) Specifies the Amazon Resource Names (ARNs) of the DataSync agents that can connect with your object storage system. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for this parameter.<br>Note:<br>Make sure you configure this parameter correctly when you first create your storage location. You cannot add or remove agents from a storage location after you create it. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies the key-value pair that represents a tag that you want to add to the resource. Tags can help you manage, filter, and search for your resources. We recommend creating a name tag for your location. |
| `ServerCertificate` | blob | no | length 0..32768 | Specifies a certificate chain for DataSync to authenticate with your object storage system if the system uses a private or self-signed certificate authority (CA). You must specify a single `.pem` file with a full certificate chain (for example, `file:///home/user/.ssh/object_storage_certificates.pem`).<br>The certificate chain might include:<br>- The object storage system's certificate<br>- All intermediate certificates (if there are any)<br>- The root certificate of the signing CA<br>You can concatenate your certificates into a `.pem` file (which can be up to 32768 bytes before base64 encoding). The following example `cat` command creates an `object_storage_certificates.pem` file that includes three certificates:<br>`cat object_server_certificate.pem intermediate_certificate.pem ca_root_certificate.pem > object_storage_certificates.pem`<br>To use this parameter, configure `ServerProtocol` to `HTTPS`. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, which includes the `SecretKey` that DataSync uses to access a specific object storage location, with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationObjectStorage` request, you provide only the KMS key ARN. DataSync uses this KMS key together with the value you specify for the `SecretKey` parameter to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `SecretKey`) or `CustomSecretConfig` (without `SecretKey`) to provide credentials for a `CreateLocationObjectStorage` request. Do not provide both parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the secret key for a specific object storage location is stored in plain text, in Secrets Manager. This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `SecretKey`) or `CustomSecretConfig` (without `SecretKey`) to provide credentials for a `CreateLocationObjectStorage` request. Do not provide both parameters for the same request. |

Response (`CreateLocationObjectStorageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the object storage system location that you create. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationS3`

- Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or destination for transferring data.<br>Important:<br>Before you begin, make sure that you read the following topics:<br>- [Storage class considerations with Amazon S3 locations](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes)<br>- [Evaluating S3 request costs when using DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#create-s3-location-s3-requests)<br>For more information, see [Configuring transfers with Amazon S3](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationS3`
- CLI: `aws datasync create-location-s3`
- boto3: `create_location_s3` (client `datasync`)
- IAM actions: `datasync:CreateLocationS3`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationS3Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies a prefix in the S3 bucket that DataSync reads from or writes to (depending on whether the bucket is a source or destination location).<br>Note:<br>DataSync can't transfer objects with a prefix that begins with a slash (`/`) or includes `//`, `/./`, or `/../` patterns. For example:<br>- `/photos`<br>- `photos//2006/January`<br>- `photos/./2006/February`<br>- `photos/../2006/March` |
| `S3BucketArn` | string | yes | length 0..268; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:[a-z\-0-9]*:[0-9]{12}:accesspoint[/:][a-zA-Z0-9\-.]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3-outposts:[a-z\-0-9]+:[0-9]{12}:outpost[/:][a-zA-Z0-9\-]{1,63}[/:]accesspoint[/:][a-zA-Z0-9\-]{1,63}$\|^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):s3:::[a-zA-Z0-9.\-_]{1,255}$` | Specifies the ARN of the S3 bucket that you want to use as a location. (When creating your DataSync task later, you specify whether this location is a transfer source or destination.)<br>If your S3 bucket is located on an Outposts resource, you must specify an Amazon S3 access point. For more information, see [Managing data access with Amazon S3 access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) in the Amazon S3 User Guide. |
| `S3StorageClass` | [S3StorageClass](shapes-1.md#s3storageclass) | no |  | Specifies the storage class that you want your objects to use when Amazon S3 is a transfer destination.<br>For buckets in Amazon Web Services Regions, the storage class defaults to `STANDARD`. For buckets on Outposts, the storage class defaults to `OUTPOSTS`.<br>For more information, see [Storage class considerations with Amazon S3 transfers](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes). |
| `S3Config` | [S3Config](shapes-1.md#s3config) | yes |  |  |
| `AgentArns` | list<string> | no | length 1..8 | (Amazon S3 on Outposts only) Specifies the Amazon Resource Name (ARN) of the DataSync agent on your Outpost.<br>For more information, see [Deploy your DataSync agent on Outposts](https://docs.aws.amazon.com/datasync/latest/userguide/deploy-agents.html#outposts-agent). |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your transfer location. |

Response (`CreateLocationS3Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the S3 location that you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLocationSmb`

- Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a source or destination for transferring data.<br>Before you begin, make sure that you understand how DataSync accesses SMB file servers. For more information, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateLocationSmb`
- CLI: `aws datasync create-location-smb`
- boto3: `create_location_smb` (client `datasync`)
- IAM actions: `datasync:CreateLocationSmb`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateLocationSmbRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subdirectory` | string | yes | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies the name of the share exported by your SMB file server where DataSync will read or write data. You can include a subdirectory in the share path (for example, `/path/to/subdirectory`). Make sure that other SMB clients in your network can also mount this path.<br>To copy all data in the subdirectory, DataSync must be able to mount the SMB share and access all of its data. For more information, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `ServerHostname` | string | yes | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the domain name or IP address (IPv4 or IPv6) of the SMB file server that your DataSync agent connects to.<br>Note:<br>If you're using Kerberos authentication, you must specify a domain name. |
| `User` | string | no | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies the user that can mount and access the files, folders, and file metadata in your SMB file server. This parameter applies only if `AuthenticationType` is set to `NTLM`.<br>For information about choosing a user with the right level of access for your transfer, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `Domain` | string | no | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | Specifies the Windows domain name that your SMB file server belongs to. This parameter applies only if `AuthenticationType` is set to `NTLM`.<br>If you have multiple domains in your environment, configuring this parameter makes sure that DataSync connects to the right file server. |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; sensitive | Specifies the password of the user who can mount your SMB file server and has permission to access the files and folders involved in your transfer. This parameter applies only if `AuthenticationType` is set to `NTLM`. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, either a `Password` or `KerberosKeytab` (for `NTLM` (default) and `KERBEROS` authentication types, respectively) that DataSync uses to access a specific SMB storage location, with a customer-managed KMS key.<br>When you include this parameter as part of a `CreateLocationSmbRequest` request, you provide only the KMS key ARN. DataSync uses this KMS key together with either the `Password` or `KerberosKeytab` you specify to create a DataSync-managed secret to store the location access credentials.<br>Make sure that DataSync has permission to access the KMS key that you specify. For more information, see [Using a service-managed secret encrypted with a custom KMS key](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#service-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with either `Password` or `KerberosKeytab`) or `CustomSecretConfig` (without any `Password` and `KerberosKeytab`) to provide credentials for a `CreateLocationSmbRequest` request. Do not provide both `CmkSecretConfig` and `CustomSecretConfig` parameters for the same request. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed Secrets Manager secret where the SMB storage location credentials is stored in Secrets Manager as plain text (for `Password`) or binary (for `KerberosKeytab`). This configuration includes the secret ARN, and the ARN for an IAM role that provides access to the secret. For more information, see [Using a secret that you manage](https://docs.aws.amazon.com/datasync/latest/userguide/location-credentials.html#custom-secret-custom-key).<br>Note:<br>You can use either `CmkSecretConfig` (with `SasConfiguration`) or `CustomSecretConfig` (without `SasConfiguration`) to provide credentials for a `CreateLocationSmbRequest` request. Do not provide both parameters for the same request. |
| `AgentArns` | list<string> | yes | length 1..8 | Specifies the DataSync agent (or agents) that can connect to your SMB file server. You specify an agent by using its Amazon Resource Name (ARN). |
| `MountOptions` | [SmbMountOptions](shapes-1.md#smbmountoptions) | no |  | Specifies the version of the SMB protocol that DataSync uses to access your SMB file server. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We recommend creating at least a name tag for your location. |
| `AuthenticationType` | [SmbAuthenticationType](shapes-1.md#smbauthenticationtype) | no |  | Specifies the authentication protocol that DataSync uses to connect to your SMB file server. DataSync supports `NTLM` (default) and `KERBEROS` authentication.<br>For more information, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `DnsIpAddresses` | list<string> | no | length 0..2 | Specifies the IPv4 or IPv6 addresses for the DNS servers that your SMB file server belongs to. This parameter applies only if `AuthenticationType` is set to `KERBEROS`.<br>If you have multiple domains in your environment, configuring this parameter makes sure that DataSync connects to the right SMB file server. |
| `KerberosPrincipal` | string | no | length 1..256; pattern `^.+$` | Specifies a Kerberos principal, which is an identity in your Kerberos realm that has permission to access the files, folders, and file metadata in your SMB file server.<br>A Kerberos principal might look like `HOST/kerberosuser@MYDOMAIN.ORG`.<br>Principal names are case sensitive. Your DataSync task execution will fail if the principal that you specify for this parameter doesn’t exactly match the principal that you use to create the keytab file. |
| `KerberosKeytab` | blob | no | length 0..65536 | Specifies your Kerberos key table (keytab) file, which includes mappings between your Kerberos principal and encryption keys.<br>To avoid task execution errors, make sure that the Kerberos principal that you use to create the keytab file matches exactly what you specify for `KerberosPrincipal`. |
| `KerberosKrb5Conf` | blob | no | length 0..131072 | Specifies a Kerberos configuration file (`krb5.conf`) that defines your Kerberos realm configuration.<br>The file must be base64 encoded. If you're using the CLI, the encoding is done for you. |

Response (`CreateLocationSmbResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the SMB location that you created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateTask`

- Configures a task, which defines where and how DataSync transfers your data.<br>A task includes a source location, destination location, and transfer options (such as bandwidth limits, scheduling, and more).<br>Important:<br>If you're planning to transfer data to or from an Amazon S3 location, review [how DataSync can affect your S3 request charges](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#create-s3-location-s3-requests) and the [DataSync pricing page](http://aws.amazon.com/datasync/pricing/) before you begin.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.CreateTask`
- CLI: `aws datasync create-task`
- boto3: `create_task` (client `datasync`)
- IAM actions: `datasync:CreateTask`, `datasync:TagResource`, `iam:PassRole`

Request (`CreateTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceLocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of your transfer's source location. |
| `DestinationLocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of your transfer's destination location. |
| `CloudWatchLogGroupArn` | string | no | length 0..562; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):logs:[a-z\-0-9]+:[0-9]{12}:log-group:([^:\*]*)(:\*)?$` | Specifies the Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task.<br>For Enhanced mode tasks, you don't need to specify anything. DataSync automatically sends logs to a CloudWatch log group named `/aws/datasync`. |
| `Name` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | Specifies the name of your task. |
| `Options` | [Options](shapes-1.md#options) | no |  | Specifies your task's settings, such as preserving file metadata, verifying data integrity, among other options. |
| `Excludes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies exclude filters that define the files, objects, and folders in your source location that you don't want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `Schedule` | [TaskSchedule](shapes-1.md#taskschedule) | no |  | Specifies a schedule for when you want your task to run. For more information, see [Scheduling your task](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html). |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies the tags that you want to apply to your task.<br>Tags are key-value pairs that help you manage, filter, and search for your DataSync resources. |
| `Includes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies include filters that define the files, objects, and folders in your source location that you want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `ManifestConfig` | [ManifestConfig](shapes-1.md#manifestconfig) | no |  | Configures a manifest, which is a list of files or objects that you want DataSync to transfer. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).<br>When using this parameter, your caller identity (the role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission. |
| `TaskReportConfig` | [TaskReportConfig](shapes-1.md#taskreportconfig) | no |  | Specifies how you want to configure a task report, which provides detailed information about your DataSync transfer. For more information, see [Monitoring your DataSync transfers with task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).<br>When using this parameter, your caller identity (the role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission. |
| `TaskMode` | [TaskMode](shapes-1.md#taskmode) | no |  | Specifies one of the following task modes for your data transfer:<br>- `ENHANCED` - Transfer virtually unlimited numbers of objects with higher performance than Basic mode. Enhanced mode tasks optimize the data transfer process by listing, preparing, transferring, and verifying data in parallel. Enhanced mode is currently available for all transfers except those that use Amazon S3 on Outposts.<br>Note:<br>To create an Enhanced mode task, the IAM role that you use to call the `CreateTask` operation must have the `iam:CreateServiceLinkedRole` permission.<br>- `BASIC` (default) - Transfer files or objects between Amazon Web Services storage and all other supported DataSync locations. Basic mode tasks are subject to [quotas](https://docs.aws.amazon.com/datasync/latest/userguide/datasync-limits.html) on the number of files, objects, and directories in a dataset. Basic mode sequentially prepares, transfers, and verifies data, making it slower than Enhanced mode for most workloads.<br>For more information, see [Understanding task mode differences](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html#task-mode-differences). |

Response (`CreateTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the task. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteAgent`

- Removes an DataSync agent resource from your Amazon Web Services account.<br>Keep in mind that this operation (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to [activate a new agent](https://docs.aws.amazon.com/datasync/latest/userguide/activate-agent.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DeleteAgent`
- CLI: `aws datasync delete-agent`
- boto3: `delete_agent` (client `datasync`)
- IAM actions: `datasync:DeleteAgent`

Request (`DeleteAgentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the agent to delete. Use the `ListAgents` operation to return a list of agents for your account and Amazon Web Services Region. |

Response (`DeleteAgentResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteLocation`

- Deletes a transfer location resource from DataSync.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DeleteLocation`
- CLI: `aws datasync delete-location`
- boto3: `delete_location` (client `datasync`)
- IAM actions: `datasync:DeleteLocation`

Request (`DeleteLocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the location to delete. |

Response (`DeleteLocationResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteTask`

- Deletes a transfer task resource from DataSync.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DeleteTask`
- CLI: `aws datasync delete-task`
- boto3: `delete_task` (client `datasync`)
- IAM actions: `datasync:DeleteTask`

Request (`DeleteTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the task that you want to delete. |

Response (`DeleteTaskResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeAgent`

- Returns information about an DataSync agent, such as its name, service endpoint type, and status.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeAgent`
- CLI: `aws datasync describe-agent`
- boto3: `describe_agent` (client `datasync`)
- IAM actions: `datasync:DescribeAgent`

Request (`DescribeAgentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the DataSync agent that you want information about. |

Response (`DescribeAgentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AgentArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | The ARN of the agent. |
| `Name` | string | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The name of the agent. |
| `Status` | [AgentStatus](shapes-1.md#agentstatus) |  | The status of the agent.<br>- If the status is `ONLINE`, the agent is configured properly and ready to use.<br>- If the status is `OFFLINE`, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a few reasons. For more information, see [What do I do if my agent is offline?](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-agents.html#troubleshoot-agent-offline) |
| `LastConnectionTime` | timestamp |  | The last time that the agent was communicating with the DataSync service. |
| `CreationTime` | timestamp |  | The time that the agent was [activated](https://docs.aws.amazon.com/datasync/latest/userguide/activate-agent.html). |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) |  | The type of [service endpoint](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html) that your agent is connected to. |
| `PrivateLinkConfig` | [PrivateLinkConfig](shapes-1.md#privatelinkconfig) |  | The network configuration that the agent uses when connecting to a [VPC service endpoint](https://docs.aws.amazon.com/datasync/latest/userguide/choose-service-endpoint.html#choose-service-endpoint-vpc). |
| `Platform` | [Platform](shapes-1.md#platform) |  | The platform-related details about the agent, such as the version number. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationAzureBlob`

- Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationAzureBlob`
- CLI: `aws datasync describe-location-azure-blob`
- boto3: `describe_location_azure_blob` (client `datasync`)
- IAM actions: `datasync:DescribeLocationAzureBlob`

Request (`DescribeLocationAzureBlobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of your Azure Blob Storage transfer location. |

Response (`DescribeLocationAzureBlobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of your Azure Blob Storage transfer location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URL of the Azure Blob Storage container involved in your transfer. |
| `AuthenticationType` | [AzureBlobAuthenticationType](shapes-1.md#azureblobauthenticationtype) |  | The authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob storage using a shared access signature (SAS) or an OpenID Connect (OIDC) token. |
| `FederatedIdentity` | [AzureFederatedIdentityConfig](shapes-1.md#azurefederatedidentityconfig) |  | The federated identity configuration that DataSync uses to access your Azure Blob Storage using an OpenID Connect (OIDC) token. |
| `BlobType` | [AzureBlobType](shapes-1.md#azureblobtype) |  | The type of blob that you want your objects or files to be when transferring them into Azure Blob Storage. Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information on blob types, see the [Azure Blob Storage documentation](https://learn.microsoft.com/en-us/rest/api/storageservices/understanding-block-blobs--append-blobs--and-page-blobs). |
| `AccessTier` | [AzureAccessTier](shapes-1.md#azureaccesstier) |  | The access tier that you want your objects or files transferred into. This only applies when using the location as a transfer destination. For more information, see [Access tiers](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-access-tiers). |
| `AgentArns` | list<string> | length 1..8 | The ARNs of the DataSync agents that can connect with your Azure Blob Storage container. |
| `CreationTime` | timestamp |  | The time that your Azure Blob Storage transfer location was created. |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as an authentication token that DataSync uses to access a specific storage location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as an authentication token that DataSync uses to access a specific storage location, with a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) |  | Describes configuration information for a customer-managed secret, such as an authentication token that DataSync uses to access a specific storage location, with a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationEfs`

- Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationEfs`
- CLI: `aws datasync describe-location-efs`
- boto3: `describe_location_efs` (client `datasync`)
- IAM actions: `datasync:DescribeLocationEfs`

Request (`DescribeLocationEfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the Amazon EFS file system location that you want information about. |

Response (`DescribeLocationEfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the Amazon EFS file system location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URL of the Amazon EFS file system location. |
| `Ec2Config` | [Ec2Config](shapes-1.md#ec2config) |  |  |
| `CreationTime` | timestamp |  | The time that the location was created. |
| `AccessPointArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):elasticfilesystem:[a-z\-0-9]+:[0-9]{12}:access-point/fsap-[0-9a-f]{8,40}$` | The ARN of the access point that DataSync uses to access the Amazon EFS file system.<br>For more information, see [Accessing restricted file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam). |
| `FileSystemAccessRoleArn` | string | length 0..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$` | The Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file system.<br>For more information, see [Creating a DataSync IAM role for file system access](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam-role). |
| `InTransitEncryption` | [EfsInTransitEncryption](shapes-1.md#efsintransitencryption) |  | Indicates whether DataSync uses Transport Layer Security (TLS) encryption when transferring data to or from the Amazon EFS file system. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationFsxLustre`

- Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationFsxLustre`
- CLI: `aws datasync describe-location-fsx-lustre`
- boto3: `describe_location_fsx_lustre` (client `datasync`)
- IAM actions: `datasync:DescribeLocationFsxLustre`

Request (`DescribeLocationFsxLustreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the FSx for Lustre location to describe. |

Response (`DescribeLocationFsxLustreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the FSx for Lustre location that was described. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URI of the FSx for Lustre location that was described. |
| `SecurityGroupArns` | list<string> | length 1..5 | The Amazon Resource Names (ARNs) of the security groups that are configured for the FSx for Lustre file system. |
| `CreationTime` | timestamp |  | The time that the FSx for Lustre location was created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationFsxOntap`

- Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is configured.<br>Note:<br>If your location uses SMB, the `DescribeLocationFsxOntap` operation doesn't actually return a `Password`.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationFsxOntap`
- CLI: `aws datasync describe-location-fsx-ontap`
- boto3: `describe_location_fsx_ontap` (client `datasync`)
- IAM actions: `datasync:DescribeLocationFsxOntap`

Request (`DescribeLocationFsxOntapRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the FSx for ONTAP file system location that you want information about. |

Response (`DescribeLocationFsxOntapResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreationTime` | timestamp |  | The time that the location was created. |
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the FSx for ONTAP file system location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The uniform resource identifier (URI) of the FSx for ONTAP file system location. |
| `Protocol` | [FsxProtocol](shapes-1.md#fsxprotocol) |  |  |
| `SecurityGroupArns` | list<string> | length 1..5 | The security groups that DataSync uses to access your FSx for ONTAP file system. |
| `StorageVirtualMachineArn` | string | length 0..162; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:storage-virtual-machine/fs-[0-9a-f]+/svm-[0-9a-f]{17,}$` | The ARN of the storage virtual machine (SVM) on your FSx for ONTAP file system where you're copying data to or from. |
| `FsxFilesystemArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):fsx:[a-z\-0-9]+:[0-9]{12}:file-system/fs-[0-9a-f]+$` | The ARN of the FSx for ONTAP file system. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationFsxOpenZfs`

- Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is configured.<br>Note:<br>Response elements related to `SMB` aren't supported with the `DescribeLocationFsxOpenZfs` operation.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationFsxOpenZfs`
- CLI: `aws datasync describe-location-fsx-open-zfs`
- boto3: `describe_location_fsx_open_zfs` (client `datasync`)
- IAM actions: `datasync:DescribeLocationFsxOpenZfs`

Request (`DescribeLocationFsxOpenZfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the FSx for OpenZFS location to describe. |

Response (`DescribeLocationFsxOpenZfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the FSx for OpenZFS location that was described. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The uniform resource identifier (URI) of the FSx for OpenZFS location that was described.<br>Example: `fsxz://us-west-2.fs-1234567890abcdef02/fsx/folderA/folder` |
| `SecurityGroupArns` | list<string> | length 1..5 | The ARNs of the security groups that are configured for the FSx for OpenZFS file system. |
| `Protocol` | [FsxProtocol](shapes-1.md#fsxprotocol) |  | The type of protocol that DataSync uses to access your file system. |
| `CreationTime` | timestamp |  | The time that the FSx for OpenZFS location was created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationFsxWindows`

- Provides details about how an DataSync transfer location for an Amazon FSx for Windows File Server file system is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationFsxWindows`
- CLI: `aws datasync describe-location-fsx-windows`
- boto3: `describe_location_fsx_windows` (client `datasync`)
- IAM actions: `datasync:DescribeLocationFsxWindows`

Request (`DescribeLocationFsxWindowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the FSx for Windows File Server location. |

Response (`DescribeLocationFsxWindowsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the FSx for Windows File Server location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The uniform resource identifier (URI) of the FSx for Windows File Server location. |
| `SecurityGroupArns` | list<string> | length 1..5 | The ARNs of the Amazon EC2 security groups that provide access to your file system's preferred subnet.<br>For information about configuring security groups for file system access, see the [Amazon FSx for Windows File Server User Guide](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/limit-access-security-groups.html). |
| `CreationTime` | timestamp |  | The time that the FSx for Windows File Server location was created. |
| `User` | string | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | The user with the permissions to mount and access the FSx for Windows File Server file system. |
| `Domain` | string | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | The name of the Microsoft Active Directory domain that the FSx for Windows File Server file system belongs to. |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `Password` that DataSync uses to access a specific storage location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `Password` that DataSync uses to access a specific storage location, with a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) |  | Describes configuration information for a customer-managed secret, such as a `Password` that DataSync uses to access a specific storage location, with a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationHdfs`

- Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationHdfs`
- CLI: `aws datasync describe-location-hdfs`
- boto3: `describe_location_hdfs` (client `datasync`)
- IAM actions: `datasync:DescribeLocationHdfs`

Request (`DescribeLocationHdfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the HDFS location. |

Response (`DescribeLocationHdfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the HDFS location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URI of the HDFS location. |
| `NameNodes` | list<[HdfsNameNode](shapes-1.md#hdfsnamenode)> | length 1.. | The NameNode that manages the HDFS namespace. |
| `BlockSize` | integer | range 1048576..1073741824 | The size of the data blocks to write into the HDFS cluster. |
| `ReplicationFactor` | integer | range 1..512 | The number of DataNodes to replicate the data to when writing to the HDFS cluster. |
| `KmsKeyProviderUri` | string | length 1..255; pattern `^kms:\/\/http[s]?@(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])(;(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9]))*:[0-9]{1,5}\/kms$` | The URI of the HDFS cluster's Key Management Server (KMS). |
| `QopConfiguration` | [QopConfiguration](shapes-1.md#qopconfiguration) |  | The Quality of Protection (QOP) configuration, which specifies the Remote Procedure Call (RPC) and data transfer protection settings configured on the HDFS cluster. |
| `AuthenticationType` | [HdfsAuthenticationType](shapes-1.md#hdfsauthenticationtype) |  | The type of authentication used to determine the identity of the user. |
| `SimpleUser` | string | length 1..256; pattern `^[_.A-Za-z0-9][-_.A-Za-z0-9]*$` | The user name to identify the client on the host operating system. This parameter is used if the `AuthenticationType` is defined as `SIMPLE`. |
| `KerberosPrincipal` | string | length 1..256; pattern `^.+$` | The Kerberos principal with access to the files and folders on the HDFS cluster. This parameter is used if the `AuthenticationType` is defined as `KERBEROS`. |
| `AgentArns` | list<string> | length 1..8 | The ARNs of the DataSync agents that can connect with your HDFS cluster. |
| `CreationTime` | timestamp |  | The time that the HDFS location was created. |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `KerberosKeytab` that DataSync uses to access a specific storage location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `KerberosKeytab` that DataSync uses to access a specific storage location, with a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) |  | Describes configuration information for a customer-managed secret, such as a `KerberosKeytab` that DataSync uses to access a specific storage location, with a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationNfs`

- Provides details about how an DataSync transfer location for a Network File System (NFS) file server is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationNfs`
- CLI: `aws datasync describe-location-nfs`
- boto3: `describe_location_nfs` (client `datasync`)
- IAM actions: `datasync:DescribeLocationNfs`

Request (`DescribeLocationNfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the NFS location that you want information about. |

Response (`DescribeLocationNfsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the NFS location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URI of the NFS location. |
| `OnPremConfig` | [OnPremConfig](shapes-1.md#onpremconfig) |  |  |
| `MountOptions` | [NfsMountOptions](shapes-1.md#nfsmountoptions) |  | The mount options that DataSync uses to mount your NFS file server. |
| `CreationTime` | timestamp |  | The time when the NFS location was created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationObjectStorage`

- Provides details about how an DataSync transfer location for an object storage system is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationObjectStorage`
- CLI: `aws datasync describe-location-object-storage`
- boto3: `describe_location_object_storage` (client `datasync`)
- IAM actions: `datasync:DescribeLocationObjectStorage`

Request (`DescribeLocationObjectStorageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the object storage system location. |

Response (`DescribeLocationObjectStorageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the object storage system location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URI of the object storage system location. |
| `AccessKey` | string | length 0..200; pattern `^.*$` | The access key (for example, a user name) required to authenticate with the object storage system. |
| `FederatedIdentity` | [ObjectStorageFederatedIdentityConfig](shapes-1.md#objectstoragefederatedidentityconfig) |  | The federated identity configuration that DataSync uses to access your object storage using an OpenID Connect (OIDC) token. |
| `ServerPort` | integer | range 1..65536 | The port that your object storage server accepts inbound network traffic on (for example, port 443). |
| `ServerProtocol` | [ObjectStorageServerProtocol](shapes-1.md#objectstorageserverprotocol) |  | The protocol that your object storage system uses to communicate. |
| `AgentArns` | list<string> | length 1..8 | The ARNs of the DataSync agents that can connect with your object storage system. |
| `CreationTime` | timestamp |  | The time that the location was created. |
| `ServerCertificate` | blob | length 0..32768 | The certificate chain for DataSync to authenticate with your object storage system if the system uses a private or self-signed certificate authority (CA). |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) |  | Describes configuration information for a customer-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationS3`

- Provides details about how an DataSync transfer location for an S3 bucket is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationS3`
- CLI: `aws datasync describe-location-s3`
- boto3: `describe_location_s3` (client `datasync`)
- IAM actions: `datasync:DescribeLocationS3`

Request (`DescribeLocationS3Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the Amazon S3 location. |

Response (`DescribeLocationS3Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the Amazon S3 location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URL of the Amazon S3 location that was described. |
| `S3StorageClass` | [S3StorageClass](shapes-1.md#s3storageclass) |  | When Amazon S3 is a destination location, this is the storage class that you chose for your objects.<br>Some storage classes have behaviors that can affect your Amazon S3 storage costs. For more information, see [Storage class considerations with Amazon S3 transfers](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes). |
| `S3Config` | [S3Config](shapes-1.md#s3config) |  |  |
| `AgentArns` | list<string> | length 1..8 | The ARNs of the DataSync agents deployed on your Outpost when using working with Amazon S3 on Outposts.<br>For more information, see [Deploy your DataSync agent on Outposts](https://docs.aws.amazon.com/datasync/latest/userguide/deploy-agents.html#outposts-agent). |
| `CreationTime` | timestamp |  | The time that the Amazon S3 location was created. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLocationSmb`

- Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is configured.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeLocationSmb`
- CLI: `aws datasync describe-location-smb`
- boto3: `describe_location_smb` (client `datasync`)
- IAM actions: `datasync:DescribeLocationSmb`

Request (`DescribeLocationSmbRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the SMB location that you want information about. |

Response (`DescribeLocationSmbResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of the SMB location. |
| `LocationUri` | string | length 0..4360; pattern `^(efs\|nfs\|s3\|smb\|hdfs\|fsx[a-z0-9-]+)://[a-zA-Z0-9.:/\-]+$` | The URI of the SMB location. |
| `AgentArns` | list<string> | length 1..8 | The ARNs of the DataSync agents that can connect with your SMB file server. |
| `User` | string | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | The user that can mount and access the files, folders, and file metadata in your SMB file server. This element applies only if `AuthenticationType` is set to `NTLM`. |
| `Domain` | string | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | The name of the Windows domain that the SMB file server belongs to. This element applies only if `AuthenticationType` is set to `NTLM`. |
| `MountOptions` | [SmbMountOptions](shapes-1.md#smbmountoptions) |  | The SMB protocol version that DataSync uses to access your SMB file server. |
| `CreationTime` | timestamp |  | The time that the SMB location was created. |
| `DnsIpAddresses` | list<string> | length 0..2 | The IPv4 or IPv6 addresses for the DNS servers that your SMB file server belongs to. This element applies only if `AuthenticationType` is set to `KERBEROS`. |
| `KerberosPrincipal` | string | length 1..256; pattern `^.+$` | The Kerberos principal that has permission to access the files, folders, and file metadata in your SMB file server. |
| `AuthenticationType` | [SmbAuthenticationType](shapes-1.md#smbauthenticationtype) |  | The authentication protocol that DataSync uses to connect to your SMB file server. |
| `ManagedSecretConfig` | [ManagedSecretConfig](shapes-1.md#managedsecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `Password` or `KerberosKeytab` that DataSync uses to access a specific storage location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) |  | Describes configuration information for a DataSync-managed secret, such as a `Password` or `KerberosKeytab` that DataSync uses to access a specific storage location, with a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) |  | Describes configuration information for a customer-managed secret, such as a `Password` or `KerberosKeytab` that DataSync uses to access a specific storage location, with a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeTask`

- Provides information about a task, which defines where and how DataSync transfers your data.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeTask`
- CLI: `aws datasync describe-task`
- boto3: `describe_task` (client `datasync`)
- IAM actions: `datasync:DescribeTask`

Request (`DescribeTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the transfer task that you want information about. |

Response (`DescribeTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | The ARN of your task. |
| `Status` | [TaskStatus](shapes-1.md#taskstatus) |  | The status of your task. For information about what each status means, see [Task statuses](https://docs.aws.amazon.com/datasync/latest/userguide/create-task-how-to.html#understand-task-creation-statuses). |
| `Name` | string | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The name of your task. |
| `CurrentTaskExecutionArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | The ARN of the most recent task execution. |
| `SourceLocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of your transfer's source location. |
| `DestinationLocationArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The ARN of your transfer's destination location. |
| `CloudWatchLogGroupArn` | string | length 0..562; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):logs:[a-z\-0-9]+:[0-9]{12}:log-group:([^:\*]*)(:\*)?$` | The Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task.<br>For more information, see [Monitoring data transfers with CloudWatch Logs](https://docs.aws.amazon.com/datasync/latest/userguide/configure-logging.html). |
| `SourceNetworkInterfaceArns` | list<string> |  | The ARNs of the [network interfaces](https://docs.aws.amazon.com/datasync/latest/userguide/datasync-network.html#required-network-interfaces) that DataSync created for your source location. |
| `DestinationNetworkInterfaceArns` | list<string> |  | The ARNs of the [network interfaces](https://docs.aws.amazon.com/datasync/latest/userguide/datasync-network.html#required-network-interfaces) that DataSync created for your destination location. |
| `Options` | [Options](shapes-1.md#options) |  | The task's settings. For example, what file metadata gets preserved, how data integrity gets verified at the end of your transfer, bandwidth limits, among other options. |
| `Excludes` | list<[FilterRule](shapes-1.md#filterrule)> | length 0..1 | The exclude filters that define the files, objects, and folders in your source location that you don't want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `Schedule` | [TaskSchedule](shapes-1.md#taskschedule) |  | The schedule for when you want your task to run. For more information, see [Scheduling your task](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html). |
| `ErrorCode` | string |  | If there's an issue with your task, you can use the error code to help you troubleshoot the problem. For more information, see [Troubleshooting issues with DataSync transfers](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-locations-tasks.html). |
| `ErrorDetail` | string |  | If there's an issue with your task, you can use the error details to help you troubleshoot the problem. For more information, see [Troubleshooting issues with DataSync transfers](https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-locations-tasks.html). |
| `CreationTime` | timestamp |  | The time that the task was created. |
| `Includes` | list<[FilterRule](shapes-1.md#filterrule)> | length 0..1 | The include filters that define the files, objects, and folders in your source location that you want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `ManifestConfig` | [ManifestConfig](shapes-1.md#manifestconfig) |  | The configuration of the manifest that lists the files or objects that you want DataSync to transfer. For more information, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html). |
| `TaskReportConfig` | [TaskReportConfig](shapes-1.md#taskreportconfig) |  | The configuration of your task report, which provides detailed information about your DataSync transfer. For more information, see [Monitoring your DataSync transfers with task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html). |
| `ScheduleDetails` | [TaskScheduleDetails](shapes-1.md#taskscheduledetails) |  | The details about your [task schedule](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html). |
| `TaskMode` | [TaskMode](shapes-1.md#taskmode) |  | The task mode that you're using. For more information, see [Choosing a task mode for your data transfer](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeTaskExecution`

- Provides information about an execution of your DataSync task. You can use this operation to help monitor the progress of an ongoing data transfer or check the results of the transfer.<br>Note:<br>Some `DescribeTaskExecution` response elements are only relevant to a specific task mode. For information, see [Understanding task mode differences](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html#task-mode-differences) and [Understanding data transfer performance counters](https://docs.aws.amazon.com/datasync/latest/userguide/transfer-performance-counters.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.DescribeTaskExecution`
- CLI: `aws datasync describe-task-execution`
- boto3: `describe_task_execution` (client `datasync`)
- IAM actions: `datasync:DescribeTaskExecution`

Request (`DescribeTaskExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskExecutionArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the task execution that you want information about. |

Response (`DescribeTaskExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskExecutionArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | The ARN of the task execution that you wanted information about. `TaskExecutionArn` is hierarchical and includes `TaskArn` for the task that was executed.<br>For example, a `TaskExecution` value with the ARN `arn:aws:datasync:us-east-1:111222333444:task/task-0208075f79cedf4a2/execution/exec-08ef1e88ec491019b` executed the task with the ARN `arn:aws:datasync:us-east-1:111222333444:task/task-0208075f79cedf4a2`. |
| `Status` | [TaskExecutionStatus](shapes-1.md#taskexecutionstatus) |  | The status of the task execution. |
| `Options` | [Options](shapes-1.md#options) |  |  |
| `Excludes` | list<[FilterRule](shapes-1.md#filterrule)> | length 0..1 | A list of filter rules that exclude specific data during your transfer. For more information and examples, see [Filtering data transferred by DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `Includes` | list<[FilterRule](shapes-1.md#filterrule)> | length 0..1 | A list of filter rules that include specific data during your transfer. For more information and examples, see [Filtering data transferred by DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `ManifestConfig` | [ManifestConfig](shapes-1.md#manifestconfig) |  | The configuration of the manifest that lists the files or objects to transfer. For more information, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html). |
| `StartTime` | timestamp |  | The time that DataSync sends the request to start the task execution. For non-queued tasks, `LaunchTime` and `StartTime` are typically the same. For queued tasks, `LaunchTime` is typically later than `StartTime` because previously queued tasks must finish running before newer tasks can begin. |
| `EstimatedFilesToTransfer` | long | model default `0` | The number of files, objects, and directories that DataSync expects to transfer over the network. This value is calculated while DataSync [prepares](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses) the transfer.<br>How this gets calculated depends primarily on your task’s [transfer mode](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-TransferMode) configuration:<br>- If `TranserMode` is set to `CHANGED` - The calculation is based on comparing the content of the source and destination locations and determining the difference that needs to be transferred. The difference can include:<br>- Anything that's added or modified at the source location.<br>- Anything that's in both locations and modified at the destination after an initial transfer (unless [OverwriteMode](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-OverwriteMode) is set to `NEVER`).<br>- (Basic task mode only) The number of items that DataSync expects to delete (if [PreserveDeletedFiles](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-PreserveDeletedFiles) is set to `REMOVE`).<br>- If `TranserMode` is set to `ALL` - The calculation is based only on the items that DataSync finds at the source location.<br>Note:<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [EstimatedFoldersToTransfer](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-EstimatedFoldersToTransfer). |
| `EstimatedBytesToTransfer` | long | model default `0` | The number of logical bytes that DataSync expects to write to the destination location. |
| `FilesTransferred` | long | model default `0` | The number of files, objects, and directories that DataSync actually transfers over the network. This value is updated periodically during your task execution when something is read from the source and sent over the network.<br>If DataSync fails to transfer something, this value can be less than `EstimatedFilesToTransfer`. In some cases, this value can also be greater than `EstimatedFilesToTransfer`. This element is implementation-specific for some location types, so don't use it as an exact indication of what's transferring or to monitor your task execution.<br>Note:<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [FoldersTransferred](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-FoldersTransferred). |
| `BytesWritten` | long | model default `0` | The number of logical bytes that DataSync actually writes to the destination location. |
| `BytesTransferred` | long | model default `0` | The number of bytes that DataSync sends to the network before compression (if compression is possible). For the number of bytes transferred over the network, see [BytesCompressed](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-BytesCompressed). |
| `BytesCompressed` | long | model default `0` | The number of physical bytes that DataSync transfers over the network after compression (if compression is possible). This number is typically less than [BytesTransferred](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-BytesTransferred) unless the data isn't compressible. |
| `Result` | [TaskExecutionResultDetail](shapes-1.md#taskexecutionresultdetail) |  | The result of the task execution. |
| `TaskReportConfig` | [TaskReportConfig](shapes-1.md#taskreportconfig) |  | The configuration of your task report, which provides detailed information about for your DataSync transfer. For more information, see [Creating a task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html). |
| `FilesDeleted` | long | model default `0` | The number of files, objects, and directories that DataSync actually deletes in your destination location. If you don't configure your task to [delete data in the destination that isn't in the source](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html), the value is always `0`.<br>Note:<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [FoldersDeleted](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-FoldersDeleted). |
| `FilesSkipped` | long | model default `0` | The number of files, objects, and directories that DataSync skips during your transfer.<br>Note:<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [FoldersSkipped](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-FoldersSkipped). |
| `FilesVerified` | long | model default `0` | The number of files, objects, and directories that DataSync verifies during your transfer.<br>Note:<br>When you configure your task to [verify only the data that's transferred](https://docs.aws.amazon.com/datasync/latest/userguide/configure-data-verification-options.html), DataSync doesn't verify directories in some situations or files that fail to transfer.<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [FoldersVerified](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-FoldersVerified). |
| `ReportResult` | [ReportResult](shapes-1.md#reportresult) |  | Indicates whether DataSync generated a complete [task report](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html) for your transfer. |
| `EstimatedFilesToDelete` | long | model default `0` | The number of files, objects, and directories that DataSync expects to delete in your destination location. If you don't configure your task to [delete data in the destination that isn't in the source](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html), the value is always `0`.<br>Note:<br>For [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html), this counter only includes files or objects. Directories are counted in [EstimatedFoldersToDelete](https://docs.aws.amazon.com/datasync/latest/userguide/API_DescribeTaskExecution.html#DataSync-DescribeTaskExecution-response-EstimatedFoldersToDelete). |
| `TaskMode` | [TaskMode](shapes-1.md#taskmode) |  | The task mode that you're using. For more information, see [Choosing a task mode for your data transfer](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FilesPrepared` | long | model default `0` | The number of files or objects that DataSync will attempt to transfer after comparing your source and destination locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).<br>This counter isn't applicable if you configure your task to [transfer all data](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html#task-option-transfer-mode). In that scenario, DataSync copies everything from the source to the destination without comparing differences between the locations. |
| `FilesListed` | [TaskExecutionFilesListedDetail](shapes-1.md#taskexecutionfileslisteddetail) |  | The number of files or objects that DataSync finds at your locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FilesFailed` | [TaskExecutionFilesFailedDetail](shapes-1.md#taskexecutionfilesfaileddetail) |  | The number of files or objects that DataSync fails to prepare, transfer, verify, and delete during your task execution.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `EstimatedFoldersToDelete` | long |  | The number of directories that DataSync expects to delete in your destination location. If you don't configure your task to [delete data in the destination that isn't in the source](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html), the value is always `0`.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `EstimatedFoldersToTransfer` | long |  | The number of directories that DataSync expects to transfer over the network. This value is calculated as DataSync [prepares](https://docs.aws.amazon.com/datasync/latest/userguide/run-task.html#understand-task-execution-statuses) directories to transfer.<br>How this gets calculated depends primarily on your task’s [transfer mode](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-TransferMode) configuration:<br>- If `TranserMode` is set to `CHANGED` - The calculation is based on comparing the content of the source and destination locations and determining the difference that needs to be transferred. The difference can include:<br>- Anything that's added or modified at the source location.<br>- Anything that's in both locations and modified at the destination after an initial transfer (unless [OverwriteMode](https://docs.aws.amazon.com/datasync/latest/userguide/API_Options.html#DataSync-Type-Options-OverwriteMode) is set to `NEVER`).<br>- If `TranserMode` is set to `ALL` - The calculation is based only on the items that DataSync finds at the source location.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersSkipped` | long |  | The number of directories that DataSync skips during your transfer.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersPrepared` | long |  | The number of directories that DataSync will attempt to transfer after comparing your source and destination locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html).<br>This counter isn't applicable if you configure your task to [transfer all data](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html#task-option-transfer-mode). In that scenario, DataSync copies everything from the source to the destination without comparing differences between the locations. |
| `FoldersTransferred` | long |  | The number of directories that DataSync actually transfers over the network. This value is updated periodically during your task execution when something is read from the source and sent over the network.<br>If DataSync fails to transfer something, this value can be less than `EstimatedFoldersToTransfer`. In some cases, this value can also be greater than `EstimatedFoldersToTransfer`.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersVerified` | long |  | The number of directories that DataSync verifies during your transfer.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersDeleted` | long |  | The number of directories that DataSync actually deletes in your destination location. If you don't configure your task to [delete data in the destination that isn't in the source](https://docs.aws.amazon.com/datasync/latest/userguide/configure-metadata.html), the value is always `0`.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersListed` | [TaskExecutionFoldersListedDetail](shapes-1.md#taskexecutionfolderslisteddetail) |  | The number of directories that DataSync finds at your locations.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `FoldersFailed` | [TaskExecutionFoldersFailedDetail](shapes-1.md#taskexecutionfoldersfaileddetail) |  | The number of directories that DataSync fails to list, prepare, transfer, verify, and delete during your task execution.<br>Note:<br>Applies only to [Enhanced mode tasks](https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html). |
| `LaunchTime` | timestamp |  | The time that the task execution actually begins. For non-queued tasks, `LaunchTime` and `StartTime` are typically the same. For queued tasks, `LaunchTime` is typically later than `StartTime` because previously queued tasks must finish running before newer tasks can begin. |
| `EndTime` | timestamp |  | The time that the transfer task ends. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListAgents`

- Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services Region specified in the request.<br>With pagination, you can reduce the number of agents returned in a response. If you get a truncated list of agents in a response, the response contains a marker that you can specify in your next request to fetch the next page of agents.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.ListAgents`
- CLI: `aws datasync list-agents`
- boto3: `list_agents` (client `datasync`)
- IAM actions: `datasync:ListAgents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Agents`, pageSize `MaxResults`

Request (`ListAgentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | Specifies the maximum number of DataSync agents to list in a response. By default, a response shows a maximum of 100 agents. |
| `NextToken` | string | no | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | Specifies an opaque string that indicates the position to begin the next list of results in the response. |

Response (`ListAgentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Agents` | list<[AgentListEntry](shapes-1.md#agentlistentry)> |  | A list of DataSync agents in your Amazon Web Services account in the Amazon Web Services Region specified in the request. The list is ordered by the agents' Amazon Resource Names (ARNs). |
| `NextToken` | string | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | The opaque string that indicates the position to begin the next list of results in the response. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListLocations`

- Returns a list of source and destination locations.<br>If you have more locations than are returned in a response (that is, the response returns only a truncated list of your agents), the response contains a token that you can specify in your next request to fetch the next page of locations.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.ListLocations`
- CLI: `aws datasync list-locations`
- boto3: `list_locations` (client `datasync`)
- IAM actions: `datasync:ListLocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Locations`, pageSize `MaxResults`

Request (`ListLocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of locations to return. |
| `NextToken` | string | no | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | An opaque string that indicates the position at which to begin the next list of locations. |
| `Filters` | list<[LocationFilter](shapes-1.md#locationfilter)> | no |  | You can use API filters to narrow down the list of resources returned by `ListLocations`. For example, to retrieve all tasks on a specific source location, you can use `ListLocations` with filter name `LocationType S3` and `Operator Equals`. |

Response (`ListLocationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Locations` | list<[LocationListEntry](shapes-1.md#locationlistentry)> |  | An array that contains a list of locations. |
| `NextToken` | string | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | An opaque string that indicates the position at which to begin returning the next list of locations. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListTagsForResource`

- Returns all the tags associated with an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.ListTagsForResource`
- CLI: `aws datasync list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `datasync`)
- IAM actions: `datasync:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:(((agent\|task\|location)/(agent\|task\|loc)-[a-z0-9]{17}(/execution/exec-[a-f0-9]{17})?)\|(system/storage-system-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(/job/discovery-job-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})?))$` | Specifies the Amazon Resource Name (ARN) of the resource that you want tag information on. |
| `MaxResults` | integer | no | range 0..100 | Specifies how many results that you want in the response. |
| `NextToken` | string | no | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | Specifies an opaque string that indicates the position to begin the next list of results in the response. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | length 0..55 | An array of tags applied to the specified resource. |
| `NextToken` | string | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | The opaque string that indicates the position to begin the next list of results in the response. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListTaskExecutions`

- Returns a list of executions for an DataSync transfer task.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.ListTaskExecutions`
- CLI: `aws datasync list-task-executions`
- boto3: `list_task_executions` (client `datasync`)
- IAM actions: `datasync:ListTaskExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TaskExecutions`, pageSize `MaxResults`

Request (`ListTaskExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | no | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the task that you want execution information about. |
| `MaxResults` | integer | no | range 0..100 | Specifies how many results you want in the response. |
| `NextToken` | string | no | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | Specifies an opaque string that indicates the position at which to begin the next list of results in the response. |

Response (`ListTaskExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskExecutions` | list<[TaskExecutionListEntry](shapes-1.md#taskexecutionlistentry)> |  | A list of the task's executions. |
| `NextToken` | string | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | The opaque string that indicates the position to begin the next list of results in the response. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListTasks`

- Returns a list of the DataSync tasks you created.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.ListTasks`
- CLI: `aws datasync list-tasks`
- boto3: `list_tasks` (client `datasync`)
- IAM actions: `datasync:ListTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tasks`, pageSize `MaxResults`

Request (`ListTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of tasks to return. |
| `NextToken` | string | no | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | An opaque string that indicates the position at which to begin the next list of tasks. |
| `Filters` | list<[TaskFilter](shapes-1.md#taskfilter)> | no |  | You can use API filters to narrow down the list of resources returned by `ListTasks`. For example, to retrieve all tasks on a specific source location, you can use `ListTasks` with filter name `LocationId` and `Operator Equals` with the ARN for the location. |

Response (`ListTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tasks` | list<[TaskListEntry](shapes-1.md#tasklistentry)> |  | A list of all the tasks that are returned. |
| `NextToken` | string | length 0..65535; pattern `^[a-zA-Z0-9=_-]+$` | An opaque string that indicates the position at which to begin returning the next list of tasks. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `StartTaskExecution`

- Starts an DataSync transfer task. For each task, you can only run one task execution at a time.<br>There are several steps to a task execution. For more information, see [Task execution statuses](https://docs.aws.amazon.com/datasync/latest/userguide/working-with-task-executions.html#understand-task-execution-statuses).<br>Important:<br>If you're planning to transfer data to or from an Amazon S3 location, review [how DataSync can affect your S3 request charges](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#create-s3-location-s3-requests) and the [DataSync pricing page](http://aws.amazon.com/datasync/pricing/) before you begin.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.StartTaskExecution`
- CLI: `aws datasync start-task-execution`
- boto3: `start_task_execution` (client `datasync`)
- IAM actions: `datasync:StartTaskExecution`, `datasync:TagResource`, `iam:PassRole`

Request (`StartTaskExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | Specifies the Amazon Resource Name (ARN) of the task that you want to start. |
| `OverrideOptions` | [Options](shapes-1.md#options) | no |  |  |
| `Includes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies a list of filter rules that determines which files to include when running a task. The pattern should contain a single filter string that consists of the patterns to include. The patterns are delimited by "\|" (that is, a pipe), for example, `"/folder1\|/folder2"`. |
| `Excludes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies a list of filter rules that determines which files to exclude from a task. The list contains a single filter string that consists of the patterns to exclude. The patterns are delimited by "\|" (that is, a pipe), for example, `"/folder1\|/folder2"`. |
| `ManifestConfig` | [ManifestConfig](shapes-1.md#manifestconfig) | no |  | Configures a manifest, which is a list of files or objects that you want DataSync to transfer. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).<br>When using this parameter, your caller identity (the role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission.<br>To remove a manifest configuration, specify this parameter with an empty value. |
| `TaskReportConfig` | [TaskReportConfig](shapes-1.md#taskreportconfig) | no |  | Specifies how you want to configure a task report, which provides detailed information about your DataSync transfer. For more information, see [Monitoring your DataSync transfers with task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).<br>When using this parameter, your caller identity (the role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission.<br>To remove a task report configuration, specify this parameter as empty. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | no | length 0..50 | Specifies the tags that you want to apply to the Amazon Resource Name (ARN) representing the task execution.<br>Tags are key-value pairs that help you manage, filter, and search for your DataSync resources. |

Response (`StartTaskExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaskExecutionArn` | string | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$` | The ARN of the running task execution. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `TagResource`

- Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter, and search for your resources.<br>These include DataSync resources, such as locations, tasks, and task executions.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.TagResource`
- CLI: `aws datasync tag-resource`
- boto3: `tag_resource` (client `datasync`)
- IAM actions: `datasync:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:(((agent\|task\|location)/(agent\|task\|loc)-[a-z0-9]{17}(/execution/exec-[a-f0-9]{17})?)\|(system/storage-system-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(/job/discovery-job-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})?))$` | Specifies the Amazon Resource Name (ARN) of the resource to apply the tag to. |
| `Tags` | list<[TagListEntry](shapes-1.md#taglistentry)> | yes | length 0..50 | Specifies the tags that you want to apply to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UntagResource`

- Removes tags from an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UntagResource`
- CLI: `aws datasync untag-resource`
- boto3: `untag_resource` (client `datasync`)
- IAM actions: `datasync:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:(((agent\|task\|location)/(agent\|task\|loc)-[a-z0-9]{17}(/execution/exec-[a-f0-9]{17})?)\|(system/storage-system-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(/job/discovery-job-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})?))$` | Specifies the Amazon Resource Name (ARN) of the resource to remove the tags from. |
| `Keys` | list<string> | yes | length 1..50 | Specifies the keys in the tags that you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateAgent`

- Updates the name of an DataSync agent.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateAgent`
- CLI: `aws datasync update-agent`
- boto3: `update_agent` (client `datasync`)
- IAM actions: `datasync:UpdateAgent`

Request (`UpdateAgentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:agent/agent-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the agent to update. |
| `Name` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | The name that you want to use to configure the agent. |

Response (`UpdateAgentResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationAzureBlob`

- Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with Azure Blob Storage](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationAzureBlob`
- CLI: `aws datasync update-location-azure-blob`
- boto3: `update_location_azure_blob` (client `datasync`)
- IAM actions: `datasync:UpdateLocationAzureBlob`, `iam:PassRole`

Request (`UpdateLocationAzureBlobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the Azure Blob Storage transfer location that you're updating. |
| `Subdirectory` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}\p{C}]*$` | Specifies path segments if you want to limit your transfer to a virtual directory in your container (for example, `/my/images`). |
| `AuthenticationType` | [AzureBlobAuthenticationType](shapes-1.md#azureblobauthenticationtype) | no |  | Specifies the authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob storage using a shared access signature (SAS) or an OpenID Connect (OIDC) token. |
| `SasConfiguration` | [AzureBlobSasConfiguration](shapes-1.md#azureblobsasconfiguration) | no |  | Specifies the SAS configuration that allows DataSync to access your Azure Blob Storage. |
| `FederatedIdentity` | [AzureFederatedIdentityConfig](shapes-1.md#azurefederatedidentityconfig) | no |  | Specifies the federated identity configuration that allows DataSync to access your Azure Blob Storage using an OpenID Connect (OIDC) token instead of a shared access signature (SAS). Provide either `FederatedIdentity` or `SasConfiguration`, but not both. |
| `BlobType` | [AzureBlobType](shapes-1.md#azureblobtype) | no |  | Specifies the type of blob that you want your objects or files to be when transferring them into Azure Blob Storage. Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information on blob types, see the [Azure Blob Storage documentation](https://learn.microsoft.com/en-us/rest/api/storageservices/understanding-block-blobs--append-blobs--and-page-blobs). |
| `AccessTier` | [AzureAccessTier](shapes-1.md#azureaccesstier) | no |  | Specifies the access tier that you want your objects or files transferred into. This only applies when using the location as a transfer destination. For more information, see [Access tiers](https://docs.aws.amazon.com/datasync/latest/userguide/creating-azure-blob-location.html#azure-blob-access-tiers). |
| `AgentArns` | list<string> | no | length 1..8 | (Optional) Specifies the Amazon Resource Name (ARN) of the DataSync agent that can connect with your Azure Blob Storage container. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for this parameter.<br>You can specify more than one agent. For more information, see [Using multiple agents for your transfer](https://docs.aws.amazon.com/datasync/latest/userguide/multiple-agents.html).<br>Note:<br>You cannot add or remove agents from a storage location after you initially create it. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Response (`UpdateLocationAzureBlobResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationEfs`

- Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with Amazon EFS](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationEfs`
- CLI: `aws datasync update-location-efs`
- boto3: `update_location_efs` (client `datasync`)
- IAM actions: `datasync:UpdateLocationEfs`, `iam:PassRole`

Request (`UpdateLocationEfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the Amazon EFS transfer location that you're updating. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies a mount path for your Amazon EFS file system. This is where DataSync reads or writes data on your file system (depending on if this is a source or destination location).<br>By default, DataSync uses the root directory (or [access point](https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html) if you provide one by using `AccessPointArn`). You can also include subdirectories using forward slashes (for example, `/path/to/folder`). |
| `AccessPointArn` | string | no | length 0..128; pattern `^(^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):elasticfilesystem:[a-z\-0-9]+:[0-9]{12}:access-point/fsap-[0-9a-f]{8,40}$)\|(^$)$` | Specifies the Amazon Resource Name (ARN) of the access point that DataSync uses to mount your Amazon EFS file system.<br>For more information, see [Accessing restricted Amazon EFS file systems](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam). |
| `FileSystemAccessRoleArn` | string | no | length 0..2048; pattern `^(^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):iam::[0-9]{12}:role/.*$)\|(^$)$` | Specifies an Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file system.<br>For information on creating this role, see [Creating a DataSync IAM role for Amazon EFS file system access](https://docs.aws.amazon.com/datasync/latest/userguide/create-efs-location.html#create-efs-location-iam-role). |
| `InTransitEncryption` | [EfsInTransitEncryption](shapes-1.md#efsintransitencryption) | no |  | Specifies whether you want DataSync to use Transport Layer Security (TLS) 1.2 encryption when it transfers data to or from your Amazon EFS file system.<br>If you specify an access point using `AccessPointArn` or an IAM role using `FileSystemAccessRoleArn`, you must set this parameter to `TLS1_2`. |

Response (`UpdateLocationEfsResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationFsxLustre`

- Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with FSx for Lustre](https://docs.aws.amazon.com/datasync/latest/userguide/create-lustre-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationFsxLustre`
- CLI: `aws datasync update-location-fsx-lustre`
- boto3: `update_location_fsx_lustre` (client `datasync`)
- IAM actions: `datasync:UpdateLocationFsxLustre`

Request (`UpdateLocationFsxLustreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the FSx for Lustre transfer location that you're updating. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies a mount path for your FSx for Lustre file system. The path can include subdirectories.<br>When the location is used as a source, DataSync reads data from the mount path. When the location is used as a destination, DataSync writes data to the mount path. If you don't include this parameter, DataSync uses the file system's root directory (`/`). |

Response (`UpdateLocationFsxLustreResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationFsxOntap`

- Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with FSx for ONTAP](https://docs.aws.amazon.com/datasync/latest/userguide/create-ontap-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationFsxOntap`
- CLI: `aws datasync update-location-fsx-ontap`
- boto3: `update_location_fsx_ontap` (client `datasync`)
- IAM actions: `datasync:UpdateLocationFsxOntap`, `iam:PassRole`

Request (`UpdateLocationFsxOntapRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the FSx for ONTAP transfer location that you're updating. |
| `Protocol` | [FsxUpdateProtocol](shapes-1.md#fsxupdateprotocol) | no |  | Specifies the data transfer protocol that DataSync uses to access your Amazon FSx file system. |
| `Subdirectory` | string | no | length 0..255; pattern `^[^\u0000\u0085\u2028\u2029\r\n]{1,255}$` | Specifies a path to the file share in the storage virtual machine (SVM) where you want to transfer data to or from.<br>You can specify a junction path (also known as a mount point), qtree path (for NFS file shares), or share name (for SMB file shares). For example, your mount path might be `/vol1`, `/vol1/tree1`, or `/share1`.<br>Note:<br>Don't specify a junction path in the SVM's root volume. For more information, see [Managing FSx for ONTAP storage virtual machines](https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-svms.html) in the Amazon FSx for NetApp ONTAP User Guide. |

Response (`UpdateLocationFsxOntapResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationFsxOpenZfs`

- Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with FSx for OpenZFS](https://docs.aws.amazon.com/datasync/latest/userguide/create-openzfs-location.html).<br>Note:<br>Request parameters related to `SMB` aren't supported with the `UpdateLocationFsxOpenZfs` operation.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationFsxOpenZfs`
- CLI: `aws datasync update-location-fsx-open-zfs`
- boto3: `update_location_fsx_open_zfs` (client `datasync`)
- IAM actions: `datasync:UpdateLocationFsxOpenZfs`

Request (`UpdateLocationFsxOpenZfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the FSx for OpenZFS transfer location that you're updating. |
| `Protocol` | [FsxProtocol](shapes-1.md#fsxprotocol) | no |  |  |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies a subdirectory in the location's path that must begin with `/fsx`. DataSync uses this subdirectory to read or write data (depending on whether the file system is a source or destination location). |

Response (`UpdateLocationFsxOpenZfsResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationFsxWindows`

- Modifies the following configuration parameters of the Amazon FSx for Windows File Server transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with FSx for Windows File Server](https://docs.aws.amazon.com/datasync/latest/userguide/create-fsx-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationFsxWindows`
- CLI: `aws datasync update-location-fsx-windows`
- boto3: `update_location_fsx_windows` (client `datasync`)
- IAM actions: `datasync:UpdateLocationFsxWindows`, `iam:PassRole`

Request (`UpdateLocationFsxWindowsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the FSx for Windows File Server transfer location that you're updating. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies a mount path for your file system using forward slashes. DataSync uses this subdirectory to read or write data (depending on whether the file system is a source or destination location). |
| `Domain` | string | no | length 0..253; pattern `^([A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252})?$` | Specifies the name of the Windows domain that your FSx for Windows File Server file system belongs to.<br>If you have multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects to the right file system. |
| `User` | string | no | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies the user with the permissions to mount and access the files, folders, and file metadata in your FSx for Windows File Server file system.<br>For information about choosing a user with the right level of access for your transfer, see [required permissions](https://docs.aws.amazon.com/datasync/latest/userguide/create-fsx-location.html#create-fsx-windows-location-permissions) for FSx for Windows File Server locations. |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; sensitive | Specifies the password of the user with the permissions to mount and access the files, folders, and file metadata in your FSx for Windows File Server file system. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as a `Password` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as a `Password` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Response (`UpdateLocationFsxWindowsResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationHdfs`

- Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with an HDFS cluster](https://docs.aws.amazon.com/datasync/latest/userguide/create-hdfs-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationHdfs`
- CLI: `aws datasync update-location-hdfs`
- boto3: `update_location_hdfs` (client `datasync`)
- IAM actions: `datasync:UpdateLocationHdfs`, `iam:PassRole`

Request (`UpdateLocationHdfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the source HDFS cluster location. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | A subdirectory in the HDFS cluster. This subdirectory is used to read data from or write data to the HDFS cluster. |
| `NameNodes` | list<[HdfsNameNode](shapes-1.md#hdfsnamenode)> | no | length 1.. | The NameNode that manages the HDFS namespace. The NameNode performs operations such as opening, closing, and renaming files and directories. The NameNode contains the information to map blocks of data to the DataNodes.<br>The number of NameNodes you can specify depends on the task mode:<br>- Enhanced mode – You can specify multiple NameNodes for HDFS High Availability (HA) configurations.<br>- Basic mode – You can specify only one NameNode. |
| `BlockSize` | integer | no | range 1048576..1073741824 | The size of the data blocks to write into the HDFS cluster. |
| `ReplicationFactor` | integer | no | range 1..512 | The number of DataNodes to replicate the data to when writing to the HDFS cluster. |
| `KmsKeyProviderUri` | string | no | length 1..255; pattern `^kms:\/\/http[s]?@(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9])(;(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-]*[A-Za-z0-9]))*:[0-9]{1,5}\/kms$` | The URI of the HDFS cluster's Key Management Server (KMS). |
| `QopConfiguration` | [QopConfiguration](shapes-1.md#qopconfiguration) | no |  | The Quality of Protection (QOP) configuration specifies the Remote Procedure Call (RPC) and data transfer privacy settings configured on the Hadoop Distributed File System (HDFS) cluster. |
| `AuthenticationType` | [HdfsAuthenticationType](shapes-1.md#hdfsauthenticationtype) | no |  | The type of authentication used to determine the identity of the user. |
| `SimpleUser` | string | no | length 1..256; pattern `^[_.A-Za-z0-9][-_.A-Za-z0-9]*$` | The user name used to identify the client on the host operating system. |
| `KerberosPrincipal` | string | no | length 1..256; pattern `^.+$` | The Kerberos principal with access to the files and folders on the HDFS cluster. |
| `KerberosKeytab` | blob | no | length 0..65536 | The Kerberos key table (keytab) that contains mappings between the defined Kerberos principal and the encrypted keys. You can load the keytab from a file by providing the file's address. |
| `KerberosKrb5Conf` | blob | no | length 0..131072 | The `krb5.conf` file that contains the Kerberos configuration information. You can load the `krb5.conf` file by providing the file's address. If you're using the CLI, it performs the base64 encoding for you. Otherwise, provide the base64-encoded text. |
| `AgentArns` | list<string> | no | length 1..8 | The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your HDFS cluster. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as a `KerberosKeytab` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as a `KerberosKeytab` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Response (`UpdateLocationHdfsResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationNfs`

- Modifies the following configuration parameters of the Network File System (NFS) transfer location that you're using with DataSync.<br>For more information, see [Configuring transfers with an NFS file server](https://docs.aws.amazon.com/datasync/latest/userguide/create-nfs-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationNfs`
- CLI: `aws datasync update-location-nfs`
- boto3: `update_location_nfs` (client `datasync`)
- IAM actions: `datasync:UpdateLocationNfs`

Request (`UpdateLocationNfsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the NFS transfer location that you want to update. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]+$` | Specifies the export path in your NFS file server that you want DataSync to mount.<br>This path (or a subdirectory of the path) is where DataSync transfers data to or from. For information on configuring an export for DataSync, see [Accessing NFS file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-nfs-location.html#accessing-nfs). |
| `ServerHostname` | string | no | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the DNS name or IP address (IPv4 or IPv6) of the NFS file server that your DataSync agent connects to. |
| `OnPremConfig` | [OnPremConfig](shapes-1.md#onpremconfig) | no |  |  |
| `MountOptions` | [NfsMountOptions](shapes-1.md#nfsmountoptions) | no |  |  |

Response (`UpdateLocationNfsResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationObjectStorage`

- Modifies the following configuration parameters of the object storage transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with an object storage system](https://docs.aws.amazon.com/datasync/latest/userguide/create-object-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationObjectStorage`
- CLI: `aws datasync update-location-object-storage`
- boto3: `update_location_object_storage` (client `datasync`)
- IAM actions: `datasync:UpdateLocationObjectStorage`, `iam:PassRole`

Request (`UpdateLocationObjectStorageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the object storage system location that you're updating. |
| `ServerPort` | integer | no | range 1..65536 | Specifies the port that your object storage server accepts inbound network traffic on (for example, port 443). |
| `ServerProtocol` | [ObjectStorageServerProtocol](shapes-1.md#objectstorageserverprotocol) | no |  | Specifies the protocol that your object storage server uses to communicate. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies the object prefix for your object storage server. If this is a source location, DataSync only copies objects with this prefix. If this is a destination location, DataSync writes all objects with this prefix. |
| `ServerHostname` | string | no | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the domain name or IP address (IPv4 or IPv6) of the object storage server that your DataSync agent connects to. |
| `AccessKey` | string | no | length 0..200; pattern `^.*$` | Specifies the access key (for example, a user name) if credentials are required to authenticate with the object storage server. |
| `SecretKey` | string | no | length 0..200; pattern `^.*$`; sensitive | Specifies the secret key (for example, a password) if credentials are required to authenticate with the object storage server.<br>Note:<br>If you provide a secret using `SecretKey`, but do not provide secret configuration details using `CmkSecretConfig` or `CustomSecretConfig`, then DataSync stores the token using your Amazon Web Services account's Secrets Manager secret. |
| `FederatedIdentity` | [ObjectStorageFederatedIdentityConfig](shapes-1.md#objectstoragefederatedidentityconfig) | no |  | Specifies the federated identity configuration that allows DataSync to access your object storage using an OpenID Connect (OIDC) token instead of a long-term access key and secret key. Provide either `FederatedIdentity` or the `AccessKey`/`SecretKey` credentials, but not both. |
| `AgentArns` | list<string> | no | length 1..8 | (Optional) Specifies the Amazon Resource Names (ARNs) of the DataSync agents that can connect with your object storage system. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for this parameter.<br>Note:<br>You cannot add or remove agents from a storage location after you initially create it. |
| `ServerCertificate` | blob | no | length 0..32768 | Specifies a certificate chain for DataSync to authenticate with your object storage system if the system uses a private or self-signed certificate authority (CA). You must specify a single `.pem` file with a full certificate chain (for example, `file:///home/user/.ssh/object_storage_certificates.pem`).<br>The certificate chain might include:<br>- The object storage system's certificate<br>- All intermediate certificates (if there are any)<br>- The root certificate of the signing CA<br>You can concatenate your certificates into a `.pem` file (which can be up to 32768 bytes before base64 encoding). The following example `cat` command creates an `object_storage_certificates.pem` file that includes three certificates:<br>`cat object_server_certificate.pem intermediate_certificate.pem ca_root_certificate.pem > object_storage_certificates.pem`<br>To use this parameter, configure `ServerProtocol` to `HTTPS`.<br>Updating this parameter doesn't interfere with tasks that you have in progress. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |

Response (`UpdateLocationObjectStorageResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationS3`

- Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with DataSync.<br>Important:<br>Before you begin, make sure that you read the following topics:<br>- [Storage class considerations with Amazon S3 locations](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes)<br>- [Evaluating S3 request costs when using DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#create-s3-location-s3-requests)
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationS3`
- CLI: `aws datasync update-location-s3`
- boto3: `update_location_s3` (client `datasync`)
- IAM actions: `datasync:UpdateLocationS3`, `iam:PassRole`

Request (`UpdateLocationS3Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the Amazon Resource Name (ARN) of the Amazon S3 transfer location that you're updating. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\p{Zs}]*$` | Specifies a prefix in the S3 bucket that DataSync reads from or writes to (depending on whether the bucket is a source or destination location).<br>Note:<br>DataSync can't transfer objects with a prefix that begins with a slash (`/`) or includes `//`, `/./`, or `/../` patterns. For example:<br>- `/photos`<br>- `photos//2006/January`<br>- `photos/./2006/February`<br>- `photos/../2006/March` |
| `S3StorageClass` | [S3StorageClass](shapes-1.md#s3storageclass) | no |  | Specifies the storage class that you want your objects to use when Amazon S3 is a transfer destination.<br>For buckets in Amazon Web Services Regions, the storage class defaults to `STANDARD`. For buckets on Outposts, the storage class defaults to `OUTPOSTS`.<br>For more information, see [Storage class considerations with Amazon S3 transfers](https://docs.aws.amazon.com/datasync/latest/userguide/create-s3-location.html#using-storage-classes). |
| `S3Config` | [S3Config](shapes-1.md#s3config) | no |  |  |

Response (`UpdateLocationS3Response`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateLocationSmb`

- Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that you're using with DataSync.<br>For more information, see [Configuring DataSync transfers with an SMB file server](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html).
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateLocationSmb`
- CLI: `aws datasync update-location-smb`
- boto3: `update_location_smb` (client `datasync`)
- IAM actions: `datasync:UpdateLocationSmb`, `iam:PassRole`

Request (`UpdateLocationSmbRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:location/loc-[0-9a-z]{17}$` | Specifies the ARN of the SMB location that you want to update. |
| `Subdirectory` | string | no | length 0..4096; pattern `^[a-zA-Z0-9_\-\+\./\(\)\$\p{Zs}]+$` | Specifies the name of the share exported by your SMB file server where DataSync will read or write data. You can include a subdirectory in the share path (for example, `/path/to/subdirectory`). Make sure that other SMB clients in your network can also mount this path.<br>To copy all data in the specified subdirectory, DataSync must be able to mount the SMB share and access all of its data. For more information, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `ServerHostname` | string | no | length 0..255; pattern `^(([a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9\-:]*[A-Za-z0-9])$` | Specifies the domain name or IP address (IPv4 or IPv6) of the SMB file server that your DataSync agent connects to.<br>Note:<br>If you're using Kerberos authentication, you must specify a domain name. |
| `User` | string | no | length 0..104; pattern `^[^\x22\x5B\x5D/\\:;\|=,+*?\x3C\x3E]{1,104}$` | Specifies the user name that can mount your SMB file server and has permission to access the files and folders involved in your transfer. This parameter applies only if `AuthenticationType` is set to `NTLM`.<br>For information about choosing a user with the right level of access for your transfer, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `Domain` | string | no | length 0..253; pattern `^[A-Za-z0-9]((\.\|-+)?[A-Za-z0-9]){0,252}$` | Specifies the Windows domain name that your SMB file server belongs to. This parameter applies only if `AuthenticationType` is set to `NTLM`.<br>If you have multiple domains in your environment, configuring this parameter makes sure that DataSync connects to the right file server. |
| `Password` | string | no | length 0..104; pattern `^.{0,104}$`; sensitive | Specifies the password of the user who can mount your SMB file server and has permission to access the files and folders involved in your transfer. This parameter applies only if `AuthenticationType` is set to `NTLM`. |
| `CmkSecretConfig` | [CmkSecretConfig](shapes-1.md#cmksecretconfig) | no |  | Specifies configuration information for a DataSync-managed secret, such as a `Password` or `KerberosKeytab` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key. |
| `CustomSecretConfig` | [CustomSecretConfig](shapes-1.md#customsecretconfig) | no |  | Specifies configuration information for a customer-managed secret, such as a `Password` or `KerberosKeytab` or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret. |
| `AgentArns` | list<string> | no | length 1..8 | Specifies the DataSync agent (or agents) that can connect to your SMB file server. You specify an agent by using its Amazon Resource Name (ARN). |
| `MountOptions` | [SmbMountOptions](shapes-1.md#smbmountoptions) | no |  |  |
| `AuthenticationType` | [SmbAuthenticationType](shapes-1.md#smbauthenticationtype) | no |  | Specifies the authentication protocol that DataSync uses to connect to your SMB file server. DataSync supports `NTLM` (default) and `KERBEROS` authentication.<br>For more information, see [Providing DataSync access to SMB file servers](https://docs.aws.amazon.com/datasync/latest/userguide/create-smb-location.html#configuring-smb-permissions). |
| `DnsIpAddresses` | list<string> | no | length 0..2 | Specifies the IP addresses (IPv4 or IPv6) for the DNS servers that your SMB file server belongs to. This parameter applies only if `AuthenticationType` is set to `KERBEROS`.<br>If you have multiple domains in your environment, configuring this parameter makes sure that DataSync connects to the right SMB file server. |
| `KerberosPrincipal` | string | no | length 1..256; pattern `^.+$` | Specifies a Kerberos prinicpal, which is an identity in your Kerberos realm that has permission to access the files, folders, and file metadata in your SMB file server.<br>A Kerberos principal might look like `HOST/kerberosuser@MYDOMAIN.ORG`.<br>Principal names are case sensitive. Your DataSync task execution will fail if the principal that you specify for this parameter doesn’t exactly match the principal that you use to create the keytab file. |
| `KerberosKeytab` | blob | no | length 0..65536 | Specifies your Kerberos key table (keytab) file, which includes mappings between your Kerberos principal and encryption keys.<br>To avoid task execution errors, make sure that the Kerberos principal that you use to create the keytab file matches exactly what you specify for `KerberosPrincipal`. |
| `KerberosKrb5Conf` | blob | no | length 0..131072 | Specifies a Kerberos configuration file (`krb5.conf`) that defines your Kerberos realm configuration.<br>The file must be base64 encoded. If you're using the CLI, the encoding is done for you. |

Response (`UpdateLocationSmbResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `UpdateTask`

- Updates the configuration of a task, which defines where and how DataSync transfers your data.
- HTTP: `POST /` with `X-Amz-Target: FmrsService.UpdateTask`
- CLI: `aws datasync update-task`
- boto3: `update_task` (client `datasync`)
- IAM actions: `datasync:UpdateTask`, `iam:PassRole`

Request (`UpdateTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskArn` | string | yes | length 0..128; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}$` | Specifies the ARN of the task that you want to update. |
| `Options` | [Options](shapes-1.md#options) | no |  |  |
| `Excludes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies exclude filters that define the files, objects, and folders in your source location that you don't want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `Schedule` | [TaskSchedule](shapes-1.md#taskschedule) | no |  | Specifies a schedule for when you want your task to run. For more information, see [Scheduling your task](https://docs.aws.amazon.com/datasync/latest/userguide/task-scheduling.html). |
| `Name` | string | no | length 0..256; pattern `^[a-zA-Z0-9\s+=._:@/-]+$` | Specifies the name of your task. |
| `CloudWatchLogGroupArn` | string | no | length 0..562; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc\|aws-iso\|aws-iso-b):logs:[a-z\-0-9]+:[0-9]{12}:log-group:([^:\*]*)(:\*)?$` | Specifies the Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task.<br>For Enhanced mode tasks, you must use `/aws/datasync` as your log group name. For example:<br>`arn:aws:logs:us-east-1:111222333444:log-group:/aws/datasync:*`<br>For more information, see [Monitoring data transfers with CloudWatch Logs](https://docs.aws.amazon.com/datasync/latest/userguide/configure-logging.html). |
| `Includes` | list<[FilterRule](shapes-1.md#filterrule)> | no | length 0..1 | Specifies include filters define the files, objects, and folders in your source location that you want DataSync to transfer. For more information and examples, see [Specifying what DataSync transfers by using filters](https://docs.aws.amazon.com/datasync/latest/userguide/filtering.html). |
| `ManifestConfig` | [ManifestConfig](shapes-1.md#manifestconfig) | no |  | Configures a manifest, which is a list of files or objects that you want DataSync to transfer. For more information and configuration examples, see [Specifying what DataSync transfers by using a manifest](https://docs.aws.amazon.com/datasync/latest/userguide/transferring-with-manifest.html).<br>When using this parameter, your caller identity (the IAM role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission.<br>To remove a manifest configuration, specify this parameter as empty. |
| `TaskReportConfig` | [TaskReportConfig](shapes-1.md#taskreportconfig) | no |  | Specifies how you want to configure a task report, which provides detailed information about your DataSync transfer. For more information, see [Monitoring your DataSync transfers with task reports](https://docs.aws.amazon.com/datasync/latest/userguide/task-reports.html).<br>When using this parameter, your caller identity (the IAM role that you're using DataSync with) must have the `iam:PassRole` permission. The [AWSDataSyncFullAccess](https://docs.aws.amazon.com/datasync/latest/userguide/security-iam-awsmanpol.html#security-iam-awsmanpol-awsdatasyncfullaccess) policy includes this permission.<br>To remove a task report configuration, specify this parameter as empty. |

Response (`UpdateTaskResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/datasync/2018-11-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `DescribeTaskExecutionResponse.TaskExecutionArn` gives the example `arn:aws:datasync:us-east-1:111222333444:task/task-0208075f79cedf4a2`, which does not match the member's own `smithy.api#pattern` (`^arn:(aws|aws-cn|aws-us-gov|aws-eusc|aws-iso|aws-iso-b):datasync:[a-z\-0-9]+:[0-9]{12}:task/task-[0-9a-f]{17}/execution/exec-[0-9a-f]{17}$`) in the same model. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datasync/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
