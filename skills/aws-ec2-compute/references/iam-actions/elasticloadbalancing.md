---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html
---

# AWS Elastic Load Balancing / AWS Elastic Load Balancing V2 IAM actions, resources and condition keys (`elasticloadbalancing`)

## Signature / Usage

Use `elasticloadbalancing:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `elasticloadbalancing` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.html (lines 24-52 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "ec2:Describe*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "elasticloadbalancing:Describe*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "cloudwatch:ListMetrics",
                "cloudwatch:GetMetricStatistics",
                "cloudwatch:Describe*"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "autoscaling:Describe*",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

#### AWS Elastic Load Balancing (`list_elb`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticloadbalancing:AddTags` | Grants permission to add the specified tags to the specified load balancer. Each load balancer can have a maximum of 10 tags | Tagging, Write | loadbalancer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:CreateAction`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ApplySecurityGroupsToLoadBalancer` | Grants permission to associate one or more security groups with your load balancer in a virtual private cloud (VPC) | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityGroup` |
| `elasticloadbalancing:AttachLoadBalancerToSubnets` | Grants permission to add one or more subnets to the set of configured subnets for the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:Subnet` |
| `elasticloadbalancing:ConfigureHealthCheck` | Grants permission to specify the health check settings to use when evaluating the health state of your back-end instances | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateAppCookieStickinessPolicy` | Grants permission to generate a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateLBCookieStickinessPolicy` | Grants permission to generate a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a specified expiration period | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateLoadBalancer` | Grants permission to create a load balancer | Write | loadbalancer | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ListenerProtocol`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:Scheme`, `elasticloadbalancing:SecurityGroup`, `elasticloadbalancing:Subnet` |
| `elasticloadbalancing:CreateLoadBalancerListeners` | Grants permission to create one or more listeners for the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ListenerProtocol`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateLoadBalancerPolicy` | Grants permission to create a policy with the specified attributes for the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityPolicy` |
| `elasticloadbalancing:DeleteLoadBalancer` | Grants permission to delete the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteLoadBalancerListeners` | Grants permission to delete the specified listeners from the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteLoadBalancerPolicy` | Grants permission to delete the specified policy from the specified load balancer. This policy must not be enabled for any listeners | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeregisterInstancesFromLoadBalancer` | Grants permission to deregister the specified instances from the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DescribeInstanceHealth` | Grants permission to describe the state of the specified instances with respect to the specified load balancer | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancerAttributes` | Grants permission to describe the attributes for the specified load balancer | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancerPolicies` | Grants permission to describe the specified policies | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancerPolicyTypes` | Grants permission to describe the specified load balancer policy types | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancers` | Grants permission to describe the specified the load balancers. If no load balancers are specified, the call describes all of your load balancers | List | not listed | not listed |
| `elasticloadbalancing:DescribeTags` | Grants permission to describe the tags associated with the specified load balancers | Read | not listed | not listed |
| `elasticloadbalancing:DetachLoadBalancerFromSubnets` | Grants permission to remove the specified subnets from the set of configured subnets for the load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DisableAvailabilityZonesForLoadBalancer` | Grants permission to remove the specified Availability Zones from the set of Availability Zones for the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:EnableAvailabilityZonesForLoadBalancer` | Grants permission to add the specified Availability Zones to the set of Availability Zones for the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyLoadBalancerAttributes` | Grants permission to modify the attributes of the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RegisterInstancesWithLoadBalancer` | Grants permission to add the specified instances to the specified load balancer | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RemoveTags` | Grants permission to remove one or more tags from the specified load balancer | Tagging, Write | loadbalancer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetLoadBalancerListenerSSLCertificate` | Grants permission to set the certificate that terminates the specified listener's SSL connections | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetLoadBalancerPoliciesForBackendServer` | Grants permission to replace the set of policies associated with the specified port on which the back-end server is listening with a new set of policies | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetLoadBalancerPoliciesOfListener` | Grants permission to replace the current set of policies for the specified load balancer port with the specified set of policies | Write | loadbalancer\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityPolicy` |

