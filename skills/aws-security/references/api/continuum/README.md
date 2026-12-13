# AWS Continuum API (continuum)

| Name | Description | Path |
|---|---|---|
| `AssociateCollector` | Associates one Collector with this Environment and configures the customer role Continuum uses to authorize access to ... | [operations-1.md](operations-1.md#associatecollector) |
| `CreateCodeFinding` | Ingests a customer-supplied security finding into an environment. | [operations-1.md](operations-1.md#createcodefinding) |
| `CreateCodeScan` | Creates an explicit scan request for one environment. | [operations-1.md](operations-1.md#createcodescan) |
| `CreateCollector` | Creates the Collector for the caller's account. | [operations-1.md](operations-1.md#createcollector) |
| `CreateEnvironment` | Creates an environment and starts its validation and any requested provisioning. | [operations-1.md](operations-1.md#createenvironment) |
| `CreateIntegration` | Creates a new integration with an external source provider. | [operations-1.md](operations-1.md#createintegration) |
| `DeleteCollector` | Deletes the Collector for the caller's account. | [operations-1.md](operations-1.md#deletecollector) |
| `DeleteEnvironment` | Deletes an environment and its associated resources. | [operations-1.md](operations-1.md#deleteenvironment) |
| `DeleteIntegration` | Deletes an integration and releases its name and account quota. | [operations-1.md](operations-1.md#deleteintegration) |
| `DisassociateCollector` | Removes one Collector association from this Environment, preserving its other associations. | [operations-1.md](operations-1.md#disassociatecollector) |
| `GetCodeFinding` | Retrieves the current state and details of a finding. | [operations-1.md](operations-1.md#getcodefinding) |
| `GetCodeIssue` | Retrieves the current state and details of an issue. | [operations-1.md](operations-1.md#getcodeissue) |
| `GetCodeIssueArtifact` | Retrieves one immutable artifact attached to an issue, including its content. | [operations-1.md](operations-1.md#getcodeissueartifact) |
| `GetCodeScan` | Retrieves one customer-visible environment scan. | [operations-1.md](operations-1.md#getcodescan) |
| `GetCollector` | Retrieves the current state of the Collector for the caller's account. | [operations-1.md](operations-1.md#getcollector) |
| `GetCollectorDataAccessAuthorization` | Authorizes an Environment's access to a Collector's data. | [operations-1.md](operations-1.md#getcollectordataaccessauthorization) |
| `GetEnvironment` | Retrieves the current state and configuration of an environment. | [operations-1.md](operations-1.md#getenvironment) |
| `GetIntegration` | Retrieves information about an integration. | [operations-1.md](operations-1.md#getintegration) |
| `GetResourcePolicy` | Retrieves the resource policy attached to a Continuum resource. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ListAssociatedCollectors` | Lists the Collectors currently associated with one Environment in ascending collectorId order. | [operations-1.md](operations-1.md#listassociatedcollectors) |
| `ListAssociatedEnvironments` | Lists the Environments currently associated with one Collector in lexicographically ascending environmentArn order. | [operations-1.md](operations-1.md#listassociatedenvironments) |
| `ListCodeFindings` | Lists the findings in an environment in descending findingId order. | [operations-1.md](operations-1.md#listcodefindings) |
| `ListCodeIssueArtifacts` | Lists the artifacts attached to an issue in descending artifactId order. | [operations-1.md](operations-1.md#listcodeissueartifacts) |
| `ListCodeIssues` | Lists the issues in an environment in descending issueId order. | [operations-1.md](operations-1.md#listcodeissues) |
| `ListCodeScans` | Lists customer-visible scans for one environment in descending scanRunId order. | [operations-1.md](operations-1.md#listcodescans) |
| `ListCollectors` | Lists the Collectors owned by the authenticated caller's account, including a Collector whose deletion is in progress. | [operations-1.md](operations-1.md#listcollectors) |
| `ListEnvironments` | Lists all environments in your account in descending environmentId order. | [operations-1.md](operations-1.md#listenvironments) |
| `ListIntegrations` | Lists the integrations in your account in descending integrationId order. | [operations-1.md](operations-1.md#listintegrations) |
| `PutResourcePolicy` | Creates or replaces the resource policy attached to a Continuum resource. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `StartIntegrationAuthorization` | Starts an OAuth authorization for a new integration and returns the values the caller sends to the provider's ... | [operations-1.md](operations-1.md#startintegrationauthorization) |
| `UpdateCollector` | Updates the customer-controlled mutable properties of a Collector. | [operations-1.md](operations-1.md#updatecollector) |
| `UpdateEnvironment` | Updates the customer-controlled mutable properties of an environment. | [operations-1.md](operations-1.md#updateenvironment) |
| `UpdateIntegration` | Rotates the credentials used by an Amazon S3 integration. | [operations-1.md](operations-1.md#updateintegration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `continuum`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `continuum`. | [shapes-2.md](shapes-2.md) |
