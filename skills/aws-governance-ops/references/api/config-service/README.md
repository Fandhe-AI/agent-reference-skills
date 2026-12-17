# AWS Config API (config-service)

| Name | Description | Path |
|---|---|---|
| `AssociateResourceTypes` | Adds all resource types specified in the `ResourceTypes` list to the RecordingGroup of specified configuration recorder ... | [operations-1.md](operations-1.md#associateresourcetypes) |
| `BatchGetAggregateResourceConfig` | Returns the current configuration items for resources that are present in your Config aggregator. | [operations-1.md](operations-1.md#batchgetaggregateresourceconfig) |
| `BatchGetResourceConfig` | Returns the `BaseConfigurationItem` for one or more requested resources. | [operations-1.md](operations-1.md#batchgetresourceconfig) |
| `DeleteAggregationAuthorization` | Deletes the authorization granted to the specified configuration aggregator account in a specified region. | [operations-1.md](operations-1.md#deleteaggregationauthorization) |
| `DeleteConfigRule` | Deletes the specified Config rule and all of its evaluation results. | [operations-1.md](operations-1.md#deleteconfigrule) |
| `DeleteConfigurationAggregator` | Deletes the specified configuration aggregator and the aggregated data associated with the aggregator. | [operations-1.md](operations-1.md#deleteconfigurationaggregator) |
| `DeleteConfigurationRecorder` | Deletes the customer managed configuration recorder. | [operations-1.md](operations-1.md#deleteconfigurationrecorder) |
| `DeleteConformancePack` | Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation results within ... | [operations-1.md](operations-1.md#deleteconformancepack) |
| `DeleteConnector` | Deletes the specified connector. | [operations-1.md](operations-1.md#deleteconnector) |
| `DeleteDeliveryChannel` | Deletes the delivery channel. | [operations-1.md](operations-1.md#deletedeliverychannel) |
| `DeleteEvaluationResults` | Deletes the evaluation results for the specified Config rule. | [operations-1.md](operations-1.md#deleteevaluationresults) |
| `DeleteOrganizationConfigRule` | Deletes the specified organization Config rule and all of its evaluation results from all member accounts in that ... | [operations-1.md](operations-1.md#deleteorganizationconfigrule) |
| `DeleteOrganizationConformancePack` | Deletes the specified organization conformance pack and all of the Config rules and remediation actions from all member ... | [operations-1.md](operations-1.md#deleteorganizationconformancepack) |
| `DeletePendingAggregationRequest` | Deletes pending authorization requests for a specified aggregator account in a specified region. | [operations-1.md](operations-1.md#deletependingaggregationrequest) |
| `DeleteRemediationConfiguration` | Deletes the remediation configuration. | [operations-1.md](operations-1.md#deleteremediationconfiguration) |
| `DeleteRemediationExceptions` | Deletes one or more remediation exceptions mentioned in the resource keys. | [operations-1.md](operations-1.md#deleteremediationexceptions) |
| `DeleteResourceConfig` | Records the configuration state for a custom resource that has been deleted. | [operations-1.md](operations-1.md#deleteresourceconfig) |
| `DeleteRetentionConfiguration` | Deletes the retention configuration. | [operations-1.md](operations-1.md#deleteretentionconfiguration) |
| `DeleteServiceLinkedConfigurationRecorder` | Deletes an existing service-linked configuration recorder. | [operations-1.md](operations-1.md#deleteservicelinkedconfigurationrecorder) |
| `DeleteStoredQuery` | Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region. | [operations-1.md](operations-1.md#deletestoredquery) |
| `DeliverConfigSnapshot` | Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel. | [operations-1.md](operations-1.md#deliverconfigsnapshot) |
| `DescribeAggregateComplianceByConfigRules` | Returns a list of compliant and noncompliant rules with the number of resources for compliant and noncompliant rules. | [operations-1.md](operations-1.md#describeaggregatecompliancebyconfigrules) |
| `DescribeAggregateComplianceByConformancePacks` | Returns a list of the existing and deleted conformance packs and their associated compliance status with the count of ... | [operations-1.md](operations-1.md#describeaggregatecompliancebyconformancepacks) |
| `DescribeAggregationAuthorizations` | Returns a list of authorizations granted to various aggregator accounts and regions. | [operations-1.md](operations-1.md#describeaggregationauthorizations) |
| `DescribeComplianceByConfigRule` | Indicates whether the specified Config rules are compliant. | [operations-1.md](operations-1.md#describecompliancebyconfigrule) |
| `DescribeComplianceByResource` | Indicates whether the specified Amazon Web Services resources are compliant. | [operations-1.md](operations-1.md#describecompliancebyresource) |
| `DescribeConfigRuleEvaluationStatus` | Returns status information for each of your Config managed rules. | [operations-1.md](operations-1.md#describeconfigruleevaluationstatus) |
| `DescribeConfigRules` | Returns details about your Config rules. | [operations-1.md](operations-1.md#describeconfigrules) |
| `DescribeConfigurationAggregatorSourcesStatus` | Returns status information for sources within an aggregator. | [operations-1.md](operations-1.md#describeconfigurationaggregatorsourcesstatus) |
| `DescribeConfigurationAggregators` | Returns the details of one or more configuration aggregators. | [operations-1.md](operations-1.md#describeconfigurationaggregators) |
| `DescribeConfigurationRecorderStatus` | Returns the current status of the configuration recorder you specify as well as the status of the last recording event ... | [operations-1.md](operations-1.md#describeconfigurationrecorderstatus) |
| `DescribeConfigurationRecorders` | Returns details for the configuration recorder you specify. | [operations-1.md](operations-1.md#describeconfigurationrecorders) |
| `DescribeConformancePackCompliance` | Returns compliance details for each rule in that conformance pack. | [operations-1.md](operations-1.md#describeconformancepackcompliance) |
| `DescribeConformancePackStatus` | Provides one or more conformance packs deployment status. | [operations-1.md](operations-1.md#describeconformancepackstatus) |
| `DescribeConformancePacks` | Returns a list of one or more conformance packs. | [operations-1.md](operations-1.md#describeconformancepacks) |
| `DescribeDeliveryChannelStatus` | Returns the current status of the specified delivery channel. | [operations-1.md](operations-1.md#describedeliverychannelstatus) |
| `DescribeDeliveryChannels` | Returns details about the specified delivery channel. | [operations-1.md](operations-1.md#describedeliverychannels) |
| `DescribeOrganizationConfigRuleStatuses` | Provides organization Config rule deployment status for an organization. | [operations-1.md](operations-1.md#describeorganizationconfigrulestatuses) |
| `DescribeOrganizationConfigRules` | Returns a list of organization Config rules. | [operations-1.md](operations-1.md#describeorganizationconfigrules) |
| `DescribeOrganizationConformancePackStatuses` | Provides organization conformance pack deployment status for an organization. | [operations-1.md](operations-1.md#describeorganizationconformancepackstatuses) |
| `DescribeOrganizationConformancePacks` | Returns a list of organization conformance packs. | [operations-1.md](operations-1.md#describeorganizationconformancepacks) |
| `DescribePendingAggregationRequests` | Returns a list of all pending aggregation requests. | [operations-1.md](operations-1.md#describependingaggregationrequests) |
| `DescribeRemediationConfigurations` | Returns the details of one or more remediation configurations. | [operations-1.md](operations-1.md#describeremediationconfigurations) |
| `DescribeRemediationExceptions` | Returns the details of one or more remediation exceptions. | [operations-1.md](operations-1.md#describeremediationexceptions) |
| `DescribeRemediationExecutionStatus` | Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for when steps ... | [operations-1.md](operations-1.md#describeremediationexecutionstatus) |
| `DescribeRetentionConfigurations` | Returns the details of one or more retention configurations. | [operations-1.md](operations-1.md#describeretentionconfigurations) |
| `DisassociateResourceTypes` | Removes all resource types specified in the `ResourceTypes` list from the RecordingGroup of configuration recorder and ... | [operations-1.md](operations-1.md#disassociateresourcetypes) |
| `GetAggregateComplianceDetailsByConfigRule` | Returns the evaluation results for the specified Config rule for a specific resource in a rule. | [operations-1.md](operations-1.md#getaggregatecompliancedetailsbyconfigrule) |
| `GetAggregateConfigRuleComplianceSummary` | Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator. | [operations-1.md](operations-1.md#getaggregateconfigrulecompliancesummary) |
| `GetAggregateConformancePackComplianceSummary` | Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and Amazon ... | [operations-1.md](operations-1.md#getaggregateconformancepackcompliancesummary) |
| `GetAggregateDiscoveredResourceCounts` | Returns the resource counts across accounts and regions that are present in your Config aggregator. | [operations-1.md](operations-1.md#getaggregatediscoveredresourcecounts) |
| `GetAggregateResourceConfig` | Returns configuration item that is aggregated for your specific resource in a specific source account and region. | [operations-1.md](operations-1.md#getaggregateresourceconfig) |
| `GetComplianceDetailsByConfigRule` | Returns the evaluation results for the specified Config rule. | [operations-1.md](operations-1.md#getcompliancedetailsbyconfigrule) |
| `GetComplianceDetailsByResource` | Returns the evaluation results for the specified Amazon Web Services resource. | [operations-1.md](operations-1.md#getcompliancedetailsbyresource) |
| `GetComplianceSummaryByConfigRule` | Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each. | [operations-1.md](operations-1.md#getcompliancesummarybyconfigrule) |
| `GetComplianceSummaryByResourceType` | Returns the number of resources that are compliant and the number that are noncompliant. | [operations-1.md](operations-1.md#getcompliancesummarybyresourcetype) |
| `GetConformancePackComplianceDetails` | Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by ... | [operations-1.md](operations-1.md#getconformancepackcompliancedetails) |
| `GetConformancePackComplianceSummary` | Returns compliance details for the conformance pack based on the cumulative compliance results of all the rules in that ... | [operations-1.md](operations-1.md#getconformancepackcompliancesummary) |
| `GetConnector` | Returns the details of the specified connector. | [operations-1.md](operations-1.md#getconnector) |
| `GetCustomRulePolicy` | Returns the policy definition containing the logic for your Config Custom Policy rule. | [operations-1.md](operations-1.md#getcustomrulepolicy) |
| `GetDiscoveredResourceCounts` | Returns the resource types, the number of each resource type, and the total number of resources that Config is ... | [operations-1.md](operations-1.md#getdiscoveredresourcecounts) |
| `GetOrganizationConfigRuleDetailedStatus` | Returns detailed status for each member account within an organization for a given organization Config rule. | [operations-2.md](operations-2.md#getorganizationconfigruledetailedstatus) |
| `GetOrganizationConformancePackDetailedStatus` | Returns detailed status for each member account within an organization for a given organization conformance pack. | [operations-2.md](operations-2.md#getorganizationconformancepackdetailedstatus) |
| `GetOrganizationCustomRulePolicy` | Returns the policy definition containing the logic for your organization Config Custom Policy rule. | [operations-2.md](operations-2.md#getorganizationcustomrulepolicy) |
| `GetResourceConfigHistory` | Returns a list of configurations items (CIs) for the specified resource. | [operations-2.md](operations-2.md#getresourceconfighistory) |
| `GetResourceEvaluationSummary` | Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules that were ... | [operations-2.md](operations-2.md#getresourceevaluationsummary) |
| `GetStoredQuery` | Returns the details of a specific stored query. | [operations-2.md](operations-2.md#getstoredquery) |
| `ListAggregateDiscoveredResources` | Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific resource type ... | [operations-2.md](operations-2.md#listaggregatediscoveredresources) |
| `ListConfigurationRecorders` | Returns a list of configuration recorders depending on the filters you specify. | [operations-2.md](operations-2.md#listconfigurationrecorders) |
| `ListConformancePackComplianceScores` | Returns a list of conformance pack compliance scores. | [operations-2.md](operations-2.md#listconformancepackcompliancescores) |
| `ListConnectors` | Returns a list of connectors depending on the filters you specify. | [operations-2.md](operations-2.md#listconnectors) |
| `ListDiscoveredResources` | Returns a list of resource resource identifiers for the specified resource types for the resources of that type. | [operations-2.md](operations-2.md#listdiscoveredresources) |
| `ListResourceEvaluations` | Returns a list of proactive resource evaluations. | [operations-2.md](operations-2.md#listresourceevaluations) |
| `ListStoredQueries` | Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region. | [operations-2.md](operations-2.md#liststoredqueries) |
| `ListTagsForResource` | List the tags for Config resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutAggregationAuthorization` | Authorizes the aggregator account and region to collect data from the source account and region. | [operations-2.md](operations-2.md#putaggregationauthorization) |
| `PutConfigRule` | Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired ... | [operations-2.md](operations-2.md#putconfigrule) |
| `PutConfigurationAggregator` | Creates and updates the configuration aggregator with the selected source accounts and regions. | [operations-2.md](operations-2.md#putconfigurationaggregator) |
| `PutConfigurationRecorder` | Creates or updates the customer managed configuration recorder. | [operations-2.md](operations-2.md#putconfigurationrecorder) |
| `PutConformancePack` | Creates or updates a conformance pack. | [operations-2.md](operations-2.md#putconformancepack) |
| `PutConnector` | Creates a connector that specifies the connection between a third-party cloud service provider and Config. | [operations-2.md](operations-2.md#putconnector) |
| `PutDeliveryChannel` | Creates or updates a delivery channel to deliver configuration information and other compliance information. | [operations-2.md](operations-2.md#putdeliverychannel) |
| `PutEvaluations` | Used by an Lambda function to deliver evaluation results to Config. | [operations-2.md](operations-2.md#putevaluations) |
| `PutExternalEvaluation` | Add or updates the evaluations for process checks. | [operations-2.md](operations-2.md#putexternalevaluation) |
| `PutOrganizationConfigRule` | Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources comply ... | [operations-2.md](operations-2.md#putorganizationconfigrule) |
| `PutOrganizationConformancePack` | Deploys conformance packs across member accounts in an Amazon Web Services Organization. | [operations-2.md](operations-2.md#putorganizationconformancepack) |
| `PutRemediationConfigurations` | Adds or updates the remediation configuration with a specific Config rule with the selected target or action. | [operations-2.md](operations-2.md#putremediationconfigurations) |
| `PutRemediationExceptions` | A remediation exception is when a specified resource is no longer considered for auto-remediation. | [operations-2.md](operations-2.md#putremediationexceptions) |
| `PutResourceConfig` | Records the configuration state for the resource provided in the request. | [operations-2.md](operations-2.md#putresourceconfig) |
| `PutRetentionConfiguration` | Creates and updates the retention configuration with details about retention period (number of days) that Config stores ... | [operations-2.md](operations-2.md#putretentionconfiguration) |
| `PutServiceLinkedConfigurationRecorder` | Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service based on the ... | [operations-2.md](operations-2.md#putservicelinkedconfigurationrecorder) |
| `PutStoredQuery` | Saves a new query or updates an existing saved query. | [operations-2.md](operations-2.md#putstoredquery) |
| `PutThirdPartyServiceLinkedConfigurationRecorder` | Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service provider based ... | [operations-2.md](operations-2.md#putthirdpartyservicelinkedconfigurationrecorder) |
| `SelectAggregateResourceConfig` | Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of Amazon Web ... | [operations-2.md](operations-2.md#selectaggregateresourceconfig) |
| `SelectResourceConfig` | Accepts a structured query language (SQL) `SELECT` command, performs the corresponding search, and returns resource ... | [operations-2.md](operations-2.md#selectresourceconfig) |
| `StartConfigRulesEvaluation` | Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the resources. | [operations-2.md](operations-2.md#startconfigrulesevaluation) |
| `StartConfigurationRecorder` | Starts the customer managed configuration recorder. | [operations-2.md](operations-2.md#startconfigurationrecorder) |
| `StartRemediationExecution` | Runs an on-demand remediation for the specified Config rules against the last known remediation configuration. | [operations-2.md](operations-2.md#startremediationexecution) |
| `StartResourceEvaluation` | Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply with ... | [operations-2.md](operations-2.md#startresourceevaluation) |
| `StopConfigurationRecorder` | Stops the customer managed configuration recorder. | [operations-2.md](operations-2.md#stopconfigurationrecorder) |
| `TagResource` | Associates the specified tags to a resource with the specified `ResourceArn`. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `config-service`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `config-service`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `config-service`. | [shapes-3.md](shapes-3.md) |
