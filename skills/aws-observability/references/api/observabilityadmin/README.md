# CloudWatch Observability Admin Service API (observabilityadmin)

| Name | Description | Path |
|---|---|---|
| `CreateCentralizationRuleForOrganization` | Creates a centralization rule that applies across an Amazon Web Services Organization. | [operations-1.md](operations-1.md#createcentralizationrulefororganization) |
| `CreateConnector` | Creates a connector to a third-party cloud provider. | [operations-1.md](operations-1.md#createconnector) |
| `CreateDatasetIntegration` | Creates a dataset integration for the caller's account in the current region and returns its ARN. | [operations-1.md](operations-1.md#createdatasetintegration) |
| `CreateS3TableIntegration` | Creates an integration between CloudWatch and S3 Tables for analytics. | [operations-1.md](operations-1.md#creates3tableintegration) |
| `CreateTelemetryPipeline` | Creates a telemetry pipeline for processing and transforming telemetry data. | [operations-1.md](operations-1.md#createtelemetrypipeline) |
| `CreateTelemetryRule` | Creates a telemetry rule that defines how telemetry should be configured for Amazon Web Services resources in your ... | [operations-1.md](operations-1.md#createtelemetryrule) |
| `CreateTelemetryRuleForOrganization` | Creates a telemetry rule that applies across an Amazon Web Services Organization. | [operations-1.md](operations-1.md#createtelemetryrulefororganization) |
| `DeleteCentralizationRuleForOrganization` | Deletes an organization-wide centralization rule. | [operations-1.md](operations-1.md#deletecentralizationrulefororganization) |
| `DeleteConnector` | Deletes a connector and its telemetry manifest. | [operations-1.md](operations-1.md#deleteconnector) |
| `DeleteDatasetIntegration` | Deletes a dataset integration for the caller's account in the current region. | [operations-1.md](operations-1.md#deletedatasetintegration) |
| `DeleteS3TableIntegration` | Deletes an S3 Table integration and its associated data. | [operations-1.md](operations-1.md#deletes3tableintegration) |
| `DeleteTelemetryPipeline` | Deletes a telemetry pipeline and its associated resources. | [operations-1.md](operations-1.md#deletetelemetrypipeline) |
| `DeleteTelemetryRule` | Deletes a telemetry rule from your account. | [operations-1.md](operations-1.md#deletetelemetryrule) |
| `DeleteTelemetryRuleForOrganization` | Deletes an organization-wide telemetry rule. | [operations-1.md](operations-1.md#deletetelemetryrulefororganization) |
| `GetCentralizationRuleForOrganization` | Retrieves the details of a specific organization centralization rule. | [operations-1.md](operations-1.md#getcentralizationrulefororganization) |
| `GetConnector` | Retrieves the details of a connector. | [operations-1.md](operations-1.md#getconnector) |
| `GetConnectorTelemetryManifest` | Retrieves the telemetry manifest of a connector and its current version. | [operations-1.md](operations-1.md#getconnectortelemetrymanifest) |
| `GetConnectorTelemetrySetup` | Generates the artifacts that you use to create the infrastructure in your cloud provider that delivers the telemetry ... | [operations-1.md](operations-1.md#getconnectortelemetrysetup) |
| `GetDatasetIntegration` | Returns the dataset integration for the caller's account in the current region. | [operations-1.md](operations-1.md#getdatasetintegration) |
| `GetS3TableIntegration` | Retrieves information about a specific S3 Table integration, including its configuration, status, and metadata. | [operations-1.md](operations-1.md#gets3tableintegration) |
| `GetTelemetryEnrichmentStatus` | Returns the current status of the resource tags for telemetry feature, which enhances telemetry data with additional ... | [operations-1.md](operations-1.md#gettelemetryenrichmentstatus) |
| `GetTelemetryEvaluationStatus` | Returns the current onboarding status of the telemetry config feature, including the status of the feature and reason ... | [operations-1.md](operations-1.md#gettelemetryevaluationstatus) |
| `GetTelemetryEvaluationStatusForOrganization` | This returns the onboarding status of the telemetry configuration feature for the organization. | [operations-1.md](operations-1.md#gettelemetryevaluationstatusfororganization) |
| `GetTelemetryPipeline` | Retrieves information about a specific telemetry pipeline, including its configuration, status, and metadata. | [operations-1.md](operations-1.md#gettelemetrypipeline) |
| `GetTelemetryRule` | Retrieves the details of a specific telemetry rule in your account. | [operations-1.md](operations-1.md#gettelemetryrule) |
| `GetTelemetryRuleForOrganization` | Retrieves the details of a specific organization telemetry rule. | [operations-1.md](operations-1.md#gettelemetryrulefororganization) |
| `GetThirdPartyTelemetryEnrichment` | Returns the details of a third-party telemetry enrichment, including its status and source configuration. | [operations-1.md](operations-1.md#getthirdpartytelemetryenrichment) |
| `ListCentralizationRulesForOrganization` | Lists all centralization rules in your organization. | [operations-1.md](operations-1.md#listcentralizationrulesfororganization) |
| `ListConnectors` | Lists the connectors in the account and Region. | [operations-1.md](operations-1.md#listconnectors) |
| `ListDatasetIntegrations` | Returns the dataset integrations in your account. | [operations-1.md](operations-1.md#listdatasetintegrations) |
| `ListResourceTelemetry` | Returns a list of telemetry configurations for Amazon Web Services resources supported by telemetry config. | [operations-1.md](operations-1.md#listresourcetelemetry) |
| `ListResourceTelemetryForOrganization` | Returns a list of telemetry configurations for Amazon Web Services resources supported by telemetry config in the ... | [operations-1.md](operations-1.md#listresourcetelemetryfororganization) |
| `ListResourcesByConnector` | Lists resources in your cloud provider that the connector can access, such as management groups, subscriptions, ... | [operations-1.md](operations-1.md#listresourcesbyconnector) |
| `ListS3TableIntegrations` | Lists all S3 Table integrations in your account. | [operations-1.md](operations-1.md#lists3tableintegrations) |
| `ListTagsForResource` | Lists all tags attached to the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTelemetryPipelines` | Returns a list of telemetry pipelines in your account. | [operations-1.md](operations-1.md#listtelemetrypipelines) |
| `ListTelemetryRules` | Lists all telemetry rules in your account. | [operations-1.md](operations-1.md#listtelemetryrules) |
| `ListTelemetryRulesForOrganization` | Lists all telemetry rules in your organization. | [operations-1.md](operations-1.md#listtelemetryrulesfororganization) |
| `ListThirdPartyTelemetryEnrichments` | Returns a summary of each third-party telemetry enrichment in your account and Region. | [operations-1.md](operations-1.md#listthirdpartytelemetryenrichments) |
| `PutConnectorTelemetryManifest` | Creates or replaces the telemetry manifest of a connector. | [operations-1.md](operations-1.md#putconnectortelemetrymanifest) |
| `StartTelemetryEnrichment` | Enables the resource tags for telemetry feature for your account, which enhances telemetry data with additional ... | [operations-1.md](operations-1.md#starttelemetryenrichment) |
| `StartTelemetryEvaluation` | This action begins onboarding the caller Amazon Web Services account to the telemetry config feature. | [operations-1.md](operations-1.md#starttelemetryevaluation) |
| `StartTelemetryEvaluationForOrganization` | This actions begins onboarding the organization and all member accounts to the telemetry config feature. | [operations-1.md](operations-1.md#starttelemetryevaluationfororganization) |
| `StartTelemetryPipelineRefresh` | Starts a refresh of an external-cloud telemetry pipeline. | [operations-1.md](operations-1.md#starttelemetrypipelinerefresh) |
| `StartThirdPartyTelemetryEnrichment` | Starts a third-party telemetry enrichment. | [operations-1.md](operations-1.md#startthirdpartytelemetryenrichment) |
| `StopTelemetryEnrichment` | Disables the resource tags for telemetry feature for your account, stopping the enhancement of telemetry data with ... | [operations-1.md](operations-1.md#stoptelemetryenrichment) |
| `StopTelemetryEvaluation` | This action begins offboarding the caller Amazon Web Services account from the telemetry config feature. | [operations-1.md](operations-1.md#stoptelemetryevaluation) |
| `StopTelemetryEvaluationForOrganization` | This action offboards the Organization of the caller Amazon Web Services account from the telemetry config feature. | [operations-1.md](operations-1.md#stoptelemetryevaluationfororganization) |
| `StopThirdPartyTelemetryEnrichment` | Stops a third-party telemetry enrichment. | [operations-1.md](operations-1.md#stopthirdpartytelemetryenrichment) |
| `TagResource` | Adds or updates tags for a resource. | [operations-1.md](operations-1.md#tagresource) |
| `TestTelemetryPipeline` | Tests a pipeline configuration with sample records to validate data processing before deployment. | [operations-1.md](operations-1.md#testtelemetrypipeline) |
| `UntagResource` | Removes tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateCentralizationRuleForOrganization` | Updates an existing centralization rule that applies across an Amazon Web Services Organization. | [operations-1.md](operations-1.md#updatecentralizationrulefororganization) |
| `UpdateDatasetIntegration` | Updates a dataset integration for the caller's account in the current region. | [operations-1.md](operations-1.md#updatedatasetintegration) |
| `UpdateTelemetryPipeline` | Updates the configuration of an existing telemetry pipeline. | [operations-1.md](operations-1.md#updatetelemetrypipeline) |
| `UpdateTelemetryRule` | Updates an existing telemetry rule in your account. | [operations-1.md](operations-1.md#updatetelemetryrule) |
| `UpdateTelemetryRuleForOrganization` | Updates an existing telemetry rule that applies across an Amazon Web Services Organization. | [operations-1.md](operations-1.md#updatetelemetryrulefororganization) |
| `ValidateTelemetryPipelineConfiguration` | Validates a pipeline configuration without creating the pipeline. | [operations-1.md](operations-1.md#validatetelemetrypipelineconfiguration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `observabilityadmin`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `observabilityadmin`. | [shapes-2.md](shapes-2.md) |
