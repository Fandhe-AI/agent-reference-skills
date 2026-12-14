# Amazon Route 53 API (route-53)

| Name | Description | Path |
|---|---|---|
| `ActivateKeySigningKey` | Activates a key-signing key (KSK) so that it can be used for signing by DNSSEC. | [operations-1.md](operations-1.md#activatekeysigningkey) |
| `AssociateVPCWithHostedZone` | Associates an Amazon VPC with a private hosted zone. | [operations-1.md](operations-1.md#associatevpcwithhostedzone) |
| `ChangeCidrCollection` | Creates, changes, or deletes CIDR blocks within a collection. | [operations-1.md](operations-1.md#changecidrcollection) |
| `ChangeResourceRecordSets` | Creates, changes, or deletes a resource record set, which contains authoritative DNS information for a specified domain ... | [operations-1.md](operations-1.md#changeresourcerecordsets) |
| `ChangeTagsForResource` | Adds, edits, or deletes tags for a health check, a health check source, or a hosted zone. | [operations-1.md](operations-1.md#changetagsforresource) |
| `CreateCidrCollection` | Creates a CIDR collection in the current Amazon Web Services account. | [operations-1.md](operations-1.md#createcidrcollection) |
| `CreateHealthCheck` | Creates a new health check. | [operations-1.md](operations-1.md#createhealthcheck) |
| `CreateHealthCheckSource` | Creates a health check source, which defines the virtual private cloud (VPC), subnets, and security groups from which ... | [operations-1.md](operations-1.md#createhealthchecksource) |
| `CreateHostedZone` | Creates a new public or private hosted zone. | [operations-1.md](operations-1.md#createhostedzone) |
| `CreateKeySigningKey` | Creates a new key-signing key (KSK) associated with a hosted zone. | [operations-1.md](operations-1.md#createkeysigningkey) |
| `CreateQueryLoggingConfig` | Creates a configuration for DNS query logging. | [operations-1.md](operations-1.md#createqueryloggingconfig) |
| `CreateResourceRecordSetProtections` | Creates one or more resource record set protections in a hosted zone. | [operations-1.md](operations-1.md#createresourcerecordsetprotections) |
| `CreateReusableDelegationSet` | Creates a delegation set (a group of four name servers) that can be reused by multiple hosted zones that were created ... | [operations-1.md](operations-1.md#createreusabledelegationset) |
| `CreateTrafficPolicy` | Creates a traffic policy, which you use to create multiple DNS resource record sets for one domain name (such as ... | [operations-1.md](operations-1.md#createtrafficpolicy) |
| `CreateTrafficPolicyInstance` | Creates resource record sets in a specified hosted zone based on the settings in a specified traffic policy version. | [operations-1.md](operations-1.md#createtrafficpolicyinstance) |
| `CreateTrafficPolicyVersion` | Creates a new version of an existing traffic policy. | [operations-1.md](operations-1.md#createtrafficpolicyversion) |
| `CreateVPCAssociationAuthorization` | Authorizes the Amazon Web Services account that created a specified VPC to submit an `AssociateVPCWithHostedZone` ... | [operations-1.md](operations-1.md#createvpcassociationauthorization) |
| `DeactivateKeySigningKey` | Deactivates a key-signing key (KSK) so that it will not be used for signing by DNSSEC. | [operations-1.md](operations-1.md#deactivatekeysigningkey) |
| `DeleteCidrCollection` | Deletes a CIDR collection in the current Amazon Web Services account. | [operations-1.md](operations-1.md#deletecidrcollection) |
| `DeleteHealthCheck` | Deletes a health check. | [operations-1.md](operations-1.md#deletehealthcheck) |
| `DeleteHealthCheckSource` | Deletes a health check source. | [operations-1.md](operations-1.md#deletehealthchecksource) |
| `DeleteHostedZone` | Deletes a hosted zone. | [operations-1.md](operations-1.md#deletehostedzone) |
| `DeleteKeySigningKey` | Deletes a key-signing key (KSK). | [operations-1.md](operations-1.md#deletekeysigningkey) |
| `DeleteQueryLoggingConfig` | Deletes a configuration for DNS query logging. | [operations-1.md](operations-1.md#deletequeryloggingconfig) |
| `DeleteResourceRecordSetProtections` | Deletes one or more resource record set protections from a hosted zone. | [operations-1.md](operations-1.md#deleteresourcerecordsetprotections) |
| `DeleteReusableDelegationSet` | Deletes a reusable delegation set. | [operations-1.md](operations-1.md#deletereusabledelegationset) |
| `DeleteTrafficPolicy` | Deletes a traffic policy. | [operations-1.md](operations-1.md#deletetrafficpolicy) |
| `DeleteTrafficPolicyInstance` | Deletes a traffic policy instance and all of the resource record sets that Amazon Route 53 created when you created the ... | [operations-1.md](operations-1.md#deletetrafficpolicyinstance) |
| `DeleteVPCAssociationAuthorization` | Removes authorization to submit an `AssociateVPCWithHostedZone` request to associate a specified VPC with a hosted zone ... | [operations-1.md](operations-1.md#deletevpcassociationauthorization) |
| `DisableHostedZoneDNSSEC` | Disables DNSSEC signing in a specific hosted zone. | [operations-1.md](operations-1.md#disablehostedzonednssec) |
| `DisassociateVPCFromHostedZone` | Disassociates an Amazon Virtual Private Cloud (Amazon VPC) from an Amazon Route 53 private hosted zone. | [operations-1.md](operations-1.md#disassociatevpcfromhostedzone) |
| `EnableHostedZoneDNSSEC` | Enables DNSSEC signing in a specific hosted zone. | [operations-1.md](operations-1.md#enablehostedzonednssec) |
| `GetAccountLimit` | Gets the specified limit for the current account, for example, the maximum number of health checks that you can create ... | [operations-1.md](operations-1.md#getaccountlimit) |
| `GetChange` | Returns the current status of a change batch request. | [operations-1.md](operations-1.md#getchange) |
| `GetCheckerIpRanges` | Route 53 does not perform authorization for this API because it retrieves information that is already available to the ... | [operations-1.md](operations-1.md#getcheckeripranges) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `route-53`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `route-53`. | [shapes-2.md](shapes-2.md) |
