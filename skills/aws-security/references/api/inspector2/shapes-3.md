---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json
---

# Inspector2 data types (inspector2) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `inspector2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json#L21694-L21704 (shape `TagComparison`, lines 21694-21704 of the model file, verbatim):

```json
    "com.amazonaws.inspector2#TagComparison": {
      "type": "enum",
      "members": {
        "EQUALS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "EQUALS"
          }
        }
      }
    },
```

## Options / Props

### AggregationRequest

- Kind: union
- Contains details about an aggregation request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountAggregation` | [AccountAggregation](shapes-1.md#accountaggregation) | no |  | An object that contains details about an aggregation request based on Amazon Web Services account IDs. |
| `amiAggregation` | [AmiAggregation](shapes-2.md#amiaggregation) | no |  | An object that contains details about an aggregation request based on Amazon Machine Images (AMIs). |
| `awsEcrContainerAggregation` | [AwsEcrContainerAggregation](shapes-2.md#awsecrcontaineraggregation) | no |  | An object that contains details about an aggregation request based on Amazon ECR container images. |
| `ec2InstanceAggregation` | [Ec2InstanceAggregation](shapes-2.md#ec2instanceaggregation) | no |  | An object that contains details about an aggregation request based on Amazon EC2 instances. |
| `findingTypeAggregation` | [FindingTypeAggregation](shapes-1.md#findingtypeaggregation) | no |  | An object that contains details about an aggregation request based on finding types. |
| `imageLayerAggregation` | [ImageLayerAggregation](shapes-2.md#imagelayeraggregation) | no |  | An object that contains details about an aggregation request based on container image layers. |
| `packageAggregation` | [PackageAggregation](shapes-2.md#packageaggregation) | no |  | An object that contains details about an aggregation request based on operating system package type. |
| `repositoryAggregation` | [RepositoryAggregation](shapes-3.md#repositoryaggregation) | no |  | An object that contains details about an aggregation request based on Amazon ECR repositories. |
| `titleAggregation` | [TitleAggregation](shapes-3.md#titleaggregation) | no |  | An object that contains details about an aggregation request based on finding title. |
| `lambdaLayerAggregation` | [LambdaLayerAggregation](shapes-2.md#lambdalayeraggregation) | no |  | Returns an object with findings aggregated by Amazon Web Services Lambda layer. |
| `lambdaFunctionAggregation` | [LambdaFunctionAggregation](shapes-2.md#lambdafunctionaggregation) | no |  | Returns an object with findings aggregated by Amazon Web Services Lambda function. |
| `codeRepositoryAggregation` | [CodeRepositoryAggregation](shapes-2.md#coderepositoryaggregation) | no |  | An object that contains details about an aggregation request based on code repositories. |
| `vmInstanceAggregation` | [VmInstanceAggregation](shapes-3.md#vminstanceaggregation) | no |  | An object that contains details about an aggregation request based on virtual machine (VM) instances. |
| `containerImageAggregation` | [ContainerImageAggregation](shapes-2.md#containerimageaggregation) | no |  | An object that contains details about an aggregation request based on container images. |
| `serverlessFunctionAggregation` | [ServerlessFunctionAggregation](shapes-3.md#serverlessfunctionaggregation) | no |  | An object that contains details about an aggregation request based on serverless functions. |

### AggregationResponse

- Kind: union
- A structure that contains details about the results of an aggregation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountAggregation` | [AccountAggregationResponse](shapes-2.md#accountaggregationresponse) | no |  | An object that contains details about an aggregation response based on Amazon Web Services account IDs. |
| `amiAggregation` | [AmiAggregationResponse](shapes-2.md#amiaggregationresponse) | no |  | An object that contains details about an aggregation response based on Amazon Machine Images (AMIs). |
| `awsEcrContainerAggregation` | [AwsEcrContainerAggregationResponse](shapes-2.md#awsecrcontaineraggregationresponse) | no |  | An object that contains details about an aggregation response based on Amazon ECR container images. |
| `ec2InstanceAggregation` | [Ec2InstanceAggregationResponse](shapes-2.md#ec2instanceaggregationresponse) | no |  | An object that contains details about an aggregation response based on Amazon EC2 instances. |
| `findingTypeAggregation` | [FindingTypeAggregationResponse](shapes-2.md#findingtypeaggregationresponse) | no |  | An object that contains details about an aggregation response based on finding types. |
| `imageLayerAggregation` | [ImageLayerAggregationResponse](shapes-2.md#imagelayeraggregationresponse) | no |  | An object that contains details about an aggregation response based on container image layers. |
| `packageAggregation` | [PackageAggregationResponse](shapes-2.md#packageaggregationresponse) | no |  | An object that contains details about an aggregation response based on operating system package type. |
| `repositoryAggregation` | [RepositoryAggregationResponse](shapes-2.md#repositoryaggregationresponse) | no |  | An object that contains details about an aggregation response based on Amazon ECR repositories. |
| `titleAggregation` | [TitleAggregationResponse](shapes-3.md#titleaggregationresponse) | no |  | An object that contains details about an aggregation response based on finding title. |
| `lambdaLayerAggregation` | [LambdaLayerAggregationResponse](shapes-2.md#lambdalayeraggregationresponse) | no |  | An aggregation of findings by Amazon Web Services Lambda layer. |
| `lambdaFunctionAggregation` | [LambdaFunctionAggregationResponse](shapes-2.md#lambdafunctionaggregationresponse) | no |  | An aggregation of findings by Amazon Web Services Lambda function. |
| `codeRepositoryAggregation` | [CodeRepositoryAggregationResponse](shapes-2.md#coderepositoryaggregationresponse) | no |  | An object that contains details about an aggregation response based on code repositories. |
| `vmInstanceAggregation` | [VmInstanceAggregationResponse](shapes-3.md#vminstanceaggregationresponse) | no |  | An object that contains details about an aggregation response based on VM instances. |
| `containerImageAggregation` | [ContainerImageAggregationResponse](shapes-2.md#containerimageaggregationresponse) | no |  | An object that contains details about an aggregation response based on container images. |
| `serverlessFunctionAggregation` | [ServerlessFunctionAggregationResponse](shapes-2.md#serverlessfunctionaggregationresponse) | no |  | An object that contains details about an aggregation response based on serverless functions. |

### CisScanConfiguration

- Kind: structure
- The CIS scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The CIS scan configuration's scan configuration ARN. |
| `ownerId` | string | no | pattern `^\d{12}\|o-[a-z0-9]{10,32}$` | The CIS scan configuration's owner ID. |
| `scanName` | string | no | length 1..128 | The name of the CIS scan configuration. |
| `securityLevel` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | no |  | The CIS scan configuration's security level. |
| `schedule` | [Schedule](shapes-3.md#schedule) | no |  | The CIS scan configuration's schedule. |
| `targets` | [CisTargets](shapes-1.md#cistargets) | no |  | The CIS scan configuration's targets. |
| `tags` | map<string, string> | no |  | The CIS scan configuration's tags. |

### CisScanResultsAggregatedByTargetResourceFilterCriteria

- Kind: structure
- The scan results aggregated by target resource filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's account ID filters. |
| `statusFilters` | list<[CisResultStatusFilter](shapes-1.md#cisresultstatusfilter)> | no | length 1..10 | The criteria's status filter. |
| `checkIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's check ID filters. |
| `targetResourceIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's target resource ID filters. |
| `targetResourceTagFilters` | list<[TagFilter](shapes-3.md#tagfilter)> | no | length 1..10 | The criteria's target resource tag filters. |
| `platformFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's platform filters. |
| `targetStatusFilters` | list<[CisTargetStatusFilter](shapes-1.md#cistargetstatusfilter)> | no | length 1..10 | The criteria's target status filters. |
| `targetStatusReasonFilters` | list<[CisTargetStatusReasonFilter](shapes-1.md#cistargetstatusreasonfilter)> | no | length 1..10 | The criteria's target status reason filters. |
| `failedChecksFilters` | list<[CisNumberFilter](shapes-1.md#cisnumberfilter)> | no | length 1..10 | The criteria's failed checks filters. |

### CodeSnippetResult

- Kind: structure
- Contains information on a code snippet retrieved by Amazon Inspector from a code vulnerability finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | string | no | length 1..100; pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:finding/[a-f0-9]{32}$` | The ARN of a finding that the code snippet is associated with. |
| `startLine` | integer | no |  | The line number of the first line of a code snippet. |
| `endLine` | integer | no |  | The line number of the last line of a code snippet. |
| `codeSnippet` | list<[CodeLine](shapes-1.md#codeline)> | no | length 1..20 | Contains information on the retrieved code snippet. |
| `suggestedFixes` | list<[SuggestedFix](shapes-3.md#suggestedfix)> | no | length 1..5 | Details of a suggested code fix. |

### CoveredResource

- Kind: structure
- An object that contains details about a resource covered by Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes |  | The type of the covered resource. Valid values:<br>- Amazon Web Services – `AWS_EC2_INSTANCE`, `AWS_LAMBDA_FUNCTION`, `AWS_ECR_CONTAINER_IMAGE`, `AWS_ECR_REPOSITORY`, `MACHINE_IMAGE`, `CODE_REPOSITORY`, or `AWS_ACCOUNT`.<br>- Microsoft Azure – `Microsoft.Compute/virtualMachines`, `Microsoft.ContainerRegistry/registries`, `Microsoft.ContainerRegistry/registry/containerRepository`, `Microsoft.ContainerRegistry/registry/containerImage`, or `Microsoft.Web/sites`.<br>- Google Cloud Platform (GCP) – `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, `artifactregistry.googleapis.com/Repository`, or `artifactregistry.googleapis.com/DockerImage`. |
| `resourceId` | string | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the covered resource. |
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the covered resource. |
| `scanType` | string | yes |  | The Amazon Inspector scan type covering the resource. |
| `scanStatus` | [ScanStatus](shapes-2.md#scanstatus) | no |  | The status of the scan covering the resource. |
| `resourceMetadata` | [ResourceScanMetadata](shapes-3.md#resourcescanmetadata) | no |  | An object that contains details about the metadata. |
| `lastScannedAt` | timestamp | no |  | The date and time the resource was last checked for vulnerabilities. |
| `scanMode` | string | no |  | The scan method that is applied to the instance. |
| `provider` | string | no |  | The cloud provider of the covered resource. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |
| `providerAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud provider account ID of the covered resource. The value format depends on the cloud provider:<br>- An Amazon Web Services account ID.<br>- An Azure subscription ID.<br>- A Google Cloud Platform (GCP) project ID, such as `my-project`. |
| `providerOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud provider organization ID of the covered resource. The value format depends on the cloud provider:<br>- An Amazon Web Services Organizations organization ID.<br>- An Azure tenant ID.<br>- A numeric Google Cloud Platform (GCP) organization ID. |
| `providerRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud provider region of the covered resource. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `providerPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud provider partition of the covered resource. |

### DailySchedule

- Kind: structure
- A daily schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | [Time](shapes-3.md#time) | yes |  | The schedule start time. |

### Ec2ConfigurationState

- Kind: structure
- Details about the state of the EC2 scan configuration for your environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanModeState` | [Ec2ScanModeState](shapes-1.md#ec2scanmodestate) | no |  | An object that contains details about the state of the Amazon EC2 scan mode. |
| `vmScannerState` | [VMScannerState](shapes-3.md#vmscannerstate) | no |  | An object that contains details about the state of the Amazon Inspector VM scanner. |

### Filter

- Kind: structure
- Details about a filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..128 | The Amazon Resource Number (ARN) associated with this filter. |
| `ownerId` | string | yes | length 12..34; pattern `(^\d{12}$)\|(^o-[a-z0-9]{10,32}$)` | The Amazon Web Services account ID of the account that created the filter. |
| `name` | string | yes | length 1..128 | The name of the filter. |
| `criteria` | [FilterCriteria](shapes-3.md#filtercriteria) | yes |  | Details on the filter criteria associated with this filter. |
| `action` | string | yes |  | The action that is to be applied to the findings that match the filter. |
| `createdAt` | timestamp | yes |  | The date and time this filter was created at. |
| `updatedAt` | timestamp | yes |  | The date and time the filter was last updated at. |
| `description` | string | no | length 1..512 | A description of the filter. |
| `reason` | string | no | length 1..512 | The reason for the filter. |
| `tags` | map<string, string> | no |  | The tags attached to the filter. |

### FilterCriteria

- Kind: structure
- Details on the criteria used to define the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the finding ARNs used to filter findings. |
| `awsAccountId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon Web Services account IDs used to filter findings. |
| `findingType` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the finding types used to filter findings. |
| `severity` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the severity used to filter findings. |
| `firstObservedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Details on the date and time a finding was first seen used to filter findings. |
| `lastObservedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Details on the date and time a finding was last seen used to filter findings. |
| `updatedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Details on the date and time a finding was last updated at used to filter findings. |
| `findingStatus` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the finding status types used to filter findings. |
| `title` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the finding title used to filter findings. |
| `inspectorScore` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | The Amazon Inspector score to filter on. |
| `resourceType` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the resource types used to filter findings. For Google Cloud Platform (GCP) resources, the resource type is `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, or `artifactregistry.googleapis.com/DockerImage`. |
| `resourceId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the resource IDs used to filter findings. |
| `resourceTags` | list<[MapFilter](shapes-2.md#mapfilter)> | no | length 1..10 | Details on the resource tags used to filter findings. |
| `ec2InstanceImageId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon EC2 instance image IDs used to filter findings. |
| `ec2InstanceVpcId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon EC2 instance VPC IDs used to filter findings. |
| `ec2InstanceSubnetId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon EC2 instance subnet IDs used to filter findings. |
| `ecrImagePushedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Details on the Amazon ECR image push date and time used to filter findings. |
| `ecrImageArchitecture` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon ECR image architecture types used to filter findings. |
| `ecrImageRegistry` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the Amazon ECR registry used to filter findings. |
| `ecrImageRepositoryName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the name of the Amazon ECR repository used to filter findings. |
| `ecrImageTags` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The tags attached to the Amazon ECR container image. |
| `ecrImageHash` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the Amazon ECR image hashes used to filter findings. |
| `ecrImageLastInUseAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Filter criteria indicating when an Amazon ECR image was last used in an Amazon ECS cluster task or Amazon EKS cluster pod. |
| `ecrImageInUseCount` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | Filter criteria indicating when details for an Amazon ECR image include when an Amazon ECR image is in use. |
| `portRange` | list<[PortRangeFilter](shapes-2.md#portrangefilter)> | no | length 1..10 | Details on the port ranges used to filter findings. |
| `networkProtocol` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on network protocol used to filter findings. |
| `componentId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the component IDs used to filter findings. |
| `componentType` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details of the component types used to filter findings. |
| `vulnerabilityId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the vulnerability ID used to filter findings. |
| `vulnerabilitySource` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the vulnerability type used to filter findings. |
| `vendorSeverity` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the vendor severity used to filter findings. |
| `vulnerablePackages` | list<[PackageFilter](shapes-3.md#packagefilter)> | no | length 1..10 | Details on the vulnerable packages used to filter findings. |
| `relatedVulnerabilities` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on the related vulnerabilities used to filter findings. |
| `fixAvailable` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Details on whether a fix is available through a version update. This value can be `YES`, `NO`, or `PARTIAL`. A `PARTIAL` fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions. |
| `lambdaFunctionName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda functions by the name of the function. |
| `lambdaFunctionLayers` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda functions by the function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). A Lambda function can have up to five layers. |
| `lambdaFunctionRuntime` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda functions by the runtime environment for the Lambda function. |
| `lambdaFunctionLastModifiedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda functions by the date and time that a user last updated the configuration, in [ISO 8601 format](https://www.iso.org/iso-8601-date-and-time-format.html) |
| `lambdaFunctionExecutionRoleArn` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda functions by execution role. |
| `exploitAvailable` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filters the list of Amazon Web Services Lambda findings by the availability of exploits. |
| `codeVulnerabilityDetectorName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The name of the detector used to identify a code vulnerability in a Lambda function used to filter findings. |
| `codeVulnerabilityDetectorTags` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The detector type tag associated with the vulnerability used to filter findings. Detector tags group related vulnerabilities by common themes or tactics. For a list of available tags by programming language, see [Java tags](https://docs.aws.amazon.com/codeguru/detector-library/java/tags/), or [Python tags](https://docs.aws.amazon.com/codeguru/detector-library/python/tags/). |
| `codeVulnerabilityFilePath` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The file path to the file in a Lambda function that contains a code vulnerability used to filter findings. |
| `epssScore` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | The EPSS score used to filter findings. |
| `codeRepositoryProjectName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for findings based on the project name in a code repository. |
| `codeRepositoryProviderType` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for findings based on the repository provider type (such as GitHub, GitLab, etc.). |
| `machineImageId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The ID of the Amazon Machine Image (AMI) used to filter findings. |
| `machineImageName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The name of the Amazon Machine Image (AMI) used to filter findings. |
| `machineImageOwnerAccountId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The ID of the Amazon Web Services account that owns the Amazon Machine Image (AMI) used to filter findings. |
| `machineImagePlatform` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The platform of the Amazon Machine Image (AMI) used to filter findings. |
| `cloudProvider` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the cloud provider. |
| `cloudProviderRegion` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the cloud provider region. |
| `cloudProviderAccountId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the cloud provider account ID. |
| `cloudProviderOrgId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the cloud provider organization ID. |
| `cloudVmImageReference` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the image reference of a VM instance. |
| `cloudVmNetworkId` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the network ID of a VM instance. |
| `cloudVmSubnetIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the subnet IDs of a VM instance. |
| `cloudImageRepositoryName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the repository name of a container image. |
| `cloudImageRegistry` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the registry of a container image. |
| `cloudImageDigest` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the digest of a container image. |
| `cloudImageTags` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the tags of a container image. |
| `cloudImagePushedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Filter criteria for when a container image was pushed. |
| `cloudImageArchitecture` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the architecture of a container image. |
| `cloudImageLastInUseAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Filter criteria for the last time a container image was in use. |
| `cloudImageInUseCount` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | Filter criteria for the in-use count of a container image. |
| `cloudServerlessFunctionName` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the name of a serverless function. |
| `cloudServerlessFunctionRuntime` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the runtime of a serverless function. |
| `cloudServerlessFunctionLastModifiedAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | Filter criteria for when a serverless function was last modified. |
| `cloudServerlessFunctionExecutionRole` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter criteria for the execution role of a serverless function. |

### Finding

- Kind: structure
- Details about an Amazon Inspector finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | string | yes | length 1..100; pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:finding/[a-f0-9]{32}$` | The Amazon Resource Number (ARN) of the finding. |
| `awsAccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the finding. |
| `type` | string | yes |  | The type of the finding. The `type` value determines the valid values for `resource` in your request. For more information, see [Finding types](https://docs.aws.amazon.com/inspector/latest/user/findings-types.html) in the Amazon Inspector user guide. |
| `description` | string | yes | length 1..1024 | The description of the finding. |
| `title` | string | no | length 1..1024 | The title of the finding. |
| `remediation` | [Remediation](shapes-2.md#remediation) | yes |  | An object that contains the details about how to remediate a finding. |
| `severity` | string | yes |  | The severity of the finding. `UNTRIAGED` applies to `PACKAGE_VULNERABILITY` type findings that the vendor has not assigned a severity yet. For more information, see [Severity levels for findings](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html) in the Amazon Inspector user guide. |
| `firstObservedAt` | timestamp | yes |  | The date and time that the finding was first observed. |
| `lastObservedAt` | timestamp | yes |  | The date and time the finding was last observed. This timestamp for this field remains unchanged until a finding is updated. |
| `updatedAt` | timestamp | no |  | The date and time the finding was last updated at. |
| `status` | string | yes |  | The status of the finding. |
| `resources` | list<[Resource](shapes-3.md#resource)> | yes | length 1..10 | Contains information on the resources involved in a finding. The `resource` value determines the valid values for `type` in your request. For more information, see [Finding types](https://docs.aws.amazon.com/inspector/latest/user/findings-types.html) in the Amazon Inspector user guide. |
| `inspectorScore` | double | no |  | The Amazon Inspector score given to the finding. |
| `inspectorScoreDetails` | [InspectorScoreDetails](shapes-2.md#inspectorscoredetails) | no |  | An object that contains details of the Amazon Inspector score. |
| `networkReachabilityDetails` | [NetworkReachabilityDetails](shapes-2.md#networkreachabilitydetails) | no |  | An object that contains the details of a network reachability finding. |
| `packageVulnerabilityDetails` | [PackageVulnerabilityDetails](shapes-3.md#packagevulnerabilitydetails) | no |  | An object that contains the details of a package vulnerability finding. |
| `fixAvailable` | string | no |  | Details on whether a fix is available through a version update. This value can be `YES`, `NO`, or `PARTIAL`. A `PARTIAL` fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions. |
| `exploitAvailable` | string | no |  | If a finding discovered in your environment has an exploit available. |
| `exploitabilityDetails` | [ExploitabilityDetails](shapes-1.md#exploitabilitydetails) | no |  | The details of an exploit available for a finding discovered in your environment. |
| `codeVulnerabilityDetails` | [CodeVulnerabilityDetails](shapes-1.md#codevulnerabilitydetails) | no |  | Details about the code vulnerability identified in a Lambda function used to filter findings. |
| `epss` | [EpssDetails](shapes-1.md#epssdetails) | no |  | The finding's EPSS score. |

### ListCisScanConfigurationsFilterCriteria

- Kind: structure
- A list of CIS scan configurations filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanNameFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scan name filters. |
| `targetResourceTagFilters` | list<[TagFilter](shapes-3.md#tagfilter)> | no | length 1..10 | The list of target resource tag filters. |
| `scanConfigurationArnFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scan configuration ARN filters. |

### ListCisScansFilterCriteria

- Kind: structure
- A list of CIS scans filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanNameFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scan name filters. |
| `targetResourceTagFilters` | list<[TagFilter](shapes-3.md#tagfilter)> | no | length 1..10 | The list of target resource tag filters. |
| `targetResourceIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of target resource ID filters. |
| `scanStatusFilters` | list<[CisScanStatusFilter](shapes-1.md#cisscanstatusfilter)> | no | length 1..10 | The list of scan status filters. |
| `scanAtFilters` | list<[CisDateFilter](shapes-1.md#cisdatefilter)> | no | length 1..1 | The list of scan at filters. |
| `scanConfigurationArnFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scan configuration ARN filters. |
| `scanArnFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scan ARN filters. |
| `scheduledByFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of scheduled by filters. |
| `failedChecksFilters` | list<[CisNumberFilter](shapes-1.md#cisnumberfilter)> | no | length 1..10 | The list of failed checks filters. |
| `targetAccountIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The list of target account ID filters. |

### MonthlySchedule

- Kind: structure
- A monthly schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | [Time](shapes-3.md#time) | yes |  | The monthly schedule's start time. |
| `day` | [Day](shapes-1.md#day) | yes |  | The monthly schedule's day. |

### PackageFilter

- Kind: structure
- Contains information on the details of a package filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that contains details on the name of the package to filter on. |
| `version` | [StringFilter](shapes-2.md#stringfilter) | no |  | The package version to filter on. |
| `epoch` | [NumberFilter](shapes-2.md#numberfilter) | no |  | An object that contains details on the package epoch to filter on. |
| `release` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that contains details on the package release to filter on. |
| `architecture` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that contains details on the package architecture type to filter on. |
| `sourceLayerHash` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that contains details on the source layer hash to filter on. |
| `sourceLambdaLayerArn` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that describes the details of a string filter. |
| `filePath` | [StringFilter](shapes-2.md#stringfilter) | no |  | An object that contains details on the package file path to filter on. |
| `runtimeReachability` | [RuntimeReachabilityFilter](shapes-2.md#runtimereachabilityfilter) | no |  | An object that contains details on the runtime reachability status of the package to filter on. For more information, see [Understanding runtime reachability](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html) in the Amazon Inspector user guide. |
| `runtimeReachabilityReason` | [RuntimeReachabilityReasonFilter](shapes-2.md#runtimereachabilityreasonfilter) | no |  | An object that contains details on the runtime reachability reason of the package to filter on. For more information, see [Understanding runtime reachability](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html) in the Amazon Inspector user guide. |
| `purlQualifier` | [PurlQualifierFilter](shapes-2.md#purlqualifierfilter) | no |  | An object that contains details on the package URL (purl) qualifier to filter on. |

### PackageVulnerabilityDetails

- Kind: structure
- Information about a package vulnerability finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vulnerabilityId` | string | yes | length 1..128 | The ID given to this vulnerability. |
| `vulnerablePackages` | list<[VulnerablePackage](shapes-3.md#vulnerablepackage)> | no |  | The packages impacted by this vulnerability. |
| `source` | string | yes | length 1.. | The source of the vulnerability information. |
| `cvss` | list<[CvssScore](shapes-1.md#cvssscore)> | no |  | An object that contains details about the CVSS score of a finding. |
| `relatedVulnerabilities` | list<string> | no |  | One or more vulnerabilities related to the one identified in this finding. |
| `sourceUrl` | string | no | length 1.. | A URL to the source of the vulnerability information. |
| `vendorSeverity` | string | no | length 1.. | The severity the vendor has given to this vulnerability type. |
| `vendorCreatedAt` | timestamp | no |  | The date and time that this vulnerability was first added to the vendor's database. |
| `vendorUpdatedAt` | timestamp | no |  | The date and time the vendor last updated this vulnerability in their database. |
| `referenceUrls` | list<string> | no |  | One or more URLs that contain details about this vulnerability type. |

### RepositoryAggregation

- Kind: structure
- The details that define an aggregation based on repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositories` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The names of repositories to aggregate findings on. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### Resource

- Kind: structure
- Details about the resource involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of resource. |
| `id` | string | yes | length 1.. | The ID of the resource. |
| `partition` | string | no | length 1.. | The partition of the resource. |
| `region` | string | no | length 1.. | The Amazon Web Services Region the impacted resource is located in. |
| `tags` | map<string, string> | no |  | The tags attached to the resource. |
| `details` | [ResourceDetails](shapes-3.md#resourcedetails) | no |  | An object that contains details about the resource involved in a finding. |
| `provider` | string | no |  | The cloud provider of the resource. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |
| `providerAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud provider account ID of the resource. The value format depends on the cloud provider:<br>- An Amazon Web Services account ID.<br>- An Azure subscription ID.<br>- A Google Cloud Platform (GCP) project ID, such as `my-project`. |
| `providerOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud provider organization ID of the resource. The value format depends on the cloud provider:<br>- An Amazon Web Services Organizations organization ID.<br>- An Azure tenant ID.<br>- A numeric Google Cloud Platform (GCP) organization ID. |

### ResourceDetails

- Kind: structure
- Contains details about the resource involved in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsEc2Instance` | [AwsEc2InstanceDetails](shapes-1.md#awsec2instancedetails) | no |  | An object that contains details about the Amazon EC2 instance involved in the finding. |
| `awsEcrContainerImage` | [AwsEcrContainerImageDetails](shapes-1.md#awsecrcontainerimagedetails) | no |  | An object that contains details about the Amazon ECR container image involved in the finding. |
| `awsLambdaFunction` | [AwsLambdaFunctionDetails](shapes-2.md#awslambdafunctiondetails) | no |  | A summary of the information about an Amazon Web Services Lambda function affected by a finding. |
| `codeRepository` | [CodeRepositoryDetails](shapes-1.md#coderepositorydetails) | no |  | Contains details about a code repository resource associated with a finding. |
| `machineImage` | [MachineImageDetails](shapes-2.md#machineimagedetails) | no |  | An object that contains details about the Amazon Machine Image (AMI) involved in the finding. |
| `vm` | [Vm](shapes-3.md#vm) | no |  | An object that contains details about a VM instance involved in the finding. |
| `image` | [Image](shapes-2.md#image) | no |  | An object that contains details about a container image involved in the finding. |
| `serverlessFunction` | [ServerlessFunction](shapes-2.md#serverlessfunction) | no |  | An object that contains details about a serverless function involved in the finding. |

### ResourceScanMetadata

- Kind: structure
- An object that contains details about the metadata for an Amazon ECR resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrRepository` | [EcrRepositoryMetadata](shapes-1.md#ecrrepositorymetadata) | no |  | An object that contains details about the repository an Amazon ECR image resides in. |
| `ecrImage` | [EcrContainerImageMetadata](shapes-1.md#ecrcontainerimagemetadata) | no |  | An object that contains details about the container metadata for an Amazon ECR image. |
| `ec2` | [Ec2Metadata](shapes-1.md#ec2metadata) | no |  | An object that contains metadata details for an Amazon EC2 instance. |
| `lambdaFunction` | [LambdaFunctionMetadata](shapes-2.md#lambdafunctionmetadata) | no |  | An object that contains metadata details for an Amazon Web Services Lambda function. |
| `codeRepository` | [CodeRepositoryMetadata](shapes-2.md#coderepositorymetadata) | no |  | Contains metadata about scan coverage for a code repository resource. |
| `vmInstance` | [VmInstanceMetadata](shapes-3.md#vminstancemetadata) | no |  | The VM instance metadata associated with a covered resource. |
| `containerImage` | [ContainerImageMetadata](shapes-1.md#containerimagemetadata) | no |  | The container image metadata associated with a covered resource. |
| `containerRepository` | [ContainerRepositoryMetadata](shapes-1.md#containerrepositorymetadata) | no |  | The container repository metadata associated with a covered resource. |
| `containerRegistry` | [ContainerRegistryMetadata](shapes-1.md#containerregistrymetadata) | no |  | The container registry metadata associated with a covered resource. |
| `serverlessFunction` | [ServerlessFunctionMetadata](shapes-2.md#serverlessfunctionmetadata) | no |  | The serverless function metadata associated with a covered resource. |
| `machineImage` | [MachineImageMetadata](shapes-2.md#machineimagemetadata) | no |  | The machine image metadata associated with a covered resource. |

### Schedule

- Kind: union
- A schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oneTime` | [OneTimeSchedule](shapes-2.md#onetimeschedule) | no |  | The schedule's one time. |
| `daily` | [DailySchedule](shapes-3.md#dailyschedule) | no |  | The schedule's daily. |
| `weekly` | [WeeklySchedule](shapes-3.md#weeklyschedule) | no |  | The schedule's weekly. |
| `monthly` | [MonthlySchedule](shapes-3.md#monthlyschedule) | no |  | The schedule's monthly. |

### ServerlessFunctionAggregation

- Kind: structure
- An aggregation of information about serverless functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs to aggregate findings for. |
| `functionNames` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The function names to aggregate findings for. |
| `runtimes` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The runtimes to aggregate findings for. |
| `functionTags` | list<[MapFilter](shapes-2.md#mapfilter)> | no | length 1..10 | The function tags to aggregate findings for. |
| `cloudProviders` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud providers to aggregate findings for. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudPartitions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud partitions to aggregate findings for. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud regions to aggregate findings for. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud organization IDs to aggregate findings for. |
| `cloudAccountIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud account IDs to aggregate findings for. |
| `sortOrder` | string | no |  | The order to sort results by. Valid values are `ASC` and `DESC`. |
| `sortBy` | string | no |  | The value to sort results by. Specify a field name from the aggregation response, such as `CRITICAL`, `HIGH`, or `ALL`. |

### SuccessfulAssociationResult

- Kind: structure
- Details about a successful association or disassociation between a code repository and a scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration that was successfully associated or disassociated. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | no |  |  |

### SuggestedFix

- Kind: structure
- A suggested fix for a vulnerability in your Lambda function code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..1000 | The fix's description. |
| `code` | string | no | length 1..2500 | The fix's code. |

### TagComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### TagFilter

- Kind: structure
- The tag filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [TagComparison](shapes-3.md#tagcomparison) | yes |  | The tag filter comparison value. |
| `key` | string | yes | length 1.. | The tag filter key. |
| `value` | string | yes | length 1.. | The tag filter value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### Time

- Kind: structure
- The time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeOfDay` | string | yes | pattern `^([0-1]?[0-9]\|2[0-3]):[0-5][0-9]$` | The time of day in 24-hour format (00:00). |
| `timezone` | string | yes | length 1..50 | The timezone. |

### TitleAggregation

- Kind: structure
- The details that define an aggregation based on finding title.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `titles` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The finding titles to aggregate on. |
| `vulnerabilityIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The vulnerability IDs of the findings. |
| `resourceType` | string | no |  | The resource type to aggregate on. For Google Cloud Platform (GCP) resources, the resource type is `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, or `artifactregistry.googleapis.com/DockerImage`. |
| `findingType` | string | no |  | The type of finding to aggregate on. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### TitleAggregationResponse

- Kind: structure
- A response that contains details on the results of a finding aggregation by title.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 1.. | The title that the findings were aggregated on. |
| `vulnerabilityId` | string | no |  | The vulnerability ID of the finding. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account associated with the findings. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that represent the count of matched findings per severity. |

### UpdateCisTargets

- Kind: structure
- Updates CIS targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length 1..10000 | The target account ids. |
| `targetResourceTags` | map<string, list<string>> | no | length 1..5 | The target resource tags. |

### UpdateConfigurationInheritance

- Kind: structure
- The per-scan-type inheritance reset settings for the `UpdateConfiguration` operation. Each member is independently optional. Including a member in this structure resets that scan type's configuration to inherit from the delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2Configuration` | string | no |  | The inheritance mode for Amazon EC2 scan configuration. Set to `INHERIT_FROM_ADMIN` to reset the member account's Amazon EC2 scan configuration to inherit from the delegated administrator. If omitted, the member account's existing Amazon EC2 scan configuration is not changed. |
| `ecrConfiguration` | string | no |  | The inheritance mode for Amazon ECR scan configuration. Set to `INHERIT_FROM_ADMIN` to reset the member account's Amazon ECR scan configuration to inherit from the delegated administrator. If omitted, the member account's existing Amazon ECR scan configuration is not changed. |
| `amiConfiguration` | string | no |  |  |

### UpdateGitHubEnterpriseServerAppInstallationDetail

- Kind: structure
- Contains the details required to complete the GitHub App installation for a GitHub Enterprise Server integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes | length 1..1024; sensitive | The authorization code received from GitHub Enterprise Server. |
| `installationId` | string | yes | length 1..1024 | The installation ID of the GitHub App associated with the integration. |
| `stateToken` | string | no | length 1..1024; pattern `^[A-Za-z0-9_-]+$`; sensitive | The PKCE state token used to validate the authorization request. |

### UpdateGitHubEnterpriseServerIntegrationDetail

- Kind: union
- Contains the details required to update an integration with a GitHub Enterprise Server instance. Provide one of the following, depending on the step of the setup flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appInstallation` | [UpdateGitHubEnterpriseServerAppInstallationDetail](shapes-3.md#updategithubenterpriseserverappinstallationdetail) | no |  | Details for completing the GitHub App installation step of the GitHub Enterprise Server integration. |
| `appRegistration` | [GitHubEnterpriseServerAppRegistrationDetail](shapes-2.md#githubenterpriseserverappregistrationdetail) | no |  | Details for completing the GitHub App manifest registration step of the GitHub Enterprise Server integration. |

### UpdateGitHubIntegrationDetail

- Kind: structure
- Contains details required to update an integration with GitHub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes | length 1..1024; sensitive | The authorization code received from GitHub to update the integration. |
| `installationId` | string | yes | length 1..1024 | The installation ID of the GitHub App associated with the integration. |
| `stateToken` | string | no | length 1..1024; pattern `^[A-Za-z0-9_-]+$`; sensitive | The PKCE state token used to validate the authorization request. |

### UpdateGitLabSelfManagedIntegrationDetail

- Kind: structure
- Contains details required to update an integration with a self-managed GitLab instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authCode` | string | yes | length 1..1024; sensitive | The authorization code received from the self-managed GitLab instance to update the integration. |
| `stateToken` | string | no | length 1..1024; pattern `^[A-Za-z0-9_-]+$`; sensitive | The PKCE state token used to validate the authorization request. |

### UpdateIntegrationDetails

- Kind: union
- Contains details required to update a code security integration with a specific repository provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gitlabSelfManaged` | [UpdateGitLabSelfManagedIntegrationDetail](shapes-3.md#updategitlabselfmanagedintegrationdetail) | no |  | Details specific to updating an integration with a self-managed GitLab instance. |
| `github` | [UpdateGitHubIntegrationDetail](shapes-3.md#updategithubintegrationdetail) | no |  | Details specific to updating an integration with GitHub. |
| `githubEnterpriseServer` | [UpdateGitHubEnterpriseServerIntegrationDetail](shapes-3.md#updategithubenterpriseserverintegrationdetail) | no |  | Details specific to updating an integration with a GitHub Enterprise Server instance. |

### Usage

- Kind: structure
- Contains usage information about the cost of Amazon Inspector operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of scan. Valid values:<br>- Amazon Web Services – `EC2_INSTANCE_HOURS`, `EC2_AGENTLESS_INSTANCE_HOURS`, `EC2_AMI_HOURS`, `EC2_AMI_ONE_SHOT_SCAN`, `ECR_INITIAL_SCAN`, `ECR_RESCAN`, `LAMBDA_FUNCTION_HOURS`, `LAMBDA_FUNCTION_CODE_HOURS`, `CODE_REPOSITORY_SAST`, `CODE_REPOSITORY_IAC`, or `CODE_REPOSITORY_SCA`.<br>- Microsoft Azure – `AZURE_VM_AGENT_BASED_INSTANCE_HOURS`, `AZURE_CONTAINER_IMAGE_INITIAL_SCAN`, `AZURE_CONTAINER_IMAGE_RESCAN`, or `AZURE_SERVERLESS_FUNCTION_HOURS`.<br>- Google Cloud Platform (GCP) – `GCP_VM_AGENT_BASED_INSTANCE_HOURS`, `GCP_CONTAINER_IMAGE_INITIAL_SCAN`, `GCP_CONTAINER_IMAGE_RESCAN`, or `GCP_CLOUD_RUN_HOURS` (Cloud Run functions). |
| `total` | double | no | range 0..; model default `0` | The total of usage. |
| `estimatedMonthlyCost` | double | no | range 0..; model default `0` | The estimated monthly cost of Amazon Inspector. |
| `currency` | string | no |  | The currency type used when calculating usage data. |
| `cloudProvider` | string | no |  | The cloud provider associated with the usage information. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |

### UsageTotal

- Kind: structure
- The total of usage for an account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | pattern `[0-9]{12}` | The account ID of the account that usage data was retrieved for. |
| `usage` | list<[Usage](shapes-3.md#usage)> | no |  | An object representing the total usage for an account. |

### VMScannerState

- Kind: structure
- The state of the Amazon Inspector VM scanner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activated` | boolean | no |  | Whether the VM scanner is activated. |
| `activatedAt` | timestamp | no |  | The date and time the VM scanner was activated. |
| `status` | string | no |  | The status of the VM scanner. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has failed validation due to missing required fields or having invalid inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | string | yes |  | The reason for the validation failure. |
| `fields` | list<[ValidationExceptionField](shapes-3.md#validationexceptionfield)> | no |  | The fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- An object that describes a validation exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the validation exception. |
| `message` | string | yes |  | The validation exception message. |

### Vm

- Kind: structure
- Contains details about a VM instance involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no | length 1.. | The type of the VM instance. |
| `vmName` | string | no | length 1.. | The name of the VM instance. |
| `vmImageReference` | string | no | length 1.. | The image reference of the VM instance. |
| `ipV4Addresses` | list<string> | no |  | The IPv4 addresses of the VM instance. |
| `ipV6Addresses` | list<string> | no |  | The IPv6 addresses of the VM instance. |
| `networkId` | string | no | length 1.. | The network ID associated with the VM instance. |
| `subnetIds` | list<string> | no | length ..16 | The subnet IDs of the VM instance. |
| `securityGroupIds` | list<string> | no | length ..5 | The security group IDs associated with the VM instance. |
| `launchedAt` | timestamp | no |  | The date and time the VM instance was launched. |
| `platform` | string | no | length 1..1024 | The platform of the VM instance. |
| `executionRole` | string | no | length 1.. | The execution role of the VM instance. |
| `keyName` | string | no | length 1.. | The key name associated with the VM instance. |

### VmInstanceAggregation

- Kind: structure
- An aggregation of information about VM instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs to aggregate findings for. |
| `operatingSystems` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The operating systems to aggregate findings for. |
| `instanceTags` | list<[MapFilter](shapes-2.md#mapfilter)> | no | length 1..10 | The instance tags to aggregate findings for. |
| `vmImageReferences` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The VM image references to aggregate findings for. |
| `cloudProviders` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud providers to aggregate findings for. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudPartitions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud partitions to aggregate findings for. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud regions to aggregate findings for. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud organization IDs to aggregate findings for. |
| `cloudAccountIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud account IDs to aggregate findings for. |
| `sortOrder` | string | no |  | The order to sort results by. Valid values are `ASC` and `DESC`. |
| `sortBy` | string | no |  | The value to sort results by. Specify a field name from the aggregation response, such as `CRITICAL`, `HIGH`, `ALL`, or `NETWORK_FINDINGS`. |

### VmInstanceAggregationResponse

- Kind: structure
- A response that contains the results of a VM instance aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | length 1.. | The resource ID for the VM instance. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this VM instance aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud account ID for the VM instance aggregation. |
| `cloudPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud infrastructure partition associated with this VM instance aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud Region associated with this VM instance aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud organization ID for the VM instance aggregation. |
| `vmImageReference` | string | no |  | The VM image reference for the VM instance. |
| `operatingSystem` | string | no |  | The operating system of the VM instance. |
| `tags` | map<string, string> | no |  | The tags attached to the VM instance. |
| `accountId` | string | no |  | The account ID associated with the VM instance. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  |  |
| `networkFindings` | long | no |  | The number of network findings for the VM instance. This field applies only to Amazon Web Services resources. |
| `exploitAvailableActiveFindingsCount` | long | no |  | The number of active findings with an exploit available for the VM instance. |
| `fixAvailableActiveFindingsCount` | long | no |  | The number of active findings with a fix available for the VM instance. |

### VmInstanceMetadata

- Kind: structure
- Contains metadata about a virtual machine (VM) instance associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | no |  | The tags associated with the VM instance. |
| `platform` | string | no |  | The platform of the VM instance. |
| `inventoryHash` | string | no | length 0..256 | The inventory hash of the VM instance. |
| `vmImageReference` | string | no | length 1..1024 | The image reference of the VM instance. |

### Vulnerability

- Kind: structure
- Contains details about a specific vulnerability Amazon Inspector can detect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1.. | The ID for the specific vulnerability. |
| `cwes` | list<string> | no | length 0.. | The Common Weakness Enumeration (CWE) associated with the vulnerability. |
| `cisaData` | [CisaData](shapes-1.md#cisadata) | no |  | An object that contains the Cybersecurity and Infrastructure Security Agency (CISA) details for the vulnerability. |
| `source` | string | no |  | The source of the vulnerability information. Possible results are `RHEL`, `AMAZON_CVE`, `DEBIAN` or `NVD`. |
| `description` | string | no |  | A description of the vulnerability. |
| `atigData` | [AtigData](shapes-1.md#atigdata) | no |  | An object that contains information about the Amazon Web Services Threat Intel Group (ATIG) details for the vulnerability. |
| `vendorSeverity` | string | no | length 1..64 | The severity assigned by the vendor. |
| `cvss4` | [Cvss4](shapes-1.md#cvss4) | no |  | An object that contains the Common Vulnerability Scoring System (CVSS) Version 4 details for the vulnerability. |
| `cvss3` | [Cvss3](shapes-1.md#cvss3) | no |  | An object that contains the Common Vulnerability Scoring System (CVSS) Version 3 details for the vulnerability. |
| `relatedVulnerabilities` | list<string> | no | length 0..100 | A list of related vulnerabilities. |
| `cvss2` | [Cvss2](shapes-1.md#cvss2) | no |  | An object that contains the Common Vulnerability Scoring System (CVSS) Version 2 details for the vulnerability. |
| `vendorCreatedAt` | timestamp | no |  | The date and time when the vendor created this vulnerability. |
| `vendorUpdatedAt` | timestamp | no |  | The date and time when the vendor last updated this vulnerability. |
| `sourceUrl` | string | no | length 0.. | A link to the official source material for this vulnerability. |
| `referenceUrls` | list<string> | no | length 0..100 | Links to various resources with more information on this vulnerability. |
| `exploitObserved` | [ExploitObserved](shapes-1.md#exploitobserved) | no |  | An object that contains details on when the exploit was observed. |
| `detectionPlatforms` | list<string> | no | length 0..100 | Platforms that the vulnerability can be detected on. |
| `epss` | [Epss](shapes-1.md#epss) | no |  | An object that contains the Exploit Prediction Scoring System (EPSS) score for a vulnerability. |

### VulnerablePackage

- Kind: structure
- Information on the vulnerable package identified by a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..1024 | The name of the vulnerable package. |
| `version` | string | yes | length 1..1024 | The version of the vulnerable package. |
| `sourceLayerHash` | string | no | length 71..71; pattern `^sha256:[a-z0-9]{64}$` | The source layer hash of the vulnerable package. |
| `epoch` | integer | no | model default `0` | The epoch of the vulnerable package. |
| `release` | string | no | length 1..1024 | The release of the vulnerable package. |
| `arch` | string | no | length 1..64 | The architecture of the vulnerable package. |
| `packageManager` | string | no |  | The package manager of the vulnerable package. |
| `filePath` | string | no | length 1..1024 | The file path of the vulnerable package. |
| `fixedInVersion` | string | no | length 1..1024 | The version of the package that contains the vulnerability fix. |
| `remediation` | string | no | length 1..1024 | The code to run in your environment to update packages with a fix available. |
| `sourceLambdaLayerArn` | string | no | pattern `^arn:[a-zA-Z0-9-]+:lambda:[a-zA-Z0-9-]+:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+$` | The Amazon Resource Number (ARN) of the Amazon Web Services Lambda function affected by a finding. |
| `runtimeReachability` | string | no |  | The runtime reachability status of the vulnerable package. For more information, see [Understanding runtime reachability](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html) in the Amazon Inspector user guide. |
| `runtimeReachabilityReason` | string | no |  | The reason for the runtime reachability status of the vulnerable package. For more information, see [Understanding runtime reachability](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-runtime-reachability.html) in the Amazon Inspector user guide. |
| `purl` | string | no | length 1..2048 | The package URL (purl) of the vulnerable package. |

### WeeklySchedule

- Kind: structure
- A weekly schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | [Time](shapes-3.md#time) | yes |  | The weekly schedule's start time. |
| `days` | list<[Day](shapes-1.md#day)> | yes | length 1..7 | The weekly schedule's days. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
