---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html
---

# Amazon VPC Lattice IAM actions, resources and condition keys (`vpc-lattice`)

## Signature / Usage

Use `vpc-lattice:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `vpc-lattice` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_id-based-policies.html (lines 185-196 of its Markdown twin https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_id-based-policies.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Action": [
            "vpc-lattice:TagResource"
         ],
         "Resource": "arn:aws:vpc-lattice:us-west-2:123456789012:*/*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `vpc-lattice:CreateAccessLogSubscription` | Grants permission to create an access log subscription | Write | AccessLogSubscription\*, ResourceConfiguration, Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:CreateListener` | Grants permission to create a listener | Write | Listener\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:CreateResourceConfiguration` | Grants permission to create a resource configuration | Write | DomainVerification, ResourceConfiguration, ResourceGateway | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName`, `vpc-lattice:VpcId` |
| `vpc-lattice:CreateResourceGateway` | Grants permission to create a resource gateway | Write | ResourceGateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:CreateRule` | Grants permission to create a rule | Write | Rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:CreateService` | Grants permission to create a service | Write | Service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:CreateServiceNetwork` | Grants permission to create a service network | Write | ServiceNetwork\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:CreateServiceNetworkResourceAssociation` | Grants permission to create an association between a service network and a resource | Write | ResourceConfiguration\*, ServiceNetwork\*, ServiceNetworkResourceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:AuthType` |
| `vpc-lattice:CreateServiceNetworkServiceAssociation` | Grants permission to create a service network and service association | Write | Service\*, ServiceNetwork\*, ServiceNetworkServiceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType`, `vpc-lattice:ServiceArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:CreateServiceNetworkVpcAssociation` | Grants permission to create a service network and VPC association | Write | ServiceNetwork\*, ServiceNetworkVpcAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:VpcId` |
| `vpc-lattice:CreateTargetGroup` | Grants permission to create a target group | Write | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:DeleteAccessLogSubscription` | Grants permission to delete an access log subscription | Write | AccessLogSubscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:DeleteAuthPolicy` | Grants permission to delete an auth policy | Permissions management, Write | Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:DeleteDomainVerification` | Grants permission to delete a domain verification | Write | DomainVerification\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName` |
| `vpc-lattice:DeleteListener` | Grants permission to delete a listener | Write | Listener\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:DeleteResourceConfiguration` | Grants permission to delete a resource configuration | Write | ResourceConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:DeleteResourceEndpointAssociation` | Grants permission to delete a resource endpoint association | Write | ResourceEndpointAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:VpcEndpointId` |
| `vpc-lattice:DeleteResourceGateway` | Grants permission to delete a resource gateway | Write | ResourceGateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:DeleteResourcePolicy` | Grants permission to delete a resource policy | Write | ResourceConfiguration, Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:DeleteRule` | Grants permission to delete a rule | Write | Rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:DeleteService` | Grants permission to delete a service | Write | Service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:DeleteServiceNetwork` | Grants permission to delete a service network | Write | ServiceNetwork\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:DeleteServiceNetworkResourceAssociation` | Grants permission to delete the association between a service network and resource | Write | ServiceNetworkResourceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:DeleteServiceNetworkServiceAssociation` | Grants permission to delete a service network service association | Write | ServiceNetworkServiceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ServiceArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:DeleteServiceNetworkVpcAssociation` | Grants permission to delete a service network and VPC association | Write | ServiceNetworkVpcAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:VpcId` |
| `vpc-lattice:DeleteTargetGroup` | Grants permission to delete a target group | Write | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:DeregisterTargets` | Grants permission to deregister targets from a target group | Write | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:GetAccessLogSubscription` | Grants permission to get information about an access log subscription | Read | AccessLogSubscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:GetAuthPolicy` | Grants permission to get information about an auth policy | Read | Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:GetDomainVerification` | Grants permission to get information about a domain verification | Read | DomainVerification\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName` |
| `vpc-lattice:GetListener` | Grants permission to get information about a listener | Read | Listener\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:GetResourceConfiguration` | Grants permission to get information about a resource configuration | Read | ResourceConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:GetResourceGateway` | Grants permission to get information about a resource gateway | Read | ResourceGateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:GetResourcePolicy` | Grants permission to get information about a resource policy | Read | ResourceConfiguration, Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:GetRule` | Grants permission to get information about a rule | Read | Rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:GetService` | Grants permission to get information about a service | Read | Service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:GetServiceNetwork` | Grants permission to get information about a service network | Read | ServiceNetwork\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:GetServiceNetworkResourceAssociation` | Grants permission to get information about an association between a service network and resource configuration | Read | ServiceNetworkResourceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:GetServiceNetworkServiceAssociation` | Grants permission to get information about a service network and service association | Read | ServiceNetworkServiceAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ServiceArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:GetServiceNetworkVpcAssociation` | Grants permission to get information about a service network and VPC association | Read | ServiceNetworkVpcAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:VpcId` |
| `vpc-lattice:GetTargetGroup` | Grants permission to get information about a target group | Read | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:ListAccessLogSubscriptions` | Grants permission to list some or all access log subscriptions about a service network or a service | List | not listed | not listed |
| `vpc-lattice:ListDomainVerifications` | Grants permission to list some or all domain verifications | List | not listed | not listed |
| `vpc-lattice:ListListeners` | Grants permission to list some or all listeners | List | not listed | not listed |
| `vpc-lattice:ListResourceConfigurations` | Grants permission to list some or all resource configurations | List | not listed | not listed |
| `vpc-lattice:ListResourceEndpointAssociations` | Grants permission to list some or all associations between a resource configuration and VPC endpoint | List | not listed | `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:VpcEndpointId` |
| `vpc-lattice:ListResourceGateways` | Grants permission to list some or all resource gateways | List | not listed | not listed |
| `vpc-lattice:ListRules` | Grants permission to list some or all rules | List | not listed | not listed |
| `vpc-lattice:ListServiceNetworkResourceAssociations` | Grants permission to list some or all associations between a service network and resource configuration | List | not listed | not listed |
| `vpc-lattice:ListServiceNetworkServiceAssociations` | Grants permission to list some or all service network and service associations | List | not listed | `vpc-lattice:ServiceArn`, `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:ListServiceNetworkVpcAssociations` | Grants permission to list some or all service network and VPC associations | List | not listed | `vpc-lattice:ServiceNetworkArn` |
| `vpc-lattice:ListServiceNetworkVpcEndpointAssociations` | Grants permission to list some or all associations between a service network and VPC endpoint | List | not listed | not listed |
| `vpc-lattice:ListServiceNetworks` | Grants permission to list the service networks owned by a caller account or shared with the caller account | List | not listed | not listed |
| `vpc-lattice:ListServices` | Grants permission to list the services owned by a caller account or shared with the caller account | List | not listed | not listed |
| `vpc-lattice:ListTagsForResource` | Grants permission to list tags for a vpc-lattice resource | Read | not listed | not listed |
| `vpc-lattice:ListTargetGroups` | Grants permission to list some or all target groups | List | not listed | not listed |
| `vpc-lattice:ListTargets` | Grants permission to list some or all targets in a target group | List | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:PutAuthPolicy` | Grants permission to create or update the auth policy for a service network or a service | Permissions management, Write | Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:PutResourcePolicy` | Grants permission to create a resource policy for a resource configuration, service, or service network | Write | ResourceConfiguration, Service, ServiceNetwork | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:RegisterTargets` | Grants permission to register targets to a target group | Write | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:StartDomainVerification` | Grants permission to start a domain verification | Write | DomainVerification\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName` |
| `vpc-lattice:TagResource` | Grants permission to tag a vpc-lattice resource | Tagging, Write | AccessLogSubscription, DomainVerification, Listener, ResourceConfiguration, ResourceEndpointAssociation, ResourceGateway, Rule, Service, ServiceNetwork, ServiceNetworkResourceAssociation, ServiceNetworkServiceAssociation, ServiceNetworkVpcAssociation, TargetGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:CreateAction`, `vpc-lattice:DomainName`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:VpcEndpointId`, `vpc-lattice:VpcId`, `vpc-lattice:AuthType`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:ServiceArn`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds` |
| `vpc-lattice:UntagResource` | Grants permission to untag a vpc-lattice resource | Tagging, Write | AccessLogSubscription, DomainVerification, Listener, ResourceConfiguration, ResourceEndpointAssociation, ResourceGateway, Rule, Service, ServiceNetwork, ServiceNetworkResourceAssociation, ServiceNetworkServiceAssociation, ServiceNetworkVpcAssociation, TargetGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:VpcEndpointId`, `vpc-lattice:VpcId`, `vpc-lattice:AuthType`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:ServiceArn`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds` |
| `vpc-lattice:UpdateAccessLogSubscription` | Grants permission to update an access log subscription | Write | AccessLogSubscription\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:UpdateListener` | Grants permission to update a listener | Write | Listener\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:UpdateResourceConfiguration` | Grants permission to update a resource configuration | Write | ResourceConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `vpc-lattice:UpdateResourceGateway` | Grants permission to update a resource gateway | Write | ResourceGateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:VpcId` |
| `vpc-lattice:UpdateRule` | Grants permission to update a rule | Write | Rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:TargetGroupArns` |
| `vpc-lattice:UpdateService` | Grants permission to update a service | Write | Service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:UpdateServiceNetwork` | Grants permission to update a service network | Write | ServiceNetwork\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `vpc-lattice:UpdateServiceNetworkVpcAssociation` | Grants permission to update a service network and VPC association | Write | ServiceNetworkVpcAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:VpcId` |
| `vpc-lattice:UpdateTargetGroup` | Grants permission to update a target group | Write | TargetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `vpc-lattice:AssociateViaAWSService` | Grants permission to associate a resource configuration through any AWS service managed networks | Permissions management, Write | not listed | not listed |
| `vpc-lattice:AssociateViaAWSService-EventsAndStates` | Grants permission to associate a resource configuration through Amazon EventBridge and AWS Step Functions service networks | Permissions management, Write | not listed | not listed |
| `vpc-lattice:CreateServiceNetworkVpcEndpointAssociation` | Grants permission to create an association between a service network and VPC endpoint | Permissions management, Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AccessLogSubscription` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:accesslogsubscription/${AccessLogSubscriptionId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `DomainVerification` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:domainverification/${DomainVerificationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:DomainName` |
| `Listener` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:service/${ServiceId}/listener/${ListenerId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:Protocol`, `vpc-lattice:TargetGroupArns` |
| `ResourceConfiguration` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:resourceconfiguration/${ResourceConfigurationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ResourceEndpointAssociation` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:resourceendpointassociation/${ResourceEndpointAssociationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:VpcEndpointId` |
| `ResourceGateway` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:resourcegateway/${ResourceGatewayId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |
| `Rule` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:service/${ServiceId}/listener/${ListenerId}/rule/${RuleId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:TargetGroupArns` |
| `Service` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:service/${ServiceId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `ServiceNetwork` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:servicenetwork/${ServiceNetworkId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:AuthType` |
| `ServiceNetworkResourceAssociation` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:servicenetworkresourceassociation/${ServiceNetworkResourceAssociationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ResourceConfigurationArn`, `vpc-lattice:ServiceNetworkArn` |
| `ServiceNetworkServiceAssociation` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:servicenetworkserviceassociation/${ServiceNetworkServiceAssociationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:ServiceArn`, `vpc-lattice:ServiceNetworkArn` |
| `ServiceNetworkVpcAssociation` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:servicenetworkvpcassociation/${ServiceNetworkVpcAssociationId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:PrivateDnsPreference`, `vpc-lattice:PrivateDnsSpecifiedDomains`, `vpc-lattice:SecurityGroupIds`, `vpc-lattice:ServiceNetworkArn`, `vpc-lattice:VpcId` |
| `TargetGroup` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:targetgroup/${TargetGroupId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `vpc-lattice:VpcId` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `vpc-lattice:AuthType` | Filters access by the auth type specified in the request | String |
| `vpc-lattice:CreateAction` | Filters access by the name of a resource-creating API action and only available during tagging resources on creation | String |
| `vpc-lattice:DomainName` | Filters access by the domain name | String |
| `vpc-lattice:PrivateDnsPreference` | Filters access by the private dns preference | String |
| `vpc-lattice:PrivateDnsSpecifiedDomains` | Filters access by the private dns domains | ArrayOfString |
| `vpc-lattice:Protocol` | Filters access by the protocol specified in the request | String |
| `vpc-lattice:ResourceConfigurationArn` | Filters access by the ARN of a resource configuration | ARN |
| `vpc-lattice:SecurityGroupIds` | Filters access by the IDs of security groups | ArrayOfString |
| `vpc-lattice:ServiceArn` | Filters access by the ARN of a service | ARN |
| `vpc-lattice:ServiceNetworkArn` | Filters access by the ARN of a service network | ARN |
| `vpc-lattice:TargetGroupArns` | Filters access by the ARNs of target groups | ArrayOfARN |
| `vpc-lattice:VpcEndpointId` | Filters access by the ID of a VPC endpoint | String |
| `vpc-lattice:VpcId` | Filters access by the ID of a virtual private cloud (VPC) | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchUpdateRule` | not listed | `vpc-lattice:UpdateRule` |
| `CreateAccessLogSubscription` | not listed | `vpc-lattice:CreateAccessLogSubscription`, `vpc-lattice:TagResource` |
| `CreateListener` | not listed | `vpc-lattice:CreateListener`, `vpc-lattice:TagResource` |
| `CreateResourceConfiguration` | not listed | `vpc-lattice:CreateResourceConfiguration`, `vpc-lattice:TagResource` |
| `CreateResourceGateway` | not listed | `vpc-lattice:CreateResourceGateway`, `vpc-lattice:TagResource` |
| `CreateRule` | not listed | `vpc-lattice:CreateRule`, `vpc-lattice:TagResource` |
| `CreateService` | not listed | `vpc-lattice:CreateService`, `vpc-lattice:TagResource` |
| `CreateServiceNetwork` | not listed | `vpc-lattice:CreateServiceNetwork`, `vpc-lattice:TagResource` |
| `CreateServiceNetworkResourceAssociation` | not listed | `vpc-lattice:AssociateViaAWSService`, `vpc-lattice:AssociateViaAWSService-EventsAndStates`, `vpc-lattice:CreateServiceNetworkResourceAssociation`, `vpc-lattice:TagResource` |
| `CreateServiceNetworkServiceAssociation` | not listed | `vpc-lattice:CreateServiceNetworkServiceAssociation`, `vpc-lattice:TagResource` |
| `CreateServiceNetworkVpcAssociation` | not listed | `vpc-lattice:AssociateViaAWSService`, `vpc-lattice:CreateServiceNetworkVpcAssociation`, `vpc-lattice:TagResource` |
| `CreateTargetGroup` | not listed | `vpc-lattice:CreateTargetGroup`, `vpc-lattice:TagResource` |
| `DeleteAccessLogSubscription` | not listed | `vpc-lattice:DeleteAccessLogSubscription` |
| `DeleteAuthPolicy` | not listed | `vpc-lattice:DeleteAuthPolicy` |
| `DeleteDomainVerification` | not listed | `vpc-lattice:DeleteDomainVerification` |
| `DeleteListener` | not listed | `vpc-lattice:DeleteListener` |
| `DeleteResourceConfiguration` | not listed | `vpc-lattice:DeleteResourceConfiguration` |
| `DeleteResourceEndpointAssociation` | not listed | `vpc-lattice:DeleteResourceEndpointAssociation` |
| `DeleteResourceGateway` | not listed | `vpc-lattice:DeleteResourceGateway` |
| `DeleteResourcePolicy` | not listed | `vpc-lattice:DeleteResourcePolicy` |
| `DeleteRule` | not listed | `vpc-lattice:DeleteRule` |
| `DeleteService` | not listed | `vpc-lattice:DeleteService` |
| `DeleteServiceNetwork` | not listed | `vpc-lattice:DeleteServiceNetwork` |
| `DeleteServiceNetworkResourceAssociation` | not listed | `vpc-lattice:DeleteServiceNetworkResourceAssociation` |
| `DeleteServiceNetworkServiceAssociation` | not listed | `vpc-lattice:DeleteServiceNetworkServiceAssociation` |
| `DeleteServiceNetworkVpcAssociation` | not listed | `vpc-lattice:DeleteServiceNetworkVpcAssociation` |
| `DeleteTargetGroup` | not listed | `vpc-lattice:DeleteTargetGroup` |
| `DeregisterTargets` | not listed | `vpc-lattice:DeregisterTargets` |
| `GetAccessLogSubscription` | not listed | `vpc-lattice:GetAccessLogSubscription` |
| `GetAuthPolicy` | not listed | `vpc-lattice:GetAuthPolicy` |
| `GetDomainVerification` | not listed | `vpc-lattice:GetDomainVerification` |
| `GetListener` | not listed | `vpc-lattice:GetListener` |
| `GetResourceConfiguration` | not listed | `vpc-lattice:GetResourceConfiguration` |
| `GetResourceGateway` | not listed | `vpc-lattice:GetResourceGateway` |
| `GetResourcePolicy` | not listed | `vpc-lattice:GetResourcePolicy` |
| `GetRule` | not listed | `vpc-lattice:GetRule` |
| `GetService` | not listed | `vpc-lattice:GetService` |
| `GetServiceNetwork` | not listed | `vpc-lattice:GetServiceNetwork` |
| `GetServiceNetworkResourceAssociation` | not listed | `vpc-lattice:GetServiceNetworkResourceAssociation` |
| `GetServiceNetworkServiceAssociation` | not listed | `vpc-lattice:GetServiceNetworkServiceAssociation` |
| `GetServiceNetworkVpcAssociation` | not listed | `vpc-lattice:GetServiceNetworkVpcAssociation` |
| `GetTargetGroup` | not listed | `vpc-lattice:GetTargetGroup` |
| `ListAccessLogSubscriptions` | not listed | `vpc-lattice:ListAccessLogSubscriptions` |
| `ListDomainVerifications` | not listed | `vpc-lattice:ListDomainVerifications` |
| `ListListeners` | not listed | `vpc-lattice:ListListeners` |
| `ListResourceConfigurations` | not listed | `vpc-lattice:ListResourceConfigurations` |
| `ListResourceEndpointAssociations` | not listed | `vpc-lattice:ListResourceEndpointAssociations` |
| `ListResourceGateways` | not listed | `vpc-lattice:ListResourceGateways` |
| `ListRules` | not listed | `vpc-lattice:ListRules` |
| `ListServiceNetworkResourceAssociations` | not listed | `vpc-lattice:ListServiceNetworkResourceAssociations` |
| `ListServiceNetworkServiceAssociations` | not listed | `vpc-lattice:ListServiceNetworkServiceAssociations` |
| `ListServiceNetworkVpcAssociations` | not listed | `vpc-lattice:ListServiceNetworkVpcAssociations` |
| `ListServiceNetworkVpcEndpointAssociations` | not listed | `vpc-lattice:ListServiceNetworkVpcEndpointAssociations` |
| `ListServiceNetworks` | not listed | `vpc-lattice:ListServiceNetworks` |
| `ListServices` | not listed | `vpc-lattice:ListServices` |
| `ListTagsForResource` | not listed | `vpc-lattice:ListTagsForResource` |
| `ListTargetGroups` | not listed | `vpc-lattice:ListTargetGroups` |
| `ListTargets` | not listed | `vpc-lattice:ListTargets` |
| `PutAuthPolicy` | not listed | `vpc-lattice:PutAuthPolicy` |
| `PutResourcePolicy` | not listed | `vpc-lattice:PutResourcePolicy` |
| `RegisterTargets` | not listed | `vpc-lattice:RegisterTargets` |
| `StartDomainVerification` | not listed | `vpc-lattice:StartDomainVerification`, `vpc-lattice:TagResource` |
| `TagResource` | not listed | `vpc-lattice:TagResource` |
| `UntagResource` | not listed | `vpc-lattice:UntagResource` |
| `UpdateAccessLogSubscription` | not listed | `vpc-lattice:UpdateAccessLogSubscription` |
| `UpdateListener` | not listed | `vpc-lattice:UpdateListener` |
| `UpdateResourceConfiguration` | not listed | `vpc-lattice:UpdateResourceConfiguration` |
| `UpdateResourceGateway` | not listed | `vpc-lattice:UpdateResourceGateway` |
| `UpdateRule` | not listed | `vpc-lattice:UpdateRule` |
| `UpdateService` | not listed | `vpc-lattice:UpdateService` |
| `UpdateServiceNetwork` | not listed | `vpc-lattice:UpdateServiceNetwork` |
| `UpdateServiceNetworkVpcAssociation` | not listed | `vpc-lattice:UpdateServiceNetworkVpcAssociation` |
| `UpdateTargetGroup` | not listed | `vpc-lattice:UpdateTargetGroup` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_id-based-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_id-based-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 185-196 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{123456789012}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
