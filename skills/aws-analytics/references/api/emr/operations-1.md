---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr/service/2009-03-31/emr-2009-03-31.json
---

# Amazon EMR operations (emr) (part 1/2)

## Signature / Usage

Operations of `emr` (sdkId `EMR`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddInstanceFleet`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ElasticMapReduce.AddInstanceFleet
```

## Options / Props

### `AddInstanceFleet`

- Adds an instance fleet to a running cluster.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.AddInstanceFleet`
- CLI: `aws emr add-instance-fleet`
- boto3: `add_instance_fleet` (client `emr`)
- IAM actions: `elasticmapreduce:AddInstanceFleet`

Request (`AddInstanceFleetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the cluster. |
| `InstanceFleet` | [InstanceFleetConfig](shapes-2.md#instancefleetconfig) | yes |  | Specifies the configuration of the instance fleet. |

Response (`AddInstanceFleetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the cluster. |
| `InstanceFleetId` | string | length 0..256 | The unique identifier of the instance fleet. |
| `ClusterArn` | string | length 20..2048 | The Amazon Resource Name of the cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `AddInstanceGroups`

- Adds one or more instance groups to a running cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.AddInstanceGroups`
- CLI: `aws emr add-instance-groups`
- boto3: `add_instance_groups` (client `emr`)
- IAM actions: `elasticmapreduce:AddInstanceGroups`

Request (`AddInstanceGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroups` | list<[InstanceGroupConfig](shapes-2.md#instancegroupconfig)> | yes |  | Instance groups to add. |
| `JobFlowId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Job flow in which to add the instance groups. |

Response (`AddInstanceGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobFlowId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The job flow ID in which the instance groups are added. |
| `InstanceGroupIds` | list<string> |  | Instance group IDs of the newly created instance groups. |
| `ClusterArn` | string | length 20..2048 | The Amazon Resource Name of the cluster. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `AddJobFlowSteps`

- AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow.<br>If your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.<br>A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3. Each step is performed by the main function of the main class of the JAR file. The main class can be specified either in the manifest of the JAR or by using the MainFunction parameter of the step.<br>Amazon EMR executes each step in the order listed. For a step to be considered complete, the main function must exit with a zero exit code and all Hadoop jobs started while the step was running must have completed and run successfully.<br>You can only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or WAITING.<br>Note:<br>The string values passed into `HadoopJarStep` object cannot exceed a total of 10240 characters.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.AddJobFlowSteps`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `add_job_flow_steps` (client `emr`)
- IAM actions: `elasticmapreduce:AddJobFlowSteps`

Request (`AddJobFlowStepsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that uniquely identifies the job flow. This identifier is returned by RunJobFlow and can also be obtained from ListClusters. |
| `Steps` | list<[StepConfig](shapes-2.md#stepconfig)> | yes |  | A list of StepConfig to be executed by the job flow. |
| `ExecutionRoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the runtime role for a step on the cluster. The runtime role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the following format: `arn:partition:service:region:account:resource`.<br>For example, `arn:aws:IAM::1234567890:role/ReadOnly` is a correctly formatted runtime role ARN. |

Response (`AddJobFlowStepsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StepIds` | list<string> |  | The identifiers of the list of steps added to the job flow. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `AddTags`

- Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see [Tag Clusters](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html).
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.AddTags`
- CLI: `aws emr add-tags`
- boto3: `add_tags` (client `emr`)
- IAM actions: `elasticmapreduce:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | The Amazon EMR resource identifier to which tags will be added. For example, a cluster identifier or an Amazon EMR Studio ID. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | A list of tags to associate with a resource. Tags are user-defined key-value pairs that consist of a required key string with a maximum of 128 characters, and an optional value string with a maximum of 256 characters. |
| `ClusterId` | string | no | length 0..256 | The ID of the cluster that scopes the tag operation. Required when the resource being tagged is a session-scoped resource. |

Response (`AddTagsOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CancelSteps`

- Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later, excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a `PENDING` or `RUNNING` state. In earlier versions of Amazon EMR, you can only cancel steps that are in a `PENDING` state.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.CancelSteps`
- CLI: `aws emr cancel-steps`
- boto3: `cancel_steps` (client `emr`)
- IAM actions: `elasticmapreduce:CancelSteps`

Request (`CancelStepsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The `ClusterID` for the specified steps that will be canceled. Use RunJobFlow and ListClusters to get ClusterIDs. |
| `StepIds` | list<string> | yes |  | The list of `StepIDs` to cancel. Use ListSteps to get steps and their states for the specified cluster. |
| `StepCancellationOption` | [StepCancellationOption](shapes-1.md#stepcancellationoption) | no |  | The option to choose to cancel `RUNNING` steps. By default, the value is `SEND_INTERRUPT`. |

Response (`CancelStepsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CancelStepsInfoList` | list<[CancelStepsInfo](shapes-1.md#cancelstepsinfo)> |  | A list of CancelStepsInfo, which shows the status of specified cancel requests for each `StepID` specified. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreatePersistentAppUI`

- Creates a persistent application user interface.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.CreatePersistentAppUI`
- CLI: `aws emr create-persistent-app-ui`
- boto3: `create_persistent_app_ui` (client `emr`)
- IAM actions: `elasticmapreduce:AccessAllEventLogs`, `elasticmapreduce:AddTags`, `elasticmapreduce:CreatePersistentAppUI`

Request (`CreatePersistentAppUIInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetResourceArn` | string | yes | length 20..2048 | The unique Amazon Resource Name (ARN) of the target resource. |
| `EMRContainersConfig` | [EMRContainersConfig](shapes-1.md#emrcontainersconfig) | no |  | The EMR containers configuration. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags for the persistent application user interface. |
| `XReferer` | string | no |  | The cross reference for the persistent application user interface. |
| `ProfilerType` | [ProfilerType](shapes-1.md#profilertype) | no |  | The profiler type for the persistent application user interface. |

Response (`CreatePersistentAppUIOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PersistentAppUIId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The persistent application user interface identifier. |
| `RuntimeRoleEnabledCluster` | boolean |  | Represents if the EMR on EC2 cluster that the persisent application user interface is created for is a runtime role enabled cluster or not. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateSecurityConfiguration`

- Creates a security configuration, which is stored in the service and can be specified when a cluster is created.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.CreateSecurityConfiguration`
- CLI: `aws emr create-security-configuration`
- boto3: `create_security_configuration` (client `emr`)
- IAM actions: `elasticmapreduce:CreateSecurityConfiguration`

Request (`CreateSecurityConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |
| `SecurityConfiguration` | string | yes |  | The security configuration details in JSON format. For JSON parameters and examples, see [Use Security Configurations to Set Up Cluster Security](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-security-configurations.html) in the Amazon EMR Management Guide. |

Response (`CreateSecurityConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |
| `CreationDateTime` | timestamp |  | The date and time the security configuration was created. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateStudio`

- Creates a new Amazon EMR Studio.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.CreateStudio`
- CLI: `aws emr create-studio`
- boto3: `create_studio` (client `emr`)
- IAM actions: `elasticmapreduce:AddTags`, `elasticmapreduce:CreateStudio`, `iam:PassRole`

Request (`CreateStudioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A descriptive name for the Amazon EMR Studio. |
| `Description` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A detailed description of the Amazon EMR Studio. |
| `AuthMode` | [AuthMode](shapes-1.md#authmode) | yes |  | Specifies whether the Studio authenticates users using IAM or IAM Identity Center. |
| `VpcId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon Virtual Private Cloud (Amazon VPC) to associate with the Studio. |
| `SubnetIds` | list<string> | yes |  | A list of subnet IDs to associate with the Amazon EMR Studio. A Studio can have a maximum of 5 subnets. The subnets must belong to the VPC specified by `VpcId`. Studio users can create a Workspace in any of the specified subnets. |
| `ServiceRole` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The IAM role that the Amazon EMR Studio assumes. The service role provides a way for Amazon EMR Studio to interoperate with other Amazon Web Services services. |
| `UserRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The IAM user role that users and groups assume when logged in to an Amazon EMR Studio. Only specify a `UserRole` when you use IAM Identity Center authentication. The permissions attached to the `UserRole` can be scoped down for each user or group using session policies. |
| `WorkspaceSecurityGroupId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio Workspace security group. The Workspace security group allows outbound network traffic to resources in the Engine security group, and it must be in the same VPC specified by `VpcId`. |
| `EngineSecurityGroupId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio Engine security group. The Engine security group allows inbound network traffic from the Workspace security group, and it must be in the same VPC specified by `VpcId`. |
| `DefaultS3Location` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location to back up Amazon EMR Studio Workspaces and notebook files. |
| `IdpAuthUrl` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The authentication endpoint of your identity provider (IdP). Specify this value when you use IAM authentication and want to let federated users log in to a Studio with the Studio URL and credentials from your IdP. Amazon EMR Studio redirects users to this endpoint to enter credentials. |
| `IdpRelayStateParameterName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name that your identity provider (IdP) uses for its `RelayState` parameter. For example, `RelayState` or `TargetSource`. Specify this value when you use IAM authentication and want to let federated users log in to a Studio using the Studio URL. The `RelayState` parameter differs by IdP. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to associate with the Amazon EMR Studio. Tags are user-defined key-value pairs that consist of a required key string with a maximum of 128 characters, and an optional value string with a maximum of 256 characters. |
| `TrustedIdentityPropagationEnabled` | boolean | no |  | A Boolean indicating whether to enable Trusted identity propagation for the Studio. The default value is `false`. |
| `IdcUserAssignment` | [IdcUserAssignment](shapes-1.md#idcuserassignment) | no |  | Specifies whether IAM Identity Center user assignment is `REQUIRED` or `OPTIONAL`. If the value is set to `REQUIRED`, users must be explicitly assigned to the Studio application to access the Studio. |
| `IdcInstanceArn` | string | no | length 20..2048 | The ARN of the IAM Identity Center instance to create the Studio application. |
| `EncryptionKeyArn` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to Amazon S3. |

Response (`CreateStudioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StudioId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `Url` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique Studio access URL. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateStudioSessionMapping`

- Maps a user or group to the Amazon EMR Studio specified by `StudioId`, and applies a session policy to refine Studio permissions for that user or group. Use `CreateStudioSessionMapping` to assign users to a Studio when you use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM authentication, see [Assign a user or group to your EMR Studio](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-manage-users.html#emr-studio-assign-users-groups).
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.CreateStudioSessionMapping`
- CLI: `aws emr create-studio-session-mapping`
- boto3: `create_studio_session_mapping` (client `emr`)
- IAM actions: `elasticmapreduce:CreateStudioSessionMapping`

Request (`CreateStudioSessionMappingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio to which the user or group will be mapped. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group from the IAM Identity Center Identity Store. For more information, see [UserId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserId) and [GroupId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-GroupId) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified, but not both. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user or group. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified, but not both. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | yes |  | Specifies whether the identity to map to the Amazon EMR Studio is a user or a group. |
| `SessionPolicyArn` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) for the session policy that will be applied to the user or group. You should specify the ARN for the session policy that you want to apply, not the ARN of your user role. For more information, see [Create an Amazon EMR Studio User Role with Session Policies](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-user-role.html). |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteSecurityConfiguration`

- Deletes a security configuration.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DeleteSecurityConfiguration`
- CLI: `aws emr delete-security-configuration`
- boto3: `delete_security_configuration` (client `emr`)
- IAM actions: `elasticmapreduce:DeleteSecurityConfiguration`

Request (`DeleteSecurityConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |

Response (`DeleteSecurityConfigurationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteStudio`

- Removes an Amazon EMR Studio from the Studio metadata store.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DeleteStudio`
- CLI: `aws emr delete-studio`
- boto3: `delete_studio` (client `emr`)
- IAM actions: `elasticmapreduce:DeleteStudio`

Request (`DeleteStudioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteStudioSessionMapping`

- Removes a user or group from an Amazon EMR Studio.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DeleteStudioSessionMapping`
- CLI: `aws emr delete-studio-session-mapping`
- boto3: `delete_studio_session_mapping` (client `emr`)
- IAM actions: `elasticmapreduce:DeleteStudioSessionMapping`

Request (`DeleteStudioSessionMappingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group to remove from the Amazon EMR Studio. For more information, see [UserId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserId) and [GroupId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-GroupId) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user name or group to remove from the Amazon EMR Studio. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | yes |  | Specifies whether the identity to delete from the Amazon EMR Studio is a user or a group. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeCluster`

- Provides cluster-level details including status, hardware and software configuration, VPC settings, and so on.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeCluster`
- CLI: `aws emr describe-cluster`
- boto3: `describe_cluster` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeCluster`

Request (`DescribeClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The identifier of the cluster to describe. |

Response (`DescribeClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-2.md#cluster) |  | This output contains the details for the requested cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeJobFlows`

- Deprecated
- This API is no longer supported and will eventually be removed. We recommend you use ListClusters, DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead.<br>DescribeJobFlows returns a list of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job flow states, and restrictions on job flow creation date and time.<br>Regardless of supplied parameters, only job flows created within the last two months are returned.<br>If no parameters are supplied, then job flows matching either of the following criteria are returned:<br>- Job flows created and completed in the last two weeks<br>- Job flows created within the last two months that are in one of the following states: `RUNNING`, `WAITING`, `SHUTTING_DOWN`, `STARTING`<br>Amazon EMR can return a maximum of 512 job flow descriptions.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeJobFlows`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_job_flows` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeJobFlows`

Request (`DescribeJobFlowsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | Return only job flows created after this date and time. |
| `CreatedBefore` | timestamp | no |  | Return only job flows created before this date and time. |
| `JobFlowIds` | list<string> | no |  | Return only job flows whose job flow ID is contained in this list. |
| `JobFlowStates` | list<[JobFlowExecutionState](shapes-1.md#jobflowexecutionstate)> | no |  | Return only job flows whose state is contained in this list. |

Response (`DescribeJobFlowsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobFlows` | list<[JobFlowDetail](shapes-2.md#jobflowdetail)> |  | A list of job flows matching the parameters supplied. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeNotebookExecution`

- Provides details of a notebook execution.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeNotebookExecution`
- CLI: `aws emr describe-notebook-execution`
- boto3: `describe_notebook_execution` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeNotebookExecution`

Request (`DescribeNotebookExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookExecutionId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the notebook execution. |

Response (`DescribeNotebookExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookExecution` | [NotebookExecution](shapes-2.md#notebookexecution) |  | Properties of the notebook execution. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribePersistentAppUI`

- Describes a persistent application user interface.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribePersistentAppUI`
- CLI: `aws emr describe-persistent-app-ui`
- boto3: `describe_persistent_app_ui` (client `emr`)
- IAM actions: `elasticmapreduce:DescribePersistentAppUI`

Request (`DescribePersistentAppUIInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PersistentAppUIId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier for the persistent application user interface. |

Response (`DescribePersistentAppUIOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PersistentAppUI` | [PersistentAppUI](shapes-2.md#persistentappui) |  | The persistent application user interface. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeReleaseLabel`

- Provides Amazon EMR release label details, such as the releases available the Region where the API request is run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases that support a specified version of Spark.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeReleaseLabel`
- CLI: `aws emr describe-release-label`
- boto3: `describe_release_label` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeReleaseLabel`

Request (`DescribeReleaseLabelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReleaseLabel` | string | no |  | The target release label to be described. |
| `NextToken` | string | no |  | The pagination token. Reserved for future use. Currently set to null. |
| `MaxResults` | integer | no | range 1..100 | Reserved for future use. Currently set to null. |

Response (`DescribeReleaseLabelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReleaseLabel` | string |  | The target release label described in the response. |
| `Applications` | list<[SimplifiedApplication](shapes-1.md#simplifiedapplication)> |  | The list of applications available for the target release label. `Name` is the name of the application. `Version` is the concise version of the application. |
| `NextToken` | string |  | The pagination token. Reserved for future use. Currently set to null. |
| `AvailableOSReleases` | list<[OSRelease](shapes-1.md#osrelease)> |  | The list of available Amazon Linux release versions for an Amazon EMR release. Contains a Label field that is formatted as shown in [Amazon Linux 2 Release Notes](https://docs.aws.amazon.com/AL2/latest/relnotes/relnotes-al2.html). For example, [2.0.20220218.1](https://docs.aws.amazon.com/AL2/latest/relnotes/relnotes-20220218.html). |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeSecurityConfiguration`

- Provides the details of a security configuration by returning the configuration JSON.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeSecurityConfiguration`
- CLI: `aws emr describe-security-configuration`
- boto3: `describe_security_configuration` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeSecurityConfiguration`

Request (`DescribeSecurityConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |

Response (`DescribeSecurityConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the security configuration. |
| `SecurityConfiguration` | string |  | The security configuration details in JSON format. |
| `CreationDateTime` | timestamp |  | The date and time the security configuration was created |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeStep`

- Provides more detail about the cluster step.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeStep`
- CLI: `aws emr describe-step`
- boto3: `describe_step` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeStep`

Request (`DescribeStepInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The identifier of the cluster with steps to describe. |
| `StepId` | string | yes |  | The identifier of the step to describe. |

Response (`DescribeStepOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Step` | [Step](shapes-2.md#step) |  | The step details for the requested step identifier. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeStudio`

- Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.DescribeStudio`
- CLI: `aws emr describe-studio`
- boto3: `describe_studio` (client `emr`)
- IAM actions: `elasticmapreduce:DescribeStudio`

Request (`DescribeStudioInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EMR Studio ID. |

Response (`DescribeStudioOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Studio` | [Studio](shapes-2.md#studio) |  | The Amazon EMR Studio details. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetAutoTerminationPolicy`

- Returns the auto-termination policy for an Amazon EMR cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetAutoTerminationPolicy`
- CLI: `aws emr get-auto-termination-policy`
- boto3: `get_auto_termination_policy` (client `emr`)
- IAM actions: `elasticmapreduce:GetAutoTerminationPolicy`

Request (`GetAutoTerminationPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of the Amazon EMR cluster for which the auto-termination policy will be fetched. |

Response (`GetAutoTerminationPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoTerminationPolicy` | [AutoTerminationPolicy](shapes-1.md#autoterminationpolicy) |  | Specifies the auto-termination policy that is attached to an Amazon EMR cluster. |

### `GetBlockPublicAccessConfiguration`

- Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current Region. For more information see [Configure Block Public Access for Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/configure-block-public-access.html) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetBlockPublicAccessConfiguration`
- CLI: `aws emr get-block-public-access-configuration`
- boto3: `get_block_public_access_configuration` (client `emr`)
- IAM actions: `elasticmapreduce:GetBlockPublicAccessConfiguration`

Request (`GetBlockPublicAccessConfigurationInput`):

(no members)

Response (`GetBlockPublicAccessConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlockPublicAccessConfiguration` | [BlockPublicAccessConfiguration](shapes-1.md#blockpublicaccessconfiguration) |  | A configuration for Amazon EMR block public access. The configuration applies to all clusters created in your account for the current Region. The configuration specifies whether block public access is enabled. If block public access is enabled, security groups associated with the cluster cannot have rules that allow inbound traffic from 0.0.0.0/0 or ::/0 on a port, unless the port is specified as an exception using `PermittedPublicSecurityGroupRuleRanges` in the `BlockPublicAccessConfiguration`. By default, Port 22 (SSH) is an exception, and public access is allowed on this port. You can change this by updating the block public access configuration to remove the exception.<br>Note:<br>For accounts that created clusters in a Region before November 25, 2019, block public access is disabled by default in that Region. To use this feature, you must manually enable and configure it. For accounts that did not create an Amazon EMR cluster in a Region before this date, block public access is enabled by default in that Region. |
| `BlockPublicAccessConfigurationMetadata` | [BlockPublicAccessConfigurationMetadata](shapes-1.md#blockpublicaccessconfigurationmetadata) |  | Properties that describe the Amazon Web Services principal that created the `BlockPublicAccessConfiguration` using the `PutBlockPublicAccessConfiguration` action as well as the date and time that the configuration was created. Each time a configuration for block public access is updated, Amazon EMR updates this metadata. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetClusterSessionCredentials`

- Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a cluster with fine-grained access control activated. You can use these credentials to connect to cluster endpoints that support username and password authentication.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetClusterSessionCredentials`
- CLI: `aws emr get-cluster-session-credentials`
- boto3: `get_cluster_session_credentials` (client `emr`)
- IAM actions: `elasticmapreduce:GetClusterSessionCredentials`

Request (`GetClusterSessionCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the cluster. |
| `ExecutionRoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the runtime role for interactive workload submission on the cluster. The runtime role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the following format: `arn:partition:service:region:account:resource`. |

Response (`GetClusterSessionCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-2.md#credentials) |  | The credentials that you can use to connect to cluster endpoints that support username and password authentication. |
| `ExpiresAt` | timestamp |  | The time when the credentials that are returned by the `GetClusterSessionCredentials` API expire. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetManagedScalingPolicy`

- Fetches the attached managed scaling policy for an Amazon EMR cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetManagedScalingPolicy`
- CLI: `aws emr get-managed-scaling-policy`
- boto3: `get_managed_scaling_policy` (client `emr`)
- IAM actions: `elasticmapreduce:GetManagedScalingPolicy`

Request (`GetManagedScalingPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of the cluster for which the managed scaling policy will be fetched. |

Response (`GetManagedScalingPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedScalingPolicy` | [ManagedScalingPolicy](shapes-1.md#managedscalingpolicy) |  | Specifies the managed scaling policy that is attached to an Amazon EMR cluster. |

### `GetOnClusterAppUIPresignedURL`

- The presigned URL properties for the cluster's application user interface.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetOnClusterAppUIPresignedURL`
- CLI: `aws emr get-on-cluster-app-ui-presigned-url`
- boto3: `get_on_cluster_app_ui_presigned_url` (client `emr`)
- IAM actions: `elasticmapreduce:GetOnClusterAppUIPresignedURL`

Request (`GetOnClusterAppUIPresignedURLInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The cluster ID associated with the cluster's application user interface presigned URL. |
| `OnClusterAppUIType` | [OnClusterAppUIType](shapes-1.md#onclusterappuitype) | no |  | The application UI type associated with the cluster's application user interface presigned URL. |
| `ApplicationId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The application ID associated with the cluster's application user interface presigned URL. |
| `DryRun` | boolean | no |  | Determines if the user interface presigned URL is for a dry run. |
| `ExecutionRoleArn` | string | no | length 20..2048 | The execution role ARN associated with the cluster's application user interface presigned URL. |

Response (`GetOnClusterAppUIPresignedURLOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PresignedURLReady` | boolean |  | Used to determine if the presigned URL is ready. |
| `PresignedURL` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The cluster's generated presigned URL. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetPersistentAppUIPresignedURL`

- The presigned URL properties for the cluster's application user interface.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetPersistentAppUIPresignedURL`
- CLI: `aws emr get-persistent-app-ui-presigned-url`
- boto3: `get_persistent_app_ui_presigned_url` (client `emr`)
- IAM actions: `elasticmapreduce:GetPersistentAppUIPresignedURL`

Request (`GetPersistentAppUIPresignedURLInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PersistentAppUIId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The persistent application user interface ID associated with the presigned URL. |
| `PersistentAppUIType` | [PersistentAppUIType](shapes-1.md#persistentappuitype) | no |  | The persistent application user interface type associated with the presigned URL. |
| `ApplicationId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The application ID associated with the presigned URL. |
| `AuthProxyCall` | boolean | no |  | A boolean that represents if the caller is an authentication proxy call. |
| `ExecutionRoleArn` | string | no | length 20..2048 | The execution role ARN associated with the presigned URL. |

Response (`GetPersistentAppUIPresignedURLOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PresignedURLReady` | boolean |  | Used to determine if the presigned URL is ready. |
| `PresignedURL` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The returned presigned URL. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetSession`

- Returns detailed information about a session.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetSession`
- CLI: `aws emr get-session`
- boto3: `get_session` (client `emr`)
- IAM actions: `elasticmapreduce:GetSession`

Request (`GetSessionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster that the session belongs to. |
| `SessionId` | string | yes | length 0..256 | The ID of the session. |

Response (`GetSessionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Session` | [Session](shapes-2.md#session) |  | The output displays information about the session. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetSessionEndpoint`

- Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use the endpoint and token to connect a PySpark client to the session. Call this operation again when the token expires to obtain a new one.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetSessionEndpoint`
- CLI: `aws emr get-session-endpoint`
- boto3: `get_session_endpoint` (client `emr`)
- IAM actions: `elasticmapreduce:GetSessionEndpoint`

Request (`GetSessionEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster that the session belongs to. |
| `SessionId` | string | yes | length 0..256 | The ID of the session. |

Response (`GetSessionEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoint` | string | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Spark Connect endpoint URL to use in the PySpark client. |
| `AuthToken` | string | sensitive | A time-limited authentication token used to connect to the Spark Connect endpoint. |
| `AuthTokenExpirationTime` | timestamp |  | The time at which the authentication token expires. After this time, call `GetSessionEndpoint` again to obtain a new token. |
| `Credentials` | [Credentials](shapes-2.md#credentials) |  | Username and password used to authenticate with the Spark Connect server when connecting directly over VPC peering. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetStudioSessionMapping`

- Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetStudioSessionMapping`
- CLI: `aws emr get-studio-session-mapping`
- boto3: `get_studio_session_mapping` (client `emr`)
- IAM actions: `elasticmapreduce:GetStudioSessionMapping`

Request (`GetStudioSessionMappingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The globally unique identifier (GUID) of the user or group. For more information, see [UserId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserId) and [GroupId](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-GroupId) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityName` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the user or group to fetch. For more information, see [UserName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html#singlesignon-Type-User-UserName) and [DisplayName](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html#singlesignon-Type-Group-DisplayName) in the IAM Identity Center Identity Store API Reference. Either `IdentityName` or `IdentityId` must be specified. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | yes |  | Specifies whether the identity to fetch is a user or a group. |

Response (`GetStudioSessionMappingOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionMapping` | [SessionMappingDetail](shapes-1.md#sessionmappingdetail) |  | The session mapping details for the specified Amazon EMR Studio and identity, including session policy ARN and creation time. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetSystemTablesConfiguration`

- Returns the system tables configuration of your account in the current Region. For each Amazon EMR platform, the response shows which system tables are enabled, how they are encrypted, and the status of each table. You can request a single platform.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.GetSystemTablesConfiguration`
- CLI: `aws emr get-system-tables-configuration`
- boto3: `get_system_tables_configuration` (client `emr`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetSystemTablesConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [SystemTablesPlatform](shapes-2.md#systemtablesplatform) | no |  | The platform to return. If you omit it, the response includes every platform. |

Response (`GetSystemTablesConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Configurations` | list<[SystemTablesConfigurationSummary](shapes-2.md#systemtablesconfigurationsummary)> | length 0..4 | The system tables configuration of every platform, or of the platform that you requested. A platform that has never been configured has a `Mode` of `NONE`, and each of its tables is `DISABLED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListBootstrapActions`

- Provides information about the bootstrap actions associated with a cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListBootstrapActions`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_bootstrap_actions` (client `emr`)
- IAM actions: `elasticmapreduce:ListBootstrapActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `BootstrapActions`

Request (`ListBootstrapActionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The cluster identifier for the bootstrap actions to list. |
| `Marker` | string | no |  | The pagination token that indicates the next set of results to retrieve. |

Response (`ListBootstrapActionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BootstrapActions` | list<[Command](shapes-1.md#command)> |  | The bootstrap actions associated with the cluster. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListClusters`

- Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the paging of the cluster list across multiple ListClusters calls.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListClusters`
- CLI: `aws emr list-clusters`
- boto3: `list_clusters` (client `emr`)
- IAM actions: `elasticmapreduce:ListClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Clusters`

Request (`ListClustersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAfter` | timestamp | no |  | The creation date and time beginning value filter for listing clusters. |
| `CreatedBefore` | timestamp | no |  | The creation date and time end value filter for listing clusters. |
| `ClusterStates` | list<[ClusterState](shapes-1.md#clusterstate)> | no |  | The cluster state filters to apply when listing clusters. Clusters that change state while this action runs may be not be returned as expected in the list of clusters. |
| `Marker` | string | no |  | The pagination token that indicates the next set of results to retrieve. |

Response (`ListClustersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Clusters` | list<[ClusterSummary](shapes-1.md#clustersummary)> |  | The list of clusters for the account based on the given filters. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListInstanceFleets`

- Lists all available details about the instance fleets in a cluster.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListInstanceFleets`
- CLI: `aws emr list-instance-fleets`
- boto3: `list_instance_fleets` (client `emr`)
- IAM actions: `elasticmapreduce:ListInstanceFleets`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `InstanceFleets`

Request (`ListInstanceFleetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The unique identifier of the cluster. |
| `Marker` | string | no |  | The pagination token that indicates the next set of results to retrieve. |

Response (`ListInstanceFleetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceFleets` | list<[InstanceFleet](shapes-2.md#instancefleet)> |  | The list of instance fleets for the cluster and given filters. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListInstanceGroups`

- Provides all available details about the instance groups in a cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListInstanceGroups`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_instance_groups` (client `emr`)
- IAM actions: `elasticmapreduce:ListInstanceGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `InstanceGroups`

Request (`ListInstanceGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The identifier of the cluster for which to list the instance groups. |
| `Marker` | string | no |  | The pagination token that indicates the next set of results to retrieve. |

Response (`ListInstanceGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceGroups` | list<[InstanceGroup](shapes-2.md#instancegroup)> |  | The list of instance groups for the cluster and given filters. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListInstances`

- Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30 days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active: AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListInstances`
- CLI: `aws emr list-instances`
- boto3: `list_instances` (client `emr`)
- IAM actions: `elasticmapreduce:ListInstances`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Instances`

Request (`ListInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The identifier of the cluster for which to list the instances. |
| `InstanceGroupId` | string | no | length 0..256 | The identifier of the instance group for which to list the instances. |
| `InstanceGroupTypes` | list<[InstanceGroupType](shapes-1.md#instancegrouptype)> | no |  | The type of instance group for which to list the instances. |
| `InstanceFleetId` | string | no | length 0..256 | The unique identifier of the instance fleet. |
| `InstanceFleetType` | [InstanceFleetType](shapes-1.md#instancefleettype) | no |  | The node type of the instance fleet. For example MASTER, CORE, or TASK. |
| `InstanceStates` | list<[InstanceState](shapes-1.md#instancestate)> | no |  | A list of instance states that will filter the instances returned with this request. |
| `Marker` | string | no |  | The pagination token that indicates the next set of results to retrieve. |

Response (`ListInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[Instance](shapes-1.md#instance)> |  | The list of instances for the cluster and given filters. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListNotebookExecutions`

- Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging of a longer notebook execution list across multiple `ListNotebookExecutions` calls.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListNotebookExecutions`
- CLI: `aws emr list-notebook-executions`
- boto3: `list_notebook_executions` (client `emr`)
- IAM actions: `elasticmapreduce:ListNotebookExecutions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `NotebookExecutions`

Request (`ListNotebookExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EditorId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique ID of the editor associated with the notebook execution. |
| `Status` | [NotebookExecutionStatus](shapes-1.md#notebookexecutionstatus) | no |  | The status filter for listing notebook executions.<br>- `START_PENDING` indicates that the cluster has received the execution request but execution has not begun.<br>- `STARTING` indicates that the execution is starting on the cluster.<br>- `RUNNING` indicates that the execution is being processed by the cluster.<br>- `FINISHING` indicates that execution processing is in the final stages.<br>- `FINISHED` indicates that the execution has completed without error.<br>- `FAILING` indicates that the execution is failing and will not finish successfully.<br>- `FAILED` indicates that the execution failed.<br>- `STOP_PENDING` indicates that the cluster has received a `StopNotebookExecution` request and the stop is pending.<br>- `STOPPING` indicates that the cluster is in the process of stopping the execution as a result of a `StopNotebookExecution` request.<br>- `STOPPED` indicates that the execution stopped because of a `StopNotebookExecution` request. |
| `From` | timestamp | no |  | The beginning of time range filter for listing notebook executions. The default is the timestamp of 30 days ago. |
| `To` | timestamp | no |  | The end of time range filter for listing notebook executions. The default is the current timestamp. |
| `Marker` | string | no |  | The pagination token, returned by a previous `ListNotebookExecutions` call, that indicates the start of the list for this `ListNotebookExecutions` call. |
| `ExecutionEngineId` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique ID of the execution engine. |

Response (`ListNotebookExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookExecutions` | list<[NotebookExecutionSummary](shapes-1.md#notebookexecutionsummary)> |  | A list of notebook executions. |
| `Marker` | string |  | A pagination token that a subsequent `ListNotebookExecutions` can use to determine the next set of results to retrieve. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListReleaseLabels`

- Retrieves release labels of Amazon EMR services in the Region where the API is called.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListReleaseLabels`
- CLI: `aws emr list-release-labels`
- boto3: `list_release_labels` (client `emr`)
- IAM actions: `elasticmapreduce:ListReleaseLabels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListReleaseLabelsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [ReleaseLabelFilter](shapes-1.md#releaselabelfilter) | no |  | Filters the results of the request. `Prefix` specifies the prefix of release labels to return. `Application` specifies the application (with/without version) of release labels to return. |
| `NextToken` | string | no |  | Specifies the next page of results. If `NextToken` is not specified, which is usually the case for the first request of ListReleaseLabels, the first page of results are determined by other filtering parameters or by the latest version. The `ListReleaseLabels` request fails if the identity (Amazon Web Services account ID) and all filtering parameters are different from the original request, or if the `NextToken` is expired or tampered with. |
| `MaxResults` | integer | no | range 1..100 | Defines the maximum number of release labels to return in a single response. The default is `100`. |

Response (`ListReleaseLabelsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReleaseLabels` | list<string> |  | The returned release labels. |
| `NextToken` | string |  | Used to paginate the next page of results if specified in the next `ListReleaseLabels` request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSecurityConfigurations`

- Lists all the security configurations visible to this account, providing their creation dates and times, and their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of the cluster list across multiple ListSecurityConfigurations calls.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListSecurityConfigurations`
- CLI: `aws emr list-security-configurations`
- boto3: `list_security_configurations` (client `emr`)
- IAM actions: `elasticmapreduce:ListSecurityConfigurations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SecurityConfigurations`

Request (`ListSecurityConfigurationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no |  | The pagination token that indicates the set of results to retrieve. |

Response (`ListSecurityConfigurationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityConfigurations` | list<[SecurityConfigurationSummary](shapes-1.md#securityconfigurationsummary)> |  | The creation date and time, and name, of each security configuration. |
| `Marker` | string |  | A pagination token that indicates the next set of results to retrieve. Include the marker in the next ListSecurityConfiguration call to retrieve the next page of results, if required. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSessions`

- Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned first.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListSessions`
- CLI: `aws emr list-sessions`
- boto3: `list_sessions` (client `emr`)
- IAM actions: `elasticmapreduce:ListSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Sessions`

Request (`ListSessionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The ID of the cluster to list sessions for. |
| `SessionStates` | list<[SessionState](shapes-1.md#sessionstate)> | no |  | An optional filter that limits the results to sessions in the specified states. |
| `NextToken` | string | no |  | The pagination token returned by a previous `ListSessions` call. Use it to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of sessions to return in each page of results. |

Response (`ListSessionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sessions` | list<[Session](shapes-2.md#session)> |  | The sessions that match the request. |
| `NextToken` | string |  | The pagination token to use in a subsequent `ListSessions` call to retrieve the next page of results. This field is absent when there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSteps`

- Provides a list of steps for the cluster in reverse order unless you specify `stepIds` with the request or filter by `StepStates`. You can specify a maximum of 10 `stepIDs`. The CLI automatically paginates results to return a list greater than 50 steps. To return more than 50 steps using the CLI, specify a `Marker`, which is a pagination token that indicates the next set of steps to retrieve.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListSteps`
- CLI: `aws emr list-steps`
- boto3: `list_steps` (client `emr`)
- IAM actions: `elasticmapreduce:ListSteps`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Steps`

Request (`ListStepsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The identifier of the cluster for which to list the steps. |
| `StepStates` | list<[StepState](shapes-2.md#stepstate)> | no |  | The filter to limit the step list based on certain states. |
| `StepIds` | list<string> | no |  | The filter to limit the step list based on the identifier of the steps. You can specify a maximum of ten Step IDs. The character constraint applies to the overall length of the array. |
| `Marker` | string | no |  | The maximum number of steps that a single `ListSteps` action returns is 50. To return a longer list of steps, use multiple `ListSteps` actions along with the `Marker` parameter, which is a pagination token that indicates the next set of results to retrieve. |

Response (`ListStepsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Steps` | list<[StepSummary](shapes-2.md#stepsummary)> |  | The filtered list of steps for the cluster. |
| `Marker` | string |  | The maximum number of steps that a single `ListSteps` action returns is 50. To return a longer list of steps, use multiple `ListSteps` actions along with the `Marker` parameter, which is a pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListStudioSessionMappings`

- Returns a list of all user or group session mappings for the Amazon EMR Studio specified by `StudioId`.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListStudioSessionMappings`
- CLI: `aws emr list-studio-session-mappings`
- boto3: `list_studio_session_mappings` (client `emr`)
- IAM actions: `elasticmapreduce:ListStudioSessionMappings`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SessionMappings`

Request (`ListStudioSessionMappingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon EMR Studio. |
| `IdentityType` | [IdentityType](shapes-1.md#identitytype) | no |  | Specifies whether to return session mappings for users or groups. If not specified, the results include session mapping details for both users and groups. |
| `Marker` | string | no |  | The pagination token that indicates the set of results to retrieve. |

Response (`ListStudioSessionMappingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionMappings` | list<[SessionMappingSummary](shapes-1.md#sessionmappingsummary)> |  | A list of session mapping summary objects. Each object includes session mapping details such as creation time, identity type (user or group), and Amazon EMR Studio ID. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListStudios`

- Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes details such as ID, Studio Access URL, and creation time for each Studio.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListStudios`
- CLI: `aws emr list-studios`
- boto3: `list_studios` (client `emr`)
- IAM actions: `elasticmapreduce:ListStudios`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Studios`

Request (`ListStudiosInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no |  | The pagination token that indicates the set of results to retrieve. |

Response (`ListStudiosOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Studios` | list<[StudioSummary](shapes-2.md#studiosummary)> |  | The list of Studio summary objects. |
| `Marker` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSupportedInstanceTypes`

- A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region and Amazon EMR release.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ListSupportedInstanceTypes`
- CLI: `aws emr list-supported-instance-types`
- boto3: `list_supported_instance_types` (client `emr`)
- IAM actions: `elasticmapreduce:ListSupportedInstanceTypes`
- Paginated: inputToken `Marker`, outputToken `Marker`

Request (`ListSupportedInstanceTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReleaseLabel` | string | yes |  | The Amazon EMR release label determines the [versions of open-source application packages](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-release-app-versions-6.x.html) that Amazon EMR has installed on the cluster. Release labels are in the format `emr-x.x.x`, where x.x.x is an Amazon EMR release number such as `emr-6.10.0`. For more information about Amazon EMR releases and their included application versions and features, see the [Amazon EMR Release Guide](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-release-components.html) . |
| `Marker` | string | no |  | The pagination token that marks the next set of results to retrieve. |

Response (`ListSupportedInstanceTypesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SupportedInstanceTypes` | list<[SupportedInstanceType](shapes-2.md#supportedinstancetype)> |  | The list of instance types that the release specified in `ListSupportedInstanceTypesInput$ReleaseLabel` supports, filtered by Amazon Web Services Region. |
| `Marker` | string |  | The pagination token that marks the next set of results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyCluster`

- Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ModifyCluster`
- CLI: `aws emr modify-cluster`
- boto3: `modify_cluster` (client `emr`)
- IAM actions: `elasticmapreduce:ModifyCluster`

Request (`ModifyClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes |  | The unique identifier of the cluster. |
| `StepConcurrencyLevel` | integer | no |  | The number of steps that can be executed concurrently. You can specify a minimum of 1 step and a maximum of 256 steps. We recommend that you do not change this parameter while steps are running or the `ActionOnFailure` setting may not behave as expected. For more information see Step$ActionOnFailure. |
| `ExtendedSupport` | boolean | no |  | Reserved. |

Response (`ModifyClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StepConcurrencyLevel` | integer |  | The number of steps that can be executed concurrently. |
| `ExtendedSupport` | boolean |  | Reserved. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyInstanceFleet`

- Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically.<br>Note:<br>The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ModifyInstanceFleet`
- CLI: `aws emr modify-instance-fleet`
- boto3: `modify_instance_fleet` (client `emr`)
- IAM actions: `elasticmapreduce:ModifyInstanceFleet`

Request (`ModifyInstanceFleetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | The unique identifier of the cluster. |
| `InstanceFleet` | [InstanceFleetModifyConfig](shapes-2.md#instancefleetmodifyconfig) | yes |  | The configuration parameters of the instance fleet. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyInstanceGroups`

- ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input parameters include the new target instance count for the group and the instance group ID. The call will either succeed or fail atomically.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.ModifyInstanceGroups`
- CLI: `aws emr modify-instance-groups`
- boto3: `modify_instance_groups` (client `emr`)
- IAM actions: `elasticmapreduce:ModifyInstanceGroups`

Request (`ModifyInstanceGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | no | length 0..256 | The ID of the cluster to which the instance group belongs. |
| `InstanceGroups` | list<[InstanceGroupModifyConfig](shapes-1.md#instancegroupmodifyconfig)> | no |  | Instance groups to change. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `PutAutoScalingPolicy`

- Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.PutAutoScalingPolicy`
- CLI: `aws emr put-auto-scaling-policy`
- boto3: `put_auto_scaling_policy` (client `emr`)
- IAM actions: `elasticmapreduce:PutAutoScalingPolicy`

Request (`PutAutoScalingPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this cluster. |
| `InstanceGroupId` | string | yes | length 0..256 | Specifies the ID of the instance group to which the automatic scaling policy is applied. |
| `AutoScalingPolicy` | [AutoScalingPolicy](shapes-2.md#autoscalingpolicy) | yes |  | Specifies the definition of the automatic scaling policy. |

Response (`PutAutoScalingPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterId` | string | length 0..256 | Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this cluster. |
| `InstanceGroupId` | string | length 0..256 | Specifies the ID of the instance group to which the scaling policy is applied. |
| `AutoScalingPolicy` | [AutoScalingPolicyDescription](shapes-2.md#autoscalingpolicydescription) |  | The automatic scaling policy definition. |
| `ClusterArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the cluster. |

### `PutAutoTerminationPolicy`

- Note:<br>Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see [Using an auto-termination policy](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-auto-termination-policy.html).<br>Creates or updates an auto-termination policy for an Amazon EMR cluster. An auto-termination policy defines the amount of idle time in seconds after which a cluster automatically terminates. For alternative cluster termination options, see [Control cluster termination](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-termination.html).
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.PutAutoTerminationPolicy`
- CLI: `aws emr put-auto-termination-policy`
- boto3: `put_auto_termination_policy` (client `emr`)
- IAM actions: `elasticmapreduce:PutAutoTerminationPolicy`

Request (`PutAutoTerminationPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of the Amazon EMR cluster to which the auto-termination policy will be attached. |
| `AutoTerminationPolicy` | [AutoTerminationPolicy](shapes-1.md#autoterminationpolicy) | no |  | Specifies the auto-termination policy to attach to the cluster. |

Response (`PutAutoTerminationPolicyOutput`):

(no members)

### `PutBlockPublicAccessConfiguration`

- Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in the current Region. For more information see [Configure Block Public Access for Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/configure-block-public-access.html) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.PutBlockPublicAccessConfiguration`
- CLI: `aws emr put-block-public-access-configuration`
- boto3: `put_block_public_access_configuration` (client `emr`)
- IAM actions: `elasticmapreduce:PutBlockPublicAccessConfiguration`

Request (`PutBlockPublicAccessConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicAccessConfiguration` | [BlockPublicAccessConfiguration](shapes-1.md#blockpublicaccessconfiguration) | yes |  | A configuration for Amazon EMR block public access. The configuration applies to all clusters created in your account for the current Region. The configuration specifies whether block public access is enabled. If block public access is enabled, security groups associated with the cluster cannot have rules that allow inbound traffic from 0.0.0.0/0 or ::/0 on a port, unless the port is specified as an exception using `PermittedPublicSecurityGroupRuleRanges` in the `BlockPublicAccessConfiguration`. By default, Port 22 (SSH) is an exception, and public access is allowed on this port. You can change this by updating `BlockPublicSecurityGroupRules` to remove the exception.<br>Note:<br>For accounts that created clusters in a Region before November 25, 2019, block public access is disabled by default in that Region. To use this feature, you must manually enable and configure it. For accounts that did not create an Amazon EMR cluster in a Region before this date, block public access is enabled by default in that Region. |

Response (`PutBlockPublicAccessConfigurationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `PutManagedScalingPolicy`

- Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy only applies to the core and task nodes. The master node cannot be scaled after initial configuration.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.PutManagedScalingPolicy`
- CLI: `aws emr put-managed-scaling-policy`
- boto3: `put_managed_scaling_policy` (client `emr`)
- IAM actions: `elasticmapreduce:PutManagedScalingPolicy`

Request (`PutManagedScalingPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of an Amazon EMR cluster where the managed scaling policy is attached. |
| `ManagedScalingPolicy` | [ManagedScalingPolicy](shapes-1.md#managedscalingpolicy) | yes |  | Specifies the constraints for the managed scaling policy. |

Response (`PutManagedScalingPolicyOutput`):

(no members)

### `PutSystemTablesConfiguration`

- Enables or disables system tables for one or more Amazon EMR platforms in your account in the current Region. System tables store Amazon EMR operational data as Apache Iceberg tables in Amazon S3 Tables in your account. For each platform in the request, the operation replaces that platform's system tables configuration; platforms that you don't specify are unchanged. The operation isn't atomic across platforms: if it returns an error, some of the platforms in the request might already be updated. Call `GetSystemTablesConfiguration` to see the current configuration of each platform before you retry. Tables are set up asynchronously: a table that you enable reports `PROVISIONING` until it is ready. Use `GetSystemTablesConfiguration` to check its status. If the storage for your system tables is still transitioning after a recent deletion, the operation returns a `ConflictException`. Wait a few minutes and retry.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.PutSystemTablesConfiguration`
- CLI: `aws emr put-system-tables-configuration`
- boto3: `put_system_tables_configuration` (client `emr`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutSystemTablesConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platforms` | list<[SystemTablesConfiguration](shapes-2.md#systemtablesconfiguration)> | yes | length 1..4 | The system tables configuration to apply to each platform. Specify each platform at most once. |

Response (`PutSystemTablesConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Configurations` | list<[SystemTablesConfigurationSummary](shapes-2.md#systemtablesconfigurationsummary)> | length 0..4 | The resulting system tables configuration of every platform, including platforms that the request didn't change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RemoveAutoScalingPolicy`

- Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.RemoveAutoScalingPolicy`
- CLI: `aws emr remove-auto-scaling-policy`
- boto3: `remove_auto_scaling_policy` (client `emr`)
- IAM actions: `elasticmapreduce:RemoveAutoScalingPolicy`

Request (`RemoveAutoScalingPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this cluster. |
| `InstanceGroupId` | string | yes | length 0..256 | Specifies the ID of the instance group to which the scaling policy is applied. |

Response (`RemoveAutoScalingPolicyOutput`):

(no members)

### `RemoveAutoTerminationPolicy`

- Removes an auto-termination policy from an Amazon EMR cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.RemoveAutoTerminationPolicy`
- CLI: `aws emr remove-auto-termination-policy`
- boto3: `remove_auto_termination_policy` (client `emr`)
- IAM actions: `elasticmapreduce:RemoveAutoTerminationPolicy`

Request (`RemoveAutoTerminationPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of the Amazon EMR cluster from which the auto-termination policy will be removed. |

Response (`RemoveAutoTerminationPolicyOutput`):

(no members)

### `RemoveManagedScalingPolicy`

- Removes a managed scaling policy from a specified Amazon EMR cluster.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.RemoveManagedScalingPolicy`
- CLI: `aws emr remove-managed-scaling-policy`
- boto3: `remove_managed_scaling_policy` (client `emr`)
- IAM actions: `elasticmapreduce:RemoveManagedScalingPolicy`

Request (`RemoveManagedScalingPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 0..256 | Specifies the ID of the cluster from which the managed scaling policy will be removed. |

Response (`RemoveManagedScalingPolicyOutput`):

(no members)

### `RemoveTags`

- Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see [Tag Clusters](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html).<br>The following example removes the stack tag with value Prod from a cluster:
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.RemoveTags`
- CLI: `aws emr remove-tags`
- boto3: `remove_tags` (client `emr`)
- IAM actions: `elasticmapreduce:RemoveTags`

Request (`RemoveTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes |  | The Amazon EMR resource identifier from which tags will be removed. For example, a cluster identifier or an Amazon EMR Studio ID. |
| `TagKeys` | list<string> | yes |  | A list of tag keys to remove from the resource. |
| `ClusterId` | string | no | length 0..256 | The ID of the cluster that scopes the tag operation. Required when the resource being untagged is a session-scoped resource. |

Response (`RemoveTagsOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `RunJobFlow`

- RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig `KeepJobFlowAliveWhenNoSteps` parameter is set to `TRUE`, the cluster transitions to the WAITING state rather than shutting down after the steps have completed.<br>For additional protection, you can set the JobFlowInstancesConfig `TerminationProtected` parameter to `TRUE` to lock the cluster and prevent it from being terminated by API call, user intervention, or in the event of a job flow error.<br>A maximum of 256 steps are allowed in each job flow.<br>If your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to connect to the master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.<br>For long-running clusters, we recommend that you periodically store your results.<br>Note:<br>The instance fleets configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions. The RunJobFlow request can contain InstanceFleets parameters or InstanceGroups parameters, but not both.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.RunJobFlow`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `run_job_flow` (client `emr`)
- IAM actions: `elasticmapreduce:AddTags`, `elasticmapreduce:RunJobFlow`, `iam:PassRole`

Request (`RunJobFlowInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the job flow. |
| `LogUri` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The location in Amazon S3 to write the log files of the job flow. If a value is not provided, logs are not created. |
| `LogEncryptionKmsKeyId` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The KMS key used for encrypting log files. If a value is not provided, the logs remain encrypted by AES-256. This attribute is only available with Amazon EMR releases 5.30.0 and later, excluding Amazon EMR 6.0.0. |
| `AdditionalInfo` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A JSON string for selecting additional features. |
| `AmiVersion` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Applies only to Amazon EMR AMI versions 3.x and 2.x. For Amazon EMR releases 4.0 and later, `ReleaseLabel` is used. To specify a custom AMI, use `CustomAmiID`. |
| `ReleaseLabel` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon EMR release label, which determines the version of open-source application packages installed on the cluster. Release labels are in the form `emr-x.x.x`, where x.x.x is an Amazon EMR release version such as `emr-5.14.0`. For more information about Amazon EMR release versions and included application versions and features, see [https://docs.aws.amazon.com/emr/latest/ReleaseGuide/](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/). The release label applies only to Amazon EMR releases version 4.0 and later. Earlier versions use `AmiVersion`. |
| `Instances` | [JobFlowInstancesConfig](shapes-2.md#jobflowinstancesconfig) | yes |  | A specification of the number and type of Amazon EC2 instances. |
| `Steps` | list<[StepConfig](shapes-2.md#stepconfig)> | no |  | A list of steps to run. |
| `StepExecutionRoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the runtime role for steps specified in the RunJobFlow request. The runtime role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type using the following format: `arn:partition:iam::account-id:role/role-name`.<br>For example, `arn:aws:iam::1234567890:role/ReadOnly` is a correctly formatted runtime role ARN.<br>This parameter applies only to steps included in the `Steps` parameter of this RunJobFlow request. It does not apply to steps added later to the cluster. |
| `BootstrapActions` | list<[BootstrapActionConfig](shapes-1.md#bootstrapactionconfig)> | no |  | A list of bootstrap actions to run before Hadoop starts on the cluster nodes. |
| `SupportedProducts` | list<string> | no |  | Note:<br>For Amazon EMR releases 3.x and 2.x. For Amazon EMR releases 4.x and later, use Applications.<br>A list of strings that indicates third-party software to use. For more information, see the [Amazon EMR Developer Guide](https://docs.aws.amazon.com/emr/latest/DeveloperGuide/emr-dg.pdf). Currently supported values are:<br>- "mapr-m3" - launch the job flow using MapR M3 Edition.<br>- "mapr-m5" - launch the job flow using MapR M5 Edition. |
| `NewSupportedProducts` | list<[SupportedProductConfig](shapes-2.md#supportedproductconfig)> | no |  | Note:<br>For Amazon EMR releases 3.x and 2.x. For Amazon EMR releases 4.x and later, use Applications.<br>A list of strings that indicates third-party software to use with the job flow that accepts a user argument list. Amazon EMR accepts and forwards the argument list to the corresponding installation script as bootstrap action arguments. For more information, see "Launch a Job Flow on the MapR Distribution for Hadoop" in the [Amazon EMR Developer Guide](https://docs.aws.amazon.com/emr/latest/DeveloperGuide/emr-dg.pdf). Supported values are:<br>- "mapr-m3" - launch the cluster using MapR M3 Edition.<br>- "mapr-m5" - launch the cluster using MapR M5 Edition.<br>- "mapr" with the user arguments specifying "--edition,m3" or "--edition,m5" - launch the job flow using MapR M3 or M5 Edition respectively.<br>- "mapr-m7" - launch the cluster using MapR M7 Edition.<br>- "hunk" - launch the cluster with the Hunk Big Data Analytics Platform.<br>- "hue"- launch the cluster with Hue installed.<br>- "spark" - launch the cluster with Apache Spark installed.<br>- "ganglia" - launch the cluster with the Ganglia Monitoring System installed. |
| `Applications` | list<[Application](shapes-1.md#application)> | no |  | Applies to Amazon EMR releases 4.0 and later. A case-insensitive list of applications for Amazon EMR to install and configure when launching the cluster. For a list of applications available for each Amazon EMR release version, see the [Amazon EMRRelease Guide](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/). |
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | no |  | For Amazon EMR releases 4.0 and later. The list of configurations supplied for the Amazon EMR cluster that you are creating. |
| `VisibleToAllUsers` | boolean | no |  | Important:<br>The VisibleToAllUsers parameter is no longer supported. By default, the value is set to `true`. Setting it to `false` now has no effect.<br>Set this value to `true` so that IAM principals in the Amazon Web Services account associated with the cluster can perform Amazon EMR actions on the cluster that their IAM policies allow. This value defaults to `true` for clusters created using the Amazon EMR API or the CLI [create-cluster](https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html) command.<br>When set to `false`, only the IAM principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions for the cluster, regardless of the IAM permissions policies attached to other IAM principals. For more information, see [Understanding the Amazon EMR cluster VisibleToAllUsers setting](https://docs.aws.amazon.com/emr/latest/ManagementGuide/security_IAM_emr-with-IAM.html#security_set_visible_to_all_users) in the Amazon EMR Management Guide. |
| `JobFlowRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Also called instance profile and Amazon EC2 role. An IAM role for an Amazon EMR cluster. The Amazon EC2 instances of the cluster assume this role. The default role is `EMR_EC2_DefaultRole`. In order to use the default role, you must have already created it using the CLI or console. |
| `ServiceRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The IAM role that Amazon EMR assumes in order to access Amazon Web Services resources on your behalf. If you've created a custom service role path, you must specify it for the service role when you launch your cluster. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags to associate with a cluster and propagate to Amazon EC2 instances. |
| `SecurityConfiguration` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of a security configuration to apply to the cluster. |
| `AutoScalingRole` | string | no | length 0..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An IAM role for automatic scaling policies. The default role is `EMR_AutoScaling_DefaultRole`. The IAM role provides permissions that the automatic scaling feature requires to launch and terminate Amazon EC2 instances in an instance group. |
| `ScaleDownBehavior` | [ScaleDownBehavior](shapes-1.md#scaledownbehavior) | no |  | Specifies the way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance group is resized. `TERMINATE_AT_INSTANCE_HOUR` indicates that Amazon EMR terminates nodes at the instance-hour boundary, regardless of when the request to terminate the instance was submitted. This option is only available with Amazon EMR 5.1.0 and later and is the default for clusters created using that version. `TERMINATE_AT_TASK_COMPLETION` indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before terminating the Amazon EC2 instances, regardless of the instance-hour boundary. With either behavior, Amazon EMR removes the least active nodes first and blocks instance termination if it could lead to HDFS corruption. `TERMINATE_AT_TASK_COMPLETION` available only in Amazon EMR releases 4.1.0 and later, and is the default for releases of Amazon EMR earlier than 5.1.0. |
| `CustomAmiId` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Available only in Amazon EMR releases 5.7.0 and later. The ID of a custom Amazon EBS-backed Linux AMI. If specified, Amazon EMR uses this AMI when it launches cluster Amazon EC2 instances. For more information about custom AMIs in Amazon EMR, see [Using a Custom AMI](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-custom-ami.html) in the Amazon EMR Management Guide. If omitted, the cluster uses the base Linux AMI for the `ReleaseLabel` specified. For Amazon EMR releases 2.x and 3.x, use `AmiVersion` instead.<br>For information about creating a custom AMI, see [Creating an Amazon EBS-Backed Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html) in the Amazon Elastic Compute Cloud User Guide for Linux Instances. For information about finding an AMI ID, see [Finding a Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/finding-an-ami.html). |
| `EbsRootVolumeSize` | integer | no |  | The size, in GiB, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 4.x and later. |
| `RepoUpgradeOnBoot` | [RepoUpgradeOnBoot](shapes-1.md#repoupgradeonboot) | no |  | Applies only when `CustomAmiID` is used. Specifies which updates from the Amazon Linux AMI package repositories to apply automatically when the instance boots using the AMI. If omitted, the default is `SECURITY`, which indicates that only security updates are applied. If `NONE` is specified, no updates are applied, and all updates must be applied manually. |
| `KerberosAttributes` | [KerberosAttributes](shapes-1.md#kerberosattributes) | no |  | Attributes for Kerberos configuration when Kerberos authentication is enabled using a security configuration. For more information see [Use Kerberos Authentication](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-kerberos.html) in the Amazon EMR Management Guide. |
| `StepConcurrencyLevel` | integer | no |  | Specifies the number of steps that can be executed concurrently. The default value is `1`. The maximum value is `256`. |
| `ManagedScalingPolicy` | [ManagedScalingPolicy](shapes-1.md#managedscalingpolicy) | no |  | The specified managed scaling policy for an Amazon EMR cluster. |
| `PlacementGroupConfigs` | list<[PlacementGroupConfig](shapes-1.md#placementgroupconfig)> | no |  | The specified placement group configuration for an Amazon EMR cluster. |
| `AutoTerminationPolicy` | [AutoTerminationPolicy](shapes-1.md#autoterminationpolicy) | no |  |  |
| `OSReleaseLabel` | string | no | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies a particular Amazon Linux release for all nodes in a cluster launch RunJobFlow request. If a release is not specified, Amazon EMR uses the latest validated Amazon Linux release for cluster launch. |
| `EbsRootVolumeIops` | integer | no |  | The IOPS, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 6.15.0 and later. |
| `EbsRootVolumeThroughput` | integer | no |  | The throughput, in MiB/s, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance. Available in Amazon EMR releases 6.15.0 and later. |
| `ExtendedSupport` | boolean | no |  | Reserved. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | Contains CloudWatch log configuration metadata and settings. |
| `SessionEnabled` | boolean | no |  | Indicates whether Spark Connect sessions are enabled on the cluster. When set to `true`, you can start Spark Connect sessions using the `StartSession` operation. |

Response (`RunJobFlowOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobFlowId` | string | length 0..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A unique identifier for the job flow. |
| `ClusterArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the cluster. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `SetKeepJobFlowAliveWhenNoSteps`

- You can use the `SetKeepJobFlowAliveWhenNoSteps` to configure a cluster (job flow) to terminate after the step execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of the current executing steps are completed, you can configure `SetKeepJobFlowAliveWhenNoSteps` to false. If you want a long running cluster, configure `SetKeepJobFlowAliveWhenNoSteps` to true.<br>For more information, see [Managing Cluster Termination](https://docs.aws.amazon.com/emr/latest/ManagementGuide/UsingEMR_TerminationProtection.html) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.SetKeepJobFlowAliveWhenNoSteps`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `set_keep_job_flow_alive_when_no_steps` (client `emr`)
- IAM actions: `elasticmapreduce:SetKeepJobFlowAliveWhenNoSteps`

Request (`SetKeepJobFlowAliveWhenNoStepsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowIds` | list<string> | yes |  | A list of strings that uniquely identify the clusters to protect. This identifier is returned by [RunJobFlow](https://docs.aws.amazon.com/emr/latest/APIReference/API_RunJobFlow.html) and can also be obtained from [DescribeJobFlows](https://docs.aws.amazon.com/emr/latest/APIReference/API_DescribeJobFlows.html). |
| `KeepJobFlowAliveWhenNoSteps` | boolean | yes |  | A Boolean that indicates whether to terminate the cluster after all steps are executed. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `SetTerminationProtection`

- SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates upon successful completion of the job flow. Calling `SetTerminationProtection` on a cluster is similar to calling the Amazon EC2 `DisableAPITermination` API on all Amazon EC2 instances in a cluster.<br>`SetTerminationProtection` is used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances persist so that you can recover any data stored in their ephemeral instance storage.<br>To terminate a cluster that has been locked by setting `SetTerminationProtection` to `true`, you must first unlock the job flow by a subsequent call to `SetTerminationProtection` in which you set the value to `false`.<br>For more information, see [Managing Cluster Termination](https://docs.aws.amazon.com/emr/latest/ManagementGuide/UsingEMR_TerminationProtection.html) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.SetTerminationProtection`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `set_termination_protection` (client `emr`)
- IAM actions: `elasticmapreduce:SetTerminationProtection`

Request (`SetTerminationProtectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowIds` | list<string> | yes |  | A list of strings that uniquely identify the clusters to protect. This identifier is returned by RunJobFlow and can also be obtained from DescribeJobFlows . |
| `TerminationProtected` | boolean | yes |  | A Boolean that indicates whether to protect the cluster and prevent the Amazon EC2 instances in the cluster from shutting down due to API calls, user intervention, or job-flow error. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `SetUnhealthyNodeReplacement`

- Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If unhealthy node replacement is on and `TerminationProtected` are off, Amazon EMR immediately terminates the unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job interruptions and failures.<br>If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes.<br>For more information, see [graceful node replacement](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-node-replacement.html) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.SetUnhealthyNodeReplacement`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `set_unhealthy_node_replacement` (client `emr`)
- IAM actions: `elasticmapreduce:SetUnhealthyNodeReplacement`

Request (`SetUnhealthyNodeReplacementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowIds` | list<string> | yes |  | The list of strings that uniquely identify the clusters for which to turn on unhealthy node replacement. You can get these identifiers by running the RunJobFlow or the DescribeJobFlows operations. |
| `UnhealthyNodeReplacement` | boolean | yes |  | Indicates whether to turn on or turn off graceful unhealthy node replacement. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `SetVisibleToAllUsers`

- Important:<br>The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your account. To restrict cluster access using an IAM policy, see [Identity and Access Management for Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-access-IAM.html).<br>Sets the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When `true`, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions that their IAM policies allow. When `false`, only the IAM principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions on the cluster, regardless of IAM permissions policies attached to other IAM principals.<br>This action works on running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter.<br>For more information, see [Understanding the Amazon EMR Cluster VisibleToAllUsers Setting](https://docs.aws.amazon.com/emr/latest/ManagementGuide/security_IAM_emr-with-IAM.html#security_set_visible_to_all_users) in the Amazon EMR Management Guide.
- HTTP: `POST /` with `X-Amz-Target: ElasticMapReduce.SetVisibleToAllUsers`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `set_visible_to_all_users` (client `emr`)
- IAM actions: `elasticmapreduce:SetVisibleToAllUsers`

Request (`SetVisibleToAllUsersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobFlowIds` | list<string> | yes |  | The unique identifier of the job flow (cluster). |
| `VisibleToAllUsers` | boolean | yes |  | A value of `true` indicates that an IAM principal in the Amazon Web Services account can perform Amazon EMR actions on the cluster that the IAM policies attached to the principal allow. A value of `false` indicates that only the IAM principal that created the cluster and the Amazon Web Services root user can perform Amazon EMR actions on the cluster. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr/service/2009-03-31/emr-2009-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `DescribeJobFlows` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: input members of the operation `RunJobFlow`: the model description of `VisibleToAllUsers` says "The VisibleToAllUsers parameter is no longer supported. By default, the value is set to true. Setting it to false now has no effect.".
- Deprecated: the model description of the operation `SetVisibleToAllUsers` says "The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/emr/2009-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 2 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
