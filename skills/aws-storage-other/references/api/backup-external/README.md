# AWS Backup External API (backup-external)

| Name | Description | Path |
|---|---|---|
| `AssociateDisk` | Associates a disk with the specified appliance node for data or metadata storage. | [operations-1.md](operations-1.md#associatedisk) |
| `CreateAppliance` | Creates an appliance with the specified network configuration and returns its activation information. | [operations-1.md](operations-1.md#createappliance) |
| `CreateResourceProvider` | Creates a resource provider on the specified appliance with configuration for the provider and its resource targets. | [operations-1.md](operations-1.md#createresourceprovider) |
| `DeleteAppliance` | Deletes the specified appliance. | [operations-1.md](operations-1.md#deleteappliance) |
| `DeleteNode` | Deletes the specified node from an appliance. | [operations-1.md](operations-1.md#deletenode) |
| `DeleteResourceProvider` | Deletes the specified resource provider. | [operations-1.md](operations-1.md#deleteresourceprovider) |
| `DeleteResourceTarget` | Deletes the specified resource target. | [operations-1.md](operations-1.md#deleteresourcetarget) |
| `GetActivationCredentials` | Returns activation credentials and image information for the specified appliance. | [operations-1.md](operations-1.md#getactivationcredentials) |
| `GetAgentDownload` | Returns the agent installer download URL and version for the specified appliance and platform. | [operations-1.md](operations-1.md#getagentdownload) |
| `GetAgentUpgradeSettings` | Retrieves the current auto-upgrade settings for an appliance. | [operations-1.md](operations-1.md#getagentupgradesettings) |
| `GetAppliance` | Returns the configuration and status of the specified appliance. | [operations-1.md](operations-1.md#getappliance) |
| `GetApplianceSizingRecommendation` | Returns appliance sizing recommendations for the specified workloads and projection period. | [operations-1.md](operations-1.md#getappliancesizingrecommendation) |
| `GetNode` | Returns information about the specified appliance node. | [operations-1.md](operations-1.md#getnode) |
| `GetResourceProvider` | Returns configuration, metadata, and status information for the specified resource provider. | [operations-1.md](operations-1.md#getresourceprovider) |
| `GetResourceTarget` | Returns configuration, metadata, and status information for the specified resource target. | [operations-1.md](operations-1.md#getresourcetarget) |
| `ListAppliances` | Returns a list of appliances. | [operations-1.md](operations-1.md#listappliances) |
| `ListDisks` | Returns a list of disks attached to the specified appliance node. | [operations-1.md](operations-1.md#listdisks) |
| `ListNodes` | Returns a list of nodes belonging to the specified appliance. | [operations-1.md](operations-1.md#listnodes) |
| `ListResourceProviders` | Returns a list of resource providers, optionally filtered by appliance or provider type. | [operations-1.md](operations-1.md#listresourceproviders) |
| `ListResourceTargets` | Returns a list of resource targets, optionally filtered by resource provider or target type. | [operations-1.md](operations-1.md#listresourcetargets) |
| `ListTags` | Returns the tags associated with the specified resource. | [operations-1.md](operations-1.md#listtags) |
| `PutAgentUpgradeSettings` | Configures per-appliance daily auto-upgrade settings. | [operations-1.md](operations-1.md#putagentupgradesettings) |
| `StartResourceProviderAgentUpgrade` | Starts an agent upgrade for the specified resource provider. | [operations-1.md](operations-1.md#startresourceprovideragentupgrade) |
| `StartResourceProviderMigration` | Starts migration of the specified resource provider to another appliance. | [operations-1.md](operations-1.md#startresourceprovidermigration) |
| `StartResourceProviderSync` | Starts synchronization of the resource targets for the specified resource provider. | [operations-1.md](operations-1.md#startresourceprovidersync) |
| `TagResource` | Adds or updates tags on the specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAppliance` | Updates the name, configuration, or operation mode of the specified appliance. | [operations-1.md](operations-1.md#updateappliance) |
| `UpdateResourceProvider` | Updates the configuration of the specified resource provider. | [operations-1.md](operations-1.md#updateresourceprovider) |
| `UpdateResourceTarget` | Updates the name or backup configuration of the specified resource target. | [operations-1.md](operations-1.md#updateresourcetarget) |
| `VerifyNodes` | Verifies the specified nodes, which must have a status of `PENDING_VERIFICATION`, so that they can be added to the ... | [operations-1.md](operations-1.md#verifynodes) |
| Data types | Structures, unions, enums and errors referenced by the operations of `backup-external`. | [shapes-1.md](shapes-1.md) |
