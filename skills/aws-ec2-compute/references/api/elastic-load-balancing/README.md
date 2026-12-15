# Elastic Load Balancing API (elastic-load-balancing)

| Name | Description | Path |
|---|---|---|
| `AddTags` | Adds the specified tags to the specified load balancer. | [operations-1.md](operations-1.md#addtags) |
| `ApplySecurityGroupsToLoadBalancer` | Associates one or more security groups with your load balancer in a virtual private cloud (VPC). | [operations-1.md](operations-1.md#applysecuritygroupstoloadbalancer) |
| `AttachLoadBalancerToSubnets` | Adds one or more subnets to the set of configured subnets for the specified load balancer. | [operations-1.md](operations-1.md#attachloadbalancertosubnets) |
| `ConfigureHealthCheck` | Specifies the health check settings to use when evaluating the health state of your EC2 instances. | [operations-1.md](operations-1.md#configurehealthcheck) |
| `CreateAppCookieStickinessPolicy` | Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie. | [operations-1.md](operations-1.md#createappcookiestickinesspolicy) |
| `CreateLBCookieStickinessPolicy` | Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a ... | [operations-1.md](operations-1.md#createlbcookiestickinesspolicy) |
| `CreateLoadBalancer` | Creates a Classic Load Balancer. | [operations-1.md](operations-1.md#createloadbalancer) |
| `CreateLoadBalancerListeners` | Creates one or more listeners for the specified load balancer. | [operations-1.md](operations-1.md#createloadbalancerlisteners) |
| `CreateLoadBalancerPolicy` | Creates a policy with the specified attributes for the specified load balancer. | [operations-1.md](operations-1.md#createloadbalancerpolicy) |
| `DeleteLoadBalancer` | Deletes the specified load balancer. | [operations-1.md](operations-1.md#deleteloadbalancer) |
| `DeleteLoadBalancerListeners` | Deletes the specified listeners from the specified load balancer. | [operations-1.md](operations-1.md#deleteloadbalancerlisteners) |
| `DeleteLoadBalancerPolicy` | Deletes the specified policy from the specified load balancer. | [operations-1.md](operations-1.md#deleteloadbalancerpolicy) |
| `DeregisterInstancesFromLoadBalancer` | Deregisters the specified instances from the specified load balancer. | [operations-1.md](operations-1.md#deregisterinstancesfromloadbalancer) |
| `DescribeAccountLimits` | Describes the current Elastic Load Balancing resource limits for your AWS account. | [operations-1.md](operations-1.md#describeaccountlimits) |
| `DescribeInstanceHealth` | Describes the state of the specified instances with respect to the specified load balancer. | [operations-1.md](operations-1.md#describeinstancehealth) |
| `DescribeLoadBalancerAttributes` | Describes the attributes for the specified load balancer. | [operations-1.md](operations-1.md#describeloadbalancerattributes) |
| `DescribeLoadBalancerPolicies` | Describes the specified policies. | [operations-1.md](operations-1.md#describeloadbalancerpolicies) |
| `DescribeLoadBalancerPolicyTypes` | Describes the specified load balancer policy types or all load balancer policy types. | [operations-1.md](operations-1.md#describeloadbalancerpolicytypes) |
| `DescribeLoadBalancers` | Describes the specified the load balancers. | [operations-1.md](operations-1.md#describeloadbalancers) |
| `DescribeTags` | Describes the tags associated with the specified load balancers. | [operations-1.md](operations-1.md#describetags) |
| `DetachLoadBalancerFromSubnets` | Removes the specified subnets from the set of configured subnets for the load balancer. | [operations-1.md](operations-1.md#detachloadbalancerfromsubnets) |
| `DisableAvailabilityZonesForLoadBalancer` | Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer in ... | [operations-1.md](operations-1.md#disableavailabilityzonesforloadbalancer) |
| `EnableAvailabilityZonesForLoadBalancer` | Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in EC2-Classic ... | [operations-1.md](operations-1.md#enableavailabilityzonesforloadbalancer) |
| `ModifyLoadBalancerAttributes` | Modifies the attributes of the specified load balancer. | [operations-1.md](operations-1.md#modifyloadbalancerattributes) |
| `RegisterInstancesWithLoadBalancer` | Adds the specified instances to the specified load balancer. | [operations-1.md](operations-1.md#registerinstanceswithloadbalancer) |
| `RemoveTags` | Removes one or more tags from the specified load balancer. | [operations-1.md](operations-1.md#removetags) |
| `SetLoadBalancerListenerSSLCertificate` | Sets the certificate that terminates the specified listener's SSL connections. | [operations-2.md](operations-2.md#setloadbalancerlistenersslcertificate) |
| `SetLoadBalancerPoliciesForBackendServer` | Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a new set ... | [operations-2.md](operations-2.md#setloadbalancerpoliciesforbackendserver) |
| `SetLoadBalancerPoliciesOfListener` | Replaces the current set of policies for the specified load balancer port with the specified set of policies. | [operations-2.md](operations-2.md#setloadbalancerpoliciesoflistener) |
| Data types | Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing`. | [shapes-1.md](shapes-1.md) |
