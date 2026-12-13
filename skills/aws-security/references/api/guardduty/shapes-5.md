---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty data types (guardduty) (part 5/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `guardduty`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json#L28030-L28043 (shape `UnprocessedDataSourcesResult`, lines 28030-28043 of the model file, verbatim):

```json
    "com.amazonaws.guardduty#UnprocessedDataSourcesResult": {
      "type": "structure",
      "members": {
        "MalwareProtection": {
          "target": "com.amazonaws.guardduty#MalwareProtectionConfigurationResult",
          "traits": {
            "smithy.api#jsonName": "malwareProtection"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies the names of the data sources that couldn't be enabled.</p>"
      }
    },
```

## Options / Props

### Finding

- Kind: structure
- Contains information about the finding that is generated when abnormal or suspicious activity is detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes |  | The ID of the account in which the finding was generated. |
| `Arn` | string | yes |  | The ARN of the finding. |
| `Confidence` | double | no |  | The confidence score for the finding. |
| `CreatedAt` | string | yes |  | The time and date when the finding was created. |
| `Description` | string | no |  | The description of the finding. |
| `Id` | string | yes |  | The ID of the finding. |
| `Partition` | string | no |  | The partition associated with the finding. |
| `Region` | string | yes |  | The Region where the finding was generated. For findings generated from [Global Service Events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html#cloudtrail-concepts-global-service-events), the Region value in the finding might differ from the Region where GuardDuty identifies the potential threat. For more information, see [How GuardDuty handles Amazon Web Services CloudTrail global events](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html#cloudtrail_global) in the Amazon GuardDuty User Guide. |
| `Resource` | [Resource](shapes-5.md#resource) | yes |  |  |
| `SchemaVersion` | string | yes |  | The version of the schema used for the finding. |
| `Service` | [Service](shapes-4.md#service) | no |  |  |
| `Severity` | double | yes |  | The severity of the finding. |
| `Title` | string | no |  | The title of the finding. |
| `Type` | string | yes | length 1..100 | The type of finding. |
| `UpdatedAt` | string | yes |  | The time and date when the finding was last updated. |
| `AssociatedAttackSequenceArn` | string | no |  | Amazon Resource Name (ARN) associated with the attack sequence finding. |
| `CustomDetectionRuleName` | string | no |  | The name of the custom detection rule that generated this finding. |

### LambdaDetails

- Kind: structure
- Information about the Lambda function involved in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | no |  | Amazon Resource Name (ARN) of the Lambda function. |
| `FunctionName` | string | no |  | Name of the Lambda function. |
| `Description` | string | no |  | Description of the Lambda function. |
| `LastModifiedAt` | timestamp | no |  | The timestamp when the Lambda function was last modified. This field is in the UTC date string format `(2023-03-22T19:37:20.168Z)`. |
| `RevisionId` | string | no |  | The revision ID of the Lambda function version. |
| `FunctionVersion` | string | no |  | The version of the Lambda function. |
| `Role` | string | no |  | The execution role of the Lambda function. |
| `VpcConfig` | [VpcConfig](shapes-4.md#vpcconfig) | no |  | Amazon Virtual Private Cloud configuration details associated with your Lambda function. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | A list of tags attached to this resource, listed in the format of `key`:`value` pair. |

### Resource

- Kind: structure
- Contains information about the Amazon Web Services resource associated with the activity that prompted GuardDuty to generate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyDetails` | [AccessKeyDetails](shapes-1.md#accesskeydetails) | no |  | The IAM access key details (user information) of a user that engaged in the activity that prompted GuardDuty to generate a finding. |
| `S3BucketDetails` | list<[S3BucketDetail](shapes-4.md#s3bucketdetail)> | no |  | Contains information on the S3 bucket. |
| `InstanceDetails` | [InstanceDetails](shapes-4.md#instancedetails) | no |  | The information about the EC2 instance associated with the activity that prompted GuardDuty to generate a finding. |
| `EksClusterDetails` | [EksClusterDetails](shapes-4.md#eksclusterdetails) | no |  | Details about the EKS cluster involved in a Kubernetes finding. |
| `KubernetesDetails` | [KubernetesDetails](shapes-4.md#kubernetesdetails) | no |  | Details about the Kubernetes user and workload involved in a Kubernetes finding. |
| `ResourceType` | string | no |  | The type of Amazon Web Services resource. |
| `EbsVolumeDetails` | [EbsVolumeDetails](shapes-4.md#ebsvolumedetails) | no |  | Contains list of scanned and skipped EBS volumes with details. |
| `EcsClusterDetails` | [EcsClusterDetails](shapes-4.md#ecsclusterdetails) | no |  | Contains information about the details of the ECS Cluster. |
| `ContainerDetails` | [Container](shapes-4.md#container) | no |  |  |
| `LambdaDetails` | [LambdaDetails](shapes-5.md#lambdadetails) | no |  | Contains information about the Lambda function that was involved in a finding. |
| `RdsDbInstanceDetails` | [RdsDbInstanceDetails](shapes-4.md#rdsdbinstancedetails) | no |  | Contains information about the database instance to which an anomalous login attempt was made. |
| `RdsLimitlessDbDetails` | [RdsLimitlessDbDetails](shapes-4.md#rdslimitlessdbdetails) | no |  | Contains information about the RDS Limitless database that was involved in a GuardDuty finding. |
| `RdsDbUserDetails` | [RdsDbUserDetails](shapes-3.md#rdsdbuserdetails) | no |  | Contains information about the user details through which anomalous login attempt was made. |
| `EbsSnapshotDetails` | [EbsSnapshotDetails](shapes-1.md#ebssnapshotdetails) | no |  | Contains details about the EBS snapshot that was scanned. |
| `Ec2ImageDetails` | [Ec2ImageDetails](shapes-1.md#ec2imagedetails) | no |  | Contains details about the EC2 image that was scanned. |
| `RecoveryPointDetails` | [RecoveryPointDetails](shapes-3.md#recoverypointdetails) | no |  | Contains details about the backup recovery point that was scanned. |
| `BedrockGuardrailDetails` | [BedrockGuardrailDetails](shapes-2.md#bedrockguardraildetails) | no |  | Contains information about the Bedrock guardrail that was involved in a finding. |
| `ModelDetails` | list<[ModelDetail](shapes-2.md#modeldetail)> | no |  | Contains information about the AI models involved in a finding. |

### UnprocessedDataSourcesResult

- Kind: structure
- Specifies the names of the data sources that couldn't be enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MalwareProtection` | [MalwareProtectionConfigurationResult](shapes-3.md#malwareprotectionconfigurationresult) | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
