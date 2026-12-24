---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html
---

# Amazon EMR on EKS (EMR Containers) IAM actions, resources and condition keys (`emr-containers`)

## Signature / Usage

Use `emr-containers:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `emr-containers` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-iam.html (lines 122-139 of its Markdown twin https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-iam.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "emr-containers:StartJobRun",
        "emr-containers:ListJobRuns",
        "emr-containers:DescribeJobRun",
        "emr-containers:CancelJobRun"
      ],
      "Resource": [
        "*"
      ],
      "Sid": "AllowEMRCONTAINERSStartjobrun"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `emr-containers:CancelJobRun` | Grants permission to cancel a job run | Write | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:CreateCertificate` | Grants permission to call the CreateCertificate method to accept the CertificateSigningRequest, and return the signed certificate | Write | not listed | not listed |
| `emr-containers:CreateJobTemplate` | Grants permission to create a job template | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `emr-containers:CreateManagedEndpoint` | Grants permission to create a managed endpoint | Write | virtualCluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `emr-containers:ExecutionRoleArn` |
| `emr-containers:CreateSecurityConfiguration` | Grants permission to create a security configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `emr-containers:CreateVirtualCluster` | Grants permission to create a virtual cluster | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `emr-containers:DeleteJobTemplate` | Grants permission to delete a job template | Write | jobTemplate\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DeleteManagedEndpoint` | Grants permission to delete a managed endpoint | Write | managedEndpoint\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DeleteSecurityConfiguration` | Grants permission to delete a security configuration | Write | securityConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DeleteVirtualCluster` | Grants permission to delete a virtual cluster | Write | virtualCluster\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DescribeJobRun` | Grants permission to describe a job run | Read | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DescribeJobTemplate` | Grants permission to describe a job template | Read | jobTemplate\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DescribeManagedEndpoint` | Grants permission to describe a managed endpoint | Read | managedEndpoint\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DescribeSecurityConfiguration` | Grants permission to describe a security configuration | Read | securityConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:DescribeVirtualCluster` | Grants permission to describe a virtual cluster | Read | virtualCluster\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:GetManagedEndpointSessionCredentials` | Grants permission to generate a session token used to connect to a managed endpoint | Write | managedEndpoint\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:ListJobRuns` | Grants permission to list job runs associated with a virtual cluster | List | virtualCluster\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:ListJobTemplates` | Grants permission to list job templates | List | not listed | not listed |
| `emr-containers:ListManagedEndpoints` | Grants permission to list managed endpoints associated with a virtual cluster | List | virtualCluster\* | `aws:ResourceTag/${TagKey}` |
| `emr-containers:ListSecurityConfigurations` | Grants permission to list security configurations | List | not listed | not listed |
| `emr-containers:ListTagsForResource` | Grants permission to list tags for the specified resource | List | jobRun, jobTemplate, managedEndpoint, securityConfiguration, virtualCluster | `aws:ResourceTag/${TagKey}` |
| `emr-containers:ListVirtualClusters` | Grants permission to list virtual clusters | List | not listed | not listed |
| `emr-containers:StartJobRun` | Grants permission to start a job run | Write | virtualCluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `emr-containers:ExecutionRoleArn`, `emr-containers:JobTemplateArn` |
| `emr-containers:TagResource` | Grants permission to tag the specified resource | Tagging, Write | jobRun, jobTemplate, managedEndpoint, securityConfiguration, virtualCluster | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `emr-containers:UntagResource` | Grants permission to untag the specified resource | Tagging, Write | jobRun, jobTemplate, managedEndpoint, securityConfiguration, virtualCluster | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `jobRun` | `arn:${Partition}:emr-containers:${Region}:${Account}:/virtualclusters/${VirtualClusterId}/jobruns/${JobRunId}` | `aws:ResourceTag/${TagKey}` |
| `jobTemplate` | `arn:${Partition}:emr-containers:${Region}:${Account}:/jobtemplates/${JobTemplateId}` | `aws:ResourceTag/${TagKey}` |
| `managedEndpoint` | `arn:${Partition}:emr-containers:${Region}:${Account}:/virtualclusters/${VirtualClusterId}/endpoints/${EndpointId}` | `aws:ResourceTag/${TagKey}` |
| `securityConfiguration` | `arn:${Partition}:emr-containers:${Region}:${Account}:/securityconfigurations/${SecurityConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `virtualCluster` | `arn:${Partition}:emr-containers:${Region}:${Account}:/virtualclusters/${VirtualClusterId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs present in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys present in the request | ArrayOfString |
| `emr-containers:ExecutionRoleArn` | Filters access by the execution role arn present in the request | ARN |
| `emr-containers:JobTemplateArn` | Filters access by the job template arn present in the request | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelJobRun` | not listed | `emr-containers:CancelJobRun` |
| `CreateJobTemplate` | not listed | `emr-containers:CreateJobTemplate`, `emr-containers:TagResource` |
| `CreateManagedEndpoint` | not listed | `emr-containers:CreateManagedEndpoint`, `emr-containers:TagResource`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateSecurityGroup`, `ec2:DeleteSecurityGroup`, `ec2:RevokeSecurityGroupEgress`, `ec2:RevokeSecurityGroupIngress`, `iam:PassRole` |
| `CreateSecurityConfiguration` | not listed | `emr-containers:CreateSecurityConfiguration`, `emr-containers:TagResource` |
| `CreateVirtualCluster` | not listed | `emr-containers:CreateVirtualCluster`, `emr-containers:TagResource` |
| `DeleteJobTemplate` | not listed | `emr-containers:DeleteJobTemplate` |
| `DeleteManagedEndpoint` | not listed | `emr-containers:DeleteManagedEndpoint`, `ec2:DeleteSecurityGroup`, `ec2:RevokeSecurityGroupEgress`, `ec2:RevokeSecurityGroupIngress` |
| `DeleteSecurityConfiguration` | not listed | `emr-containers:DeleteSecurityConfiguration` |
| `DeleteVirtualCluster` | not listed | `emr-containers:DeleteVirtualCluster`, `eks:AssociateAccessPolicy`, `eks:DeleteAccessEntry`, `eks:DescribeAccessEntry`, `eks:DisassociateAccessPolicy`, `eks:ListAssociatedAccessPolicies` |
| `DescribeJobRun` | not listed | `emr-containers:DescribeJobRun` |
| `DescribeJobTemplate` | not listed | `emr-containers:DescribeJobTemplate` |
| `DescribeManagedEndpoint` | not listed | `emr-containers:DescribeManagedEndpoint` |
| `DescribeSecurityConfiguration` | not listed | `emr-containers:DescribeSecurityConfiguration` |
| `DescribeVirtualCluster` | not listed | `emr-containers:DescribeVirtualCluster` |
| `GetManagedEndpointSessionCredentials` | not listed | `emr-containers:GetManagedEndpointSessionCredentials` |
| `ListJobRuns` | not listed | `emr-containers:ListJobRuns` |
| `ListJobTemplates` | not listed | `emr-containers:ListJobTemplates` |
| `ListManagedEndpoints` | not listed | `emr-containers:ListManagedEndpoints` |
| `ListSecurityConfigurations` | not listed | `emr-containers:ListSecurityConfigurations` |
| `ListTagsForResource` | not listed | `emr-containers:ListTagsForResource` |
| `ListVirtualClusters` | not listed | `emr-containers:ListVirtualClusters` |
| `StartJobRun` | not listed | `emr-containers:DescribeJobTemplate`, `emr-containers:StartJobRun`, `emr-containers:TagResource`, `iam:PassRole` |
| `TagResource` | not listed | `emr-containers:TagResource` |
| `UntagResource` | not listed | `emr-containers:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
