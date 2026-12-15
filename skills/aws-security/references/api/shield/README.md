# AWS Shield API (shield)

| Name | Description | Path |
|---|---|---|
| `AssociateDRTLogBucket` | Authorizes the Shield Response Team (SRT) to access the specified Amazon S3 bucket containing log data such as ... | [operations-1.md](operations-1.md#associatedrtlogbucket) |
| `AssociateDRTRole` | Authorizes the Shield Response Team (SRT) using the specified role, to access your Amazon Web Services account to ... | [operations-1.md](operations-1.md#associatedrtrole) |
| `AssociateHealthCheck` | Adds health-based detection to the Shield Advanced protection for a resource. | [operations-1.md](operations-1.md#associatehealthcheck) |
| `AssociateProactiveEngagementDetails` | Initializes proactive engagement and sets the list of contacts for the Shield Response Team (SRT) to use. | [operations-1.md](operations-1.md#associateproactiveengagementdetails) |
| `CreateProtection` | Enables Shield Advanced for a specific Amazon Web Services resource. | [operations-1.md](operations-1.md#createprotection) |
| `CreateProtectionGroup` | Creates a grouping of protected resources so they can be handled as a collective. | [operations-1.md](operations-1.md#createprotectiongroup) |
| `CreateSubscription` | Activates Shield Advanced for an account. | [operations-1.md](operations-1.md#createsubscription) |
| `DeleteProtection` | Deletes an Shield Advanced Protection. | [operations-1.md](operations-1.md#deleteprotection) |
| `DeleteProtectionGroup` | Removes the specified protection group. | [operations-1.md](operations-1.md#deleteprotectiongroup) |
| `DeleteSubscription` | Removes Shield Advanced from an account. | [operations-1.md](operations-1.md#deletesubscription) |
| `DescribeAttack` | Describes the details of a DDoS attack. | [operations-1.md](operations-1.md#describeattack) |
| `DescribeAttackStatistics` | Provides information about the number and type of attacks Shield has detected in the last year for all resources that ... | [operations-1.md](operations-1.md#describeattackstatistics) |
| `DescribeDRTAccess` | Returns the current role and list of Amazon S3 log buckets used by the Shield Response Team (SRT) to access your Amazon ... | [operations-1.md](operations-1.md#describedrtaccess) |
| `DescribeEmergencyContactSettings` | A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you if you have ... | [operations-1.md](operations-1.md#describeemergencycontactsettings) |
| `DescribeProtection` | Lists the details of a Protection object. | [operations-1.md](operations-1.md#describeprotection) |
| `DescribeProtectionGroup` | Returns the specification for the specified protection group. | [operations-1.md](operations-1.md#describeprotectiongroup) |
| `DescribeSubscription` | Provides details about the Shield Advanced subscription for an account. | [operations-1.md](operations-1.md#describesubscription) |
| `DisableApplicationLayerAutomaticResponse` | Disable the Shield Advanced automatic application layer DDoS mitigation feature for the protected resource. | [operations-1.md](operations-1.md#disableapplicationlayerautomaticresponse) |
| `DisableProactiveEngagement` | Removes authorization from the Shield Response Team (SRT) to notify contacts about escalations to the SRT and to ... | [operations-1.md](operations-1.md#disableproactiveengagement) |
| `DisassociateDRTLogBucket` | Removes the Shield Response Team's (SRT) access to the specified Amazon S3 bucket containing the logs that you shared ... | [operations-1.md](operations-1.md#disassociatedrtlogbucket) |
| `DisassociateDRTRole` | Removes the Shield Response Team's (SRT) access to your Amazon Web Services account. | [operations-1.md](operations-1.md#disassociatedrtrole) |
| `DisassociateHealthCheck` | Removes health-based detection from the Shield Advanced protection for a resource. | [operations-1.md](operations-1.md#disassociatehealthcheck) |
| `EnableApplicationLayerAutomaticResponse` | Enable the Shield Advanced automatic application layer DDoS mitigation for the protected resource. | [operations-1.md](operations-1.md#enableapplicationlayerautomaticresponse) |
| `EnableProactiveEngagement` | Authorizes the Shield Response Team (SRT) to use email and phone to notify contacts about escalations to the SRT and to ... | [operations-1.md](operations-1.md#enableproactiveengagement) |
| `GetSubscriptionState` | Returns the `SubscriptionState`, either `Active` or `Inactive`. | [operations-1.md](operations-1.md#getsubscriptionstate) |
| `ListAttacks` | Returns all ongoing DDoS attacks or all DDoS attacks during a specified time period. | [operations-1.md](operations-1.md#listattacks) |
| `ListProtectionGroups` | Retrieves ProtectionGroup objects for the account. | [operations-1.md](operations-1.md#listprotectiongroups) |
| `ListProtections` | Retrieves Protection objects for the account. | [operations-1.md](operations-1.md#listprotections) |
| `ListResourcesInProtectionGroup` | Retrieves the resources that are included in the protection group. | [operations-1.md](operations-1.md#listresourcesinprotectiongroup) |
| `ListTagsForResource` | Gets information about Amazon Web Services tags for a specified Amazon Resource Name (ARN) in Shield. | [operations-1.md](operations-1.md#listtagsforresource) |
| `TagResource` | Adds or updates tags for a resource in Shield. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from a resource in Shield. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateApplicationLayerAutomaticResponse` | Updates an existing Shield Advanced automatic application layer DDoS mitigation configuration for the specified ... | [operations-1.md](operations-1.md#updateapplicationlayerautomaticresponse) |
| `UpdateEmergencyContactSettings` | Updates the details of the list of email addresses and phone numbers that the Shield Response Team (SRT) can use to ... | [operations-1.md](operations-1.md#updateemergencycontactsettings) |
| `UpdateProtectionGroup` | Updates an existing protection group. | [operations-1.md](operations-1.md#updateprotectiongroup) |
| `UpdateSubscription` | Updates the details of an existing subscription. | [operations-1.md](operations-1.md#updatesubscription) |
| Data types | Structures, unions, enums and errors referenced by the operations of `shield`. | [shapes-1.md](shapes-1.md) |
