# Amazon Prometheus Service API (amp)

| Name | Description | Path |
|---|---|---|
| `CreateAlertManagerDefinition` | The `CreateAlertManagerDefinition` operation creates the alert manager definition in a workspace. | [operations-1.md](operations-1.md#createalertmanagerdefinition) |
| `CreateAnomalyDetector` | Creates an anomaly detector within a workspace using the Random Cut Forest algorithm for time-series analysis. | [operations-1.md](operations-1.md#createanomalydetector) |
| `CreateLoggingConfiguration` | The `CreateLoggingConfiguration` operation creates rules and alerting logging configuration for the workspace. | [operations-1.md](operations-1.md#createloggingconfiguration) |
| `CreateQueryLoggingConfiguration` | Creates a query logging configuration for the specified workspace. | [operations-1.md](operations-1.md#createqueryloggingconfiguration) |
| `CreateRuleGroupsNamespace` | The `CreateRuleGroupsNamespace` operation creates a rule groups namespace within a workspace. | [operations-1.md](operations-1.md#createrulegroupsnamespace) |
| `CreateScraper` | Creates a scraper to collect metrics from Prometheus-compatible sources. | [operations-1.md](operations-1.md#createscraper) |
| `CreateWorkspace` | Creates a Prometheus workspace. | [operations-1.md](operations-1.md#createworkspace) |
| `DeleteAlertManagerDefinition` | Deletes the alert manager definition from a workspace. | [operations-1.md](operations-1.md#deletealertmanagerdefinition) |
| `DeleteAnomalyDetector` | Removes an anomaly detector from a workspace. | [operations-1.md](operations-1.md#deleteanomalydetector) |
| `DeleteLoggingConfiguration` | Deletes the rules and alerting logging configuration for a workspace. | [operations-1.md](operations-1.md#deleteloggingconfiguration) |
| `DeleteQueryLoggingConfiguration` | Deletes the query logging configuration for the specified workspace. | [operations-1.md](operations-1.md#deletequeryloggingconfiguration) |
| `DeleteResourcePolicy` | Deletes the resource-based policy attached to an Amazon Managed Service for Prometheus workspace. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRuleGroupsNamespace` | Deletes one rule groups namespace and its associated rule groups definition. | [operations-1.md](operations-1.md#deleterulegroupsnamespace) |
| `DeleteScraper` | The `DeleteScraper` operation deletes one scraper, and stops any metrics collection that the scraper performs. | [operations-1.md](operations-1.md#deletescraper) |
| `DeleteScraperLoggingConfiguration` | Deletes the logging configuration for a Amazon Managed Service for Prometheus scraper. | [operations-1.md](operations-1.md#deletescraperloggingconfiguration) |
| `DeleteWorkspace` | Deletes an existing workspace. | [operations-1.md](operations-1.md#deleteworkspace) |
| `DescribeAlertManagerDefinition` | Retrieves the full information about the alert manager definition for a workspace. | [operations-1.md](operations-1.md#describealertmanagerdefinition) |
| `DescribeAnomalyDetector` | Retrieves detailed information about a specific anomaly detector, including its status and configuration. | [operations-1.md](operations-1.md#describeanomalydetector) |
| `DescribeLoggingConfiguration` | Returns complete information about the current rules and alerting logging configuration of the workspace. | [operations-1.md](operations-1.md#describeloggingconfiguration) |
| `DescribeQueryLoggingConfiguration` | Retrieves the details of the query logging configuration for the specified workspace. | [operations-1.md](operations-1.md#describequeryloggingconfiguration) |
| `DescribeResourcePolicy` | Returns information about the resource-based policy attached to an Amazon Managed Service for Prometheus workspace. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeRuleGroupsNamespace` | Returns complete information about one rule groups namespace. | [operations-1.md](operations-1.md#describerulegroupsnamespace) |
| `DescribeScraper` | The `DescribeScraper` operation displays information about an existing scraper. | [operations-1.md](operations-1.md#describescraper) |
| `DescribeScraperLoggingConfiguration` | Describes the logging configuration for a Amazon Managed Service for Prometheus scraper. | [operations-1.md](operations-1.md#describescraperloggingconfiguration) |
| `DescribeWorkspace` | Returns information about an existing workspace. | [operations-1.md](operations-1.md#describeworkspace) |
| `DescribeWorkspaceConfiguration` | Use this operation to return information about the configuration of a workspace. | [operations-1.md](operations-1.md#describeworkspaceconfiguration) |
| `GetDefaultScraperConfiguration` | The `GetDefaultScraperConfiguration` operation returns the default scraper configuration used when Amazon EKS creates a ... | [operations-1.md](operations-1.md#getdefaultscraperconfiguration) |
| `ListAnomalyDetectors` | Returns a paginated list of anomaly detectors for a workspace with optional filtering by alias. | [operations-1.md](operations-1.md#listanomalydetectors) |
| `ListRuleGroupsNamespaces` | Returns a list of rule groups namespaces in a workspace. | [operations-1.md](operations-1.md#listrulegroupsnamespaces) |
| `ListScrapers` | The `ListScrapers` operation lists all of the scrapers in your account. | [operations-1.md](operations-1.md#listscrapers) |
| `ListTagsForResource` | The `ListTagsForResource` operation returns the tags that are associated with an Amazon Managed Service for Prometheus ... | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListWorkspaces` | Lists all of the Amazon Managed Service for Prometheus workspaces in your account. | [operations-1.md](operations-1.md#listworkspaces) |
| `PutAlertManagerDefinition` | Updates an existing alert manager definition in a workspace. | [operations-1.md](operations-1.md#putalertmanagerdefinition) |
| `PutAnomalyDetector` | When you call `PutAnomalyDetector`, the operation creates a new anomaly detector if one doesn't exist, or updates an ... | [operations-1.md](operations-1.md#putanomalydetector) |
| `PutResourcePolicy` | Creates or updates a resource-based policy for an Amazon Managed Service for Prometheus workspace. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `PutRuleGroupsNamespace` | Updates an existing rule groups namespace within a workspace. | [operations-1.md](operations-1.md#putrulegroupsnamespace) |
| `TagResource` | The `TagResource` operation associates tags with an Amazon Managed Service for Prometheus resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tags from an Amazon Managed Service for Prometheus resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateLoggingConfiguration` | Updates the log group ARN or the workspace ID of the current rules and alerting logging configuration. | [operations-1.md](operations-1.md#updateloggingconfiguration) |
| `UpdateQueryLoggingConfiguration` | Updates the query logging configuration for the specified workspace. | [operations-1.md](operations-1.md#updatequeryloggingconfiguration) |
| `UpdateScraper` | Updates an existing scraper. | [operations-1.md](operations-1.md#updatescraper) |
| `UpdateScraperLoggingConfiguration` | Updates the logging configuration for a Amazon Managed Service for Prometheus scraper. | [operations-1.md](operations-1.md#updatescraperloggingconfiguration) |
| `UpdateWorkspaceAlias` | Updates the alias of an existing workspace. | [operations-1.md](operations-1.md#updateworkspacealias) |
| `UpdateWorkspaceConfiguration` | Use this operation to create or update the label sets, label set limits, and retention period of a workspace. | [operations-1.md](operations-1.md#updateworkspaceconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `amp`. | [shapes-1.md](shapes-1.md) |
