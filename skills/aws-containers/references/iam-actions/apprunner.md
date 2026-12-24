---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html
---

# AWS App Runner IAM actions, resources and condition keys (`apprunner`)

## Signature / Usage

Use `apprunner:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `apprunner` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/apprunner/latest/dg/security_iam_id-based-policy-examples.html (lines 88-100 of its Markdown twin https://docs.aws.amazon.com/apprunner/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
  { "Version":"2012-10-17",
  "Statement": 
     [ { "Sid": "AllowCreateAppRunnerServiceWithNonProdConnections", 
         "Effect": "Allow",
         "Action": "apprunner:CreateService",
         "Resource": "*",
         "Condition": 
            { "ArnNotLike":
               {"apprunner:ConnectionArn":"arn:aws:apprunner:*:*:connection/prod/*"} 
            } 
       }
     ] 
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `apprunner:AssociateCustomDomain` | Grants permission to associate your own domain name with the AWS App Runner subdomain URL of your App Runner service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:CreateAutoScalingConfiguration` | Grants permission to create an AWS App Runner automatic scaling configuration resource | Write | autoscalingconfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:CreateConnection` | Grants permission to create an AWS App Runner connection resource | Write | connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:CreateObservabilityConfiguration` | Grants permission to create an AWS App Runner observability configuration resource | Write | observabilityconfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:CreateService` | Grants permission to create an AWS App Runner service resource | Write | autoscalingconfiguration, connection, observabilityconfiguration, service\*, vpcconnector | `apprunner:AutoScalingConfigurationArn`, `apprunner:ConnectionArn`, `apprunner:ObservabilityConfigurationArn`, `apprunner:VpcConnectorArn`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:CreateVpcConnector` | Grants permission to create an AWS App Runner VPC connector resource | Write | vpcconnector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:CreateVpcIngressConnection` | Grants permission to create an AWS App Runner VpcIngressConnection resource | Write | vpcingressconnection\* | `apprunner:ServiceArn`, `apprunner:VpcEndpointId`, `apprunner:VpcId`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:DeleteAutoScalingConfiguration` | Grants permission to delete an AWS App Runner automatic scaling configuration resource | Write | autoscalingconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DeleteConnection` | Grants permission to delete an AWS App Runner connection resource | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DeleteObservabilityConfiguration` | Grants permission to delete an AWS App Runner observability configuration resource | Write | observabilityconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DeleteService` | Grants permission to delete an AWS App Runner service resource | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DeleteVpcConnector` | Grants permission to delete an AWS App Runner VPC connector resource | Write | vpcconnector\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DeleteVpcIngressConnection` | Grants permission to delete an AWS App Runner VpcIngressConnection resource | Write | vpcingressconnection\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeAutoScalingConfiguration` | Grants permission to retrieve the description of an AWS App Runner automatic scaling configuration resource | Read | autoscalingconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeCustomDomains` | Grants permission to retrieve descriptions of custom domain names associated with an AWS App Runner service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeObservabilityConfiguration` | Grants permission to retrieve the description of an AWS App Runner observability configuration resource | Read | observabilityconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeOperation` | Grants permission to retrieve the description of an operation that occurred on an AWS App Runner service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeService` | Grants permission to retrieve the description of an AWS App Runner service resource | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeVpcConnector` | Grants permission to retrieve the description of an AWS App Runner VPC connector resource | Read | vpcconnector\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeVpcIngressConnection` | Grants permission to retrieve the description of an AWS App Runner VpcIngressConnection resource | Read | vpcingressconnection\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DisassociateCustomDomain` | Grants permission to disassociate a custom domain name from an AWS App Runner service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:ListAutoScalingConfigurations` | Grants permission to retrieve a list of AWS App Runner automatic scaling configurations in your AWS account | List | not listed | not listed |
| `apprunner:ListConnections` | Grants permission to retrieve a list of AWS App Runner connections in your AWS account | List | not listed | not listed |
| `apprunner:ListObservabilityConfigurations` | Grants permission to retrieve a list of AWS App Runner observability configurations in your AWS account | List | not listed | not listed |
| `apprunner:ListOperations` | Grants permission to retrieve a list of operations that occurred on an AWS App Runner service resource | List | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:ListServices` | Grants permission to retrieve a list of running AWS App Runner services in your AWS account | List | not listed | not listed |
| `apprunner:ListServicesForAutoScalingConfiguration` | Grants permission to retrieve a list of associated AppRunner services of an AWS App Runner automatic scaling configuration in your AWS account | List | autoscalingconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:ListTagsForResource` | Grants permission to list tags associated with an AWS App Runner resource | Read | autoscalingconfiguration, connection, observabilityconfiguration, service, vpcconnector | `aws:ResourceTag/${TagKey}` |
| `apprunner:ListVpcConnectors` | Grants permission to retrieve a list of AWS App Runner VPC connectors in your AWS account | List | not listed | not listed |
| `apprunner:ListVpcIngressConnections` | Grants permission to retrieve a list of AWS App Runner VpcIngressConnections in your AWS account | List | not listed | not listed |
| `apprunner:PauseService` | Grants permission to pause an active AWS App Runner service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:ResumeService` | Grants permission to resume an active AWS App Runner service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:StartDeployment` | Grants permission to initiate a manual deployemnt to an AWS App Runner service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:TagResource` | Grants permission to add tags to, or update tag values of, an AWS App Runner resource | Tagging, Write | autoscalingconfiguration, connection, observabilityconfiguration, service, vpcconnector, vpcingressconnection | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:UntagResource` | Grants permission to remove tags from an AWS App Runner resource | Tagging, Write | autoscalingconfiguration, connection, observabilityconfiguration, service, vpcconnector, vpcingressconnection | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `apprunner:UpdateDefaultAutoScalingConfiguration` | Grants permission to update an AWS App Runner automatic scaling configuration to be the default in your AWS account | Write | autoscalingconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:UpdateService` | Grants permission to update an AWS App Runner service resource | Write | autoscalingconfiguration, connection, observabilityconfiguration, service\*, vpcconnector | `apprunner:AutoScalingConfigurationArn`, `apprunner:ConnectionArn`, `apprunner:ObservabilityConfigurationArn`, `apprunner:VpcConnectorArn`, `aws:ResourceTag/${TagKey}` |
| `apprunner:UpdateVpcIngressConnection` | Grants permission to update an AWS App Runner VpcIngressConnection resource | Write | vpcingressconnection\* | `apprunner:VpcEndpointId`, `apprunner:VpcId`, `aws:ResourceTag/${TagKey}` |
| `apprunner:AssociateWebAcl` | Grants permission to associate the service with an AWS WAF web ACL | Write | service\*, webacl\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DescribeWebAclForService` | Grants permission to get the AWS WAF web ACL that is associated with an AWS App Runner service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:DisassociateWebAcl` | Grants permission to disassociate the service with an AWS WAF web ACL | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `apprunner:ListAssociatedServicesForWebAcl` | Grants permission to list the services that are associated with an AWS WAF web ACL | List | webacl\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `autoscalingconfiguration` | `arn:${Partition}:apprunner:${Region}:${Account}:autoscalingconfiguration/${AutoscalingConfigurationName}/${AutoscalingConfigurationVersion}/${AutoscalingConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `connection` | `arn:${Partition}:apprunner:${Region}:${Account}:connection/${ConnectionName}/${ConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `observabilityconfiguration` | `arn:${Partition}:apprunner:${Region}:${Account}:observabilityconfiguration/${ObservabilityConfigurationName}/${ObservabilityConfigurationVersion}/${ObservabilityConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:apprunner:${Region}:${Account}:service/${ServiceName}/${ServiceId}` | `aws:ResourceTag/${TagKey}` |
| `vpcconnector` | `arn:${Partition}:apprunner:${Region}:${Account}:vpcconnector/${VpcConnectorName}/${VpcConnectorVersion}/${VpcConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `vpcingressconnection` | `arn:${Partition}:apprunner:${Region}:${Account}:vpcingressconnection/${VpcIngressConnectionName}/${VpcIngressConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `webacl` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/webacl/${Name}/${Id}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `apprunner:AutoScalingConfigurationArn` | Filters access by the CreateService and UpdateService actions based on the ARN of an associated AutoScalingConfiguration resource | ARN |
| `apprunner:ConnectionArn` | Filters access by the CreateService and UpdateService actions based on the ARN of an associated Connection resource | ARN |
| `apprunner:ObservabilityConfigurationArn` | Filters access by the CreateService and UpdateService actions based on the ARN of an associated ObservabilityConfiguration resource | ARN |
| `apprunner:ServiceArn` | Filters access by the CreateVpcIngressConnection action based on the ARN of an associated Service resource | ARN |
| `apprunner:VpcConnectorArn` | Filters access by the CreateService and UpdateService actions based on the ARN of an associated VpcConnector resource | ARN |
| `apprunner:VpcEndpointId` | Filters access by the CreateVpcIngressConnection and UpdateVpcIngressConnection actions based on the VPC Endpoint in the request | String |
| `apprunner:VpcId` | Filters access by the CreateVpcIngressConnection and UpdateVpcIngressConnection actions based on the VPC in the request | String |
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateCustomDomain` | not listed | `apprunner:AssociateCustomDomain` |
| `CreateAutoScalingConfiguration` | not listed | `apprunner:CreateAutoScalingConfiguration`, `apprunner:TagResource` |
| `CreateConnection` | not listed | `apprunner:CreateConnection`, `apprunner:TagResource` |
| `CreateObservabilityConfiguration` | not listed | `apprunner:CreateObservabilityConfiguration`, `apprunner:TagResource` |
| `CreateService` | not listed | `apprunner:CreateService`, `apprunner:TagResource`, `iam:PassRole` |
| `CreateVpcConnector` | not listed | `apprunner:CreateVpcConnector`, `apprunner:TagResource` |
| `CreateVpcIngressConnection` | not listed | `apprunner:CreateVpcIngressConnection`, `apprunner:TagResource` |
| `DeleteAutoScalingConfiguration` | not listed | `apprunner:DeleteAutoScalingConfiguration` |
| `DeleteConnection` | not listed | `apprunner:DeleteConnection` |
| `DeleteObservabilityConfiguration` | not listed | `apprunner:DeleteObservabilityConfiguration` |
| `DeleteService` | not listed | `apprunner:DeleteService`, `apprunner:DisassociateCustomDomain` |
| `DeleteVpcConnector` | not listed | `apprunner:DeleteVpcConnector` |
| `DeleteVpcIngressConnection` | not listed | `apprunner:DeleteVpcIngressConnection` |
| `DescribeAutoScalingConfiguration` | not listed | `apprunner:DescribeAutoScalingConfiguration` |
| `DescribeCustomDomains` | not listed | `apprunner:DescribeCustomDomains` |
| `DescribeObservabilityConfiguration` | not listed | `apprunner:DescribeObservabilityConfiguration` |
| `DescribeService` | not listed | `apprunner:DescribeService` |
| `DescribeVpcConnector` | not listed | `apprunner:DescribeVpcConnector` |
| `DescribeVpcIngressConnection` | not listed | `apprunner:DescribeVpcIngressConnection` |
| `DisassociateCustomDomain` | not listed | `apprunner:DisassociateCustomDomain` |
| `ListAutoScalingConfigurations` | not listed | `apprunner:ListAutoScalingConfigurations` |
| `ListConnections` | not listed | `apprunner:ListConnections` |
| `ListObservabilityConfigurations` | not listed | `apprunner:ListObservabilityConfigurations` |
| `ListOperations` | not listed | `apprunner:ListOperations` |
| `ListServices` | not listed | `apprunner:ListServices` |
| `ListServicesForAutoScalingConfiguration` | not listed | `apprunner:ListServicesForAutoScalingConfiguration` |
| `ListTagsForResource` | not listed | `apprunner:ListTagsForResource` |
| `ListVpcConnectors` | not listed | `apprunner:ListVpcConnectors` |
| `ListVpcIngressConnections` | not listed | `apprunner:ListVpcIngressConnections` |
| `PauseService` | not listed | `apprunner:PauseService` |
| `ResumeService` | not listed | `apprunner:ResumeService` |
| `StartDeployment` | not listed | `apprunner:StartDeployment` |
| `TagResource` | not listed | `apprunner:TagResource` |
| `UntagResource` | not listed | `apprunner:UntagResource` |
| `UpdateDefaultAutoScalingConfiguration` | not listed | `apprunner:UpdateDefaultAutoScalingConfiguration` |
| `UpdateService` | not listed | `apprunner:UpdateService`, `iam:PassRole` |
| `UpdateVpcIngressConnection` | not listed | `apprunner:UpdateVpcIngressConnection` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/apprunner/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/apprunner/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 88-100 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{arn:aws:}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
