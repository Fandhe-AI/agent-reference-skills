# Amazon CloudWatch Application Signals API (application-signals)

| Name | Description | Path |
|---|---|---|
| `BatchDeleteInstrumentationConfigurations` | Deletes multiple instrumentation configurations in a single request. | [operations-1.md](operations-1.md#batchdeleteinstrumentationconfigurations) |
| `BatchGetServiceLevelObjectiveBudgetReport` | Use this operation to retrieve one or more service level objective (SLO) budget reports. | [operations-1.md](operations-1.md#batchgetservicelevelobjectivebudgetreport) |
| `BatchUpdateExclusionWindows` | Add or remove time window exclusions for one or more Service Level Objectives (SLOs). | [operations-1.md](operations-1.md#batchupdateexclusionwindows) |
| `CreateInstrumentationConfiguration` | Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and ... | [operations-1.md](operations-1.md#createinstrumentationconfiguration) |
| `CreateServiceLevelObjective` | Creates a service level objective (SLO), which can help you ensure that your critical business operations are meeting ... | [operations-1.md](operations-1.md#createservicelevelobjective) |
| `DeleteGroupingConfiguration` | Deletes the grouping configuration for this account. | [operations-1.md](operations-1.md#deletegroupingconfiguration) |
| `DeleteInstrumentationConfiguration` | Deletes the specified instrumentation configuration. | [operations-1.md](operations-1.md#deleteinstrumentationconfiguration) |
| `DeleteServiceLevelObjective` | Deletes the specified service level objective. | [operations-1.md](operations-1.md#deleteservicelevelobjective) |
| `GetInstrumentationConfiguration` | Returns the details of a single instrumentation configuration identified by service, environment, signal type, and ... | [operations-1.md](operations-1.md#getinstrumentationconfiguration) |
| `GetInstrumentationConfigurationStatus` | Retrieves the status history for a single instrumentation configuration during a specified time range. | [operations-1.md](operations-1.md#getinstrumentationconfigurationstatus) |
| `GetService` | Returns information about a service discovered by Application Signals. | [operations-1.md](operations-1.md#getservice) |
| `GetServiceLevelObjective` | Returns information about one SLO created in the account. | [operations-1.md](operations-1.md#getservicelevelobjective) |
| `ListAuditFindings` | Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis. | [operations-1.md](operations-1.md#listauditfindings) |
| `ListEntityEvents` | Returns a list of change events for a specific entity, such as deployments, configuration changes, or other ... | [operations-1.md](operations-1.md#listentityevents) |
| `ListGroupingAttributeDefinitions` | Returns the current grouping configuration for this account, including all custom grouping attribute definitions that ... | [operations-1.md](operations-1.md#listgroupingattributedefinitions) |
| `ListInstrumentationConfigurations` | Returns all active instrumentation configurations for a service and environment. | [operations-1.md](operations-1.md#listinstrumentationconfigurations) |
| `ListServiceDependencies` | Returns a list of service dependencies of the service that you specify. | [operations-1.md](operations-1.md#listservicedependencies) |
| `ListServiceDependents` | Returns the list of dependents that invoked the specified service during the provided time range. | [operations-1.md](operations-1.md#listservicedependents) |
| `ListServiceLevelObjectiveExclusionWindows` | Retrieves all exclusion windows configured for a specific SLO. | [operations-1.md](operations-1.md#listservicelevelobjectiveexclusionwindows) |
| `ListServiceLevelObjectives` | Returns a list of SLOs created in this account. | [operations-1.md](operations-1.md#listservicelevelobjectives) |
| `ListServiceOperations` | Returns a list of the operations of this service that have been discovered by Application Signals. | [operations-1.md](operations-1.md#listserviceoperations) |
| `ListServiceStates` | Returns information about the last deployment and other change states of services. | [operations-1.md](operations-1.md#listservicestates) |
| `ListServices` | Returns a list of services that have been discovered by Application Signals. | [operations-1.md](operations-1.md#listservices) |
| `ListTagsForResource` | Displays the tags associated with a CloudWatch resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutGroupingConfiguration` | Creates or updates the grouping configuration for this account. | [operations-1.md](operations-1.md#putgroupingconfiguration) |
| `ReportInstrumentationConfigurationStatus` | Reports the status of one or more instrumentation configurations from SDK instances. | [operations-1.md](operations-1.md#reportinstrumentationconfigurationstatus) |
| `StartDiscovery` | Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the ... | [operations-1.md](operations-1.md#startdiscovery) |
| `TagResource` | Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level objective. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateServiceLevelObjective` | Updates an existing service level objective (SLO). | [operations-1.md](operations-1.md#updateservicelevelobjective) |
| Data types | Structures, unions, enums and errors referenced by the operations of `application-signals`. | [shapes-1.md](shapes-1.md) |
