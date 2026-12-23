---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html
---

# AWS Compute Optimizer IAM actions, resources and condition keys (`compute-optimizer`)

## Signature / Usage

Use `compute-optimizer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `compute-optimizer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html (lines 477-486 of its Markdown twin https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": "compute-optimizer:*",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `compute-optimizer:DeleteRecommendationPreferences` | Grants permission to delete recommendation preferences | Write | not listed | `compute-optimizer:ResourceType` |
| `compute-optimizer:DescribeRecommendationExportJobs` | Grants permission to view the status of recommendation export jobs | List | not listed | not listed |
| `compute-optimizer:ExportAutoScalingGroupRecommendations` | Grants permission to export AutoScaling group recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportEBSVolumeRecommendations` | Grants permission to export EBS volume recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportEC2InstanceRecommendations` | Grants permission to export EC2 instance recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportECSServiceRecommendations` | Grants permission to export ECS service recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportIdleRecommendations` | Grants permission to export idle recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportLambdaFunctionRecommendations` | Grants permission to export Lambda function recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:ExportLicenseRecommendations` | Grants permission to export license recommendations to S3 for the provided account(s) | Write | not listed | not listed |
| `compute-optimizer:ExportRDSDatabaseRecommendations` | Grants permission to export rds recommendations to S3 for the provided accounts | Write | not listed | not listed |
| `compute-optimizer:GetAutoScalingGroupRecommendations` | Grants permission to get recommendations for the provided AutoScaling groups | List | not listed | not listed |
| `compute-optimizer:GetEBSVolumeRecommendations` | Grants permission to get recommendations for the provided EBS volumes | List | not listed | not listed |
| `compute-optimizer:GetEC2InstanceRecommendations` | Grants permission to get recommendations for the provided EC2 instances | List | not listed | not listed |
| `compute-optimizer:GetEC2RecommendationProjectedMetrics` | Grants permission to get the recommendation projected metrics of the specified instance | List | not listed | not listed |
| `compute-optimizer:GetECSServiceRecommendationProjectedMetrics` | Grants permission to get the recommendation projected metrics of the specified ECS service | List | not listed | not listed |
| `compute-optimizer:GetECSServiceRecommendations` | Grants permission to get recommendations for the provided ECS services | List | not listed | not listed |
| `compute-optimizer:GetEffectiveRecommendationPreferences` | Grants permission to get recommendation preferences that are in effect | Read | not listed | `compute-optimizer:ResourceType` |
| `compute-optimizer:GetEnrollmentStatus` | Grants permission to get the enrollment status for the specified account | List | not listed | not listed |
| `compute-optimizer:GetEnrollmentStatusesForOrganization` | Grants permission to get the enrollment statuses for member accounts of the organization | List | not listed | not listed |
| `compute-optimizer:GetIdleRecommendations` | Grants permission to get idle recommendations for the specified account(s) | List | not listed | not listed |
| `compute-optimizer:GetLambdaFunctionRecommendations` | Grants permission to get recommendations for the provided Lambda functions | List | not listed | not listed |
| `compute-optimizer:GetLicenseRecommendations` | Grants permission to get license recommendations for the specified account(s) | List | not listed | not listed |
| `compute-optimizer:GetRDSDatabaseRecommendationProjectedMetrics` | Grants permission to get the recommendation projected metrics of the specified instance | List | not listed | not listed |
| `compute-optimizer:GetRDSDatabaseRecommendations` | Grants permission to get rds recommendations for the specified account(s) | List | not listed | not listed |
| `compute-optimizer:GetRecommendationPreferences` | Grants permission to get recommendation preferences | Read | not listed | `compute-optimizer:ResourceType` |
| `compute-optimizer:GetRecommendationSummaries` | Grants permission to get the recommendation summaries for the specified account(s) | List | not listed | not listed |
| `compute-optimizer:PutRecommendationPreferences` | Grants permission to put recommendation preferences | Write | not listed | `compute-optimizer:ResourceType` |
| `compute-optimizer:UpdateEnrollmentStatus` | Grants permission to update the enrollment status | Write | not listed | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `compute-optimizer:ResourceType` | Filters access by the resource type | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteRecommendationPreferences` | not listed | `compute-optimizer:DeleteRecommendationPreferences` |
| `DescribeRecommendationExportJobs` | not listed | `compute-optimizer:DescribeRecommendationExportJobs` |
| `ExportAutoScalingGroupRecommendations` | not listed | `compute-optimizer:ExportAutoScalingGroupRecommendations`, `compute-optimizer:GetAutoScalingGroupRecommendations`, `autoscaling:DescribeAutoScalingGroups` |
| `ExportEBSVolumeRecommendations` | not listed | `compute-optimizer:ExportEBSVolumeRecommendations`, `compute-optimizer:GetEBSVolumeRecommendations`, `ec2:DescribeVolumes` |
| `ExportEC2InstanceRecommendations` | not listed | `compute-optimizer:ExportEC2InstanceRecommendations`, `compute-optimizer:GetEC2InstanceRecommendations`, `ec2:DescribeInstances` |
| `ExportECSServiceRecommendations` | not listed | `compute-optimizer:ExportECSServiceRecommendations`, `compute-optimizer:GetECSServiceRecommendations`, `ecs:ListClusters`, `ecs:ListServices` |
| `ExportIdleRecommendations` | not listed | `compute-optimizer:ExportIdleRecommendations`, `compute-optimizer:GetIdleRecommendations` |
| `ExportLambdaFunctionRecommendations` | not listed | `compute-optimizer:ExportLambdaFunctionRecommendations`, `compute-optimizer:GetLambdaFunctionRecommendations`, `lambda:ListFunctions`, `lambda:ListProvisionedConcurrencyConfigs` |
| `ExportLicenseRecommendations` | not listed | `compute-optimizer:ExportLicenseRecommendations`, `compute-optimizer:GetLicenseRecommendations`, `ec2:DescribeInstances` |
| `ExportRDSDatabaseRecommendations` | not listed | `compute-optimizer:ExportRDSDatabaseRecommendations`, `compute-optimizer:GetRDSDatabaseRecommendations`, `rds:DescribeDBClusters`, `rds:DescribeDBInstances` |
| `GetAutoScalingGroupRecommendations` | not listed | `compute-optimizer:GetAutoScalingGroupRecommendations`, `autoscaling:DescribeAutoScalingGroups` |
| `GetEBSVolumeRecommendations` | not listed | `compute-optimizer:GetEBSVolumeRecommendations`, `ec2:DescribeVolumes` |
| `GetEC2InstanceRecommendations` | not listed | `compute-optimizer:GetEC2InstanceRecommendations`, `ec2:DescribeInstances` |
| `GetEC2RecommendationProjectedMetrics` | not listed | `compute-optimizer:GetEC2RecommendationProjectedMetrics`, `ec2:DescribeInstances` |
| `GetECSServiceRecommendationProjectedMetrics` | not listed | `compute-optimizer:GetECSServiceRecommendationProjectedMetrics` |
| `GetECSServiceRecommendations` | not listed | `compute-optimizer:GetECSServiceRecommendations`, `ecs:ListClusters`, `ecs:ListServices` |
| `GetEffectiveRecommendationPreferences` | not listed | `compute-optimizer:GetEffectiveRecommendationPreferences`, `autoscaling:DescribeAutoScalingGroups`, `autoscaling:DescribeAutoScalingInstances`, `ec2:DescribeInstances` |
| `GetEnrollmentStatus` | not listed | `compute-optimizer:GetEnrollmentStatus` |
| `GetEnrollmentStatusesForOrganization` | not listed | `compute-optimizer:GetEnrollmentStatusesForOrganization`, `organizations:ListAccounts` |
| `GetIdleRecommendations` | not listed | `compute-optimizer:GetIdleRecommendations` |
| `GetLambdaFunctionRecommendations` | not listed | `compute-optimizer:GetLambdaFunctionRecommendations`, `lambda:ListFunctions`, `lambda:ListProvisionedConcurrencyConfigs` |
| `GetLicenseRecommendations` | not listed | `compute-optimizer:GetLicenseRecommendations`, `ec2:DescribeInstances` |
| `GetRDSDatabaseRecommendationProjectedMetrics` | not listed | `compute-optimizer:GetRDSDatabaseRecommendationProjectedMetrics`, `rds:DescribeDBInstances` |
| `GetRDSDatabaseRecommendations` | not listed | `compute-optimizer:GetRDSDatabaseRecommendations`, `rds:DescribeDBClusters`, `rds:DescribeDBInstances` |
| `GetRecommendationPreferences` | not listed | `compute-optimizer:GetRecommendationPreferences` |
| `GetRecommendationSummaries` | not listed | `compute-optimizer:GetRecommendationSummaries` |
| `PutRecommendationPreferences` | not listed | `compute-optimizer:PutRecommendationPreferences` |
| `UpdateEnrollmentStatus` | not listed | `compute-optimizer:UpdateEnrollmentStatus` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/compute-optimizer/latest/ug/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
