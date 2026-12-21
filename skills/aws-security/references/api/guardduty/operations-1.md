---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty operations (guardduty) (part 1/2)

## Signature / Usage

Operations of `guardduty` (sdkId `GuardDuty`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptAdministratorInvitation`, built from the `smithy.api#http` trait; no values or body.

```http
POST /detector/{DetectorId}/administrator HTTP/1.1
```

## Options / Props

### `AcceptAdministratorInvitation`

- Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that sent the invitation.
- HTTP: `POST /detector/{DetectorId}/administrator` (success 200)
- CLI: `aws guardduty accept-administrator-invitation`
- boto3: `accept_administrator_invitation` (client `guardduty`)
- IAM actions: `guardduty:AcceptAdministratorInvitation`

Request (`AcceptAdministratorInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account. |
| `AdministratorId` | string | body | yes |  | The account ID of the GuardDuty administrator account whose invitation you're accepting. |
| `InvitationId` | string | body | yes |  | The value that is used to validate the administrator account to the member account. |

Response (`AcceptAdministratorInvitationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `AcceptInvitation`

- Deprecated: This operation is deprecated, use AcceptAdministratorInvitation instead
- Accepts the invitation to be monitored by a GuardDuty administrator account.
- HTTP: `POST /detector/{DetectorId}/master` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `accept_invitation` (client `guardduty`)
- IAM actions: `guardduty:AcceptInvitation`

Request (`AcceptInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MasterId` | string | body | yes |  | The account ID of the GuardDuty administrator account whose invitation you're accepting. |
| `InvitationId` | string | body | yes |  | The value that is used to validate the administrator account to the member account. |

Response (`AcceptInvitationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ArchiveFindings`

- Archives GuardDuty findings that are specified by the list of finding IDs.<br>Note:<br>Only the administrator account can archive findings. Member accounts don't have permission to archive findings from their accounts.
- HTTP: `POST /detector/{DetectorId}/findings/archive` (success 200)
- CLI: `aws guardduty archive-findings`
- boto3: `archive_findings` (client `guardduty`)
- IAM actions: `guardduty:ArchiveFindings`

Request (`ArchiveFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that specifies the GuardDuty service whose findings you want to archive.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingIds` | list<string> | body | yes | length 0..50 | The IDs of the findings that you want to archive. |

Response (`ArchiveFindingsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateCustomDetectionRuleAssociation`

- Enables a custom detection rule for your account by creating an association. You specify the rule and the mode in which it operates.
- HTTP: `POST /custom-detection-rule/association` (success 200)
- CLI: `aws guardduty create-custom-detection-rule-association`
- boto3: `create_custom_detection_rule_association` (client `guardduty`)
- IAM actions: `guardduty:CreateCustomDetectionRuleAssociation`, `guardduty:TagResource`

Request (`CreateCustomDetectionRuleAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | body | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | body | yes |  | The rule execution mode. Valid values: `LIVE` \| `DRY_RUN`. |
| `ClientToken` | string | body | no | length 0..64 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. Maximum 64 characters. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to the new custom detection rule association resource. |

Response (`CreateCustomDetectionRuleAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleAssociation` | [AssociationDetail](shapes-1.md#associationdetail) | body |  | The details of the newly created custom detection rule association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `CreateCustomDetectionRuleOrgConfiguration`

- Creates an organization-level configuration that enables a custom detection rule across your organization. This operation is available only to the delegated administrator account.
- HTTP: `POST /custom-detection-rule/org-configuration` (success 200)
- CLI: `aws guardduty create-custom-detection-rule-org-configuration`
- boto3: `create_custom_detection_rule_org_configuration` (client `guardduty`)
- IAM actions: `guardduty:CreateCustomDetectionRuleOrgConfiguration`

Request (`CreateCustomDetectionRuleOrgConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | body | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | body | yes |  | The execution mode of the organization configuration. Valid values: `LIVE` \| `DRY_RUN`. |
| `IncludeAccountIds` | list<string> | body | no | length 0..50000 | The account IDs to include in the organization configuration. Mutually exclusive with `ExcludeAccountIds`. |
| `ExcludeAccountIds` | list<string> | body | no | length 0..50000 | The account IDs to exclude from the organization configuration. Mutually exclusive with `IncludeAccountIds`. |
| `ClientToken` | string | body | no | length 0..64 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. |

Response (`CreateCustomDetectionRuleOrgConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `CreateDetector`

- Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one detector per account per Region. All data sources are enabled in a new detector by default.<br>- When you don't specify any `features`, with an exception to `RUNTIME_MONITORING`, all the optional features are enabled by default.<br>- When you specify some of the `features`, any feature that is not specified in the API call gets enabled by default, with an exception to `RUNTIME_MONITORING`.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector` (success 200)
- CLI: `aws guardduty create-detector`
- boto3: `create_detector` (client `guardduty`)
- IAM actions: `guardduty:CreateDetector`, `guardduty:TagResource`

Request (`CreateDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Enable` | boolean | body | yes |  | A Boolean value that specifies whether the detector is to be enabled. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `FindingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body | no |  | A value that specifies how frequently updated findings are exported. |
| `DataSources` | [DataSourceConfigurations](shapes-3.md#datasourceconfigurations) | body | no | deprecated: This parameter is deprecated, use Features instead | Describes which data sources will be enabled for the detector.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html). |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new detector resource. |
| `Features` | list<[DetectorFeatureConfiguration](shapes-1.md#detectorfeatureconfiguration)> | body | no |  | A list of features that will be configured for the detector. |

Response (`CreateDetectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DetectorId` | string | body | length 1..300 | The unique ID of the created detector. |
| `UnprocessedDataSources` | [UnprocessedDataSourcesResult](shapes-5.md#unprocesseddatasourcesresult) | body |  | Specifies the data sources that couldn't be enabled when GuardDuty was enabled for the first time. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateFilter`

- Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web Services account per Region is 100. For more information, see [Quotas for GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_limits.html).
- HTTP: `POST /detector/{DetectorId}/filter` (success 200)
- CLI: `aws guardduty create-filter`
- boto3: `create_filter` (client `guardduty`)
- IAM actions: `guardduty:CreateFilter`, `guardduty:TagResource`

Request (`CreateFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detector ID associated with the GuardDuty account for which you want to create a filter.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Name` | string | body | yes | length 3..64 | The name of the filter. Valid characters include period (.), underscore (\_), dash (-), and alphanumeric characters. A whitespace is considered to be an invalid character. |
| `Description` | string | body | no | length 0..512 | The description of the filter. Valid characters include alphanumeric characters, and special characters such as hyphen, period, colon, underscore, parentheses (`{ }`, `[ ]`, and `( )`), forward slash, horizontal tab, vertical tab, newline, form feed, return, and whitespace. |
| `Action` | [FilterAction](shapes-1.md#filteraction) | body | no | length 1..300 | Specifies the action that is to be applied to the findings that match the filter.<br>Default: NOOP |
| `Rank` | integer | body | no | range 1..100 | Specifies the position of the filter in the list of current filters. Also specifies the order in which this filter is applied to the findings. |
| `FindingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | yes |  | Represents the criteria to be used in the filter for querying findings. The following fields are available for filtering:<br>- accountId<br>- arn<br>- associatedAttackSequenceArn<br>- confidence<br>- createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- id<br>- partition<br>- region<br>- resource.accessKeyDetails.accessKeyId<br>- resource.accessKeyDetails.principalId<br>- resource.accessKeyDetails.userIdentity.accessKeyId<br>- resource.accessKeyDetails.userIdentity.accountId<br>- resource.accessKeyDetails.userIdentity.arn<br>- resource.accessKeyDetails.userIdentity.principalId<br>- resource.accessKeyDetails.userIdentity.sessionContext.attributes.mfaAuthenticated<br>- resource.accessKeyDetails.userIdentity.sessionContext.ec2RoleDelivery<br>- resource.accessKeyDetails.userIdentity.sessionContext.invokedBy<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.accountId<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.arn<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.principalId<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.type<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.userName<br>- resource.accessKeyDetails.userIdentity.sessionContext.sourceIdentity<br>- resource.accessKeyDetails.userIdentity.sessionContext.webIdFederationData.attributes<br>- resource.accessKeyDetails.userIdentity.sessionContext.webIdFederationData.federatedProvider<br>- resource.accessKeyDetails.userIdentity.type<br>- resource.accessKeyDetails.userIdentity.userName<br>- resource.accessKeyDetails.userName<br>- resource.accessKeyDetails.userType<br>- resource.bedrockGuardrailDetails.guardrailArn<br>- resource.bedrockGuardrailDetails.guardrailVersion<br>- resource.containerDetails.containerRuntime<br>- resource.containerDetails.id<br>- resource.containerDetails.image<br>- resource.containerDetails.imagePrefix<br>- resource.containerDetails.name<br>- resource.containerDetails.securityContext.allowPrivilegeEscalation<br>- resource.containerDetails.securityContext.privileged<br>- resource.containerDetails.volumeMounts.mountPath<br>- resource.containerDetails.volumeMounts.name<br>- resource.ebsSnapshotDetails.snapshotArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.deviceName<br>- resource.ebsVolumeDetails.scannedVolumeDetails.encryptionType<br>- resource.ebsVolumeDetails.scannedVolumeDetails.kmsKeyArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.snapshotArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeSizeInGB<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeType<br>- resource.ebsVolumeDetails.skippedVolumeDetails.deviceName<br>- resource.ebsVolumeDetails.skippedVolumeDetails.encryptionType<br>- resource.ebsVolumeDetails.skippedVolumeDetails.kmsKeyArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.snapshotArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeSizeInGB<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeType<br>- resource.ec2ImageDetails.imageArn<br>- resource.ecsClusterDetails.activeServicesCount<br>- resource.ecsClusterDetails.arn<br>- resource.ecsClusterDetails.name<br>- resource.ecsClusterDetails.registeredContainerInstancesCount<br>- resource.ecsClusterDetails.runningTasksCount<br>- resource.ecsClusterDetails.status<br>- resource.ecsClusterDetails.tags.key<br>- resource.ecsClusterDetails.tags.value<br>- resource.ecsClusterDetails.taskDetails.arn<br>- resource.ecsClusterDetails.taskDetails.containers.containerRuntime<br>- resource.ecsClusterDetails.taskDetails.containers.id<br>- resource.ecsClusterDetails.taskDetails.containers.image<br>- resource.ecsClusterDetails.taskDetails.containers.imagePrefix<br>- resource.ecsClusterDetails.taskDetails.containers.name<br>- resource.ecsClusterDetails.taskDetails.containers.securityContext.allowPrivilegeEscalation<br>- resource.ecsClusterDetails.taskDetails.containers.securityContext.privileged<br>- resource.ecsClusterDetails.taskDetails.containers.volumeMounts.mountPath<br>- resource.ecsClusterDetails.taskDetails.containers.volumeMounts.name<br>- resource.ecsClusterDetails.taskDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.ecsClusterDetails.taskDetails.definitionArn<br>- resource.ecsClusterDetails.taskDetails.group<br>- resource.ecsClusterDetails.taskDetails.launchType<br>- resource.ecsClusterDetails.taskDetails.startedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.ecsClusterDetails.taskDetails.startedBy<br>- resource.ecsClusterDetails.taskDetails.tags.key<br>- resource.ecsClusterDetails.taskDetails.tags.value<br>- resource.ecsClusterDetails.taskDetails.version<br>- resource.ecsClusterDetails.taskDetails.volumes.hostPath.path<br>- resource.ecsClusterDetails.taskDetails.volumes.name<br>- resource.eksClusterDetails.arn<br>- resource.eksClusterDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.eksClusterDetails.name<br>- resource.eksClusterDetails.status<br>- resource.eksClusterDetails.tags.key<br>- resource.eksClusterDetails.tags.value<br>- resource.eksClusterDetails.vpcId<br>- resource.instanceDetails.availabilityZone<br>- resource.instanceDetails.iamInstanceProfile.arn<br>- resource.instanceDetails.iamInstanceProfile.id<br>- resource.instanceDetails.imageDescription<br>- resource.instanceDetails.imageId<br>- resource.instanceDetails.instanceId<br>- resource.instanceDetails.instanceState<br>- resource.instanceDetails.instanceType<br>- resource.instanceDetails.launchTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.instanceDetails.networkInterfaces.ipv6Addresses<br>- resource.instanceDetails.networkInterfaces.networkInterfaceId<br>- resource.instanceDetails.networkInterfaces.privateDnsName<br>- resource.instanceDetails.networkInterfaces.privateIpAddress<br>- resource.instanceDetails.networkInterfaces.privateIpAddresses.privateDnsName<br>- resource.instanceDetails.networkInterfaces.privateIpAddresses.privateIpAddress<br>- resource.instanceDetails.networkInterfaces.publicDnsName<br>- resource.instanceDetails.networkInterfaces.publicIp<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupId<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupName<br>- resource.instanceDetails.networkInterfaces.subnetId<br>- resource.instanceDetails.networkInterfaces.vpcId<br>- resource.instanceDetails.outpostArn<br>- resource.instanceDetails.platform<br>- resource.instanceDetails.productCodes.productCodeId<br>- resource.instanceDetails.productCodes.productCodeType<br>- resource.instanceDetails.tags.key<br>- resource.instanceDetails.tags.value<br>- resource.kubernetesDetails.kubernetesUserDetails.groups<br>- resource.kubernetesDetails.kubernetesUserDetails.impersonatedUser.groups<br>- resource.kubernetesDetails.kubernetesUserDetails.impersonatedUser.username<br>- resource.kubernetesDetails.kubernetesUserDetails.sessionName<br>- resource.kubernetesDetails.kubernetesUserDetails.uid<br>- resource.kubernetesDetails.kubernetesUserDetails.username<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.containerRuntime<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.id<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.image<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.imagePrefix<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.securityContext.allowPrivilegeEscalation<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.securityContext.privileged<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.volumeMounts.mountPath<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.volumeMounts.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostIpc<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostNetwork<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostPid<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.namespace<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.serviceAccountName<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.type<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.uid<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.volumes.hostPath.path<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.volumes.name<br>- resource.lambdaDetails.description<br>- resource.lambdaDetails.functionArn<br>- resource.lambdaDetails.functionName<br>- resource.lambdaDetails.functionVersion<br>- resource.lambdaDetails.lastModifiedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.lambdaDetails.revisionId<br>- resource.lambdaDetails.role<br>- resource.lambdaDetails.tags.key<br>- resource.lambdaDetails.tags.value<br>- resource.lambdaDetails.vpcConfig.securityGroups.groupId<br>- resource.lambdaDetails.vpcConfig.securityGroups.groupName<br>- resource.lambdaDetails.vpcConfig.subnetIds<br>- resource.lambdaDetails.vpcConfig.vpcId<br>- resource.rdsDbInstanceDetails.dbClusterIdentifier<br>- resource.rdsDbInstanceDetails.dbInstanceArn<br>- resource.rdsDbInstanceDetails.dbInstanceIdentifier<br>- resource.rdsDbInstanceDetails.dbSecurityGroups.name<br>- resource.rdsDbInstanceDetails.dbSecurityGroups.status<br>- resource.rdsDbInstanceDetails.dbiResourceId<br>- resource.rdsDbInstanceDetails.engine<br>- resource.rdsDbInstanceDetails.engineVersion<br>- resource.rdsDbInstanceDetails.iamDatabaseAuthenticationEnabled<br>- resource.rdsDbInstanceDetails.publiclyAccessible<br>- resource.rdsDbInstanceDetails.vpcId<br>- resource.rdsDbInstanceDetails.vpcSecurityGroups.status<br>- resource.rdsDbInstanceDetails.vpcSecurityGroups.vpcSecurityGroupId<br>- resource.rdsDbUserDetails.application<br>- resource.rdsDbUserDetails.authMethod<br>- resource.rdsDbUserDetails.database<br>- resource.rdsDbUserDetails.ssl<br>- resource.rdsDbUserDetails.user<br>- resource.rdsLimitlessDbDetails.dbClusterIdentifier<br>- resource.rdsLimitlessDbDetails.dbShardGroupArn<br>- resource.rdsLimitlessDbDetails.dbShardGroupIdentifier<br>- resource.rdsLimitlessDbDetails.dbShardGroupResourceId<br>- resource.rdsLimitlessDbDetails.engine<br>- resource.rdsLimitlessDbDetails.engineVersion<br>- resource.rdsLimitlessDbDetails.tags.key<br>- resource.rdsLimitlessDbDetails.tags.value<br>- resource.recoveryPointDetails.backupVaultName<br>- resource.recoveryPointDetails.recoveryPointArn<br>- resource.resourceType<br>- resource.s3BucketDetails.arn<br>- resource.s3BucketDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.s3BucketDetails.defaultServerSideEncryption.encryptionType<br>- resource.s3BucketDetails.defaultServerSideEncryption.kmsMasterKeyArn<br>- resource.s3BucketDetails.name<br>- resource.s3BucketDetails.owner.id<br>- resource.s3BucketDetails.publicAccess.effectivePermission<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.blockPublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.blockPublicPolicy<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.ignorePublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.restrictPublicBuckets<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.accessControlList.allowsPublicReadAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.accessControlList.allowsPublicWriteAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.blockPublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.blockPublicPolicy<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.ignorePublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.restrictPublicBuckets<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.bucketPolicy.allowsPublicReadAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.bucketPolicy.allowsPublicWriteAccess<br>- resource.s3BucketDetails.s3ObjectDetails.eTag<br>- resource.s3BucketDetails.s3ObjectDetails.hash<br>- resource.s3BucketDetails.s3ObjectDetails.key<br>- resource.s3BucketDetails.s3ObjectDetails.objectArn<br>- resource.s3BucketDetails.s3ObjectDetails.versionId<br>- resource.s3BucketDetails.tags.key<br>- resource.s3BucketDetails.tags.value<br>- resource.s3BucketDetails.type<br>- schemaVersion<br>- service.action.actionType<br>- service.action.awsApiCallAction.api<br>- service.action.awsApiCallAction.callerType<br>- service.action.awsApiCallAction.domainDetails.domain<br>- service.action.awsApiCallAction.errorCode<br>- service.action.awsApiCallAction.remoteAccountDetails.accountId<br>- service.action.awsApiCallAction.remoteAccountDetails.affiliated<br>- service.action.awsApiCallAction.remoteAccountDetails.awsServiceName<br>- service.action.awsApiCallAction.remoteIpDetails.city.cityName<br>- service.action.awsApiCallAction.remoteIpDetails.country.countryCode<br>- service.action.awsApiCallAction.remoteIpDetails.country.countryName<br>- service.action.awsApiCallAction.remoteIpDetails.geoLocation.lat<br>- service.action.awsApiCallAction.remoteIpDetails.geoLocation.lon<br>- service.action.awsApiCallAction.remoteIpDetails.ipAddressV4<br>- service.action.awsApiCallAction.remoteIpDetails.ipAddressV6<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asn<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asnOrg<br>- service.action.awsApiCallAction.remoteIpDetails.organization.isp<br>- service.action.awsApiCallAction.remoteIpDetails.organization.org<br>- service.action.awsApiCallAction.serviceName<br>- service.action.awsApiCallAction.userAgent<br>- service.action.dnsRequestAction.blocked<br>- service.action.dnsRequestAction.domain<br>- service.action.dnsRequestAction.domainWithSuffix<br>- service.action.dnsRequestAction.protocol<br>- service.action.dnsRequestAction.vpcOwnerAccountId<br>- service.action.kubernetesApiCallAction.namespace<br>- service.action.kubernetesApiCallAction.parameters<br>- service.action.kubernetesApiCallAction.remoteIpDetails.city.cityName<br>- service.action.kubernetesApiCallAction.remoteIpDetails.country.countryCode<br>- service.action.kubernetesApiCallAction.remoteIpDetails.country.countryName<br>- service.action.kubernetesApiCallAction.remoteIpDetails.geoLocation.lat<br>- service.action.kubernetesApiCallAction.remoteIpDetails.geoLocation.lon<br>- service.action.kubernetesApiCallAction.remoteIpDetails.ipAddressV4<br>- service.action.kubernetesApiCallAction.remoteIpDetails.ipAddressV6<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.asn<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.asnOrg<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.isp<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.org<br>- service.action.kubernetesApiCallAction.requestUri<br>- service.action.kubernetesApiCallAction.resource<br>- service.action.kubernetesApiCallAction.resourceName<br>- service.action.kubernetesApiCallAction.sourceIPs<br>- service.action.kubernetesApiCallAction.statusCode<br>- service.action.kubernetesApiCallAction.subresource<br>- service.action.kubernetesApiCallAction.userAgent<br>- service.action.kubernetesApiCallAction.verb<br>- service.action.kubernetesPermissionCheckedDetails.allowed<br>- service.action.kubernetesPermissionCheckedDetails.namespace<br>- service.action.kubernetesPermissionCheckedDetails.resource<br>- service.action.kubernetesPermissionCheckedDetails.verb<br>- service.action.kubernetesRoleBindingDetails.kind<br>- service.action.kubernetesRoleBindingDetails.name<br>- service.action.kubernetesRoleBindingDetails.roleRefKind<br>- service.action.kubernetesRoleBindingDetails.roleRefName<br>- service.action.kubernetesRoleBindingDetails.uid<br>- service.action.kubernetesRoleDetails.kind<br>- service.action.kubernetesRoleDetails.name<br>- service.action.kubernetesRoleDetails.uid<br>- service.action.networkConnectionAction.blocked<br>- service.action.networkConnectionAction.connectionDirection<br>- service.action.networkConnectionAction.localIpDetails.ipAddressV4<br>- service.action.networkConnectionAction.localIpDetails.ipAddressV6<br>- service.action.networkConnectionAction.localNetworkInterface<br>- service.action.networkConnectionAction.localPortDetails.port<br>- service.action.networkConnectionAction.localPortDetails.portName<br>- service.action.networkConnectionAction.protocol<br>- service.action.networkConnectionAction.remoteIpDetails.city.cityName<br>- service.action.networkConnectionAction.remoteIpDetails.country.countryCode<br>- service.action.networkConnectionAction.remoteIpDetails.country.countryName<br>- service.action.networkConnectionAction.remoteIpDetails.geoLocation.lat<br>- service.action.networkConnectionAction.remoteIpDetails.geoLocation.lon<br>- service.action.networkConnectionAction.remoteIpDetails.ipAddressV4<br>- service.action.networkConnectionAction.remoteIpDetails.ipAddressV6<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asn<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asnOrg<br>- service.action.networkConnectionAction.remoteIpDetails.organization.isp<br>- service.action.networkConnectionAction.remoteIpDetails.organization.org<br>- service.action.networkConnectionAction.remotePortDetails.port<br>- service.action.networkConnectionAction.remotePortDetails.portName<br>- service.action.portProbeAction.blocked<br>- service.action.portProbeAction.portProbeDetails.localIpDetails.ipAddressV4<br>- service.action.portProbeAction.portProbeDetails.localIpDetails.ipAddressV6<br>- service.action.portProbeAction.portProbeDetails.localPortDetails.port<br>- service.action.portProbeAction.portProbeDetails.localPortDetails.portName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.city.cityName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.country.countryCode<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.country.countryName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.geoLocation.lat<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.geoLocation.lon<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.ipAddressV4<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.ipAddressV6<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.asn<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.asnOrg<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.isp<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.org<br>- service.action.rdsLoginAttemptAction.loginAttributes.application<br>- service.action.rdsLoginAttemptAction.loginAttributes.failedLoginAttempts<br>- service.action.rdsLoginAttemptAction.loginAttributes.successfulLoginAttempts<br>- service.action.rdsLoginAttemptAction.loginAttributes.user<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.city.cityName<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.country.countryCode<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.country.countryName<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.geoLocation.lat<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.geoLocation.lon<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.ipAddressV4<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.ipAddressV6<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.asn<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.asnOrg<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.isp<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.org<br>- service.additionalInfo.agentDetails.agentId<br>- service.additionalInfo.agentDetails.agentVersion<br>- service.additionalInfo.anomalies.anomalousAPIs<br>- service.additionalInfo.authenticationMethod<br>- service.additionalInfo.averagePacketSizeIn<br>- service.additionalInfo.averagePacketSizeOut<br>- service.additionalInfo.context<br>- service.additionalInfo.domain<br>- service.additionalInfo.inBytes<br>- service.additionalInfo.localNetworkInterfaceOwner<br>- service.additionalInfo.localPort<br>- service.additionalInfo.outBytes<br>- service.additionalInfo.packetsIn<br>- service.additionalInfo.packetsOut<br>- service.additionalInfo.policyArn<br>- service.additionalInfo.policyName<br>- service.additionalInfo.remotePort<br>- service.additionalInfo.sample<br>- service.additionalInfo.scannedPort<br>- service.additionalInfo.threatFileSha256<br>- service.additionalInfo.threatListName<br>- service.additionalInfo.threatName<br>- service.additionalInfo.totalBytesIn<br>- service.additionalInfo.totalBytesOut<br>- service.additionalInfo.type<br>- service.additionalInfo.unusual.asnOrg<br>- service.additionalInfo.unusual.port<br>- service.additionalInfo.unusualProtocol<br>- service.additionalInfo.userAgent.fullUserAgent<br>- service.additionalInfo.userAgent.userAgentCategory<br>- service.additionalInfo.value<br>- service.additionalInfo.vpcOwnerAccountId<br>- service.archived<br>- service.count<br>- service.detection.sequence.actors.id<br>- service.detection.sequence.actors.process.name<br>- service.detection.sequence.actors.process.path<br>- service.detection.sequence.actors.process.sha256<br>- service.detection.sequence.actors.session.createdTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.actors.session.issuer<br>- service.detection.sequence.actors.session.mfaStatus<br>- service.detection.sequence.actors.session.uid<br>- service.detection.sequence.actors.user.account.account<br>- service.detection.sequence.actors.user.account.uid<br>- service.detection.sequence.actors.user.credentialUid<br>- service.detection.sequence.actors.user.name<br>- service.detection.sequence.actors.user.type<br>- service.detection.sequence.actors.user.uid<br>- service.detection.sequence.additionalSequenceTypes<br>- service.detection.sequence.description<br>- service.detection.sequence.endpoints.autonomousSystem.name<br>- service.detection.sequence.endpoints.autonomousSystem.number<br>- service.detection.sequence.endpoints.connection.direction<br>- service.detection.sequence.endpoints.domain<br>- service.detection.sequence.endpoints.id<br>- service.detection.sequence.endpoints.ip<br>- service.detection.sequence.endpoints.location.city<br>- service.detection.sequence.endpoints.location.country<br>- service.detection.sequence.endpoints.location.lat<br>- service.detection.sequence.endpoints.location.lon<br>- service.detection.sequence.endpoints.port<br>- service.detection.sequence.resources.accountId<br>- service.detection.sequence.resources.cloudPartition<br>- service.detection.sequence.resources.data.accessKey.principalId<br>- service.detection.sequence.resources.data.accessKey.userName<br>- service.detection.sequence.resources.data.accessKey.userType<br>- service.detection.sequence.resources.data.autoscalingAutoScalingGroup.ec2InstanceUids<br>- service.detection.sequence.resources.data.cloudformationStack.ec2InstanceUids<br>- service.detection.sequence.resources.data.container.image<br>- service.detection.sequence.resources.data.container.imageUid<br>- service.detection.sequence.resources.data.ec2Image.ec2InstanceUids<br>- service.detection.sequence.resources.data.ec2Instance.availabilityZone<br>- service.detection.sequence.resources.data.ec2Instance.ec2NetworkInterfaceUids<br>- service.detection.sequence.resources.data.ec2Instance.iamInstanceProfile.arn<br>- service.detection.sequence.resources.data.ec2Instance.iamInstanceProfile.id<br>- service.detection.sequence.resources.data.ec2Instance.imageDescription<br>- service.detection.sequence.resources.data.ec2Instance.instanceState<br>- service.detection.sequence.resources.data.ec2Instance.instanceType<br>- service.detection.sequence.resources.data.ec2Instance.outpostArn<br>- service.detection.sequence.resources.data.ec2Instance.platform<br>- service.detection.sequence.resources.data.ec2Instance.productCodes.productCodeId<br>- service.detection.sequence.resources.data.ec2Instance.productCodes.productCodeType<br>- service.detection.sequence.resources.data.ec2LaunchTemplate.ec2InstanceUids<br>- service.detection.sequence.resources.data.ec2LaunchTemplate.version<br>- service.detection.sequence.resources.data.ec2NetworkInterface.ipv6Addresses<br>- service.detection.sequence.resources.data.ec2NetworkInterface.privateIpAddresses.privateDnsName<br>- service.detection.sequence.resources.data.ec2NetworkInterface.privateIpAddresses.privateIpAddress<br>- service.detection.sequence.resources.data.ec2NetworkInterface.publicIp<br>- service.detection.sequence.resources.data.ec2NetworkInterface.securityGroups.groupId<br>- service.detection.sequence.resources.data.ec2NetworkInterface.securityGroups.groupName<br>- service.detection.sequence.resources.data.ec2NetworkInterface.subNetId<br>- service.detection.sequence.resources.data.ec2NetworkInterface.vpcId<br>- service.detection.sequence.resources.data.ec2Vpc.ec2InstanceUids<br>- service.detection.sequence.resources.data.ecsCluster.ec2InstanceUids<br>- service.detection.sequence.resources.data.ecsCluster.status<br>- service.detection.sequence.resources.data.ecsTask.containerUids<br>- service.detection.sequence.resources.data.ecsTask.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.ecsTask.launchType<br>- service.detection.sequence.resources.data.ecsTask.taskDefinitionArn<br>- service.detection.sequence.resources.data.eksCluster.arn<br>- service.detection.sequence.resources.data.eksCluster.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.eksCluster.ec2InstanceUids<br>- service.detection.sequence.resources.data.eksCluster.status<br>- service.detection.sequence.resources.data.eksCluster.vpcId<br>- service.detection.sequence.resources.data.iamInstanceProfile.ec2InstanceUids<br>- service.detection.sequence.resources.data.iamInstanceProfile.id<br>- service.detection.sequence.resources.data.kubernetesWorkload.containerUids<br>- service.detection.sequence.resources.data.kubernetesWorkload.namespace<br>- service.detection.sequence.resources.data.kubernetesWorkload.type<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicAclAccess<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicAclIgnoreBehavior<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicBucketRestrictBehavior<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicPolicyAccess<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicAclAccess<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicAclIgnoreBehavior<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicBucketRestrictBehavior<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicPolicyAccess<br>- service.detection.sequence.resources.data.s3Bucket.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.s3Bucket.effectivePermission<br>- service.detection.sequence.resources.data.s3Bucket.encryptionKeyArn<br>- service.detection.sequence.resources.data.s3Bucket.encryptionType<br>- service.detection.sequence.resources.data.s3Bucket.ownerId<br>- service.detection.sequence.resources.data.s3Bucket.publicReadAccess<br>- service.detection.sequence.resources.data.s3Bucket.publicWriteAccess<br>- service.detection.sequence.resources.data.s3Bucket.s3ObjectUids<br>- service.detection.sequence.resources.data.s3Object.eTag<br>- service.detection.sequence.resources.data.s3Object.key<br>- service.detection.sequence.resources.data.s3Object.versionId<br>- service.detection.sequence.resources.name<br>- service.detection.sequence.resources.region<br>- service.detection.sequence.resources.resourceType<br>- service.detection.sequence.resources.service<br>- service.detection.sequence.resources.tags.key<br>- service.detection.sequence.resources.tags.value<br>- service.detection.sequence.resources.uid<br>- service.detection.sequence.sequenceIndicators.key<br>- service.detection.sequence.sequenceIndicators.title<br>- service.detection.sequence.sequenceIndicators.values<br>- service.detection.sequence.signals.actorIds<br>- service.detection.sequence.signals.count<br>- service.detection.sequence.signals.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.description<br>- service.detection.sequence.signals.endpointIds<br>- service.detection.sequence.signals.firstSeenAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.lastSeenAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.name<br>- service.detection.sequence.signals.resourceUids<br>- service.detection.sequence.signals.severity<br>- service.detection.sequence.signals.signalIndicators.key<br>- service.detection.sequence.signals.signalIndicators.title<br>- service.detection.sequence.signals.signalIndicators.values<br>- service.detection.sequence.signals.type<br>- service.detection.sequence.signals.uid<br>- service.detection.sequence.signals.updatedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.uid<br>- service.detectorId<br>- service.ebsVolumeScanDetails.scanCompletedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.count<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.severity<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.threatName<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.files<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.totalGb<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.volumes<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.itemCount<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.shortened<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.fileName<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.filePath<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.hash<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.volumeArn<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.itemCount<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.name<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.severity<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.uniqueThreatNameCount<br>- service.ebsVolumeScanDetails.scanDetections.threatsDetectedItemCount.files<br>- service.ebsVolumeScanDetails.scanId<br>- service.ebsVolumeScanDetails.scanStartedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.ebsVolumeScanDetails.scanType<br>- service.ebsVolumeScanDetails.sources<br>- service.ebsVolumeScanDetails.triggerFindingId<br>- service.eventFirstSeen<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.eventLastSeen<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.evidence.threatIntelligenceDetails.threatFileSha256<br>- service.evidence.threatIntelligenceDetails.threatListName<br>- service.evidence.threatIntelligenceDetails.threatNames<br>- service.featureName<br>- service.malwareScanDetails.scanCategory<br>- service.malwareScanDetails.scanConfiguration.incrementalScanDetails.baselineResourceArn<br>- service.malwareScanDetails.scanConfiguration.triggerType<br>- service.malwareScanDetails.scanId<br>- service.malwareScanDetails.scanType<br>- service.malwareScanDetails.threats.count<br>- service.malwareScanDetails.threats.hash<br>- service.malwareScanDetails.threats.itemDetails.additionalInfo.deviceName<br>- service.malwareScanDetails.threats.itemDetails.additionalInfo.versionId<br>- service.malwareScanDetails.threats.itemDetails.hash<br>- service.malwareScanDetails.threats.itemDetails.itemPath<br>- service.malwareScanDetails.threats.itemDetails.resourceArn<br>- service.malwareScanDetails.threats.itemPaths.hash<br>- service.malwareScanDetails.threats.itemPaths.nestedItemPath<br>- service.malwareScanDetails.threats.name<br>- service.malwareScanDetails.threats.source<br>- service.malwareScanDetails.uniqueThreatCount<br>- service.resourceRole<br>- service.runtimeDetails.context.addressFamily<br>- service.runtimeDetails.context.commandLineExample<br>- service.runtimeDetails.context.fileOperation<br>- service.runtimeDetails.context.filePath<br>- service.runtimeDetails.context.fileSystemType<br>- service.runtimeDetails.context.flags<br>- service.runtimeDetails.context.ianaProtocolNumber<br>- service.runtimeDetails.context.ldPreloadValue<br>- service.runtimeDetails.context.libraryPath<br>- service.runtimeDetails.context.memoryRegions<br>- service.runtimeDetails.context.modifiedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.euid<br>- service.runtimeDetails.context.modifyingProcess.executablePath<br>- service.runtimeDetails.context.modifyingProcess.executableSha256<br>- service.runtimeDetails.context.modifyingProcess.lineage.euid<br>- service.runtimeDetails.context.modifyingProcess.lineage.executablePath<br>- service.runtimeDetails.context.modifyingProcess.lineage.name<br>- service.runtimeDetails.context.modifyingProcess.lineage.namespacePid<br>- service.runtimeDetails.context.modifyingProcess.lineage.parentUuid<br>- service.runtimeDetails.context.modifyingProcess.lineage.pid<br>- service.runtimeDetails.context.modifyingProcess.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.lineage.userId<br>- service.runtimeDetails.context.modifyingProcess.lineage.uuid<br>- service.runtimeDetails.context.modifyingProcess.name<br>- service.runtimeDetails.context.modifyingProcess.namespacePid<br>- service.runtimeDetails.context.modifyingProcess.parentUuid<br>- service.runtimeDetails.context.modifyingProcess.pid<br>- service.runtimeDetails.context.modifyingProcess.pwd<br>- service.runtimeDetails.context.modifyingProcess.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.user<br>- service.runtimeDetails.context.modifyingProcess.userId<br>- service.runtimeDetails.context.modifyingProcess.uuid<br>- service.runtimeDetails.context.moduleFilePath<br>- service.runtimeDetails.context.moduleName<br>- service.runtimeDetails.context.moduleSha256<br>- service.runtimeDetails.context.mountSource<br>- service.runtimeDetails.context.mountTarget<br>- service.runtimeDetails.context.relatedFilePaths<br>- service.runtimeDetails.context.releaseAgentPath<br>- service.runtimeDetails.context.runcBinaryPath<br>- service.runtimeDetails.context.scriptPath<br>- service.runtimeDetails.context.serviceName<br>- service.runtimeDetails.context.shellHistoryFilePath<br>- service.runtimeDetails.context.socketPath<br>- service.runtimeDetails.context.targetProcess.euid<br>- service.runtimeDetails.context.targetProcess.executablePath<br>- service.runtimeDetails.context.targetProcess.executableSha256<br>- service.runtimeDetails.context.targetProcess.lineage.euid<br>- service.runtimeDetails.context.targetProcess.lineage.executablePath<br>- service.runtimeDetails.context.targetProcess.lineage.name<br>- service.runtimeDetails.context.targetProcess.lineage.namespacePid<br>- service.runtimeDetails.context.targetProcess.lineage.parentUuid<br>- service.runtimeDetails.context.targetProcess.lineage.pid<br>- service.runtimeDetails.context.targetProcess.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.targetProcess.lineage.userId<br>- service.runtimeDetails.context.targetProcess.lineage.uuid<br>- service.runtimeDetails.context.targetProcess.name<br>- service.runtimeDetails.context.targetProcess.namespacePid<br>- service.runtimeDetails.context.targetProcess.parentUuid<br>- service.runtimeDetails.context.targetProcess.pid<br>- service.runtimeDetails.context.targetProcess.pwd<br>- service.runtimeDetails.context.targetProcess.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.targetProcess.user<br>- service.runtimeDetails.context.targetProcess.userId<br>- service.runtimeDetails.context.targetProcess.uuid<br>- service.runtimeDetails.context.threatFilePath<br>- service.runtimeDetails.context.toolCategory<br>- service.runtimeDetails.context.toolName<br>- service.runtimeDetails.process.euid<br>- service.runtimeDetails.process.executablePath<br>- service.runtimeDetails.process.executableSha256<br>- service.runtimeDetails.process.lineage.euid<br>- service.runtimeDetails.process.lineage.executablePath<br>- service.runtimeDetails.process.lineage.name<br>- service.runtimeDetails.process.lineage.namespacePid<br>- service.runtimeDetails.process.lineage.parentUuid<br>- service.runtimeDetails.process.lineage.pid<br>- service.runtimeDetails.process.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.process.lineage.userId<br>- service.runtimeDetails.process.lineage.uuid<br>- service.runtimeDetails.process.name<br>- service.runtimeDetails.process.namespacePid<br>- service.runtimeDetails.process.parentUuid<br>- service.runtimeDetails.process.pid<br>- service.runtimeDetails.process.pwd<br>- service.runtimeDetails.process.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.process.user<br>- service.runtimeDetails.process.userId<br>- service.runtimeDetails.process.uuid<br>- service.serviceName<br>- service.userFeedback<br>- severity<br>To configure severity based filters, use the following for the [FindingCriteria](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_FindingCriteria.html) condition:<br>- Low: `["1", "2", "3"]`<br>- Medium: `["4", "5", "6"]`<br>- High: `["7", "8"]`<br>- Critical: `["9", "10"]`<br>For more information, see [Findings severity levels](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-severity.html) in the Amazon GuardDuty User Guide.<br>- type<br>- updatedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000 |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new filter resource. |

Response (`CreateFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 3..64 | The name of the successfully created filter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateIPSet`

- Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications. GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the administrator account can use this operation.
- HTTP: `POST /detector/{DetectorId}/ipset` (success 200)
- CLI: `aws guardduty create-ip-set`
- boto3: `create_ip_set` (client `guardduty`)
- IAM actions: `guardduty:CreateIPSet`, `guardduty:TagResource`

Request (`CreateIPSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Name` | string | body | yes | length 1..300 | The user-friendly name to identify the IPSet.<br>Allowed characters are alphanumeric, whitespace, dash (-), and underscores (\_). |
| `Format` | [IpSetFormat](shapes-2.md#ipsetformat) | body | yes | length 1..300 | The format of the file that contains the IPSet. |
| `Location` | string | body | yes | length 1..300 | The URI of the file that contains the IPSet. |
| `Activate` | boolean | body | yes |  | A Boolean value that indicates whether GuardDuty is to start using the uploaded IPSet. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new IP set resource. |
| `ExpectedBucketOwner` | string | body | no | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |

Response (`CreateIPSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IpSetId` | string | body |  | The ID of the IPSet resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateInvestigation`

- This API is currently available as a preview. During the preview, you can initiate up to 10 investigations per account per day, with a total limit of 100 investigations per account. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo).<br>Initiates a GuardDuty investigation that automatically analyzes security findings, correlates related activity, performs account-level analysis, and produces a structured investigation summary with recommended next steps.<br>Only the administrator account can create an investigation. Member accounts don't have permission to create investigations from their accounts.<br>To use this operation, the `AI_ANALYST` feature must be enabled on your detector.<br>This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS), which automatically selects the optimal Amazon Web Services Region within your geography to process the investigation analysis and generate the investigation report. This maximizes available compute resources, model availability, and delivers the best customer experience. Your data remains stored only in the Region where the investigation request originates, however, investigation data and summary results may be processed outside that Region. All data is transmitted encrypted across Amazon's secure network. For more information, see [GuardDuty Investigation](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-investigation.html).
- HTTP: `POST /detector/{DetectorId}/investigation` (success 202)
- CLI: `aws guardduty create-investigation`
- boto3: `create_investigation` (client `guardduty`)
- IAM actions: `guardduty:CreateInvestigation`

Request (`CreateInvestigationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector for the account in which the investigation is created.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `TriggerPrompt` | string | body | yes | length 1..2048 | A natural-language description of what to investigate. For example:<br>- `"Investigate finding 1ab2c3d4e5f6a7b8c9d0e1f2a3b4c5d6 in account 123456789012"`<br>- `"Analyze findings in account with id 123456789012"`<br>- `"Analyze findings in my organization"` |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |

Response (`CreateInvestigationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | body | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the newly created investigation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateMalwareProtectionPlan`

- Creates a new Malware Protection plan for the protected resource.<br>When you create a Malware Protection plan, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see [Amazon Web Services service terms for GuardDuty Malware Protection](http://aws.amazon.com/service-terms/#87.\_Amazon_GuardDuty).
- HTTP: `POST /malware-protection-plan` (success 200)
- CLI: `aws guardduty create-malware-protection-plan`
- boto3: `create_malware_protection_plan` (client `guardduty`)
- IAM actions: `guardduty:CreateMalwareProtectionPlan`, `guardduty:TagResource`, `iam:PassRole`

Request (`CreateMalwareProtectionPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Role` | string | body | yes |  | Amazon Resource Name (ARN) of the IAM role that has the permissions to scan and add tags to the associated protected resource. |
| `ProtectedResource` | [CreateProtectedResource](shapes-1.md#createprotectedresource) | body | yes |  | Information about the protected resource that is associated with the created Malware Protection plan. Presently, `S3Bucket` is the only supported protected resource. |
| `Actions` | [MalwareProtectionPlanActions](shapes-2.md#malwareprotectionplanactions) | body | no |  | Information about whether the tags will be added to the S3 object after scanning. |
| `Tags` | map<string, string> | body | no | length 1..200 | Tags added to the Malware Protection plan resource. |

Response (`CreateMalwareProtectionPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MalwareProtectionPlanId` | string | body |  | A unique identifier associated with the Malware Protection plan resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateMembers`

- Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web Services account IDs. This step is a prerequisite for managing the associated member accounts either by invitation or through an organization.<br>As a delegated administrator, using `CreateMembers` will enable GuardDuty in the added member accounts, with the exception of the organization delegated administrator account. A delegated administrator must enable GuardDuty prior to being added as a member.<br>When you use CreateMembers as an Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member accounts in this request, irrespective of the accounts being new or existing members. For more information about the existing auto-enable settings for your organization, see [DescribeOrganizationConfiguration](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DescribeOrganizationConfiguration.html).<br>If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.<br>When the member accounts added through Organizations are later disassociated, you (administrator) can't invite them by calling the InviteMembers API. You can create an association with these member accounts again only by calling the CreateMembers API.
- HTTP: `POST /detector/{DetectorId}/member` (success 200)
- CLI: `aws guardduty create-members`
- boto3: `create_members` (client `guardduty`)
- IAM actions: `guardduty:CreateMembers`

Request (`CreateMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account for which you want to associate member accounts.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountDetails` | list<[AccountDetail](shapes-1.md#accountdetail)> | body | yes | length 1..50 | A list of account ID and email address pairs of the accounts that you want to associate with the GuardDuty administrator account. |

Response (`CreateMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that include the `accountIds` of the unprocessed accounts and a result string that explains why each was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreatePublishingDestination`

- Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the findings, the destination resource must exist.
- HTTP: `POST /detector/{DetectorId}/publishingDestination` (success 200)
- CLI: `aws guardduty create-publishing-destination`
- boto3: `create_publishing_destination` (client `guardduty`)
- IAM actions: `guardduty:CreatePublishingDestination`, `guardduty:TagResource`

Request (`CreatePublishingDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the GuardDuty detector associated with the publishing destination.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | body | yes | length 1..300 | The type of resource for the publishing destination. Currently only Amazon S3 buckets are supported. |
| `DestinationProperties` | [DestinationProperties](shapes-1.md#destinationproperties) | body | yes |  | The properties of the publishing destination, including the ARNs for the destination and the KMS key used for encryption. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new publishing destination resource. |

Response (`CreatePublishingDestinationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DestinationId` | string | body |  | The ID of the publishing destination that is created. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateSampleFindings`

- Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for `findingTypes`, the API generates sample findings of all supported finding types.
- HTTP: `POST /detector/{DetectorId}/findings/create` (success 200)
- CLI: `aws guardduty create-sample-findings`
- boto3: `create_sample_findings` (client `guardduty`)
- IAM actions: `guardduty:CreateSampleFindings`

Request (`CreateSampleFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector for which you need to create sample findings.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingTypes` | list<string> | body | no | length 0..50 | The types of sample findings to generate. |

Response (`CreateSampleFindingsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateThreatEntitySet`

- Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity sets. Only users of the administrator account can manage entity sets, which automatically apply to member accounts.
- HTTP: `POST /detector/{DetectorId}/threatentityset` (success 200)
- CLI: `aws guardduty create-threat-entity-set`
- boto3: `create_threat_entity_set` (client `guardduty`)
- IAM actions: `guardduty:CreateThreatEntitySet`, `guardduty:TagResource`

Request (`CreateThreatEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account for which you want to create a threat entity set.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Name` | string | body | yes | length 1..300 | A user-friendly name to identify the threat entity set.<br>The name of your list can include lowercase letters, uppercase letters, numbers, dash (-), and underscore (\_). |
| `Format` | [ThreatEntitySetFormat](shapes-4.md#threatentitysetformat) | body | yes | length 1..300 | The format of the file that contains the threat entity set. |
| `Location` | string | body | yes | length 1..300 | The URI of the file that contains the threat entity set. The format of the `Location` URL must be a valid Amazon S3 URL format. Invalid URL formats will result in an error, regardless of whether you activate the entity set or not. For more information about format of the location URLs, see [Format of location URL under Step 2: Adding trusted or threat intelligence data](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-lists-create-activate.html) in the Amazon GuardDuty User Guide. |
| `ExpectedBucketOwner` | string | body | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Activate` | boolean | body | yes |  | A boolean value that indicates whether GuardDuty should start using the uploaded threat entity set to generate findings. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new threat entity set resource. |

Response (`CreateThreatEntitySetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThreatEntitySetId` | string | body |  | The ID returned by GuardDuty after creation of the threat entity set resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateThreatIntelSet`

- Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates findings based on ThreatIntelSets. Only users of the administrator account can use this operation.
- HTTP: `POST /detector/{DetectorId}/threatintelset` (success 200)
- CLI: `aws guardduty create-threat-intel-set`
- boto3: `create_threat_intel_set` (client `guardduty`)
- IAM actions: `guardduty:CreateThreatIntelSet`, `guardduty:TagResource`

Request (`CreateThreatIntelSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account for which you want to create a `threatIntelSet`.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Name` | string | body | yes | length 1..300 | A user-friendly ThreatIntelSet name displayed in all findings that are generated by activity that involves IP addresses included in this ThreatIntelSet. |
| `Format` | [ThreatIntelSetFormat](shapes-4.md#threatintelsetformat) | body | yes | length 1..300 | The format of the file that contains the ThreatIntelSet. |
| `Location` | string | body | yes | length 1..300 | The URI of the file that contains the ThreatIntelSet. |
| `Activate` | boolean | body | yes |  | A Boolean value that indicates whether GuardDuty is to start using the uploaded ThreatIntelSet. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new threat list resource. |
| `ExpectedBucketOwner` | string | body | no | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |

Response (`CreateThreatIntelSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThreatIntelSetId` | string | body |  | The ID of the ThreatIntelSet resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `CreateTrustedEntitySet`

- Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate findings for the entries that are specified in a trusted entity set. At any given time, you can have only one trusted entity set.<br>Only users of the administrator account can manage the entity sets, which automatically apply to member accounts.
- HTTP: `POST /detector/{DetectorId}/trustedentityset` (success 200)
- CLI: `aws guardduty create-trusted-entity-set`
- boto3: `create_trusted_entity_set` (client `guardduty`)
- IAM actions: `guardduty:CreateTrustedEntitySet`, `guardduty:TagResource`

Request (`CreateTrustedEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account for which you want to create a trusted entity set.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Name` | string | body | yes | length 1..300 | A user-friendly name to identify the trusted entity set.<br>The name of your list can include lowercase letters, uppercase letters, numbers, dash (-), and underscore (\_). |
| `Format` | [TrustedEntitySetFormat](shapes-4.md#trustedentitysetformat) | body | yes | length 1..300 | The format of the file that contains the trusted entity set. |
| `Location` | string | body | yes | length 1..300 | The URI of the file that contains the threat entity set. The format of the `Location` URL must be a valid Amazon S3 URL format. Invalid URL formats will result in an error, regardless of whether you activate the entity set or not. For more information about format of the location URLs, see [Format of location URL under Step 2: Adding trusted or threat intelligence data](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-lists-create-activate.html) in the Amazon GuardDuty User Guide. |
| `ExpectedBucketOwner` | string | body | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Activate` | boolean | body | yes |  | A boolean value that indicates whether GuardDuty is to start using the uploaded trusted entity set. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags to be added to a new trusted entity set resource. |

Response (`CreateTrustedEntitySetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrustedEntitySetId` | string | body |  | The ID returned by GuardDuty after creation of the trusted entity set resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeclineInvitations`

- Declines invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs.
- HTTP: `POST /invitation/decline` (success 200)
- CLI: `aws guardduty decline-invitations`
- boto3: `decline_invitations` (client `guardduty`)
- IAM actions: `guardduty:DeclineInvitations`

Request (`DeclineInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the Amazon Web Services accounts that sent invitations to the current member account that you want to decline invitations from. |

Response (`DeclineInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteCustomDetectionRuleAssociation`

- Disables a custom detection rule by deleting its association. This operation is idempotent.
- HTTP: `DELETE /custom-detection-rule/rule/{RuleId}/association/{AssociationId}` (success 200)
- CLI: `aws guardduty delete-custom-detection-rule-association`
- boto3: `delete_custom_detection_rule_association` (client `guardduty`)
- IAM actions: `guardduty:DeleteCustomDetectionRuleAssociation`
- Idempotent

Request (`DeleteCustomDetectionRuleAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `AssociationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The unique identifier for the association to delete. |

Response (`DeleteCustomDetectionRuleAssociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `DeleteCustomDetectionRuleOrgConfiguration`

- Deletes the organization-level configuration for a custom detection rule. This operation is available only to the delegated administrator account.
- HTTP: `DELETE /custom-detection-rule/org-configuration/{RuleId}` (success 200)
- CLI: `aws guardduty delete-custom-detection-rule-org-configuration`
- boto3: `delete_custom_detection_rule_org_configuration` (client `guardduty`)
- IAM actions: `guardduty:DeleteCustomDetectionRuleOrgConfiguration`
- Idempotent

Request (`DeleteCustomDetectionRuleOrgConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | query `mode` | yes |  | The execution mode of the organization configuration to delete. Valid values: `LIVE` \| `DRY_RUN`. |

Response (`DeleteCustomDetectionRuleOrgConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `DeleteDetector`

- Deletes an Amazon GuardDuty detector that is specified by the detector ID.
- HTTP: `DELETE /detector/{DetectorId}` (success 200)
- CLI: `aws guardduty delete-detector`
- boto3: `delete_detector` (client `guardduty`)
- IAM actions: `guardduty:DeleteDetector`

Request (`DeleteDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that you want to delete.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |

Response (`DeleteDetectorResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteFilter`

- Deletes the filter specified by the filter name.
- HTTP: `DELETE /detector/{DetectorId}/filter/{FilterName}` (success 200)
- CLI: `aws guardduty delete-filter`
- boto3: `delete_filter` (client `guardduty`)
- IAM actions: `guardduty:DeleteFilter`

Request (`DeleteFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the filter.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FilterName` | string | uri | yes |  | The name of the filter that you want to delete. |

Response (`DeleteFilterResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteIPSet`

- Deletes the IPSet specified by the `ipSetId`. IPSets are called trusted IP lists in the console user interface.
- HTTP: `DELETE /detector/{DetectorId}/ipset/{IpSetId}` (success 200)
- CLI: `aws guardduty delete-ip-set`
- boto3: `delete_ip_set` (client `guardduty`)
- IAM actions: `guardduty:DeleteIPSet`

Request (`DeleteIPSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the IPSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `IpSetId` | string | uri | yes |  | The unique ID of the IPSet to delete. |

Response (`DeleteIPSetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteInvitations`

- Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs.
- HTTP: `POST /invitation/delete` (success 200)
- CLI: `aws guardduty delete-invitations`
- boto3: `delete_invitations` (client `guardduty`)
- IAM actions: `guardduty:DeleteInvitations`

Request (`DeleteInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the Amazon Web Services accounts that sent invitations to the current member account that you want to delete invitations from. |

Response (`DeleteInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteMalwareProtectionPlan`

- Deletes the Malware Protection plan ID associated with the Malware Protection plan resource. Use this API only when you no longer want to protect the resource associated with this Malware Protection plan ID.
- HTTP: `DELETE /malware-protection-plan/{MalwareProtectionPlanId}` (success 200)
- CLI: `aws guardduty delete-malware-protection-plan`
- boto3: `delete_malware_protection_plan` (client `guardduty`)
- IAM actions: `guardduty:DeleteMalwareProtectionPlan`

Request (`DeleteMalwareProtectionPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MalwareProtectionPlanId` | string | uri | yes |  | A unique identifier associated with Malware Protection plan resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `DeleteMembers`

- Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account IDs.<br>With `autoEnableOrganizationMembers` configuration for your organization set to `ALL`, you'll receive an error if you attempt to disable GuardDuty for a member account in your organization.
- HTTP: `POST /detector/{DetectorId}/member/delete` (success 200)
- CLI: `aws guardduty delete-members`
- boto3: `delete_members` (client `guardduty`)
- IAM actions: `guardduty:DeleteMembers`

Request (`DeleteMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account whose members you want to delete.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the GuardDuty member accounts that you want to delete. |

Response (`DeleteMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | The accounts that could not be processed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeletePublishingDestination`

- Deletes the publishing definition with the specified `destinationId`.
- HTTP: `DELETE /detector/{DetectorId}/publishingDestination/{DestinationId}` (success 200)
- CLI: `aws guardduty delete-publishing-destination`
- boto3: `delete_publishing_destination` (client `guardduty`)
- IAM actions: `guardduty:DeletePublishingDestination`

Request (`DeletePublishingDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the publishing destination to delete.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `DestinationId` | string | uri | yes |  | The ID of the publishing destination to delete. |

Response (`DeletePublishingDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteThreatEntitySet`

- Deletes the threat entity set that is associated with the specified `threatEntitySetId`.
- HTTP: `DELETE /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}` (success 200)
- CLI: `aws guardduty delete-threat-entity-set`
- boto3: `delete_threat_entity_set` (client `guardduty`)
- IAM actions: `guardduty:DeleteThreatEntitySet`

Request (`DeleteThreatEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the threat entity set resource.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatEntitySetId` | string | uri | yes |  | The unique ID that helps GuardDuty identify which threat entity set needs to be deleted. |

Response (`DeleteThreatEntitySetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteThreatIntelSet`

- Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.
- HTTP: `DELETE /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}` (success 200)
- CLI: `aws guardduty delete-threat-intel-set`
- boto3: `delete_threat_intel_set` (client `guardduty`)
- IAM actions: `guardduty:DeleteThreatIntelSet`

Request (`DeleteThreatIntelSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the threatIntelSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatIntelSetId` | string | uri | yes |  | The unique ID of the threatIntelSet that you want to delete. |

Response (`DeleteThreatIntelSetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DeleteTrustedEntitySet`

- Deletes the trusted entity set that is associated with the specified `trustedEntitySetId`.
- HTTP: `DELETE /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}` (success 200)
- CLI: `aws guardduty delete-trusted-entity-set`
- boto3: `delete_trusted_entity_set` (client `guardduty`)
- IAM actions: `guardduty:DeleteTrustedEntitySet`

Request (`DeleteTrustedEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the trusted entity set resource.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `TrustedEntitySetId` | string | uri | yes |  | The unique ID that helps GuardDuty identify which trusted entity set needs to be deleted. |

Response (`DeleteTrustedEntitySetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DescribeMalwareScans`

- Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An administrator can view the malware scans for all the member accounts.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/malware-scans` (success 200)
- CLI: `aws guardduty describe-malware-scans`
- boto3: `describe_malware_scans` (client `guardduty`)
- IAM actions: `guardduty:DescribeMalwareScans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Scans`, pageSize `MaxResults`

Request (`DescribeMalwareScansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that the request is associated with.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `NextToken` | string | body | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |
| `MaxResults` | integer | body | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | body | no |  | Represents the criteria to be used in the filter for describing scan entries. |
| `SortCriteria` | [SortCriteria](shapes-4.md#sortcriteria) | body | no |  | Represents the criteria used for sorting scan entries. The [`attributeName`](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_SortCriteria.html#guardduty-Type-SortCriteria-attributeName) is required and it must be `scanStartTime`. |

Response (`DescribeMalwareScansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Scans` | list<[Scan](shapes-4.md#scan)> | body |  | Contains information about malware scans associated with GuardDuty Malware Protection for EC2. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DescribeOrganizationConfiguration`

- Returns information about the account selected as the delegated administrator for GuardDuty.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `GET /detector/{DetectorId}/admin` (success 200)
- CLI: `aws guardduty describe-organization-configuration`
- boto3: `describe_organization_configuration` (client `guardduty`)
- IAM actions: `guardduty:DescribeOrganizationConfiguration`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detector ID of the delegated administrator for which you need to retrieve the information.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill `nextToken` in the request with the value of `NextToken` from the previous response to continue listing data. |

Response (`DescribeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | body | deprecated: This field is deprecated, use AutoEnableOrganizationMembers instead | Indicates whether GuardDuty is automatically enabled for accounts added to the organization.<br>Even though this is still supported, we recommend using `AutoEnableOrganizationMembers` to achieve the similar results. |
| `MemberAccountLimitReached` | boolean | body |  | Indicates whether the maximum number of allowed member accounts are already associated with the delegated administrator account for your organization. |
| `DataSources` | [OrganizationDataSourceConfigurationsResult](shapes-3.md#organizationdatasourceconfigurationsresult) | body | deprecated: This parameter is deprecated, use Features instead | Describes which data sources are enabled automatically for member accounts. |
| `Features` | list<[OrganizationFeatureConfigurationResult](shapes-3.md#organizationfeatureconfigurationresult)> | body |  | A list of features that are configured for this organization. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |
| `AutoEnableOrganizationMembers` | [AutoEnableMembers](shapes-1.md#autoenablemembers) | body |  | Indicates the auto-enablement configuration of GuardDuty or any of the corresponding protection plans for the member accounts in the organization.<br>- `NEW`: Indicates that when a new account joins the organization, they will have GuardDuty or any of the corresponding protection plans enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have GuardDuty and any of the corresponding protection plans enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>- `NONE`: Indicates that GuardDuty or any of the corresponding protection plans will not be automatically enabled for any account in the organization. The administrator must manage GuardDuty for each account in the organization individually.<br>When you update the auto-enable setting from `ALL` or `NEW` to `NONE`, this action doesn't disable the corresponding option for your existing accounts. This configuration will apply to the new accounts that join the organization. After you update the auto-enable settings, no new account will have the corresponding option as enabled. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DescribePublishingDestination`

- Returns information about the publishing destination specified by the provided `destinationId`.
- HTTP: `GET /detector/{DetectorId}/publishingDestination/{DestinationId}` (success 200)
- CLI: `aws guardduty describe-publishing-destination`
- boto3: `describe_publishing_destination` (client `guardduty`)
- IAM actions: `guardduty:DescribePublishingDestination`

Request (`DescribePublishingDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the publishing destination to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `DestinationId` | string | uri | yes |  | The ID of the publishing destination to retrieve. |

Response (`DescribePublishingDestinationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DestinationId` | string | body |  | The ID of the publishing destination. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | body | length 1..300 | The type of publishing destination. Currently, only Amazon S3 buckets are supported. |
| `Status` | [PublishingStatus](shapes-3.md#publishingstatus) | body | length 1..300 | The status of the publishing destination. |
| `PublishingFailureStartTimestamp` | long | body |  | The time, in epoch millisecond format, at which GuardDuty was first unable to publish findings to the destination. |
| `DestinationProperties` | [DestinationProperties](shapes-1.md#destinationproperties) | body |  | A `DestinationProperties` object that includes the `DestinationArn` and `KmsKeyArn` of the publishing destination. |
| `Tags` | map<string, string> | body | length 1..200 | The tags of the publishing destination resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DisableOrganizationAdminAccount`

- Removes the existing GuardDuty delegated administrator of the organization. Only the organization's management account can run this API operation.
- HTTP: `POST /admin/disable` (success 200)
- CLI: `aws guardduty disable-organization-admin-account`
- boto3: `disable_organization_admin_account` (client `guardduty`)
- IAM actions: `guardduty:DisableOrganizationAdminAccount`

Request (`DisableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AdminAccountId` | string | body | yes |  | The Amazon Web Services Account ID for the organizations account to be disabled as a GuardDuty delegated administrator. |

Response (`DisableOrganizationAdminAccountResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DisassociateFromAdministratorAccount`

- Disassociates the current GuardDuty member account from its administrator account.<br>When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the [CreateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html) API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.<br>With `autoEnableOrganizationMembers` configuration for your organization set to `ALL`, you'll receive an error if you attempt to disable GuardDuty in a member account.
- HTTP: `POST /detector/{DetectorId}/administrator/disassociate` (success 200)
- CLI: `aws guardduty disassociate-from-administrator-account`
- boto3: `disassociate_from_administrator_account` (client `guardduty`)
- IAM actions: `guardduty:DisassociateFromAdministratorAccount`

Request (`DisassociateFromAdministratorAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account. |

Response (`DisassociateFromAdministratorAccountResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DisassociateFromMasterAccount`

- Deprecated: This operation is deprecated, use DisassociateFromAdministratorAccount instead
- Disassociates the current GuardDuty member account from its administrator account.<br>When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the [CreateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html) API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.
- HTTP: `POST /detector/{DetectorId}/master/disassociate` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `disassociate_from_master_account` (client `guardduty`)
- IAM actions: `guardduty:DisassociateFromMasterAccount`

Request (`DisassociateFromMasterAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account. |

Response (`DisassociateFromMasterAccountResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `DisassociateMembers`

- Disassociates GuardDuty member accounts (from the current administrator account) specified by the account IDs.<br>When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the [CreateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html) API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.<br>With `autoEnableOrganizationMembers` configuration for your organization set to `ALL`, you'll receive an error if you attempt to disassociate a member account before removing them from your organization.<br>If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.<br>When the member accounts added through Organizations are later disassociated, you (administrator) can't invite them by calling the InviteMembers API. You can create an association with these member accounts again only by calling the CreateMembers API.
- HTTP: `POST /detector/{DetectorId}/member/disassociate` (success 200)
- CLI: `aws guardduty disassociate-members`
- boto3: `disassociate_members` (client `guardduty`)
- IAM actions: `guardduty:DisassociateMembers`

Request (`DisassociateMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account whose members you want to disassociate from the administrator account. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the GuardDuty member accounts that you want to disassociate from the administrator account. |

Response (`DisassociateMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `EnableOrganizationAdminAccount`

- Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator. Only the organization's management account can run this API operation.
- HTTP: `POST /admin/enable` (success 200)
- CLI: `aws guardduty enable-organization-admin-account`
- boto3: `enable_organization_admin_account` (client `guardduty`)
- IAM actions: `guardduty:EnableOrganizationAdminAccount`

Request (`EnableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AdminAccountId` | string | body | yes |  | The Amazon Web Services account ID for the organization account to be enabled as a GuardDuty delegated administrator. |

Response (`EnableOrganizationAdminAccountResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetAdministratorAccount`

- Provides the details of the GuardDuty administrator account associated with the current GuardDuty member account.<br>Based on the type of account that runs this API, the following list shows how the API behavior varies:<br>- When the GuardDuty administrator account runs this API, it will return success (`HTTP 200`) but no content.<br>- When a member account runs this API, it will return the details of the GuardDuty administrator account that is associated with this calling member account.<br>- When an individual account (not associated with an organization) runs this API, it will return success (`HTTP 200`) but no content.
- HTTP: `GET /detector/{DetectorId}/administrator` (success 200)
- CLI: `aws guardduty get-administrator-account`
- boto3: `get_administrator_account` (client `guardduty`)
- IAM actions: `guardduty:GetAdministratorAccount`

Request (`GetAdministratorAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account. |

Response (`GetAdministratorAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Administrator` | [Administrator](shapes-1.md#administrator) | body |  | The administrator account details. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetCoverageStatistics`

- Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the statistics for all the resources associated with the active member accounts in your organization who have enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.
- HTTP: `POST /detector/{DetectorId}/coverage/statistics` (success 200)
- CLI: `aws guardduty get-coverage-statistics`
- boto3: `get_coverage_statistics` (client `guardduty`)
- IAM actions: `guardduty:GetCoverageStatistics`

Request (`GetCoverageStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FilterCriteria` | [CoverageFilterCriteria](shapes-1.md#coveragefiltercriteria) | body | no |  | Represents the criteria used to filter the coverage statistics. |
| `StatisticsType` | list<[CoverageStatisticsType](shapes-1.md#coveragestatisticstype)> | body | yes |  | Represents the statistics type used to aggregate the coverage details. |

Response (`GetCoverageStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoverageStatistics` | [CoverageStatistics](shapes-3.md#coveragestatistics) | body |  | Represents the count aggregated by the `statusCode` and `resourceType`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetCustomDetectionRule`

- Returns details for a custom detection rule in GuardDuty, including its detection logic.
- HTTP: `GET /custom-detection-rule/rule/{RuleId}` (success 200)
- CLI: `aws guardduty get-custom-detection-rule`
- boto3: `get_custom_detection_rule` (client `guardduty`)
- IAM actions: `guardduty:GetCustomDetectionRule`
- Read-only

Request (`GetCustomDetectionRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |

Response (`GetCustomDetectionRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rule` | [RuleDetail](shapes-3.md#ruledetail) | body |  | The details of the custom detection rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetCustomDetectionRuleAssociation`

- Returns details for a custom detection rule association.
- HTTP: `GET /custom-detection-rule/rule/{RuleId}/association/{AssociationId}` (success 200)
- CLI: `aws guardduty get-custom-detection-rule-association`
- boto3: `get_custom_detection_rule_association` (client `guardduty`)
- IAM actions: `guardduty:GetCustomDetectionRuleAssociation`
- Read-only

Request (`GetCustomDetectionRuleAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `AssociationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The unique identifier for the association. |

Response (`GetCustomDetectionRuleAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleAssociation` | [AssociationDetail](shapes-1.md#associationdetail) | body |  | The details of the custom detection rule association. |
| `Tags` | map<string, string> | body | length 1..200 | The tags associated with the custom detection rule association resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetCustomDetectionRuleOrgConfiguration`

- Returns the organization-level configuration for a custom detection rule.
- HTTP: `GET /custom-detection-rule/org-configuration/{RuleId}` (success 200)
- CLI: `aws guardduty get-custom-detection-rule-org-configuration`
- boto3: `get_custom_detection_rule_org_configuration` (client `guardduty`)
- IAM actions: `guardduty:GetCustomDetectionRuleOrgConfiguration`
- Read-only

Request (`GetCustomDetectionRuleOrgConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | query `mode` | yes |  | The execution mode of the organization configuration to retrieve. Valid values: `LIVE` \| `DRY_RUN`. |

Response (`GetCustomDetectionRuleOrgConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [DetectionRuleOrgConfiguration](shapes-1.md#detectionruleorgconfiguration) | body |  | The details of the organization configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetDetector`

- Retrieves a GuardDuty detector specified by the detectorId.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `GET /detector/{DetectorId}` (success 200)
- CLI: `aws guardduty get-detector`
- boto3: `get_detector` (client `guardduty`)
- IAM actions: `guardduty:GetDetector`

Request (`GetDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that you want to get.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |

Response (`GetDetectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | string | body |  | The timestamp of when the detector was created. |
| `FindingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body |  | The publishing frequency of the finding. |
| `ServiceRole` | string | body |  | The GuardDuty service role. |
| `Status` | [DetectorStatus](shapes-1.md#detectorstatus) | body | length 1..300 | The detector status. |
| `UpdatedAt` | string | body |  | The last-updated timestamp for the detector. |
| `DataSources` | [DataSourceConfigurationsResult](shapes-3.md#datasourceconfigurationsresult) | body | deprecated: This parameter is deprecated, use Features instead | Describes which data sources are enabled for the detector. |
| `Tags` | map<string, string> | body | length 1..200 | The tags of the detector resource. |
| `Features` | list<[DetectorFeatureConfigurationResult](shapes-2.md#detectorfeatureconfigurationresult)> | body |  | Describes the features that have been enabled for the detector. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetFilter`

- Returns the details of the filter specified by the filter name.
- HTTP: `GET /detector/{DetectorId}/filter/{FilterName}` (success 200)
- CLI: `aws guardduty get-filter`
- boto3: `get_filter` (client `guardduty`)
- IAM actions: `guardduty:GetFilter`

Request (`GetFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with this filter.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FilterName` | string | uri | yes |  | The name of the filter you want to get. |

Response (`GetFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 3..64 | The name of the filter. |
| `Description` | string | body | length 0..512 | The description of the filter. |
| `Action` | [FilterAction](shapes-1.md#filteraction) | body | length 1..300 | Specifies the action that is to be applied to the findings that match the filter. |
| `Rank` | integer | body | range 1..100 | Specifies the position of the filter in the list of current filters. Also specifies the order in which this filter is applied to the findings. |
| `FindingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body |  | Represents the criteria to be used in the filter for querying findings. |
| `Tags` | map<string, string> | body | length 1..200 | The tags of the filter resource. |
| `CreatedAt` | timestamp | body |  | The timestamp when the filter was created. This field is not available for filters that were created before the lifecycle metadata feature was enabled (legacy filters). |
| `UpdatedAt` | timestamp | body |  | The timestamp when the filter was last updated. For legacy filters, this field is present only after the filter has been updated at least once since the lifecycle metadata feature was enabled. |
| `Version` | long | body | range 1.. | The version of the filter. Every time the filter is updated, the version increments by 1. This field is not available for legacy filters that were created before the lifecycle metadata feature was enabled. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetFindings`

- Describes Amazon GuardDuty findings specified by finding IDs.
- HTTP: `POST /detector/{DetectorId}/findings/get` (success 200)
- CLI: `aws guardduty get-findings`
- boto3: `get_findings` (client `guardduty`)
- IAM actions: `guardduty:GetFindings`

Request (`GetFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that specifies the GuardDuty service whose findings you want to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingIds` | list<string> | body | yes | length 0..50 | The IDs of the findings that you want to retrieve. |
| `SortCriteria` | [SortCriteria](shapes-4.md#sortcriteria) | body | no |  | Represents the criteria used for sorting findings. |

Response (`GetFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Findings` | list<[Finding](shapes-5.md#finding)> | body | length 0..50 | A list of findings. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetFindingsStatistics`

- Lists GuardDuty findings statistics for the specified detector ID.<br>You must provide either `findingStatisticTypes` or `groupBy` parameter, and not both. You can use the `maxResults` and `orderBy` parameters only when using `groupBy`.<br>There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/findings/statistics` (success 200)
- CLI: `aws guardduty get-findings-statistics`
- boto3: `get_findings_statistics` (client `guardduty`)
- IAM actions: `guardduty:GetFindingsStatistics`

Request (`GetFindingsStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector whose findings statistics you want to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingStatisticTypes` | list<[FindingStatisticType](shapes-1.md#findingstatistictype)> | body | no | length 0..10; deprecated: This parameter is deprecated, please use GroupBy instead | The types of finding statistics to retrieve. |
| `FindingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | Represents the criteria that is used for querying findings. |
| `GroupBy` | [GroupByType](shapes-2.md#groupbytype) | body | no |  | Displays the findings statistics grouped by one of the listed valid values. |
| `OrderBy` | [OrderBy](shapes-2.md#orderby) | body | no |  | Displays the sorted findings in the requested order. The default value of `orderBy` is `DESC`.<br>You can use this parameter only with the `groupBy` parameter. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned in the response. The default value is 25.<br>You can use this parameter only with the `groupBy` parameter. |

Response (`GetFindingsStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingStatistics` | [FindingStatistics](shapes-4.md#findingstatistics) | body |  | The finding statistics object. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items.<br>This parameter is currently not supported. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetIPSet`

- Retrieves the IPSet specified by the `ipSetId`.
- HTTP: `GET /detector/{DetectorId}/ipset/{IpSetId}` (success 200)
- CLI: `aws guardduty get-ip-set`
- boto3: `get_ip_set` (client `guardduty`)
- IAM actions: `guardduty:GetIPSet`

Request (`GetIPSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the IPSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `IpSetId` | string | uri | yes |  | The unique ID of the IPSet to retrieve. |

Response (`GetIPSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..300 | The user-friendly name for the IPSet. |
| `Format` | [IpSetFormat](shapes-2.md#ipsetformat) | body | length 1..300 | The format of the file that contains the IPSet. |
| `Location` | string | body | length 1..300 | The URI of the file that contains the IPSet. |
| `Status` | [IpSetStatus](shapes-2.md#ipsetstatus) | body | length 1..300 | The status of IPSet file that was uploaded. |
| `Tags` | map<string, string> | body | length 1..200 | The tags of the IPSet resource. |
| `ExpectedBucketOwner` | string | body | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. This field appears in the response only if it was provided during IPSet creation or update. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetInvestigation`

- This API is currently available as a preview. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo).<br>Retrieves the results and status of a specific GuardDuty investigation.<br>GuardDuty returns the results, including the summary and the scope of the investigation, only when the investigation status is `COMPLETED`. By default, GuardDuty returns the summary as text in `Summary`. To return a typed summary in `SummaryData` instead, set `SummaryFormat` to `STRUCTURED`.<br>An administrator account can retrieve any investigation within the organization. Member accounts can only retrieve investigations that belong to them.
- HTTP: `GET /detector/{DetectorId}/investigation/{InvestigationId}` (success 200)
- CLI: `aws guardduty get-investigation`
- boto3: `get_investigation` (client `guardduty`)
- IAM actions: `guardduty:GetInvestigation`

Request (`GetInvestigationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector associated with the investigation.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `InvestigationId` | string | uri | yes | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the investigation to retrieve. |
| `SummaryFormat` | [SummaryFormat](shapes-4.md#summaryformat) | query `summaryFormat` | no |  | The format in which to return the investigation summary. Possible values:<br>- `STRING` – (Default) Returns the summary as text in `Summary`.<br>- `STRUCTURED` – Returns a typed summary in `SummaryData`.<br>GuardDuty returns a summary only when the investigation status is `COMPLETED`. |

Response (`GetInvestigationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Investigation` | [Investigation](shapes-4.md#investigation) | body |  | The details and results of the requested investigation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetInvitationsCount`

- Returns the count of all GuardDuty membership invitations that were sent to the current member account except the currently accepted invitation.
- HTTP: `GET /invitation/count` (success 200)
- CLI: `aws guardduty get-invitations-count`
- boto3: `get_invitations_count` (client `guardduty`)
- IAM actions: `guardduty:GetInvitationsCount`

Request (`GetInvitationsCountRequest`):

(no members)

Response (`GetInvitationsCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvitationsCount` | integer | body |  | The number of received invitations. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetMalwareProtectionPlan`

- Retrieves the Malware Protection plan details associated with a Malware Protection plan ID.
- HTTP: `GET /malware-protection-plan/{MalwareProtectionPlanId}` (success 200)
- CLI: `aws guardduty get-malware-protection-plan`
- boto3: `get_malware_protection_plan` (client `guardduty`)
- IAM actions: `guardduty:GetMalwareProtectionPlan`

Request (`GetMalwareProtectionPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MalwareProtectionPlanId` | string | uri | yes |  | A unique identifier associated with Malware Protection plan resource. |

Response (`GetMalwareProtectionPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | Amazon Resource Name (ARN) of the protected resource. |
| `Role` | string | body |  | Amazon Resource Name (ARN) of the IAM role that includes the permissions to scan and add tags to the associated protected resource. |
| `ProtectedResource` | [CreateProtectedResource](shapes-1.md#createprotectedresource) | body |  | Information about the protected resource that is associated with the created Malware Protection plan. Presently, `S3Bucket` is the only supported protected resource. |
| `Actions` | [MalwareProtectionPlanActions](shapes-2.md#malwareprotectionplanactions) | body |  | Information about whether the tags will be added to the S3 object after scanning. |
| `CreatedAt` | timestamp | body |  | The timestamp when the Malware Protection plan resource was created. |
| `Status` | [MalwareProtectionPlanStatus](shapes-2.md#malwareprotectionplanstatus) | body |  | Malware Protection plan status. |
| `StatusReasons` | list<[MalwareProtectionPlanStatusReason](shapes-2.md#malwareprotectionplanstatusreason)> | body | length 0..50 | Information about the issue code and message associated to the status of your Malware Protection plan. |
| `Tags` | map<string, string> | body | length 1..200 | Tags added to the Malware Protection plan resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetMalwareScan`

- Retrieves the detailed information for a specific malware scan. Each member account can view the malware scan details for their own account. An administrator can view malware scan details for all accounts in the organization.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `GET /malware-scan/{ScanId}` (success 200)
- CLI: `aws guardduty get-malware-scan`
- boto3: `get_malware_scan` (client `guardduty`)
- IAM actions: `guardduty:GetMalwareScan`

Request (`GetMalwareScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ScanId` | string | uri | yes |  | A unique identifier that gets generated when you invoke the API without any error. Each malware scan has a corresponding scan ID. Using this scan ID, you can monitor the status of your malware scan. |

Response (`GetMalwareScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScanId` | string | body | length 1..200 | A unique identifier associated with the malware scan. Each malware scan has a corresponding scan ID. Using this scan ID, you can monitor the status of your malware scan. |
| `DetectorId` | string | body | length 1..300 | The unique ID of the detector that is associated with the request, if it belongs to an account which is a GuardDuty customer.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AdminDetectorId` | string | body | length 1..300 | The unique detector ID of the administrator account that the request is associated with. If the account is an administrator, the `AdminDetectorId` will be the same as the one used for `DetectorId. If the customer is not a GuardDuty customer, this field will not be present.`.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ResourceArn` | string | body | length 1..200 | Amazon Resource Name (ARN) of the resource on which a malware scan was invoked. |
| `ResourceType` | [MalwareProtectionResourceType](shapes-2.md#malwareprotectionresourcetype) | body |  | The type of resource that was scanned for malware. |
| `ScannedResourcesCount` | integer | body | range 0.. | The total number of resources that were successfully scanned. This is dependent on the resource type. |
| `SkippedResourcesCount` | integer | body | range 0.. | The total number of resources that were skipped during the scan. |
| `FailedResourcesCount` | integer | body | range 0.. | The total number of resources that failed to be scanned. |
| `ScannedResources` | list<[ScannedResource](shapes-4.md#scannedresource)> | body |  | A list of resources along with their metadata that were scanned as part of the malware scan operation. |
| `ScanConfiguration` | [ScanConfiguration](shapes-4.md#scanconfiguration) | body |  | Information about the scan configuration used for the malware scan. |
| `ScanCategory` | [ScanCategory](shapes-3.md#scancategory) | body |  | The category of the malware scan, indicating the type of scan performed. |
| `ScanStatus` | [MalwareProtectionScanStatus](shapes-2.md#malwareprotectionscanstatus) | body |  | A value representing the current status of the malware scan. |
| `ScanStatusReason` | [ScanStatusReason](shapes-4.md#scanstatusreason) | body |  | Represents the reason for the current scan status, if applicable. |
| `ScanType` | [MalwareProtectionScanType](shapes-2.md#malwareprotectionscantype) | body |  | A value representing the initiator of the scan. |
| `ScanStartedAt` | timestamp | body |  | The timestamp representing when the malware scan was started. |
| `ScanCompletedAt` | timestamp | body |  | The timestamp representing when the malware scan was completed. |
| `ScanResultDetails` | [GetMalwareScanResultDetails](shapes-4.md#getmalwarescanresultdetails) | body |  | Detailed information about the results of the malware scan, if the scan completed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `GetMalwareScanSettings`

- Returns the details of the malware scan settings.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `GET /detector/{DetectorId}/malware-scan-settings` (success 200)
- CLI: `aws guardduty get-malware-scan-settings`
- boto3: `get_malware_scan_settings` (client `guardduty`)
- IAM actions: `guardduty:GetMalwareScanSettings`

Request (`GetMalwareScanSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with this scan.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |

Response (`GetMalwareScanSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScanResourceCriteria` | [ScanResourceCriteria](shapes-3.md#scanresourcecriteria) | body |  | Represents the criteria to be used in the filter for scanning resources. |
| `EbsSnapshotPreservation` | [EbsSnapshotPreservation](shapes-1.md#ebssnapshotpreservation) | body |  | An enum value representing possible snapshot preservation settings. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetMasterAccount`

- Deprecated: This operation is deprecated, use GetAdministratorAccount instead
- Provides the details for the GuardDuty administrator account associated with the current GuardDuty member account.
- HTTP: `GET /detector/{DetectorId}/master` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_master_account` (client `guardduty`)
- IAM actions: `guardduty:GetMasterAccount`

Request (`GetMasterAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |

Response (`GetMasterAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Master` | [Master](shapes-2.md#master) | body |  | The administrator account details. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetMemberDetectors`

- Describes which data sources are enabled for the member account's detector.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/member/detector/get` (success 200)
- CLI: `aws guardduty get-member-detectors`
- boto3: `get_member_detectors` (client `guardduty`)
- IAM actions: `guardduty:GetMemberDetectors`

Request (`GetMemberDetectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detector ID for the administrator account.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of member account IDs. |

Response (`GetMemberDetectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MemberDataSourceConfigurations` | list<[MemberDataSourceConfiguration](shapes-3.md#memberdatasourceconfiguration)> | body | length 1..50 | An object that describes which data sources are enabled for a member account. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of member account IDs that were unable to be processed along with an explanation for why they were not processed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetMembers`

- Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account IDs.
- HTTP: `POST /detector/{DetectorId}/member/get` (success 200)
- CLI: `aws guardduty get-members`
- boto3: `get_members` (client `guardduty`)
- IAM actions: `guardduty:GetMembers`

Request (`GetMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account whose members you want to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the GuardDuty member accounts that you want to describe. |

Response (`GetMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Members` | list<[Member](shapes-2.md#member)> | body | length 0..50 | A list of members. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetOrganizationStatistics`

- Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated GuardDuty administrator of an organization can run this API.<br>When you create a new organization, it might take up to 24 hours to generate the statistics for the entire organization.
- HTTP: `GET /organization/statistics` (success 200)
- CLI: `aws guardduty get-organization-statistics`
- boto3: `get_organization_statistics` (client `guardduty`)
- IAM actions: `guardduty:GetOrganizationStatistics`

Request: none

Response (`GetOrganizationStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrganizationDetails` | [OrganizationDetails](shapes-3.md#organizationdetails) | body |  | Information about the statistics report for your organization. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetRemainingFreeTrialDays`

- Provides the number of days left for each data source used in the free trial period.
- HTTP: `POST /detector/{DetectorId}/freeTrial/daysRemaining` (success 200)
- CLI: `aws guardduty get-remaining-free-trial-days`
- boto3: `get_remaining_free_trial_days` (client `guardduty`)
- IAM actions: `guardduty:GetRemainingFreeTrialDays`

Request (`GetRemainingFreeTrialDaysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty member account.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account identifiers of the GuardDuty member account. |

Response (`GetRemainingFreeTrialDaysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Accounts` | list<[AccountFreeTrialInfo](shapes-2.md#accountfreetrialinfo)> | body |  | The member accounts which were included in a request and were processed successfully. |
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | The member account that was included in a request but for which the request could not be processed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetThreatEntitySet`

- Retrieves the threat entity set associated with the specified `threatEntitySetId`.
- HTTP: `GET /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}` (success 200)
- CLI: `aws guardduty get-threat-entity-set`
- boto3: `get_threat_entity_set` (client `guardduty`)
- IAM actions: `guardduty:GetThreatEntitySet`

Request (`GetThreatEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the threat entity set resource.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatEntitySetId` | string | uri | yes |  | The unique ID that helps GuardDuty identify the threat entity set. |

Response (`GetThreatEntitySetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..300 | The name of the threat entity set associated with the specified `threatEntitySetId`. |
| `Format` | [ThreatEntitySetFormat](shapes-4.md#threatentitysetformat) | body | length 1..300 | The format of the file that contains the threat entity set. |
| `Location` | string | body | length 1..300 | The URI of the file that contains the threat entity set. |
| `ExpectedBucketOwner` | string | body | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Status` | [ThreatEntitySetStatus](shapes-4.md#threatentitysetstatus) | body | length 1..300 | The status of the associated threat entity set. |
| `Tags` | map<string, string> | body | length 1..200 | The tags associated with the threat entity set resource. |
| `CreatedAt` | timestamp | body |  | The timestamp when the associated threat entity set was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the associated threat entity set was updated. |
| `ErrorDetails` | string | body |  | The error details when the status is shown as `ERROR`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetThreatIntelSet`

- Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.
- HTTP: `GET /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}` (success 200)
- CLI: `aws guardduty get-threat-intel-set`
- boto3: `get_threat_intel_set` (client `guardduty`)
- IAM actions: `guardduty:GetThreatIntelSet`

Request (`GetThreatIntelSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the threatIntelSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatIntelSetId` | string | uri | yes |  | The unique ID of the threatIntelSet that you want to get. |

Response (`GetThreatIntelSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..300 | A user-friendly ThreatIntelSet name displayed in all findings that are generated by activity that involves IP addresses included in this ThreatIntelSet. |
| `Format` | [ThreatIntelSetFormat](shapes-4.md#threatintelsetformat) | body | length 1..300 | The format of the threatIntelSet. |
| `Location` | string | body | length 1..300 | The URI of the file that contains the ThreatIntelSet. |
| `Status` | [ThreatIntelSetStatus](shapes-4.md#threatintelsetstatus) | body | length 1..300 | The status of threatIntelSet file uploaded. |
| `Tags` | map<string, string> | body | length 1..200 | The tags of the threat list resource. |
| `ExpectedBucketOwner` | string | body | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. This field appears in the response only if it was provided during ThreatIntelSet creation or update. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `AcceptInvitation` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use AcceptAdministratorInvitation instead").
- Deprecated: the operation `DisassociateFromMasterAccount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use DisassociateFromAdministratorAccount instead").
- Deprecated: the operation `GetMasterAccount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use GetAdministratorAccount instead").
- Deprecated: input members of the operation `CreateDetector`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: output members of the operation `DescribeOrganizationConfiguration`: `AutoEnable` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use AutoEnableOrganizationMembers instead"); `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: output members of the operation `GetDetector`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: input members of the operation `GetFindingsStatistics`: `FindingStatisticTypes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, please use GroupBy instead").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/guardduty/2017-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/guardduty/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
