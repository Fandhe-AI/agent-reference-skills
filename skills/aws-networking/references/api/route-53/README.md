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
| `GetDNSSEC` | Returns information about DNSSEC for a specific hosted zone, including the key-signing keys (KSKs) in the hosted zone. | [operations-2.md](operations-2.md#getdnssec) |
| `GetGeoLocation` | Gets information about whether a specified geographic location is supported for Amazon Route 53 geolocation resource ... | [operations-2.md](operations-2.md#getgeolocation) |
| `GetHealthCheck` | Gets information about a specified health check. | [operations-2.md](operations-2.md#gethealthcheck) |
| `GetHealthCheckCount` | Retrieves the number of health checks that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#gethealthcheckcount) |
| `GetHealthCheckLastFailureReason` | Gets the reason that a specified health check failed most recently. | [operations-2.md](operations-2.md#gethealthchecklastfailurereason) |
| `GetHealthCheckSource` | Gets information about a specified health check source, including its status and the virtual private cloud (VPC), ... | [operations-2.md](operations-2.md#gethealthchecksource) |
| `GetHealthCheckStatus` | Gets status of a specified health check. | [operations-2.md](operations-2.md#gethealthcheckstatus) |
| `GetHostedZone` | Gets information about a specified hosted zone including the four name servers assigned to the hosted zone. | [operations-2.md](operations-2.md#gethostedzone) |
| `GetHostedZoneChangeBatch` | Returns one change batch from the change history of a hosted zone, including every change in the batch. | [operations-2.md](operations-2.md#gethostedzonechangebatch) |
| `GetHostedZoneCount` | Retrieves the number of hosted zones that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#gethostedzonecount) |
| `GetHostedZoneLimit` | Gets the specified limit for a specified hosted zone, for example, the maximum number of records that you can create in ... | [operations-2.md](operations-2.md#gethostedzonelimit) |
| `GetQueryLoggingConfig` | Gets information about a specified configuration for DNS query logging. | [operations-2.md](operations-2.md#getqueryloggingconfig) |
| `GetReusableDelegationSet` | Retrieves information about a specified reusable delegation set, including the four name servers that are assigned to ... | [operations-2.md](operations-2.md#getreusabledelegationset) |
| `GetReusableDelegationSetLimit` | Gets the maximum number of hosted zones that you can associate with the specified reusable delegation set. | [operations-2.md](operations-2.md#getreusabledelegationsetlimit) |
| `GetTrafficPolicy` | Gets information about a specific traffic policy version. | [operations-2.md](operations-2.md#gettrafficpolicy) |
| `GetTrafficPolicyInstance` | Gets information about a specified traffic policy instance. | [operations-2.md](operations-2.md#gettrafficpolicyinstance) |
| `GetTrafficPolicyInstanceCount` | Gets the number of traffic policy instances that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#gettrafficpolicyinstancecount) |
| `ListCidrBlocks` | Returns a paginated list of location objects and their CIDR blocks. | [operations-2.md](operations-2.md#listcidrblocks) |
| `ListCidrCollections` | Returns a paginated list of CIDR collections in the Amazon Web Services account (metadata only). | [operations-2.md](operations-2.md#listcidrcollections) |
| `ListCidrLocations` | Returns a paginated list of CIDR locations for the given collection (metadata only, does not include CIDR blocks). | [operations-2.md](operations-2.md#listcidrlocations) |
| `ListGeoLocations` | Retrieves a list of supported geographic locations. | [operations-2.md](operations-2.md#listgeolocations) |
| `ListHealthCheckSources` | Retrieves a list of the health check sources that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#listhealthchecksources) |
| `ListHealthChecks` | Retrieve a list of the health checks that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#listhealthchecks) |
| `ListHealthChecksBySource` | Retrieves a list of the health checks that use a specified health check source. | [operations-2.md](operations-2.md#listhealthchecksbysource) |
| `ListHostedZoneChangeBatches` | Lists the change batches in an Amazon Route 53 hosted zone. | [operations-2.md](operations-2.md#listhostedzonechangebatches) |
| `ListHostedZones` | Retrieves a list of the public and private hosted zones that are associated with the current Amazon Web Services ... | [operations-2.md](operations-2.md#listhostedzones) |
| `ListHostedZonesByName` | Retrieves a list of your hosted zones in lexicographic order. | [operations-2.md](operations-2.md#listhostedzonesbyname) |
| `ListHostedZonesByVPC` | Lists all the private hosted zones that a specified VPC is associated with, regardless of which Amazon Web Services ... | [operations-2.md](operations-2.md#listhostedzonesbyvpc) |
| `ListQueryLoggingConfigs` | Lists the configurations for DNS query logging that are associated with the current Amazon Web Services account or the ... | [operations-2.md](operations-2.md#listqueryloggingconfigs) |
| `ListResourceRecordSetChanges` | Lists the individual changes in the change history of a hosted zone. | [operations-2.md](operations-2.md#listresourcerecordsetchanges) |
| `ListResourceRecordSetProtections` | Lists the resource record set protections in a hosted zone. | [operations-2.md](operations-2.md#listresourcerecordsetprotections) |
| `ListResourceRecordSets` | Lists the resource record sets in a specified hosted zone. | [operations-2.md](operations-2.md#listresourcerecordsets) |
| `ListReusableDelegationSets` | Retrieves a list of the reusable delegation sets that are associated with the current Amazon Web Services account. | [operations-2.md](operations-2.md#listreusabledelegationsets) |
| `ListTagsForResource` | Lists tags for one health check or hosted zone. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTagsForResources` | Lists tags for up to 10 health checks or hosted zones. | [operations-2.md](operations-2.md#listtagsforresources) |
| `ListTrafficPolicies` | Gets information about the latest version for every traffic policy that is associated with the current Amazon Web ... | [operations-2.md](operations-2.md#listtrafficpolicies) |
| `ListTrafficPolicyInstances` | Gets information about the traffic policy instances that you created by using the current Amazon Web Services account. | [operations-2.md](operations-2.md#listtrafficpolicyinstances) |
| `ListTrafficPolicyInstancesByHostedZone` | Gets information about the traffic policy instances that you created in a specified hosted zone. | [operations-2.md](operations-2.md#listtrafficpolicyinstancesbyhostedzone) |
| `ListTrafficPolicyInstancesByPolicy` | Gets information about the traffic policy instances that you created by using a specify traffic policy version. | [operations-2.md](operations-2.md#listtrafficpolicyinstancesbypolicy) |
| `ListTrafficPolicyVersions` | Gets information about all of the versions for a specified traffic policy. | [operations-2.md](operations-2.md#listtrafficpolicyversions) |
| `ListVPCAssociationAuthorizations` | Gets a list of the VPCs that were created by other accounts and that can be associated with a specified hosted zone ... | [operations-2.md](operations-2.md#listvpcassociationauthorizations) |
| `TestDNSAnswer` | Gets the value that Amazon Route 53 returns in response to a DNS request for a specified record name and type. | [operations-2.md](operations-2.md#testdnsanswer) |
| `UpdateHealthCheck` | Updates an existing health check. | [operations-2.md](operations-2.md#updatehealthcheck) |
| `UpdateHostedZoneComment` | Updates the comment for a specified hosted zone. | [operations-2.md](operations-2.md#updatehostedzonecomment) |
| `UpdateHostedZoneFeatures` | Updates the features configuration for a hosted zone. | [operations-2.md](operations-2.md#updatehostedzonefeatures) |
| `UpdateHostedZoneTier` | Changes the tier of a hosted zone. | [operations-2.md](operations-2.md#updatehostedzonetier) |
| `UpdateTrafficPolicyComment` | Updates the comment for a specified traffic policy version. | [operations-2.md](operations-2.md#updatetrafficpolicycomment) |
| `UpdateTrafficPolicyInstance` | Updates the resource record sets in a specified hosted zone that were created based on the settings in a specified ... | [operations-2.md](operations-2.md#updatetrafficpolicyinstance) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `route-53`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `route-53`. | [shapes-2.md](shapes-2.md) |
