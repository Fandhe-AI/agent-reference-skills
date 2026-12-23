# AWS Continuum API (continuum)

| Name | Description | Path |
|---|---|---|
| `AssociateCollector` | Associates one Collector with this Environment and configures the customer role Continuum uses to authorize access to ... | [operations-1.md](operations-1.md#associatecollector) |
| `BatchDeletePentests` | Deletes multiple penetration tests in a single request. | [operations-1.md](operations-1.md#batchdeletepentests) |
| `BatchGetPentestFindings` | Retrieves multiple security testing findings in a single request. | [operations-1.md](operations-1.md#batchgetpentestfindings) |
| `BatchGetPentestJobTasks` | Retrieves multiple security testing tasks for a pentest job in a single request. | [operations-1.md](operations-1.md#batchgetpentestjobtasks) |
| `BatchGetPentestJobs` | Retrieves multiple security testing jobs in a single request. | [operations-1.md](operations-1.md#batchgetpentestjobs) |
| `BatchGetPentestThreatModelRuns` | Retrieves details for one or more pentest threat model runs. | [operations-1.md](operations-1.md#batchgetpentestthreatmodelruns) |
| `BatchGetPentestThreats` | Retrieves details for one or more threats. | [operations-1.md](operations-1.md#batchgetpentestthreats) |
| `BatchGetPentests` | Retrieves multiple penetration tests in a single request. | [operations-1.md](operations-1.md#batchgetpentests) |
| `BatchGetTargetDomains` | Retrieves multiple target domains in a single request. | [operations-1.md](operations-1.md#batchgettargetdomains) |
| `CreateCodeFinding` | Ingests a customer-supplied security finding into an environment. | [operations-1.md](operations-1.md#createcodefinding) |
| `CreateCodeScan` | Creates an explicit scan request for one environment. | [operations-1.md](operations-1.md#createcodescan) |
| `CreateCollector` | Creates the Collector for the caller's account. | [operations-1.md](operations-1.md#createcollector) |
| `CreateEnvironment` | Creates an environment and starts its validation and any requested provisioning. | [operations-1.md](operations-1.md#createenvironment) |
| `CreateIntegration` | Creates a new integration with an external source provider. | [operations-1.md](operations-1.md#createintegration) |
| `CreatePackageDecision` | Evaluates one package against the service-managed malicious-package baseline and the calling account's policies, and ... | [operations-1.md](operations-1.md#createpackagedecision) |
| `CreatePentest` | Creates a new penetration test configuration. | [operations-1.md](operations-1.md#createpentest) |
| `CreateSupplyChainPolicy` | Creates a Supply Chain policy in the calling account and Region. | [operations-1.md](operations-1.md#createsupplychainpolicy) |
| `CreateSupplyChainPolicyException` | Creates a policy exception that suppresses specific rules of one policy, customer-managed or service-managed, for ... | [operations-1.md](operations-1.md#createsupplychainpolicyexception) |
| `CreateTargetDomain` | Creates a target domain. | [operations-1.md](operations-1.md#createtargetdomain) |
| `DeleteCollector` | Deletes the Collector for the caller's account. | [operations-1.md](operations-1.md#deletecollector) |
| `DeleteEnvironment` | Deletes an environment and its associated resources. | [operations-1.md](operations-1.md#deleteenvironment) |
| `DeleteIntegration` | Deletes an integration and releases its name and account quota. | [operations-1.md](operations-1.md#deleteintegration) |
| `DeleteSupplyChainPolicy` | Deletes a policy and every policy exception that references it. | [operations-1.md](operations-1.md#deletesupplychainpolicy) |
| `DeleteSupplyChainPolicyException` | Deletes a policy exception. | [operations-1.md](operations-1.md#deletesupplychainpolicyexception) |
| `DeleteTargetDomain` | Deletes a target domain record. | [operations-1.md](operations-1.md#deletetargetdomain) |
| `DisassociateCollector` | Removes one Collector association from this Environment, preserving its other associations. | [operations-1.md](operations-1.md#disassociatecollector) |
| `GetCodeFinding` | Retrieves the current state and details of a finding. | [operations-1.md](operations-1.md#getcodefinding) |
| `GetCodeIssue` | Retrieves the current state and details of an issue. | [operations-1.md](operations-1.md#getcodeissue) |
| `GetCodeIssueArtifact` | Retrieves one immutable artifact attached to an issue, including its content. | [operations-1.md](operations-1.md#getcodeissueartifact) |
| `GetCodeScan` | Retrieves one customer-visible environment scan. | [operations-1.md](operations-1.md#getcodescan) |
| `GetCollector` | Retrieves the current state of the Collector for the caller's account. | [operations-1.md](operations-1.md#getcollector) |
| `GetCollectorDataAccessAuthorization` | Authorizes an Environment's access to a Collector's data. | [operations-1.md](operations-1.md#getcollectordataaccessauthorization) |
| `GetEnvironment` | Retrieves the current state and configuration of an environment. | [operations-1.md](operations-1.md#getenvironment) |
| `GetIntegration` | Retrieves information about an integration. | [operations-1.md](operations-1.md#getintegration) |
| `GetPackageDecision` | Returns one package decision owned by the calling account. | [operations-1.md](operations-1.md#getpackagedecision) |
| `GetResourcePolicy` | Retrieves the resource policy attached to a Continuum resource. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetSupplyChainManagedPolicy` | Returns one read-only policy created and managed by an AWS service, such as the malicious-package baseline. | [operations-1.md](operations-1.md#getsupplychainmanagedpolicy) |
| `GetSupplyChainPolicy` | Returns one policy owned by the calling account. | [operations-1.md](operations-1.md#getsupplychainpolicy) |
| `GetSupplyChainPolicyException` | Returns one policy exception owned by the calling account, with its status computed from expiresAt. | [operations-2.md](operations-2.md#getsupplychainpolicyexception) |
| `GetVulnerability` | Returns metadata for one vulnerability ID, such as an ID from MandatoryBaselineEvidence.vulnerabilityIds. | [operations-2.md](operations-2.md#getvulnerability) |
| `ListAssociatedCollectors` | Lists the Collectors currently associated with one Environment in ascending collectorId order. | [operations-1.md](operations-1.md#listassociatedcollectors) |
| `ListAssociatedEnvironments` | Lists the Environments currently associated with one Collector in lexicographically ascending environmentArn order. | [operations-1.md](operations-1.md#listassociatedenvironments) |
| `ListCodeFindings` | Lists the findings in an environment in descending findingId order. | [operations-1.md](operations-1.md#listcodefindings) |
| `ListCodeIssueArtifacts` | Lists the artifacts attached to an issue in descending artifactId order. | [operations-1.md](operations-1.md#listcodeissueartifacts) |
| `ListCodeIssues` | Lists the issues in an environment in descending issueId order. | [operations-1.md](operations-1.md#listcodeissues) |
| `ListCodeScans` | Lists customer-visible scans for one environment in descending scanRunId order. | [operations-1.md](operations-1.md#listcodescans) |
| `ListCollectors` | Lists the Collectors owned by the authenticated caller's account, including a Collector whose deletion is in progress. | [operations-1.md](operations-1.md#listcollectors) |
| `ListDecisionEvidence` | Returns the immutable evidence recorded for one decision: which baseline, rules, and policy exceptions applied to the ... | [operations-2.md](operations-2.md#listdecisionevidence) |
| `ListEnvironments` | Lists all environments in your account in descending environmentId order. | [operations-1.md](operations-1.md#listenvironments) |
| `ListIntegrations` | Lists the integrations in your account in descending integrationId order. | [operations-1.md](operations-1.md#listintegrations) |
| `ListPackageDecisions` | Lists the package decisions made for the calling account, newest first by completedAt. | [operations-2.md](operations-2.md#listpackagedecisions) |
| `ListPentestActorMessages` | Lists the MFA messages received for an actor at its server-generated address. | [operations-2.md](operations-2.md#listpentestactormessages) |
| `ListPentestDiscoveredEndpoints` | Lists discovered endpoints associated with a pentest job with optional URI prefix filtering. | [operations-2.md](operations-2.md#listpentestdiscoveredendpoints) |
| `ListPentestFindings` | Lists findings with filtering and pagination support. | [operations-2.md](operations-2.md#listpentestfindings) |
| `ListPentestIntegratedResources` | Lists the integrated resources for an Environment. | [operations-2.md](operations-2.md#listpentestintegratedresources) |
| `ListPentestJobTasks` | Lists tasks associated with a specific pentest job. | [operations-2.md](operations-2.md#listpentestjobtasks) |
| `ListPentestJobs` | Lists penetration test jobs associated with a penetration test. | [operations-2.md](operations-2.md#listpentestjobs) |
| `ListPentestThreatModelRuns` | Lists pentest threat model runs for a pentest. | [operations-2.md](operations-2.md#listpentestthreatmodelruns) |
| `ListPentestThreats` | Lists the threats from a pentest threat model run. | [operations-2.md](operations-2.md#listpentestthreats) |
| `ListPentests` | Lists penetration tests in an Environment. | [operations-2.md](operations-2.md#listpentests) |
| `ListSupplyChainPolicies` | Lists customer-managed and service-managed policies visible to the calling account in the current Region. | [operations-2.md](operations-2.md#listsupplychainpolicies) |
| `ListSupplyChainPolicyExceptions` | Lists policy exceptions owned by the calling account in the current Region. | [operations-2.md](operations-2.md#listsupplychainpolicyexceptions) |
| `ListTagsForResource` | Returns the tags on a Continuum resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTargetDomains` | Lists target domains. | [operations-2.md](operations-2.md#listtargetdomains) |
| `PutResourcePolicy` | Creates or replaces the resource policy attached to a Continuum resource. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `StartIntegrationAuthorization` | Starts an OAuth authorization for a new integration and returns the values the caller sends to the provider's ... | [operations-1.md](operations-1.md#startintegrationauthorization) |
| `StartPentestCodeRemediation` | Start code remediation for the findings. | [operations-2.md](operations-2.md#startpentestcoderemediation) |
| `StartPentestJob` | Initiates the execution of a penetration test. | [operations-2.md](operations-2.md#startpentestjob) |
| `StartPentestThreatModelRun` | Starts a threat model run for a pentest. | [operations-2.md](operations-2.md#startpentestthreatmodelrun) |
| `StopPentestJob` | Stops the execution of a running penetration test. | [operations-2.md](operations-2.md#stoppentestjob) |
| `StopPentestThreatModelRun` | Stops a running pentest threat model run. | [operations-2.md](operations-2.md#stoppentestthreatmodelrun) |
| `TagResource` | Adds tags to a Continuum resource, or changes the values of tags that it already has. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a Continuum resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCollector` | Updates the customer-controlled mutable properties of a Collector. | [operations-1.md](operations-1.md#updatecollector) |
| `UpdateEnvironment` | Updates the customer-controlled mutable properties of an environment. | [operations-1.md](operations-1.md#updateenvironment) |
| `UpdateIntegration` | Rotates the credentials used by an Amazon S3 integration. | [operations-1.md](operations-1.md#updateintegration) |
| `UpdatePentest` | Updates an existing penetration test with new configuration or settings. | [operations-2.md](operations-2.md#updatepentest) |
| `UpdatePentestFinding` | Updates an existing security finding with new details or status. | [operations-2.md](operations-2.md#updatepentestfinding) |
| `UpdatePentestIntegratedResources` | Updates the integrated resources for an Environment. | [operations-2.md](operations-2.md#updatepentestintegratedresources) |
| `UpdateSupplyChainPolicy` | Updates an existing policy. | [operations-2.md](operations-2.md#updatesupplychainpolicy) |
| `UpdateSupplyChainPolicyException` | Replaces the mutable fields of an active policy exception: the rules it suppresses, the package it applies to, the ... | [operations-2.md](operations-2.md#updatesupplychainpolicyexception) |
| `UpdateTargetDomain` | Updates a target domain record. | [operations-2.md](operations-2.md#updatetargetdomain) |
| `VerifyTargetDomain` | Verify ownership for a registered target domain. | [operations-2.md](operations-2.md#verifytargetdomain) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `continuum`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `continuum`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `continuum`. | [shapes-3.md](shapes-3.md) |
