# Elastic Load Balancing API (elastic-load-balancing-v2)

| Name | Description | Path |
|---|---|---|
| `AddListenerCertificates` | Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. | [operations-1.md](operations-1.md#addlistenercertificates) |
| `AddTags` | Adds the specified tags to the specified Elastic Load Balancing resource. | [operations-1.md](operations-1.md#addtags) |
| `AddTrustStoreRevocations` | Adds the specified revocation file to the specified trust store. | [operations-1.md](operations-1.md#addtruststorerevocations) |
| `CreateListener` | Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. | [operations-1.md](operations-1.md#createlistener) |
| `CreateLoadBalancer` | Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. | [operations-1.md](operations-1.md#createloadbalancer) |
| `CreateRule` | Creates a rule for the specified listener. | [operations-1.md](operations-1.md#createrule) |
| `CreateTargetGroup` | Creates a target group. | [operations-1.md](operations-1.md#createtargetgroup) |
| `CreateTrustStore` | Creates a trust store. | [operations-1.md](operations-1.md#createtruststore) |
| `DeleteListener` | Deletes the specified listener. | [operations-1.md](operations-1.md#deletelistener) |
| `DeleteLoadBalancer` | Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. | [operations-1.md](operations-1.md#deleteloadbalancer) |
| `DeleteRule` | Deletes the specified rule. | [operations-1.md](operations-1.md#deleterule) |
| `DeleteSharedTrustStoreAssociation` | Deletes a shared trust store association. | [operations-1.md](operations-1.md#deletesharedtruststoreassociation) |
| `DeleteTargetGroup` | Deletes the specified target group. | [operations-1.md](operations-1.md#deletetargetgroup) |
| `DeleteTrustStore` | Deletes a trust store. | [operations-1.md](operations-1.md#deletetruststore) |
| `DeregisterTargets` | Deregisters the specified targets from the specified target group. | [operations-1.md](operations-1.md#deregistertargets) |
| `DescribeAccountLimits` | Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. | [operations-1.md](operations-1.md#describeaccountlimits) |
| `DescribeCapacityReservation` | Describes the capacity reservation status for the specified load balancer. | [operations-1.md](operations-1.md#describecapacityreservation) |
| `DescribeListenerAttributes` | Describes the attributes for the specified listener. | [operations-1.md](operations-1.md#describelistenerattributes) |
| `DescribeListenerCertificates` | Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. | [operations-1.md](operations-1.md#describelistenercertificates) |
| `DescribeListeners` | Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load Balancer, ... | [operations-1.md](operations-1.md#describelisteners) |
| `DescribeLoadBalancerAttributes` | Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. | [operations-1.md](operations-1.md#describeloadbalancerattributes) |
| `DescribeLoadBalancers` | Describes the specified load balancers or all of your load balancers. | [operations-1.md](operations-1.md#describeloadbalancers) |
| `DescribeRules` | Describes the specified rules or the rules for the specified listener. | [operations-1.md](operations-1.md#describerules) |
| `DescribeSSLPolicies` | Describes the specified policies or all policies used for SSL negotiation. | [operations-1.md](operations-1.md#describesslpolicies) |
| `DescribeTags` | Describes the tags for the specified Elastic Load Balancing resources. | [operations-1.md](operations-1.md#describetags) |
| `DescribeTargetGroupAttributes` | Describes the attributes for the specified target group. | [operations-1.md](operations-1.md#describetargetgroupattributes) |
| `DescribeTargetGroups` | Describes the specified target groups or all of your target groups. | [operations-2.md](operations-2.md#describetargetgroups) |
| `DescribeTargetHealth` | Describes the health of the specified targets or all of your targets. | [operations-2.md](operations-2.md#describetargethealth) |
| `DescribeTrustStoreAssociations` | Describes all resources associated with the specified trust store. | [operations-2.md](operations-2.md#describetruststoreassociations) |
| `DescribeTrustStoreRevocations` | Describes the revocation files in use by the specified trust store or revocation files. | [operations-2.md](operations-2.md#describetruststorerevocations) |
| `DescribeTrustStores` | Describes all trust stores for the specified account. | [operations-2.md](operations-2.md#describetruststores) |
| `GetResourcePolicy` | Retrieves the resource policy for a specified resource. | [operations-2.md](operations-2.md#getresourcepolicy) |
| `GetTrustStoreCaCertificatesBundle` | Retrieves the ca certificate bundle. | [operations-2.md](operations-2.md#gettruststorecacertificatesbundle) |
| `GetTrustStoreRevocationContent` | Retrieves the specified revocation file. | [operations-2.md](operations-2.md#gettruststorerevocationcontent) |
| `ModifyCapacityReservation` | Modifies the capacity reservation of the specified load balancer. | [operations-2.md](operations-2.md#modifycapacityreservation) |
| `ModifyIpPools` | [Application Load Balancers] Modify the IP pool associated to a load balancer. | [operations-2.md](operations-2.md#modifyippools) |
| `ModifyListener` | Replaces the specified properties of the specified listener. | [operations-2.md](operations-2.md#modifylistener) |
| `ModifyListenerAttributes` | Modifies the specified attributes of the specified listener. | [operations-2.md](operations-2.md#modifylistenerattributes) |
| `ModifyLoadBalancerAttributes` | Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or Gateway Load ... | [operations-2.md](operations-2.md#modifyloadbalancerattributes) |
| `ModifyRule` | Replaces the specified properties of the specified rule. | [operations-2.md](operations-2.md#modifyrule) |
| `ModifyTargetGroup` | Modifies the health checks used when evaluating the health state of the targets in the specified target group. | [operations-2.md](operations-2.md#modifytargetgroup) |
| `ModifyTargetGroupAttributes` | Modifies the specified attributes of the specified target group. | [operations-2.md](operations-2.md#modifytargetgroupattributes) |
| `ModifyTrustStore` | Update the ca certificate bundle for the specified trust store. | [operations-2.md](operations-2.md#modifytruststore) |
| `RegisterTargets` | Registers the specified targets with the specified target group. | [operations-2.md](operations-2.md#registertargets) |
| `RemoveListenerCertificates` | Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener. | [operations-2.md](operations-2.md#removelistenercertificates) |
| `RemoveTags` | Removes the specified tags from the specified Elastic Load Balancing resources. | [operations-2.md](operations-2.md#removetags) |
| `RemoveTrustStoreRevocations` | Removes the specified revocation file from the specified trust store. | [operations-2.md](operations-2.md#removetruststorerevocations) |
| `SetIpAddressType` | Sets the type of IP addresses used by the subnets of the specified load balancer. | [operations-2.md](operations-2.md#setipaddresstype) |
| `SetRulePriorities` | Sets the priorities of the specified rules. | [operations-2.md](operations-2.md#setrulepriorities) |
| `SetSecurityGroups` | Associates the specified security groups with the specified Application Load Balancer or Network Load Balancer. | [operations-2.md](operations-2.md#setsecuritygroups) |
| `SetSubnets` | Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer, Network ... | [operations-2.md](operations-2.md#setsubnets) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing-v2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing-v2`. | [shapes-2.md](shapes-2.md) |