#### AWS Elastic Load Balancing V2 (`list_elb-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticloadbalancing:AddListenerCertificates` | Grants permission to add the specified certificates to the specified secure listener | Write | listener/app\*, listener/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:AddTags` | Grants permission to add the specified tags to the specified load balancer. Each load balancer can have a maximum of 10 tags | Tagging, Write | listener-rule/app, listener-rule/net, listener/app, listener/gwy, listener/net, loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/, targetgroup, truststore | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:CreateAction`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:AddTrustStoreRevocations` | Grants permission to add revocations to a trust store | Write | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:AssociateCertificate` | Grants permission to associate an ACM certificate with a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CancelProxyVersionUpdate` | Grants permission to cancel an in-progress version update for a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateListener` | Grants permission to create a listener for the specified Application Load Balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ListenerProtocol`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityPolicy` |
| `elasticloadbalancing:CreateLoadBalancer` | Grants permission to create a load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:Scheme`, `elasticloadbalancing:SecurityGroup`, `elasticloadbalancing:Subnet` |
| `elasticloadbalancing:CreateProxy` | Grants permission to create a proxy | Write | proxy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticloadbalancing:CreateRule` | Grants permission to create a rule for the specified listener | Write | listener/app\*, listener/net\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateTargetGroup` | Grants permission to create a target group | Write | targetgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:CreateTrustStore` | Grants permission to create a trust store | Write | truststore | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteListener` | Grants permission to delete the specified listener | Write | listener/app\*, listener/gwy\*, listener/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteLoadBalancer` | Grants permission to delete the specified load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteProxy` | Grants permission to delete a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteRule` | Grants permission to delete the specified rule | Write | listener-rule/app\*, listener-rule/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteSharedTrustStoreAssociation` | Grants permission to delete the specified shared trust store association | Write | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteTargetGroup` | Grants permission to delete the specified target group | Write | targetgroup\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteTrustStore` | Grants permission to delete the specified trust store | Write | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeregisterTargets` | Grants permission to deregister the specified targets from the specified target group | Write | targetgroup\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DescribeAccountLimits` | Grants permission to describe the Elastic Load Balancing resource limits for the AWS account | Read | not listed | not listed |
| `elasticloadbalancing:DescribeCapacityReservation` | Grants permission to describe the capacity reservation for a load balancer | Read | not listed | not listed |
| `elasticloadbalancing:DescribeListenerAttributes` | Grants permission to describe the attributes for the specified listener | Read | not listed | not listed |
| `elasticloadbalancing:DescribeListenerCertificates` | Grants permission to describe the certificates for the specified secure listener | Read | not listed | not listed |
| `elasticloadbalancing:DescribeListeners` | Grants permission to describe the specified listeners or the listeners for the specified Application Load Balancer | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancerAttributes` | Grants permission to describe the attributes for the specified load balancer | Read | not listed | not listed |
| `elasticloadbalancing:DescribeLoadBalancers` | Grants permission to describe the specified the load balancers. If no load balancers are specified, the call describes all of your load balancers | List | not listed | not listed |
| `elasticloadbalancing:DescribeRules` | Grants permission to describe the specified rules or the rules for the specified listener | Read | not listed | not listed |
| `elasticloadbalancing:DescribeSSLPolicies` | Grants permission to describe the specified policies or all policies used for SSL negotiation | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTags` | Grants permission to describe the tags associated with the specified resource | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTargetGroupAttributes` | Grants permission to describe the attributes for the specified target group | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTargetGroups` | Grants permission to describe the specified target groups or all of your target groups | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTargetHealth` | Grants permission to describe the health of the specified targets or all of your targets | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTrustStoreAssociations` | Grants permission to describe the associations with a trust store | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTrustStoreRevocations` | Grants permission to describe the specified trust stores revocations or all of your revocations related to a trust store | Read | not listed | not listed |
| `elasticloadbalancing:DescribeTrustStores` | Grants permission to describe the specified trust stores or all of your trust stores | Read | not listed | not listed |
| `elasticloadbalancing:DisassociateCertificate` | Grants permission to disassociate an ACM certificate from a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetProxy` | Grants permission to get information about a proxy | Read | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetProxyAttributes` | Grants permission to get the attributes of a proxy | Read | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetProxyConfigurationContents` | Grants permission to get the configuration file and configuration archive contents of a proxy | Read | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetProxyUpdate` | Grants permission to get information about a proxy update | Read | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetResourcePolicy` | Grants permission to retrieve the resource policy associated with the resource | Read | truststore | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetTrustStoreCaCertificatesBundle` | Grants permission to retrieve a trust store CA certificates bundle | Read | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetTrustStoreRevocationContent` | Grants permission to retrieve a trust store revocation content | Read | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ListCertificateAssociations` | Grants permission to list the ACM certificate associations for a proxy | List | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ListProxies` | Grants permission to list the proxies in your account | List | not listed | not listed |
| `elasticloadbalancing:ListProxyUpdates` | Grants permission to list the updates for a proxy | List | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ListProxyVersions` | Grants permission to list the available proxy versions | List | not listed | not listed |
| `elasticloadbalancing:ListTagsForResource` | Grants permission to list the tags for a proxy | Read | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyCapacityReservation` | Grants permission to modify the capacity reservation for a load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyIpPools` | Grants permission to modify the ip pools for a load balancer | Write | loadbalancer/app/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyListener` | Grants permission to modify the specified properties of the specified listener | Write | listener/app\*, listener/gwy\*, listener/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ListenerProtocol`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityPolicy` |
| `elasticloadbalancing:ModifyListenerAttributes` | Grants permission to modify the attributes of the specified listener | Write | listener/app\*, listener/gwy\*, listener/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyLoadBalancerAttributes` | Grants permission to modify the attributes of the specified load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyRule` | Grants permission to modify the specified rule | Write | listener-rule/app\*, listener-rule/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyTargetGroup` | Grants permission to modify the health checks used when evaluating the health state of the targets in the specified target group | Write | targetgroup\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyTargetGroupAttributes` | Grants permission to modify the specified attributes of the specified target group | Write | targetgroup\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:ModifyTrustStore` | Grants permission to modify the specified trust store | Write | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RegisterTargets` | Grants permission to register the specified targets with the specified target group | Write | targetgroup\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RemoveListenerCertificates` | Grants permission to remove the specified certificates of the specified secure listener | Write | listener/app\*, listener/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RemoveTags` | Grants permission to remove one or more tags from the specified load balancer | Tagging, Write | listener-rule/app, listener-rule/net, listener/app, listener/gwy, listener/net, loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/, targetgroup, truststore | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:RemoveTrustStoreRevocations` | Grants permission to remove revocations from a trust store | Write | truststore\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetIpAddressType` | Grants permission to set the type of IP addresses used by the subnets of the specified load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetRulePriorities` | Grants permission to set the priorities of the specified rules | Write | listener-rule/app\*, listener-rule/net\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:SetSecurityGroups` | Grants permission to associate the specified security groups with the specified load balancer | Write | loadbalancer/app/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:SecurityGroup` |
| `elasticloadbalancing:SetSubnets` | Grants permission to enable the Availability Zone for the specified subnets for the specified load balancer | Write | loadbalancer/app/, loadbalancer/gwy/, loadbalancer/net/ | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}`, `elasticloadbalancing:Subnet` |
| `elasticloadbalancing:TagResource` | Grants permission to add tags to a proxy | Tagging, Write | proxy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticloadbalancing:UntagResource` | Grants permission to remove tags from a proxy | Tagging, Write | proxy\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticloadbalancing:UpdateProxyAttributes` | Grants permission to update the attributes of a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:UpdateProxyConfiguration` | Grants permission to update the configuration of a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:UpdateProxyNetworkConfiguration` | Grants permission to update the network configuration of a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:UpdateProxyVersion` | Grants permission to update the version of a proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `elasticloadbalancing:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for load balancers | Permissions management, Write | not listed | not listed |
| `elasticloadbalancing:CreateProxyWafAssociation` | Grants permission to associate a WAF web ACL with a proxy | Write | not listed | not listed |
| `elasticloadbalancing:CreateWebACLAssociation` | Grants permission to associate WAF WebACL to the specified load balancer | Write | loadbalancer/app/\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DeleteProxyWafAssociation` | Grants permission to disassociate a WAF web ACL from a proxy | Write | not listed | not listed |
| `elasticloadbalancing:DeleteWebACLAssociation` | Grants permission to disassociate WAF WebACL from the specified load balancer | Write | loadbalancer/app/\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:DescribeWebACLAssociation` | Grants permission to describe all load balancers associated to a WAF WebACL in your account | List | not listed | not listed |
| `elasticloadbalancing:GetLoadBalancerWebACL` | Grants permission to retrieve the WAF WebACL associated to the specified load balancer | Read | loadbalancer/app/\* | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `elasticloadbalancing:GetProxyWafAssociation` | Grants permission to get the WAF web ACL associated with a proxy | Read | not listed | not listed |
| `elasticloadbalancing:ListProxyWafAssociations` | Grants permission to list the proxies associated with a WAF web ACL | List | not listed | not listed |
| `elasticloadbalancing:SetWebAcl` | Grants permission to give WebAcl permission to WAF | Write | not listed | not listed |

### Resource types

#### AWS Elastic Load Balancing (`list_elb`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `loadbalancer` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/${LoadBalancerName}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |

#### AWS Elastic Load Balancing V2 (`list_elb-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `listener-rule/app` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:listener-rule/app/${LoadBalancerName}/${LoadBalancerId}/${ListenerId}/${ListenerRuleId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `listener-rule/net` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:listener-rule/net/${LoadBalancerName}/${LoadBalancerId}/${ListenerId}/${ListenerRuleId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `listener/app` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:listener/app/${LoadBalancerName}/${LoadBalancerId}/${ListenerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `listener/gwy` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:listener/gwy/${LoadBalancerName}/${LoadBalancerId}/${ListenerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `listener/net` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:listener/net/${LoadBalancerName}/${LoadBalancerId}/${ListenerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `loadbalancer/app/` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/app/${LoadBalancerName}/${LoadBalancerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `loadbalancer/gwy/` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/gwy/${LoadBalancerName}/${LoadBalancerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `loadbalancer/net/` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/net/${LoadBalancerName}/${LoadBalancerId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `proxy` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:proxy/${ProxyName}:${ProxyId}` | `aws:ResourceTag/${TagKey}` |
| `targetgroup` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:targetgroup/${TargetGroupName}/${TargetGroupId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `truststore` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:truststore/${TrustStoreName}/${TrustStoreId}` | `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |

### Condition keys

#### AWS Elastic Load Balancing (`list_elb`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:CreateAction` | Filters access by the name of a resource-creating API action | String |
| `elasticloadbalancing:ListenerProtocol` | Filters access by the listener protocols that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:ResourceTag/` | Filters access by the preface string for a tag key and value pair that are attached to a resource | String |
| `elasticloadbalancing:ResourceTag/${TagKey}` | Filters access by the preface string for a tag key and value pair that are attached to a resource | String |
| `elasticloadbalancing:Scheme` | Filters access by the load balancer scheme that are allowed in the request | String |
| `elasticloadbalancing:SecurityGroup` | Filters access by the security-group IDs that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:SecurityPolicy` | Filters access by the SSL Security Policies that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:Subnet` | Filters access by the subnet IDs that are allowed in the request | ArrayOfString |

#### AWS Elastic Load Balancing V2 (`list_elb-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:CreateAction` | Filters access by the name of a resource-creating API action | String |
| `elasticloadbalancing:ListenerProtocol` | Filters access by the listener protocol that is allowed in the request | ArrayOfString |
| `elasticloadbalancing:ResourceTag/${TagKey}` | Filters access by the preface string for a tag key and value pair that are attached to a resource | String |
| `elasticloadbalancing:Scheme` | Filters access by the load balancer scheme that is allowed in the request | String |
| `elasticloadbalancing:SecurityGroup` | Filters access by the security-group IDs that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:SecurityPolicy` | Filters access by the SSL Security Policies that are allowed in the request | ArrayOfString |
| `elasticloadbalancing:Subnet` | Filters access by the subnet IDs that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

#### AWS Elastic Load Balancing (`list_elb`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTags` | not listed | `elasticloadbalancing:AddTags` |
| `ApplySecurityGroupsToLoadBalancer` | not listed | `elasticloadbalancing:ApplySecurityGroupsToLoadBalancer` |
| `AttachLoadBalancerToSubnets` | not listed | `elasticloadbalancing:AttachLoadBalancerToSubnets` |
| `ConfigureHealthCheck` | not listed | `elasticloadbalancing:ConfigureHealthCheck` |
| `CreateAppCookieStickinessPolicy` | not listed | `elasticloadbalancing:CreateAppCookieStickinessPolicy` |
| `CreateLBCookieStickinessPolicy` | not listed | `elasticloadbalancing:CreateLBCookieStickinessPolicy` |
| `CreateLoadBalancer` | not listed | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateLoadBalancer` |
| `CreateLoadBalancerListeners` | not listed | `elasticloadbalancing:CreateLoadBalancerListeners` |
| `CreateLoadBalancerPolicy` | not listed | `elasticloadbalancing:CreateLoadBalancerPolicy` |
| `DeleteLoadBalancer` | not listed | `elasticloadbalancing:DeleteLoadBalancer` |
| `DeleteLoadBalancerListeners` | not listed | `elasticloadbalancing:DeleteLoadBalancerListeners` |
| `DeleteLoadBalancerPolicy` | not listed | `elasticloadbalancing:DeleteLoadBalancerPolicy` |
| `DeregisterInstancesFromLoadBalancer` | not listed | `elasticloadbalancing:DeregisterInstancesFromLoadBalancer` |
| `DescribeAccountLimits` | not listed | `elasticloadbalancing:DescribeAccountLimits` (differs by API; see Notes) |
| `DescribeInstanceHealth` | not listed | `elasticloadbalancing:DescribeInstanceHealth` |
| `DescribeLoadBalancerAttributes` | not listed | `elasticloadbalancing:DescribeLoadBalancerAttributes` |
| `DescribeLoadBalancerPolicies` | not listed | `elasticloadbalancing:DescribeLoadBalancerPolicies` |
| `DescribeLoadBalancerPolicyTypes` | not listed | `elasticloadbalancing:DescribeLoadBalancerPolicyTypes` |
| `DescribeLoadBalancers` | not listed | `elasticloadbalancing:DescribeLoadBalancers` |
| `DescribeTags` | not listed | `elasticloadbalancing:DescribeTags` |
| `DetachLoadBalancerFromSubnets` | not listed | `elasticloadbalancing:DetachLoadBalancerFromSubnets` |
| `DisableAvailabilityZonesForLoadBalancer` | not listed | `elasticloadbalancing:DisableAvailabilityZonesForLoadBalancer` |
| `EnableAvailabilityZonesForLoadBalancer` | not listed | `elasticloadbalancing:EnableAvailabilityZonesForLoadBalancer` |
| `ModifyLoadBalancerAttributes` | not listed | `elasticloadbalancing:ModifyLoadBalancerAttributes` |
| `RegisterInstancesWithLoadBalancer` | not listed | `elasticloadbalancing:RegisterInstancesWithLoadBalancer` |
| `RemoveTags` | not listed | `elasticloadbalancing:RemoveTags` |
| `SetLoadBalancerListenerSSLCertificate` | not listed | `elasticloadbalancing:SetLoadBalancerListenerSSLCertificate` |
| `SetLoadBalancerPoliciesForBackendServer` | not listed | `elasticloadbalancing:SetLoadBalancerPoliciesForBackendServer` |
| `SetLoadBalancerPoliciesOfListener` | not listed | `elasticloadbalancing:SetLoadBalancerPoliciesOfListener` |

#### AWS Elastic Load Balancing V2 (`list_elb-v2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateCertificate` | `elb-proxy` | `elasticloadbalancing:AssociateCertificate` |
| `CreateProxy` | `elb-proxy` | `elasticloadbalancing:CreateProxy`, `elasticloadbalancing:TagResource`, `iam:PassRole` |
| `DeleteProxy` | `elb-proxy` | `elasticloadbalancing:DeleteProxy` |
| `DisassociateCertificate` | `elb-proxy` | `elasticloadbalancing:DisassociateCertificate` |
| `GetProxy` | `elb-proxy` | `elasticloadbalancing:GetProxy` |
| `GetProxyAttributes` | `elb-proxy` | `elasticloadbalancing:GetProxyAttributes` |
| `GetProxyConfigurationContents` | `elb-proxy` | `elasticloadbalancing:GetProxyConfigurationContents` |
| `GetProxyUpdate` | `elb-proxy` | `elasticloadbalancing:GetProxyUpdate` |
| `ListCertificateAssociations` | `elb-proxy` | `elasticloadbalancing:ListCertificateAssociations` |
| `ListProxies` | `elb-proxy` | `elasticloadbalancing:ListProxies` |
| `ListProxyUpdates` | `elb-proxy` | `elasticloadbalancing:ListProxyUpdates` |
| `ListProxyVersions` | `elb-proxy` | `elasticloadbalancing:ListProxyVersions` |
| `ListTagsForResource` | `elb-proxy` | `elasticloadbalancing:ListTagsForResource` |
| `TagResource` | `elb-proxy` | `elasticloadbalancing:TagResource` |
| `UntagResource` | `elb-proxy` | `elasticloadbalancing:UntagResource` |
| `UpdateProxyAttributes` | `elb-proxy` | `elasticloadbalancing:UpdateProxyAttributes` |
| `UpdateProxyConfiguration` | `elb-proxy` | `elasticloadbalancing:UpdateProxyConfiguration` |
| `UpdateProxyNetworkConfiguration` | `elb-proxy` | `elasticloadbalancing:UpdateProxyNetworkConfiguration` |
| `AddListenerCertificates` | `elbv2` | `elasticloadbalancing:AddListenerCertificates` |
| `AddTags` | `elbv2` | `elasticloadbalancing:AddTags` |
| `AddTrustStoreRevocations` | `elbv2` | `elasticloadbalancing:AddTrustStoreRevocations` |
| `CreateListener` | `elbv2` | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateListener` |
| `CreateLoadBalancer` | `elbv2` | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateLoadBalancer` |
| `CreateRule` | `elbv2` | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateRule` |
| `CreateTargetGroup` | `elbv2` | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateTargetGroup` |
| `CreateTrustStore` | `elbv2` | `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateTrustStore` |
| `DeleteListener` | `elbv2` | `elasticloadbalancing:DeleteListener` |
| `DeleteLoadBalancer` | `elbv2` | `elasticloadbalancing:DeleteLoadBalancer` |
| `DeleteRule` | `elbv2` | `elasticloadbalancing:DeleteRule` |
| `DeleteSharedTrustStoreAssociation` | `elbv2` | `elasticloadbalancing:DeleteSharedTrustStoreAssociation` |
| `DeleteTargetGroup` | `elbv2` | `elasticloadbalancing:DeleteTargetGroup` |
| `DeleteTrustStore` | `elbv2` | `elasticloadbalancing:DeleteTrustStore` |
| `DeregisterTargets` | `elbv2` | `elasticloadbalancing:DeregisterTargets` |
| `DescribeAccountLimits` | `elbv2` | `elasticloadbalancing:DescribeAccountLimits` |
| `DescribeCapacityReservation` | `elbv2` | `elasticloadbalancing:DescribeCapacityReservation` |
| `DescribeListenerAttributes` | `elbv2` | `elasticloadbalancing:DescribeListenerAttributes` |
| `DescribeListenerCertificates` | `elbv2` | `elasticloadbalancing:DescribeListenerCertificates` |
| `DescribeListeners` | `elbv2` | `elasticloadbalancing:DescribeListeners` |
| `DescribeLoadBalancerAttributes` | `elbv2` | `elasticloadbalancing:DescribeLoadBalancerAttributes` |
| `DescribeLoadBalancers` | `elbv2` | `elasticloadbalancing:DescribeLoadBalancers` |
| `DescribeRules` | `elbv2` | `elasticloadbalancing:DescribeRules` |
| `DescribeSSLPolicies` | `elbv2` | `elasticloadbalancing:DescribeSSLPolicies` |
| `DescribeTags` | `elbv2` | `elasticloadbalancing:DescribeTags` |
| `DescribeTargetGroupAttributes` | `elbv2` | `elasticloadbalancing:DescribeTargetGroupAttributes` |
| `DescribeTargetGroups` | `elbv2` | `elasticloadbalancing:DescribeTargetGroups` |
| `DescribeTargetHealth` | `elbv2` | `elasticloadbalancing:DescribeTargetHealth` |
| `DescribeTrustStoreAssociations` | `elbv2` | `elasticloadbalancing:DescribeTrustStoreAssociations` |
| `DescribeTrustStoreRevocations` | `elbv2` | `elasticloadbalancing:DescribeTrustStoreRevocations` |
| `DescribeTrustStores` | `elbv2` | `elasticloadbalancing:DescribeTrustStores` |
| `GetResourcePolicy` | `elbv2` | `elasticloadbalancing:GetResourcePolicy` |
| `GetTrustStoreCaCertificatesBundle` | `elbv2` | `elasticloadbalancing:GetTrustStoreCaCertificatesBundle` |
| `GetTrustStoreRevocationContent` | `elbv2` | `elasticloadbalancing:GetTrustStoreRevocationContent` |
| `ModifyCapacityReservation` | `elbv2` | `elasticloadbalancing:ModifyCapacityReservation` |
| `ModifyIpPools` | `elbv2` | `elasticloadbalancing:ModifyIpPools` |
| `ModifyListener` | `elbv2` | `elasticloadbalancing:ModifyListener` |
| `ModifyListenerAttributes` | `elbv2` | `elasticloadbalancing:ModifyListenerAttributes` |
| `ModifyLoadBalancerAttributes` | `elbv2` | `elasticloadbalancing:ModifyLoadBalancerAttributes` |
| `ModifyRule` | `elbv2` | `elasticloadbalancing:ModifyRule` |
| `ModifyTargetGroup` | `elbv2` | `elasticloadbalancing:ModifyTargetGroup` |
| `ModifyTargetGroupAttributes` | `elbv2` | `elasticloadbalancing:ModifyTargetGroupAttributes` |
| `ModifyTrustStore` | `elbv2` | `elasticloadbalancing:ModifyTrustStore` |
| `RegisterTargets` | `elbv2` | `elasticloadbalancing:RegisterTargets` |
| `RemoveListenerCertificates` | `elbv2` | `elasticloadbalancing:RemoveListenerCertificates` |
| `RemoveTags` | `elbv2` | `elasticloadbalancing:RemoveTags` |
| `RemoveTrustStoreRevocations` | `elbv2` | `elasticloadbalancing:RemoveTrustStoreRevocations` |
| `SetIpAddressType` | `elbv2` | `elasticloadbalancing:SetIpAddressType` |
| `SetRulePriorities` | `elbv2` | `elasticloadbalancing:SetRulePriorities` |
| `SetSecurityGroups` | `elbv2` | `elasticloadbalancing:SetSecurityGroups` |
| `SetSubnets` | `elbv2` | `elasticloadbalancing:SetSubnets` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the rows marked "differs by API" are copied as written because the entry applies to several APIs whose actions differ; the actions table links some of the listed actions to an operation of another API. `DescribeAccountLimits` (SDK client not listed) applies to the APIs `elastic-load-balancing`, `elastic-load-balancing-v2`; checked mapping: `elastic-load-balancing`: not listed; `elastic-load-balancing-v2`: as written. The API reference pages generated from the service models show the checked mapping for each API.

## Related

- [README](README.md)
