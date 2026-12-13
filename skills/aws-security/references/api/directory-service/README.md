# AWS Directory Service API (directory-service)

| Name | Description | Path |
|---|---|---|
| `AcceptSharedDirectory` | Accepts a directory sharing request that was sent from the directory owner account. | [operations-1.md](operations-1.md#acceptshareddirectory) |
| `AddIpRoutes` | If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR address ... | [operations-1.md](operations-1.md#addiproutes) |
| `AddRegion` | Adds two domain controllers in the specified Region for the specified directory. | [operations-1.md](operations-1.md#addregion) |
| `AddTagsToResource` | Adds or overwrites one or more tags for the specified directory. | [operations-1.md](operations-1.md#addtagstoresource) |
| `CancelSchemaExtension` | Cancels an in-progress schema extension to a Microsoft AD directory. | [operations-1.md](operations-1.md#cancelschemaextension) |
| `ConnectDirectory` | Creates an AD Connector to connect to a self-managed directory. | [operations-1.md](operations-1.md#connectdirectory) |
| `CreateAlias` | Creates an alias for a directory and assigns the alias to the directory. | [operations-1.md](operations-1.md#createalias) |
| `CreateComputer` | Creates an Active Directory computer object in the specified directory. | [operations-1.md](operations-1.md#createcomputer) |
| `CreateConditionalForwarder` | Creates a conditional forwarder associated with your Amazon Web Services directory. | [operations-1.md](operations-1.md#createconditionalforwarder) |
| `CreateDirectory` | Creates a Simple AD directory. | [operations-1.md](operations-1.md#createdirectory) |
| `CreateHybridAD` | Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon Web Services. | [operations-1.md](operations-1.md#createhybridad) |
| `CreateLogSubscription` | Creates a subscription to forward real-time Directory Service domain controller security logs to the specified Amazon ... | [operations-1.md](operations-1.md#createlogsubscription) |
| `CreateMicrosoftAD` | Creates a Microsoft AD directory in the Amazon Web Services Cloud. | [operations-1.md](operations-1.md#createmicrosoftad) |
| `CreateSnapshot` | Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. | [operations-1.md](operations-1.md#createsnapshot) |
| `CreateTrust` | Directory Service for Microsoft Active Directory allows you to configure trust relationships. | [operations-1.md](operations-1.md#createtrust) |
| `DeleteADAssessment` | Deletes a directory assessment and all associated data. | [operations-1.md](operations-1.md#deleteadassessment) |
| `DeleteConditionalForwarder` | Deletes a conditional forwarder that has been set up for your Amazon Web Services directory. | [operations-1.md](operations-1.md#deleteconditionalforwarder) |
| `DeleteDirectory` | Deletes an Directory Service directory. | [operations-1.md](operations-1.md#deletedirectory) |
| `DeleteLogSubscription` | Deletes the specified log subscription. | [operations-1.md](operations-1.md#deletelogsubscription) |
| `DeleteSnapshot` | Deletes a directory snapshot. | [operations-1.md](operations-1.md#deletesnapshot) |
| `DeleteTrust` | Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain. | [operations-1.md](operations-1.md#deletetrust) |
| `DeregisterCertificate` | Deletes from the system the certificate that was registered for secure LDAP or client certificate authentication. | [operations-1.md](operations-1.md#deregistercertificate) |
| `DeregisterEventTopic` | Removes the specified directory as a publisher to the specified Amazon SNS topic. | [operations-1.md](operations-1.md#deregistereventtopic) |
| `DescribeADAssessment` | Retrieves detailed information about a directory assessment, including its current status, validation results, and ... | [operations-1.md](operations-1.md#describeadassessment) |
| `DescribeCAEnrollmentPolicy` | Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified directory. | [operations-1.md](operations-1.md#describecaenrollmentpolicy) |
| `DescribeCertificate` | Displays information about the certificate registered for secure LDAP or client certificate authentication. | [operations-1.md](operations-1.md#describecertificate) |
| `DescribeClientAuthenticationSettings` | Retrieves information about the type of client authentication for the specified directory, if the type is specified. | [operations-1.md](operations-1.md#describeclientauthenticationsettings) |
| `DescribeConditionalForwarders` | Obtains information about the conditional forwarders for this account. | [operations-1.md](operations-1.md#describeconditionalforwarders) |
| `DescribeDirectories` | Obtains information about the directories that belong to this account. | [operations-1.md](operations-1.md#describedirectories) |
| `DescribeDirectoryDataAccess` | Obtains status of directory data access enablement through the Directory Service Data API for the specified directory. | [operations-1.md](operations-1.md#describedirectorydataaccess) |
| `DescribeDomainControllers` | Provides information about any domain controllers in your directory. | [operations-1.md](operations-1.md#describedomaincontrollers) |
| `DescribeEventTopics` | Obtains information about which Amazon SNS topics receive status messages from the specified directory. | [operations-1.md](operations-1.md#describeeventtopics) |
| `DescribeHybridADUpdate` | Retrieves information about update activities for a hybrid directory. | [operations-1.md](operations-1.md#describehybridadupdate) |
| `DescribeLDAPSSettings` | Describes the status of LDAP security for the specified directory. | [operations-1.md](operations-1.md#describeldapssettings) |
| `DescribeRegions` | Provides information about the Regions that are configured for multi-Region replication. | [operations-1.md](operations-1.md#describeregions) |
| `DescribeSettings` | Retrieves information about the configurable settings for the specified directory. | [operations-1.md](operations-1.md#describesettings) |
| `DescribeSharedDirectories` | Returns the shared directories in your account. | [operations-1.md](operations-1.md#describeshareddirectories) |
| `DescribeSnapshots` | Obtains information about the directory snapshots that belong to this account. | [operations-1.md](operations-1.md#describesnapshots) |
| `DescribeTrusts` | Obtains information about the trust relationships for this account. | [operations-1.md](operations-1.md#describetrusts) |
| `DescribeUpdateDirectory` | Describes the updates of a directory for a particular update type. | [operations-1.md](operations-1.md#describeupdatedirectory) |
| `DisableCAEnrollmentPolicy` | Disables the certificate authority (CA) enrollment policy for the specified directory. | [operations-1.md](operations-1.md#disablecaenrollmentpolicy) |
| `DisableClientAuthentication` | Disables alternative client authentication methods for the specified directory. | [operations-1.md](operations-1.md#disableclientauthentication) |
| `DisableDirectoryDataAccess` | Deactivates access to directory data via the Directory Service Data API for the specified directory. | [operations-1.md](operations-1.md#disabledirectorydataaccess) |
| `DisableLDAPS` | Deactivates LDAP secure calls for the specified directory. | [operations-1.md](operations-1.md#disableldaps) |
| `DisableRadius` | Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an ... | [operations-1.md](operations-1.md#disableradius) |
| `DisableSso` | Disables single-sign on for a directory. | [operations-1.md](operations-1.md#disablesso) |
| `EnableCAEnrollmentPolicy` | Enables certificate authority (CA) enrollment policy for the specified directory. | [operations-1.md](operations-1.md#enablecaenrollmentpolicy) |
| `EnableClientAuthentication` | Enables alternative client authentication methods for the specified directory. | [operations-2.md](operations-2.md#enableclientauthentication) |
| `EnableDirectoryDataAccess` | Enables access to directory data via the Directory Service Data API for the specified directory. | [operations-2.md](operations-2.md#enabledirectorydataaccess) |
| `EnableLDAPS` | Activates the switch for the specific directory to always use LDAP secure calls. | [operations-2.md](operations-2.md#enableldaps) |
| `EnableRadius` | Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD ... | [operations-2.md](operations-2.md#enableradius) |
| `EnableSso` | Enables single sign-on for a directory. | [operations-2.md](operations-2.md#enablesso) |
| `GetDirectoryLimits` | Obtains directory limit information for the current Region. | [operations-2.md](operations-2.md#getdirectorylimits) |
| `GetSnapshotLimits` | Obtains the manual snapshot limits for a directory. | [operations-2.md](operations-2.md#getsnapshotlimits) |
| `ListADAssessments` | Retrieves a list of directory assessments for the specified directory or all assessments in your account. | [operations-2.md](operations-2.md#listadassessments) |
| `ListCertificates` | For the specified directory, lists all the certificates registered for a secure LDAP or client certificate ... | [operations-2.md](operations-2.md#listcertificates) |
| `ListIpRoutes` | Lists the address blocks that you have added to a directory. | [operations-2.md](operations-2.md#listiproutes) |
| `ListLogSubscriptions` | Lists the active log subscriptions for the Amazon Web Services account. | [operations-2.md](operations-2.md#listlogsubscriptions) |
| `ListSchemaExtensions` | Lists all schema extensions applied to a Microsoft AD Directory. | [operations-2.md](operations-2.md#listschemaextensions) |
| `ListTagsForResource` | Lists all tags on a directory. | [operations-2.md](operations-2.md#listtagsforresource) |
| `RegisterCertificate` | Registers a certificate for a secure LDAP or client certificate authentication. | [operations-2.md](operations-2.md#registercertificate) |
| `RegisterEventTopic` | Associates a directory with an Amazon SNS topic. | [operations-2.md](operations-2.md#registereventtopic) |
| `RejectSharedDirectory` | Rejects a directory sharing request that was sent from the directory owner account. | [operations-2.md](operations-2.md#rejectshareddirectory) |
| `RemoveIpRoutes` | Removes IP address blocks from a directory. | [operations-2.md](operations-2.md#removeiproutes) |
| `RemoveRegion` | Stops all replication and removes the domain controllers from the specified Region. | [operations-2.md](operations-2.md#removeregion) |
| `RemoveTagsFromResource` | Removes tags from a directory. | [operations-2.md](operations-2.md#removetagsfromresource) |
| `ResetUserPassword` | Resets the password for any user in your Managed Microsoft AD or Simple AD directory. | [operations-2.md](operations-2.md#resetuserpassword) |
| `RestoreFromSnapshot` | Restores a directory using an existing directory snapshot. | [operations-2.md](operations-2.md#restorefromsnapshot) |
| `ShareDirectory` | Shares a specified directory (`DirectoryId`) in your Amazon Web Services account (directory owner) with another Amazon ... | [operations-2.md](operations-2.md#sharedirectory) |
| `StartADAssessment` | Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. | [operations-2.md](operations-2.md#startadassessment) |
| `StartSchemaExtension` | Applies a schema extension to a Microsoft AD directory. | [operations-2.md](operations-2.md#startschemaextension) |
| `UnshareDirectory` | Stops the directory sharing between the directory owner and consumer accounts. | [operations-2.md](operations-2.md#unsharedirectory) |
| `UpdateConditionalForwarder` | Updates a conditional forwarder that has been set up for your Amazon Web Services directory. | [operations-2.md](operations-2.md#updateconditionalforwarder) |
| `UpdateDirectorySetup` | Updates directory configuration for the specified update type. | [operations-2.md](operations-2.md#updatedirectorysetup) |
| `UpdateHybridAD` | Updates the configuration of an existing hybrid directory. | [operations-2.md](operations-2.md#updatehybridad) |
| `UpdateNumberOfDomainControllers` | Adds or removes domain controllers to or from the directory. | [operations-2.md](operations-2.md#updatenumberofdomaincontrollers) |
| `UpdateRadius` | Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or Microsoft AD ... | [operations-2.md](operations-2.md#updateradius) |
| `UpdateSettings` | Updates the configurable settings for the specified directory. | [operations-2.md](operations-2.md#updatesettings) |
| `UpdateTrust` | Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active Directory. | [operations-2.md](operations-2.md#updatetrust) |
| `VerifyTrust` | Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. | [operations-2.md](operations-2.md#verifytrust) |
| Data types | Structures, unions, enums and errors referenced by the operations of `directory-service`. | [shapes-1.md](shapes-1.md) |
