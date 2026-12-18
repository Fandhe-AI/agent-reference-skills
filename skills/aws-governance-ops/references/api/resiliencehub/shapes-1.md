---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json
---

# AWS Resilience Hub data types (resiliencehub)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resiliencehub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json#L9883-L9893 (shape `SopServiceType`, lines 9883-9893 of the model file, verbatim):

```json
    "com.amazonaws.resiliencehub#SopServiceType": {
      "type": "enum",
      "members": {
        "SSM": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SSM"
          }
        }
      }
    },
```

## Options / Props

### AcceptGroupingRecommendationEntry

- Kind: structure
- Indicates the grouping recommendation you have accepted to include in your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupingRecommendationId` | string | yes | length 1..255 | Indicates the identifier of the grouping recommendation. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |

### Alarm

- Kind: structure
- Indicates the Amazon CloudWatch alarm detected while running an assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Amazon CloudWatch alarm. |
| `source` | string | no | length 1..255 | Indicates the source of the Amazon CloudWatch alarm. That is, it indicates if the alarm was created using Resilience Hub recommendation (`AwsResilienceHub`), or if you had created the alarm in Amazon CloudWatch (`Customer`). |

### AlarmRecommendation

- Kind: structure
- Defines a recommendation for a CloudWatch alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | Identifier of the alarm recommendation. |
| `referenceId` | string | yes | length 1..500 | Reference identifier of the alarm recommendation. |
| `name` | string | yes | length 1..500 | Name of the alarm recommendation. |
| `description` | string | no | length 0..500 | Description of the alarm recommendation. |
| `type` | [AlarmType](shapes-1.md#alarmtype) | yes |  | Type of alarm recommendation. |
| `appComponentName` | string | no | pattern `^\S{1,255}$`; deprecated: An alarm recommendation can be attached to multiple Application Components, hence this property will be replaced by the new property 'appComponentNames'. | Application Component name for the CloudWatch alarm recommendation. This name is saved as the first item in the `appComponentNames` list. |
| `items` | list<[RecommendationItem](shapes-1.md#recommendationitem)> | no |  | List of CloudWatch alarm recommendations. |
| `prerequisite` | string | no | length 1..500 | The prerequisite for the alarm recommendation. |
| `appComponentNames` | list<string> | no |  | List of Application Component names for the CloudWatch alarm recommendation. |
| `recommendationStatus` | [RecommendationStatus](shapes-1.md#recommendationstatus) | no |  | Status of the recommended Amazon CloudWatch alarm. |

### AlarmType

- Kind: enum

| Value | Description |
|---|---|
| `Metric` |  |
| `Composite` |  |
| `Canary` |  |
| `Logs` |  |
| `Event` |  |

### App

- Kind: structure
- Defines an Resilience Hub application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `name` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name for the application. |
| `description` | string | no | length 0..500 | Optional description for an application. |
| `policyArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `creationTime` | timestamp | yes |  | Date and time when the application was created. |
| `status` | [AppStatusType](shapes-1.md#appstatustype) | no |  | Status of the application. |
| `complianceStatus` | [AppComplianceStatusType](shapes-1.md#appcompliancestatustype) | no |  | Current status of compliance for the resiliency policy. |
| `lastAppComplianceEvaluationTime` | timestamp | no |  | Date and time the most recent compliance evaluation. |
| `resiliencyScore` | double | no | model default `0` | Current resiliency score for the application. |
| `lastResiliencyScoreEvaluationTime` | timestamp | no |  | Date and time the most recent resiliency score evaluation. |
| `tags` | map<string, string> | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |
| `assessmentSchedule` | [AppAssessmentScheduleType](shapes-1.md#appassessmentscheduletype) | no |  | Assessment execution schedule with 'Daily' or 'Disabled' values. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | no |  | Defines the roles and credentials that Resilience Hub would use while creating the application, importing its resources, and running an assessment. |
| `eventSubscriptions` | list<[EventSubscription](shapes-1.md#eventsubscription)> | no | length 0..10 | The list of events you would like to subscribe and get notification for. Currently, Resilience Hub supports notifications only for Drift detected and Scheduled assessment failure events. |
| `driftStatus` | [AppDriftStatusType](shapes-1.md#appdriftstatustype) | no |  | Indicates if compliance drifts (deviations) were detected while running an assessment for your application. |
| `lastDriftEvaluationTime` | timestamp | no |  | Indicates the last time that a drift was evaluated. |
| `rtoInSecs` | integer | no |  | Recovery Time Objective (RTO) in seconds. |
| `rpoInSecs` | integer | no |  | Recovery Point Objective (RPO) in seconds. |
| `awsApplicationArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of Resource Groups group that is integrated with an AppRegistry application. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

### AppAssessment

- Kind: structure
- Defines an application assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | no | pattern `^\S{1,50}$` | Version of an application. |
| `invoker` | [AssessmentInvoker](shapes-1.md#assessmentinvoker) | yes |  | The entity that invoked the assessment. |
| `cost` | [Cost](shapes-1.md#cost) | no |  | Cost for the application. |
| `resiliencyScore` | [ResiliencyScore](shapes-1.md#resiliencyscore) | no |  | Current resiliency score for an application. |
| `compliance` | map<[DisruptionType](shapes-1.md#disruptiontype), [DisruptionCompliance](shapes-1.md#disruptioncompliance)> | no |  | Application compliance against the resiliency policy. |
| `complianceStatus` | [ComplianceStatus](shapes-1.md#compliancestatus) | no |  | Current status of the compliance for the resiliency policy. |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | yes |  | Current status of the assessment for the resiliency policy. |
| `startTime` | timestamp | no |  | Starting time for the action. |
| `endTime` | timestamp | no |  | End time for the action. |
| `message` | string | no | length 1..500 | Error or warning message from the assessment execution |
| `assessmentName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the assessment. |
| `assessmentArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `policy` | [ResiliencyPolicy](shapes-1.md#resiliencypolicy) | no |  | Resiliency policy of an application. |
| `tags` | map<string, string> | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |
| `resourceErrorsDetails` | [ResourceErrorsDetails](shapes-1.md#resourceerrorsdetails) | no |  | A resource error object containing a list of errors retrieving an application's resources. |
| `versionName` | string | no | pattern `^\S{1,50}$` | Version name of the published application. |
| `driftStatus` | [DriftStatus](shapes-1.md#driftstatus) | no |  | Indicates if compliance drifts (deviations) were detected while running an assessment for your application. |
| `summary` | [AssessmentSummary](shapes-1.md#assessmentsummary) | no |  | Indicates the AI-generated summary for the Resilience Hub assessment, providing a concise overview that highlights the top risks and recommendations.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |

### AppAssessmentScheduleType

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Daily` |  |

### AppAssessmentSummary

- Kind: structure
- Defines an application assessment summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | no | pattern `^\S{1,50}$` | Version of an application. |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | yes |  | Current status of the assessment for the resiliency policy. |
| `invoker` | [AssessmentInvoker](shapes-1.md#assessmentinvoker) | no |  | Entity that invoked the assessment. |
| `startTime` | timestamp | no |  | Starting time for the action. |
| `endTime` | timestamp | no |  | End time for the action. |
| `message` | string | no | length 1..500 | Message from the assessment run. |
| `assessmentName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the assessment. |
| `assessmentArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `complianceStatus` | [ComplianceStatus](shapes-1.md#compliancestatus) | no |  | Current status of compliance for the resiliency policy. |
| `cost` | [Cost](shapes-1.md#cost) | no |  | Cost for an application. |
| `resiliencyScore` | double | no | model default `0` | Current resiliency score for the application. |
| `versionName` | string | no | pattern `^\S{1,50}$` | Name of an application version. |
| `driftStatus` | [DriftStatus](shapes-1.md#driftstatus) | no |  | Indicates if compliance drifts (deviations) were detected while running an assessment for your application. |

### AppComplianceStatusType

- Kind: enum

| Value | Description |
|---|---|
| `PolicyBreached` |  |
| `PolicyMet` |  |
| `NotAssessed` |  |
| `ChangesDetected` |  |
| `NotApplicable` |  |
| `MissingPolicy` |  |

### AppComponent

- Kind: structure
- Defines an Application Component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Name of the Application Component. |
| `type` | string | yes | length 1..255 | The type of Application Component. |
| `id` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Identifier of the Application Component. |
| `additionalInfo` | map<string, list<string>> | no |  | Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"` |

### AppComponentCompliance

- Kind: structure
- Defines the compliance of an Application Component against the resiliency policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cost` | [Cost](shapes-1.md#cost) | no |  | The cost for the application. |
| `appComponentName` | string | no | pattern `^\S{1,255}$` | Name of the Application Component. |
| `compliance` | map<[DisruptionType](shapes-1.md#disruptiontype), [DisruptionCompliance](shapes-1.md#disruptioncompliance)> | no |  | The compliance of the Application Component against the resiliency policy. |
| `message` | string | no | length 1..500 | The compliance message. |
| `status` | [ComplianceStatus](shapes-1.md#compliancestatus) | no |  | Status of the action. |
| `resiliencyScore` | [ResiliencyScore](shapes-1.md#resiliencyscore) | no |  | The current resiliency score for the application. |

### AppDriftStatusType

- Kind: enum

| Value | Description |
|---|---|
| `NotChecked` |  |
| `NotDetected` |  |
| `Detected` |  |

### AppInputSource

- Kind: structure
- The list of Resilience Hub application input sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceName` | string | no | length 1..255 | The name of the input source. |
| `importType` | [ResourceMappingType](shapes-1.md#resourcemappingtype) | yes |  | The resource type of the input source. |
| `sourceArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) of the input source. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `terraformSource` | [TerraformSource](shapes-1.md#terraformsource) | no |  | The name of the Terraform s3 state ﬁle. |
| `resourceCount` | integer | no | model default `0` | The number of resources. |
| `eksSourceClusterNamespace` | [EksSourceClusterNamespace](shapes-1.md#ekssourceclusternamespace) | no |  | The namespace on your Amazon Elastic Kubernetes Service cluster. |

### AppStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleting` |  |

### AppSummary

- Kind: structure
- Defines an application summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `name` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the application. |
| `description` | string | no | length 0..500 | The optional description for an app. |
| `creationTime` | timestamp | yes |  | Date and time when the app was created. |
| `complianceStatus` | [AppComplianceStatusType](shapes-1.md#appcompliancestatustype) | no |  | The current status of compliance for the resiliency policy. |
| `resiliencyScore` | double | no | model default `0` | The current resiliency score for the application. |
| `assessmentSchedule` | [AppAssessmentScheduleType](shapes-1.md#appassessmentscheduletype) | no |  | Assessment execution schedule with 'Daily' or 'Disabled' values. |
| `status` | [AppStatusType](shapes-1.md#appstatustype) | no |  | Status of the application. |
| `driftStatus` | [AppDriftStatusType](shapes-1.md#appdriftstatustype) | no |  | Indicates if compliance drifts (deviations) were detected while running an assessment for your application. |
| `lastAppComplianceEvaluationTime` | timestamp | no |  | Date and time of the most recent compliance evaluation. |
| `rtoInSecs` | integer | no |  | Recovery Time Objective (RTO) in seconds. |
| `rpoInSecs` | integer | no |  | Recovery Point Objective (RPO) in seconds. |
| `awsApplicationArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of Resource Groups group that is integrated with an AppRegistry application. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

### AppVersionSummary

- Kind: structure
- Version of an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appVersion` | string | yes | pattern `^\S{1,50}$` | Version of an application. |
| `identifier` | long | no |  | Identifier of the application version. |
| `creationTime` | timestamp | no |  | Creation time of the application version. |
| `versionName` | string | no | pattern `^\S{1,50}$` | Name of the application version. |

### AssessmentInvoker

- Kind: enum

| Value | Description |
|---|---|
| `User` |  |
| `System` |  |

### AssessmentRiskRecommendation

- Kind: structure
- Indicates a specific risk identified in the Resilience Hub assessment and the corresponding recommendation provided to address that risk.<br>Note:<br>The assessment summary generated by large language models (LLMs) on Amazon Bedrock are only suggestions. The current level of generative AI technology is not perfect and LLMs are not infallible. Bias and incorrect answers, although rare, should be expected. Review each recommendation in the assessment summary before you use the output from an LLM.<br>Note:<br>This property is available only in the US East (N. Virginia) Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `risk` | string | no | length 1..255 | Indicates the description of the potential risk identified in the application as part of the Resilience Hub assessment.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |
| `recommendation` | string | no | length 1..255 | Indicates the recommendation provided by the Resilience Hub to address the identified risks in the application.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |
| `appComponents` | list<string> | no |  | Indicates the Application Components (AppComponents) that were assessed as part of the assessment and are associated with the identified risk and recommendation.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |

### AssessmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### AssessmentSummary

- Kind: structure
- Indicates the AI-generated summary for the Resilience Hub assessment, providing a concise overview that highlights the top risks and recommendations.<br>Note:<br>This property is available only in the US East (N. Virginia) Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | no | length 1..500 | Indicates a concise summary that provides an overview of the Resilience Hub assessment.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |
| `riskRecommendations` | list<[AssessmentRiskRecommendation](shapes-1.md#assessmentriskrecommendation)> | no |  | Indicates the top risks and recommendations identified by the Resilience Hub assessment, each representing a specific risk and the corresponding recommendation to address it.<br>Note:<br>This property is available only in the US East (N. Virginia) Region. |

### BatchUpdateRecommendationStatusFailedEntry

- Kind: structure
- List of operational recommendations that did not get included or excluded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryId` | string | yes | length 1..255 | An identifier of an entry in this batch that is used to communicate the result.<br>Note:<br>The `entryId`s of a batch request need to be unique within a request. |
| `errorMessage` | string | yes | length 0..500 | Indicates the error that occurred while excluding an operational recommendation. |

### BatchUpdateRecommendationStatusSuccessfulEntry

- Kind: structure
- List of operational recommendations that were successfully included or excluded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryId` | string | yes | length 1..255 | An identifier for an entry in this batch that is used to communicate the result.<br>Note:<br>The `entryId`s of a batch request need to be unique within a request. |
| `referenceId` | string | yes | length 1..500 | Reference identifier of the operational recommendation. |
| `item` | [UpdateRecommendationStatusItem](shapes-1.md#updaterecommendationstatusitem) | no |  | The operational recommendation item. |
| `excluded` | boolean | yes |  | Indicates if the operational recommendation was successfully excluded. |
| `appComponentId` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Indicates the identifier of an AppComponent. |
| `excludeReason` | [ExcludeRecommendationReason](shapes-1.md#excluderecommendationreason) | no |  | Indicates the reason for excluding an operational recommendation. |

### ComplianceDrift

- Kind: structure
- Indicates the compliance drifts (recovery time objective (RTO) and recovery point objective (RPO)) that were detected for an assessed entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | length 1..255 | Identifier of an entity in which drift was detected. For compliance drift, the entity ID can be either application ID or the AppComponent ID. |
| `entityType` | string | no | length 1..255 | The type of entity in which drift was detected. For compliance drifts, Resilience Hub supports `AWS::ResilienceHub::AppComponent` and `AWS::ResilienceHub::Application`. |
| `driftType` | [DriftType](shapes-1.md#drifttype) | no |  | The type of drift detected. Currently, Resilience Hub supports only ApplicationCompliance drift type. |
| `appId` | string | no | length 1..255 | Identifier of your application. |
| `appVersion` | string | no | length 1..255 | Published version of your application on which drift was detected. |
| `expectedReferenceId` | string | no | length 1..255 | Assessment identifier of a previous assessment of the same application version. Resilience Hub uses the previous assessment (associated with the reference identifier) to compare the compliance with the current assessment to identify drifts. |
| `expectedValue` | map<[DisruptionType](shapes-1.md#disruptiontype), [DisruptionCompliance](shapes-1.md#disruptioncompliance)> | no |  | The expected compliance value of an entity. |
| `actualReferenceId` | string | no | length 1..255 | Assessment identifier that is associated with this drift item. |
| `actualValue` | map<[DisruptionType](shapes-1.md#disruptiontype), [DisruptionCompliance](shapes-1.md#disruptioncompliance)> | no |  | Actual compliance value of the entity. |
| `diffType` | [DifferenceType](shapes-1.md#differencetype) | no |  | Difference type between actual and expected recovery point objective (RPO) and recovery time objective (RTO) values. Currently, Resilience Hub supports only `NotEqual` difference type. |

### ComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PolicyBreached` |  |
| `PolicyMet` |  |
| `NotApplicable` |  |
| `MissingPolicy` |  |

### ComponentRecommendation

- Kind: structure
- Defines recommendations for an Resilience Hub Application Component, returned as an object. This object contains component names, configuration recommendations, and recommendation statuses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appComponentName` | string | yes | pattern `^\S{1,255}$` | Name of the Application Component. |
| `recommendationStatus` | [RecommendationComplianceStatus](shapes-1.md#recommendationcompliancestatus) | yes |  | Status of the recommendation. |
| `configRecommendations` | list<[ConfigRecommendation](shapes-1.md#configrecommendation)> | yes |  | List of recommendations. |

### Condition

- Kind: structure
- Indicates the condition based on which you want to filter the metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes | length 1..255 | Indicates the field in the metric. |
| `operator` | [ConditionOperatorType](shapes-1.md#conditionoperatortype) | yes |  | Indicates the type of operator or comparison to be used when evaluating a condition against the specified field. |
| `value` | string | no | length 1..255 | Indicates the value or data against which a condition is evaluated. |

### ConditionOperatorType

- Kind: enum

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `GreaterThen` |  |
| `GreaterOrEquals` |  |
| `LessThen` |  |
| `LessOrEquals` |  |

### ConfigRecommendation

- Kind: structure
- Defines a recommendation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cost` | [Cost](shapes-1.md#cost) | no |  | The cost for the application. |
| `appComponentName` | string | no | pattern `^\S{1,255}$` | Name of the Application Component. |
| `compliance` | map<[DisruptionType](shapes-1.md#disruptiontype), [DisruptionCompliance](shapes-1.md#disruptioncompliance)> | no |  | The current compliance against the resiliency policy before applying the configuration change. |
| `recommendationCompliance` | map<[DisruptionType](shapes-1.md#disruptiontype), [RecommendationDisruptionCompliance](shapes-1.md#recommendationdisruptioncompliance)> | no |  | The expected compliance against the resiliency policy after applying the configuration change. |
| `optimizationType` | [ConfigRecommendationOptimizationType](shapes-1.md#configrecommendationoptimizationtype) | yes |  | The type of optimization. |
| `name` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the recommendation configuration. |
| `description` | string | no | length 0..500 | The optional description for an app. |
| `suggestedChanges` | list<string> | no |  | List of the suggested configuration changes. |
| `haArchitecture` | [HaArchitecture](shapes-1.md#haarchitecture) | no |  | The architecture type. |
| `referenceId` | string | yes | length 1..500 | Reference identifier for the recommendation configuration. |

### ConfigRecommendationOptimizationType

- Kind: enum

| Value | Description |
|---|---|
| `LeastCost` |  |
| `LeastChange` |  |
| `BestAZRecovery` |  |
| `LeastErrors` |  |
| `BestAttainable` |  |
| `BestRegionRecovery` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception occurs when a conflict with a previous successful write is detected. This generally occurs when the previous write did not have time to propagate to the host serving the current request. A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |
| `resourceId` | string | no | pattern `.*` | The identifier of the resource that the exception applies to. |
| `resourceType` | string | no | pattern `.*` | The type of the resource that the exception applies to. |

### Cost

- Kind: structure
- Defines a cost object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | double | yes | model default `0` | The cost amount. |
| `currency` | string | yes | length 0..3 | The cost currency, for example `USD`. |
| `frequency` | [CostFrequency](shapes-1.md#costfrequency) | yes |  | The cost frequency. |

### CostFrequency

- Kind: enum

| Value | Description |
|---|---|
| `Hourly` |  |
| `Daily` |  |
| `Monthly` |  |
| `Yearly` |  |

### DataLocationConstraint

- Kind: enum

| Value | Description |
|---|---|
| `AnyLocation` |  |
| `SameContinent` |  |
| `SameCountry` |  |

### DifferenceType

- Kind: enum

| Value | Description |
|---|---|
| `NotEqual` |  |
| `Added` |  |
| `Removed` |  |

### DisruptionCompliance

- Kind: structure
- Defines the compliance against the resiliency policy for a disruption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `achievableRtoInSecs` | integer | no | range 0..; model default `0` | The Recovery Time Objective (RTO) that is achievable, in seconds |
| `currentRtoInSecs` | integer | no | range 0..; model default `0` | The current RTO, in seconds. |
| `rtoReferenceId` | string | no | length 1..500 | Reference identifier of the RTO. |
| `rtoDescription` | string | no | length 1..500 | The RTO description. |
| `currentRpoInSecs` | integer | no | range 0..; model default `0` | The current RPO, in seconds. |
| `rpoReferenceId` | string | no | length 1..500 | Reference identifier of the RPO . |
| `rpoDescription` | string | no | length 1..500 | The RPO description. |
| `complianceStatus` | [ComplianceStatus](shapes-1.md#compliancestatus) | yes |  | The current status of compliance for the resiliency policy. |
| `achievableRpoInSecs` | integer | no | range 0..; model default `0` | The Recovery Point Objective (RPO) that is achievable, in seconds. |
| `message` | string | no | length 1..500 | The disruption compliance message. |

### DisruptionType

- Kind: enum

| Value | Description |
|---|---|
| `Software` |  |
| `Hardware` |  |
| `AZ` |  |
| `Region` |  |

### DriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotChecked` |  |
| `NotDetected` |  |
| `Detected` |  |

### DriftType

- Kind: enum

| Value | Description |
|---|---|
| `ApplicationCompliance` |  |
| `AppComponentResiliencyComplianceStatus` |  |

### EksSource

- Kind: structure
- The input source of the Amazon Elastic Kubernetes Service cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eksClusterArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service cluster. The format for this ARN is: arn:`aws`:eks:`region`:`account-id`:cluster/`cluster-name`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `namespaces` | list<string> | yes |  | The list of namespaces located on your Amazon Elastic Kubernetes Service cluster. |

### EksSourceClusterNamespace

- Kind: structure
- The input source of the namespace that is located on your Amazon Elastic Kubernetes Service cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eksClusterArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service cluster. The format for this ARN is: arn:`aws`:eks:`region`:`account-id`:cluster/`cluster-name`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | Name of the namespace that is located on your Amazon Elastic Kubernetes Service cluster. |

### ErrorDetail

- Kind: structure
- Indicates the error that was encountered while importing a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorMessage` | string | no | length 0..500 | Provides additional information about the error. |

### EstimatedCostTier

- Kind: enum

| Value | Description |
|---|---|
| `L1` |  |
| `L2` |  |
| `L3` |  |
| `L4` |  |

### EventSubscription

- Kind: structure
- Indicates an event you would like to subscribe and get notification for. Currently, Resilience Hub supports notifications only for Drift detected and Scheduled assessment failure events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255 | Unique name to identify an event subscription. |
| `eventType` | [EventType](shapes-1.md#eventtype) | yes |  | The type of event you would like to subscribe and get notification for. Currently, Resilience Hub supports notifications only for Drift detected (`DriftDetected`) and Scheduled assessment failure (`ScheduledAssessmentFailure`) events. |
| `snsTopicArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Amazon Simple Notification Service topic. The format for this ARN is: `arn:partition:sns:region:account:topic-name`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `ScheduledAssessmentFailure` |  |
| `DriftDetected` |  |

### ExcludeRecommendationReason

- Kind: enum

| Value | Description |
|---|---|
| `AlreadyImplemented` |  |
| `NotRelevant` |  |
| `ComplexityOfImplementation` |  |

### Experiment

- Kind: structure
- Indicates the FIS experiment detected while running an assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentArn` | string | no | length 1..255 | Amazon Resource Name (ARN) of the FIS experiment. |
| `experimentTemplateId` | string | no | length 1..255 | Identifier of the FIS experiment template. |

### FailedGroupingRecommendationEntry

- Kind: structure
- Indicates the accepted grouping recommendation whose implementation failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupingRecommendationId` | string | yes | length 1..255 | Indicates the identifier of the grouping recommendation. |
| `errorMessage` | string | yes | length 0..500 | Indicates the error that occurred while implementing a grouping recommendation. |

### FailurePolicy

- Kind: structure
- Defines a failure policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rtoInSecs` | integer | yes | range 0..; model default `0` | Recovery Time Objective (RTO) in seconds. |
| `rpoInSecs` | integer | yes | range 0..; model default `0` | Recovery Point Objective (RPO) in seconds. |

### Field

- Kind: structure
- Indicates the field or attribute of a resource or data structure on which a condition is being applied or evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255 | Name of the field. |
| `aggregation` | [FieldAggregationType](shapes-1.md#fieldaggregationtype) | no |  | (Optional) Indicates the type of aggregation or summary operation (such as Sum, Average, and so on) to be performed on a particular field or set of data. |

### FieldAggregationType

- Kind: enum

| Value | Description |
|---|---|
| `Min` |  |
| `Max` |  |
| `Sum` |  |
| `Avg` |  |
| `Count` |  |

### GroupingAppComponent

- Kind: structure
- Creates a new recommended Application Component (AppComponent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appComponentId` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Indicates the identifier of an AppComponent. |
| `appComponentType` | string | yes | length 1..255 | Indicates the type of an AppComponent. |
| `appComponentName` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Indicates the name of an AppComponent. |

### GroupingRecommendation

- Kind: structure
- Creates a new grouping recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupingRecommendationId` | string | yes | length 1..255 | Indicates all the reasons available for rejecting a grouping recommendation. |
| `groupingAppComponent` | [GroupingAppComponent](shapes-1.md#groupingappcomponent) | yes |  | Indicates the name of the recommended Application Component (AppComponent). |
| `resources` | list<[GroupingResource](shapes-1.md#groupingresource)> | yes |  | Indicates the resources that are grouped in a recommended AppComponent. |
| `score` | double | yes | model default `0` | Indicates the confidence level of the grouping recommendation. |
| `recommendationReasons` | list<string> | yes |  | Indicates all the reasons available for rejecting a grouping recommendation. |
| `status` | [GroupingRecommendationStatusType](shapes-1.md#groupingrecommendationstatustype) | yes |  | Indicates the status of grouping resources into AppComponents. |
| `confidenceLevel` | [GroupingRecommendationConfidenceLevel](shapes-1.md#groupingrecommendationconfidencelevel) | yes |  | Indicates the confidence level of Resilience Hub on the grouping recommendation. |
| `creationTime` | timestamp | yes |  | Indicates the creation time of the grouping recommendation. |
| `rejectionReason` | [GroupingRecommendationRejectionReason](shapes-1.md#groupingrecommendationrejectionreason) | no |  | Indicates the reason you had selected while rejecting a grouping recommendation. |

### GroupingRecommendationConfidenceLevel

- Kind: enum

| Value | Description |
|---|---|
| `High` |  |
| `Medium` |  |

### GroupingRecommendationRejectionReason

- Kind: enum

| Value | Description |
|---|---|
| `DistinctBusinessPurpose` |  |
| `SeparateDataConcern` |  |
| `DistinctUserGroupHandling` |  |
| `Other` |  |

### GroupingRecommendationStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Accepted` |  |
| `Rejected` |  |
| `PendingDecision` |  |

### GroupingResource

- Kind: structure
- Indicates the resource that will be grouped in the recommended Application Component (AppComponent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | length 1..255 | Indicates the resource name. |
| `resourceType` | string | yes | length 1..255 | Indicates the resource type. |
| `physicalResourceId` | [PhysicalResourceId](shapes-1.md#physicalresourceid) | yes |  | Indicates the physical identifier of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | yes |  | Indicates the logical identifier of the resource. |
| `sourceAppComponentIds` | list<string> | yes |  | Indicates the identifier of the source AppComponents in which the resources were previously grouped into. |

### HaArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `MultiSite` |  |
| `WarmStandby` |  |
| `PilotLight` |  |
| `BackupAndRestore` |  |
| `NoRecoveryPlan` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception occurs when there is an internal failure in the Resilience Hub service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |

### LogicalResourceId

- Kind: structure
- Defines a logical resource identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..255 | Identifier of the resource. |
| `logicalStackName` | string | no | length 1..255 | The name of the CloudFormation stack this resource belongs to. |
| `resourceGroupName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the resource group that this resource belongs to. |
| `terraformSourceName` | string | no | length 1..255 | The name of the Terraform S3 state file this resource belongs to. |
| `eksSourceName` | string | no | length 1..255 | Name of the Amazon Elastic Kubernetes Service cluster and namespace this resource belongs to.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format. |

### MetricsExportStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### PermissionModel

- Kind: structure
- Defines the roles and credentials that Resilience Hub would use while creating the application, importing its resources, and running an assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PermissionModelType](shapes-1.md#permissionmodeltype) | yes |  | Defines how Resilience Hub scans your resources. It can scan for the resources by using a pre-existing role in your Amazon Web Services account, or by using the credentials of the current IAM user. |
| `invokerRoleName` | string | no | pattern `^([^/]([!-~]+/){1,511})?[A-Za-z0-9_+=,.@-]{1,64}$` | Existing Amazon Web Services IAM role name in the primary Amazon Web Services account that will be assumed by Resilience Hub Service Principle to obtain a read-only access to your application resources while running an assessment.<br>If your IAM role includes a path, you must include the path in the `invokerRoleName` parameter. For example, if your IAM role's ARN is `arn:aws:iam:123456789012:role/my-path/role-name`, you should pass `my-path/role-name`.<br>Note:<br>- You must have `iam:passRole` permission for this role while creating or updating the application.<br>- Currently, `invokerRoleName` accepts only `[A-Za-z0-9_+=,.@-]` characters. |
| `crossAccountRoleArns` | list<string> | no | length 0..10 | Defines a list of role Amazon Resource Names (ARNs) to be used in other accounts. These ARNs are used for querying purposes while importing resources and assessing your application.<br>Note:<br>- These ARNs are required only when your resources are in other accounts and you have different role name in these accounts. Else, the invoker role name will be used in the other accounts.<br>- These roles must have a trust policy with `sts:AssumeRole` permission to the invoker role in the primary account. |

### PermissionModelType

- Kind: enum

| Value | Description |
|---|---|
| `LegacyIAMUser` |  |
| `RoleBased` |  |

### PhysicalIdentifierType

- Kind: enum

| Value | Description |
|---|---|
| `Arn` |  |
| `Native` |  |

### PhysicalResource

- Kind: structure
- Defines a physical resource. A physical resource is a resource that exists in your account. It can be identified using an Amazon Resource Name (ARN) or an Resilience Hub-native identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | yes |  | Logical identifier of the resource. |
| `physicalResourceId` | [PhysicalResourceId](shapes-1.md#physicalresourceid) | yes |  | Identifier of the physical resource. |
| `resourceType` | string | yes | length 1..255 | Type of resource. |
| `appComponents` | list<[AppComponent](shapes-1.md#appcomponent)> | no |  | The application components that belong to this resource. |
| `additionalInfo` | map<string, list<string>> | no |  | Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"` |
| `excluded` | boolean | no |  | Indicates if a resource is included or excluded from the assessment. |
| `sourceType` | [ResourceSourceType](shapes-1.md#resourcesourcetype) | no |  | Type of input source. |
| `parentResourceName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the parent resource. |

### PhysicalResourceId

- Kind: structure
- Defines a physical resource identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..255 | Identifier of the physical resource. |
| `type` | [PhysicalIdentifierType](shapes-1.md#physicalidentifiertype) | yes |  | Specifies the type of physical resource identifier.<br>Arn<br>The resource identifier is an Amazon Resource Name (ARN) and it can identify the following list of resources:<br>- `AWS::ECS::Service`<br>- `AWS::EFS::FileSystem`<br>- `AWS::ElasticLoadBalancingV2::LoadBalancer`<br>- `AWS::Lambda::Function`<br>- `AWS::SNS::Topic`<br>Native<br>The resource identifier is an Resilience Hub-native identifier and it can identify the following list of resources:<br>- `AWS::ApiGateway::RestApi`<br>- `AWS::ApiGatewayV2::Api`<br>- `AWS::AutoScaling::AutoScalingGroup`<br>- `AWS::DocDB::DBCluster`<br>- `AWS::DocDB::DBGlobalCluster`<br>- `AWS::DocDB::DBInstance`<br>- `AWS::DynamoDB::GlobalTable`<br>- `AWS::DynamoDB::Table`<br>- `AWS::EC2::EC2Fleet`<br>- `AWS::EC2::Instance`<br>- `AWS::EC2::NatGateway`<br>- `AWS::EC2::Volume`<br>- `AWS::ElasticLoadBalancing::LoadBalancer`<br>- `AWS::RDS::DBCluster`<br>- `AWS::RDS::DBInstance`<br>- `AWS::RDS::GlobalCluster`<br>- `AWS::Route53::RecordSet`<br>- `AWS::S3::Bucket`<br>- `AWS::SQS::Queue` |
| `awsRegion` | string | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | The Amazon Web Services Region that the physical resource is located in. |
| `awsAccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account that owns the physical resource. |

### RecommendationComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `BreachedUnattainable` |  |
| `BreachedCanMeet` |  |
| `MetCanImprove` |  |
| `MissingPolicy` |  |

### RecommendationDisruptionCompliance

- Kind: structure
- Defines a disruption compliance recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expectedComplianceStatus` | [ComplianceStatus](shapes-1.md#compliancestatus) | yes |  | The expected compliance status after applying the recommended configuration change. |
| `expectedRtoInSecs` | integer | no | range 0..; model default `0` | The expected RTO after applying the recommended configuration change. |
| `expectedRtoDescription` | string | no | length 1..500 | The expected Recovery Time Objective (RTO) description after applying the recommended configuration change. |
| `expectedRpoInSecs` | integer | no | range 0..; model default `0` | The expected RPO after applying the recommended configuration change. |
| `expectedRpoDescription` | string | no | length 1..500 | The expected Recovery Point Objective (RPO) description after applying the recommended configuration change. |

### RecommendationItem

- Kind: structure
- Defines a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | no | length 1..500 | Identifier of the resource. |
| `targetAccountId` | string | no | pattern `^[0-9]{12}$` | Identifier of the target account. |
| `targetRegion` | string | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | The target region. |
| `alreadyImplemented` | boolean | no |  | Specifies if the recommendation has already been implemented. |
| `excluded` | boolean | no |  | Indicates if an operational recommendation item is excluded. |
| `excludeReason` | [ExcludeRecommendationReason](shapes-1.md#excluderecommendationreason) | no |  | Indicates the reason for excluding an operational recommendation. |
| `latestDiscoveredExperiment` | [Experiment](shapes-1.md#experiment) | no |  | Indicates the experiment created in FIS that was discovered by Resilience Hub, which matches the recommendation. |
| `discoveredAlarm` | [Alarm](shapes-1.md#alarm) | no |  | Indicates the previously implemented Amazon CloudWatch alarm discovered by Resilience Hub. |

### RecommendationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Implemented` |  |
| `Inactive` |  |
| `NotImplemented` |  |
| `Excluded` |  |

### RecommendationTemplate

- Kind: structure
- Defines a recommendation template created with the CreateRecommendationTemplate action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templatesLocation` | [S3Location](shapes-1.md#s3location) | no |  | The file location of the template. |
| `assessmentArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `recommendationIds` | list<string> | no | length 1..200 | Identifiers for the recommendations used in the recommendation template. |
| `recommendationTypes` | list<[RenderRecommendationType](shapes-1.md#renderrecommendationtype)> | yes | length 1..4 | An array of strings that specify the recommendation template type or types.<br>Alarm<br>The template is an AlarmRecommendation template.<br>Sop<br>The template is a SopRecommendation template.<br>Test<br>The template is a TestRecommendation template. |
| `format` | [TemplateFormat](shapes-1.md#templateformat) | yes |  | Format of the recommendation template.<br>CfnJson<br>The template is CloudFormation JSON.<br>CfnYaml<br>The template is CloudFormation YAML. |
| `recommendationTemplateArn` | string | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) for the recommendation template. |
| `message` | string | no | length 1..500 | Message for the recommendation template. |
| `status` | [RecommendationTemplateStatus](shapes-1.md#recommendationtemplatestatus) | yes |  | Status of the action. |
| `name` | string | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name for the recommendation template. |
| `startTime` | timestamp | no |  | The start time for the action. |
| `endTime` | timestamp | no |  | The end time for the action. |
| `tags` | map<string, string> | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |
| `needsReplacements` | boolean | no |  | Indicates if replacements are needed. |

### RecommendationTemplateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### RejectGroupingRecommendationEntry

- Kind: structure
- Indicates the rejected grouping recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupingRecommendationId` | string | yes | length 1..255 | Indicates the identifier of the grouping recommendation. |
| `rejectionReason` | [GroupingRecommendationRejectionReason](shapes-1.md#groupingrecommendationrejectionreason) | no |  | Indicates the reason you had selected while rejecting a grouping recommendation. |

### RenderRecommendationType

- Kind: enum

| Value | Description |
|---|---|
| `Alarm` |  |
| `Sop` |  |
| `Test` |  |

### ResiliencyPolicy

- Kind: structure
- Defines a resiliency policy.<br>Note:<br>Resilience Hub allows you to provide a value of zero for `rtoInSecs` and `rpoInSecs` of your resiliency policy. But, while assessing your application, the lowest possible assessment result is near zero. Hence, if you provide value zero for `rtoInSecs` and `rpoInSecs`, the estimated workload RTO and estimated workload RPO result will be near zero and the Compliance status for your application will be set to Policy breached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `policyName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the policy |
| `policyDescription` | string | no | length 0..500 | Description of the resiliency policy. |
| `dataLocationConstraint` | [DataLocationConstraint](shapes-1.md#datalocationconstraint) | no |  | Specifies a high-level geographical location constraint for where your resilience policy data can be stored. |
| `tier` | [ResiliencyPolicyTier](shapes-1.md#resiliencypolicytier) | no |  | The tier for this resiliency policy, ranging from the highest severity (`MissionCritical`) to lowest (`NonCritical`). |
| `estimatedCostTier` | [EstimatedCostTier](shapes-1.md#estimatedcosttier) | no |  | Specifies the estimated cost tier of the resiliency policy. |
| `policy` | map<[DisruptionType](shapes-1.md#disruptiontype), [FailurePolicy](shapes-1.md#failurepolicy)> | no |  | The resiliency policy. |
| `creationTime` | timestamp | no |  | Date and time when the resiliency policy was created. |
| `tags` | map<string, string> | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |

### ResiliencyPolicyTier

- Kind: enum

| Value | Description |
|---|---|
| `MissionCritical` |  |
| `Critical` |  |
| `Important` |  |
| `CoreServices` |  |
| `NonCritical` |  |
| `NotApplicable` |  |

### ResiliencyScore

- Kind: structure
- The overall resiliency score, returned as an object that includes the disruption score and outage score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | yes | model default `0` | The outage score for a valid key. |
| `disruptionScore` | map<[DisruptionType](shapes-1.md#disruptiontype), double> | yes |  | The disruption score for a valid key. |
| `componentScore` | map<[ResiliencyScoreType](shapes-1.md#resiliencyscoretype), [ScoringComponentResiliencyScore](shapes-1.md#scoringcomponentresiliencyscore)> | no |  | The score generated by Resilience Hub for the scoring component after running an assessment.<br>For example, if the `score` is 25 points, it indicates the overall score of your application generated by Resilience Hub after running an assessment. |

### ResiliencyScoreType

- Kind: enum

| Value | Description |
|---|---|
| `Compliance` |  |
| `Test` |  |
| `Alarm` |  |
| `Sop` |  |

### ResourceDrift

- Kind: structure
- Indicates the resources that have drifted in the current application version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the application whose resources have drifted. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | no | pattern `^\S{1,50}$` | Version of the application whose resources have drifted. |
| `referenceId` | string | no | pattern `^\S{1,255}$` | Reference identifier of the resource drift. |
| `resourceIdentifier` | [ResourceIdentifier](shapes-1.md#resourceidentifier) | no |  | Identifier of the drifted resource. |
| `diffType` | [DifferenceType](shapes-1.md#differencetype) | no |  | Indicates if the resource was added or removed. |

### ResourceError

- Kind: structure
- Defines application resource errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logicalResourceId` | string | no | length 1..255 | Identifier of the logical resource. |
| `physicalResourceId` | string | no | length 1..255 | Identifier of the physical resource. |
| `reason` | string | no | length 0..500 | This is the error message. |

### ResourceErrorsDetails

- Kind: structure
- A list of errors retrieving an application's resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceErrors` | list<[ResourceError](shapes-1.md#resourceerror)> | no |  | A list of errors retrieving an application's resources. |
| `hasMoreErrors` | boolean | no |  | This indicates if there are more errors not listed in the `resourceErrors` list. |

### ResourceIdentifier

- Kind: structure
- Defines a resource identifier for the drifted resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | no |  | Logical identifier of the drifted resource. |
| `resourceType` | string | no | length 1..255 | Type of the drifted resource. |

### ResourceImportStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### ResourceImportStrategyType

- Kind: enum

| Value | Description |
|---|---|
| `AddOnly` |  |
| `ReplaceAll` |  |

### ResourceMapping

- Kind: structure
- Defines a resource mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resource that this resource is mapped to when the `mappingType` is `Resource`. |
| `logicalStackName` | string | no | length 1..255 | Name of the CloudFormation stack this resource is mapped to when the `mappingType` is `CfnStack`. |
| `appRegistryAppName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the application this resource is mapped to when the `mappingType` is `AppRegistryApp`. |
| `resourceGroupName` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the Resource Groups that this resource is mapped to when the `mappingType` is `ResourceGroup`. |
| `mappingType` | [ResourceMappingType](shapes-1.md#resourcemappingtype) | yes |  | Specifies the type of resource mapping. |
| `physicalResourceId` | [PhysicalResourceId](shapes-1.md#physicalresourceid) | yes |  | Identifier of the physical resource. |
| `terraformSourceName` | string | no | length 1..255 | Name of the Terraform source that this resource is mapped to when the `mappingType` is `Terraform`. |
| `eksSourceName` | string | no | length 1..255 | Name of the Amazon Elastic Kubernetes Service cluster and namespace that this resource is mapped to when the `mappingType` is `EKS`.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format. |

### ResourceMappingType

- Kind: enum

| Value | Description |
|---|---|
| `CfnStack` |  |
| `Resource` |  |
| `AppRegistryApp` |  |
| `ResourceGroup` |  |
| `Terraform` |  |
| `EKS` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception occurs when the specified resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |
| `resourceId` | string | no | pattern `.*` | The identifier of the resource that the exception applies to. |
| `resourceType` | string | no | pattern `.*` | The type of the resource that the exception applies to. |

### ResourceResolutionStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### ResourceSourceType

- Kind: enum

| Value | Description |
|---|---|
| `AppTemplate` |  |
| `Discovered` |  |

### ResourcesGroupingRecGenStatusType

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Failed` |  |
| `Success` |  |

### S3Location

- Kind: structure
- The location of the Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no | length 1..500 | The name of the Amazon S3 bucket. |
| `prefix` | string | no | length 1..500 | The prefix for the Amazon S3 bucket. |

### ScoringComponentResiliencyScore

- Kind: structure
- Resiliency score of each scoring component. For more information about scoring component, see [Calculating resiliency score](https://docs.aws.amazon.com/resilience-hub/latest/userguide/calculate-score.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no | model default `0` | Resiliency score points given for the scoring component. The score is always less than or equal to the `possibleScore`. |
| `possibleScore` | double | no | model default `0` | Maximum possible score that can be obtained for the scoring component.<br>For example, if the `possibleScore` is 20 points, it indicates the maximum possible score you can achieve for the scoring component when you run a new assessment after implementing all the Resilience Hub recommendations. |
| `outstandingCount` | long | no | model default `0` | Number of recommendations that must be implemented to obtain the maximum possible score for the scoring component. For SOPs, alarms, and tests, these are the number of recommendations that must be implemented. For compliance, these are the number of Application Components that have breached the resiliency policy.<br>For example, if the `outstandingCount` for Alarms coverage scoring component is 5, it indicates that 5 Amazon CloudWatch alarms need to be implemented to achieve the maximum possible score. |
| `excludedCount` | long | no | model default `0` | Number of recommendations that were excluded from the assessment.<br>For example, if the `excludedCount` for Alarms coverage scoring component is 7, it indicates that 7 Amazon CloudWatch alarms are excluded from the assessment. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This exception occurs when you have exceeded your service quota. To perform the requested action, remove some of the relevant resources, or use Service Quotas to request a service quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |

### SopRecommendation

- Kind: structure
- Defines a standard operating procedure (SOP) recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceType` | [SopServiceType](shapes-1.md#sopservicetype) | yes |  | The service type. |
| `appComponentName` | string | no | pattern `^\S{1,255}$` | Name of the Application Component. |
| `description` | string | no | length 1..500 | Description of the SOP recommendation. |
| `recommendationId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | Identifier for the SOP recommendation. |
| `name` | string | no | length 1..500 | Name of the SOP recommendation. |
| `items` | list<[RecommendationItem](shapes-1.md#recommendationitem)> | no |  | The recommendation items. |
| `referenceId` | string | yes | length 1..500 | Reference identifier for the SOP recommendation. |
| `prerequisite` | string | no | length 1..500 | Prerequisite for the SOP recommendation. |
| `recommendationStatus` | [RecommendationStatus](shapes-1.md#recommendationstatus) | no |  | Status of the recommended standard operating procedure. |

### SopServiceType

- Kind: enum

| Value | Description |
|---|---|
| `SSM` |  |

### Sort

- Kind: structure
- Indicates the sorting order of the fields in the metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes | length 1..255 | Indicates the order in which you want to sort the metrics. By default, the list is sorted in ascending order. To sort the list in descending order, set this field to False. |
| `ascending` | boolean | no |  | Indicates the name or identifier of the field or attribute that should be used as the basis for sorting the metrics. |

### TemplateFormat

- Kind: enum

| Value | Description |
|---|---|
| `CfnYaml` |  |
| `CfnJson` |  |

### TerraformSource

- Kind: structure
- The Terraform s3 state file you need to import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3StateFileUrl` | string | yes | length ..2000; pattern `^((https://([^/]+)\.s3((-\|\.)[^/]+)?\.amazonaws\.com(.cn)?)\|(s3://([^/]+)))/\S{1,2000}$` | The URL of the Terraform s3 state file you need to import. |

### TestRecommendation

- Kind: structure
- Defines a test recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | Identifier for the test recommendation. |
| `referenceId` | string | yes | length 1..500 | Reference identifier for the test recommendation. |
| `appComponentId` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Indicates the identifier of the AppComponent. |
| `appComponentName` | string | no | pattern `^\S{1,255}$` | Name of the Application Component. |
| `name` | string | no | length 1..500 | Name of the test recommendation. |
| `intent` | string | no | length 0..500 | Intent of the test recommendation. |
| `risk` | [TestRisk](shapes-1.md#testrisk) | no |  | Level of risk for this test recommendation. |
| `type` | [TestType](shapes-1.md#testtype) | no |  | Type of test recommendation. |
| `description` | string | no | length 1..500 | Description for the test recommendation. |
| `items` | list<[RecommendationItem](shapes-1.md#recommendationitem)> | no |  | The test recommendation items. |
| `prerequisite` | string | no | length 1..500 | Prerequisite of the test recommendation. |
| `dependsOnAlarms` | list<string> | no | length 1..200 | A list of recommended alarms that are used in the test and must be exported before or with the test. |
| `recommendationStatus` | [RecommendationStatus](shapes-1.md#recommendationstatus) | no |  | Status of the recommended test. |

### TestRisk

- Kind: enum

| Value | Description |
|---|---|
| `Small` |  |
| `Medium` |  |
| `High` |  |

### TestType

- Kind: enum

| Value | Description |
|---|---|
| `Software` |  |
| `Hardware` |  |
| `AZ` |  |
| `Region` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- This exception occurs when you have exceeded the limit on the number of requests per second.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the operation. |

### UnsupportedResource

- Kind: structure
- Defines a resource that is not supported by Resilience Hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | yes |  | Logical resource identifier for the unsupported resource. |
| `physicalResourceId` | [PhysicalResourceId](shapes-1.md#physicalresourceid) | yes |  | Physical resource identifier for the unsupported resource. |
| `resourceType` | string | yes | length 1..255 | The type of resource. |
| `unsupportedResourceStatus` | string | no | length 1..255 | The status of the unsupported resource. |

### UpdateRecommendationStatusItem

- Kind: structure
- Defines the operational recommendation item that needs a status update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | no | length 1..500 | Resource identifier of the operational recommendation item. |
| `targetAccountId` | string | no | pattern `^[0-9]{12}$` | Identifier of the target Amazon Web Services account. |
| `targetRegion` | string | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Identifier of the target Amazon Web Services Region. |

### UpdateRecommendationStatusRequestEntry

- Kind: structure
- Defines the operational recommendation item that is to be included or excluded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryId` | string | yes | length 1..255 | An identifier for an entry in this batch that is used to communicate the result.<br>Note:<br>The `entryId`s of a batch request need to be unique within a request. |
| `referenceId` | string | yes | length 1..500 | Reference identifier of the operational recommendation item. |
| `item` | [UpdateRecommendationStatusItem](shapes-1.md#updaterecommendationstatusitem) | no |  | The operational recommendation item. |
| `excluded` | boolean | yes |  | Indicates if the operational recommendation needs to be excluded. If set to True, the operational recommendation will be excluded. |
| `appComponentId` | string | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{0,254}$` | Indicates the identifier of the AppComponent. |
| `excludeReason` | [ExcludeRecommendationReason](shapes-1.md#excluderecommendationreason) | no |  | Indicates the reason for excluding an operational recommendation. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- This exception occurs when a request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..500 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `AlarmRecommendation`: `appComponentName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "An alarm recommendation can be attached to multiple Application Components, hence this property will be replaced by the new property 'appComponentNames'.").
- Corrected from the official docs: the model documentation of `PermissionModel.crossAccountRoleArns` says "a trust policy with iam:AssumeRole permission"; `iam:AssumeRole` is not an IAM action: the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html, snapshot 2026-12-01) lists `sts:AssumeRole` for AWS Security Token Service and no `iam:AssumeRole` action, and the trust policy of the role in a secondary account in the user guide below uses `sts:AssumeRole`. The API Reference page for `PermissionModel` (https://docs.aws.amazon.com/resilience-hub/latest/APIReference/API_PermissionModel.html, retrieved 2026-12-19) repeats the model text. The AWS Resilience Hub User Guide (Roles in different AWS account for cross-account access) (https://docs.aws.amazon.com/resilience-hub/latest/userguide/security-iam-resilience-cross-account-roles.html, retrieved 2026-12-19) states "{"Effect": "Allow","Principal": {"AWS": ["arn:aws:iam::primary_account_id:role/InvokerRoleName"]},"Action": "sts:AssumeRole"}". The table shows the corrected text "Defines a list of role Amazon Resource Names (ARNs) to be used in other accounts. These ARNs are used for querying purposes while importing resources and assessing your application.<br>Note:<br>- These ARNs are required only when your resources are in other accounts and you have different role name in these accounts. Else, the invoker role name will be used in the other accounts.<br>- These roles must have a trust policy with `sts:AssumeRole` permission to the invoker role in the primary account." instead of the model text.
- Source inconsistency: the model documentation of `ResourceDrift.appArn` says `arn:partition:resiliencehub:region:account:app-assessment/app-id`; the Service Authorization Reference (AWS Resilience Hub, resource type `application`) (https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html, retrieved 2026-12-01) states "arn:${Partition}:resiliencehub:${Region}:${Account}:app/${AppId}"; `App.appArn` in the same model gives the format `arn:partition:resiliencehub:region:account:app/app-id` for an application ARN, and the same reference lists `app-assessment` (`app-assessment/${AppAssessmentId}`) as the resource type of an assessment, not of an application. The table keeps the model text.
- Source inconsistency: the model documentation of `Sort.field` says "To sort the list in descending order, set this field to False."; the AWS Resilience Hub API Reference (Sort, `field`) (https://docs.aws.amazon.com/resilience-hub/latest/APIReference/API_Sort.html, retrieved 2026-12-19) states "To sort the list in descending order, set this field to False. Type: String"; `field` is a string, and this text describes a boolean sort order, while the text of `ascending` (a boolean) describes the name of the field to sort by, so the two descriptions appear to be swapped; the API Reference page repeats the model text. The table keeps the model text.
- Source inconsistency: the model documentation of `Sort.ascending` says "Indicates the name or identifier of the field or attribute that should be used as the basis for sorting the metrics."; the AWS Resilience Hub API Reference (Sort, `ascending`) (https://docs.aws.amazon.com/resilience-hub/latest/APIReference/API_Sort.html, retrieved 2026-12-19) states "Indicates the name or identifier of the field or attribute that should be used as the basis for sorting the metrics. Type: Boolean"; `ascending` is a boolean, and this text describes the name of the field to sort by, while the text of `field` (a string) describes the sort order, so the two descriptions appear to be swapped; the API Reference page repeats the model text. The table keeps the model text.

## Related

- [README](README.md)
