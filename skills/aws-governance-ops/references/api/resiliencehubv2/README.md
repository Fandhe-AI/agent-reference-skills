# AWS Resilience Hub V2 API (resiliencehubv2)

| Name | Description | Path |
|---|---|---|
| `CreateAssertion` | Creates a resilience assertion for a service. | [operations-1.md](operations-1.md#createassertion) |
| `CreateInputSource` | Creates an input source for a service. | [operations-1.md](operations-1.md#createinputsource) |
| `CreatePolicy` | Creates a resilience policy that defines availability and disaster recovery requirements. | [operations-1.md](operations-1.md#createpolicy) |
| `CreateReport` | On-demand report creation. | [operations-1.md](operations-1.md#createreport) |
| `CreateService` | Creates a service. | [operations-1.md](operations-1.md#createservice) |
| `CreateServiceFunction` | Creates a service function within a service. | [operations-1.md](operations-1.md#createservicefunction) |
| `CreateServiceFunctionResources` | Associates resources with a service function. | [operations-1.md](operations-1.md#createservicefunctionresources) |
| `CreateSystem` | Creates a system that represents a logical grouping of services. | [operations-1.md](operations-1.md#createsystem) |
| `CreateTest` | Creates a test for a service by configuring a test template. | [operations-1.md](operations-1.md#createtest) |
| `CreateTestTemplate` | The `CreateTestTemplate` operation creates a custom test template in AWS Resilience Hub. | [operations-2.md](operations-2.md#createtesttemplate) |
| `CreateTestTemplateVersion` | Creates a new version of a custom test template. | [operations-2.md](operations-2.md#createtesttemplateversion) |
| `CreateUserJourney` | Creates a user journey within a system. | [operations-1.md](operations-1.md#createuserjourney) |
| `DeleteAssertion` | Deletes a resilience assertion from a service. | [operations-1.md](operations-1.md#deleteassertion) |
| `DeleteInputSource` | Deletes an input source. | [operations-1.md](operations-1.md#deleteinputsource) |
| `DeletePolicy` | Deletes a resilience policy. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeleteService` | Deletes a service. | [operations-1.md](operations-1.md#deleteservice) |
| `DeleteServiceFunction` | Deletes a service function. | [operations-1.md](operations-1.md#deleteservicefunction) |
| `DeleteServiceFunctionResources` | Removes resources from a service function. | [operations-1.md](operations-1.md#deleteservicefunctionresources) |
| `DeleteSystem` | Deletes a system. | [operations-1.md](operations-1.md#deletesystem) |
| `DeleteTest` | Deletes a test. | [operations-1.md](operations-1.md#deletetest) |
| `DeleteTestSources` | Removes monitoring sources from a test. | [operations-1.md](operations-1.md#deletetestsources) |
| `DeleteTestTemplate` | Deletes a custom test template and all of its versions. | [operations-2.md](operations-2.md#deletetesttemplate) |
| `DeleteUserJourney` | Deletes a user journey. | [operations-1.md](operations-1.md#deleteuserjourney) |
| `GetDependencyInsights` | Retrieves the dependency insights generated for a service. | [operations-1.md](operations-1.md#getdependencyinsights) |
| `GetFailureModeFinding` | Retrieves a finding by findingId. | [operations-1.md](operations-1.md#getfailuremodefinding) |
| `GetPolicy` | Retrieves a resilience policy by ARN. | [operations-1.md](operations-1.md#getpolicy) |
| `GetResilienceScore` | Retrieves the resilience score of a service, or previews it under a proposed scoring configuration. | [operations-2.md](operations-2.md#getresiliencescore) |
| `GetScoringConfiguration` | Retrieves the active resilience scoring configuration for your account. | [operations-2.md](operations-2.md#getscoringconfiguration) |
| `GetService` | Retrieves a service by ARN. | [operations-1.md](operations-1.md#getservice) |
| `GetSystem` | Retrieves a system by ARN. | [operations-1.md](operations-1.md#getsystem) |
| `GetTest` | Retrieves a test by ID. | [operations-1.md](operations-1.md#gettest) |
| `GetTestRun` | Retrieves a test run by ID, including its status, results, and the configuration snapshotted when the run started. | [operations-1.md](operations-1.md#gettestrun) |
| `GetTestTemplate` | Retrieves a resilience test template by ARN, including the parameters it accepts and the fault actions it runs. | [operations-1.md](operations-1.md#gettesttemplate) |
| `GetUserJourney` | Retrieves a user journey. | [operations-1.md](operations-1.md#getuserjourney) |
| `ImportApp` | Imports a V1 app into the V2 resource model, creating a service with the same name. | [operations-1.md](operations-1.md#importapp) |
| `ImportPolicy` | Imports a V1 policy into V2, mapping RTO/RPO values from V1 scenarios. | [operations-1.md](operations-1.md#importpolicy) |
| `ListAssertions` | Lists resilience assertions for a service. | [operations-1.md](operations-1.md#listassertions) |
| `ListDependencies` | Lists dependencies discovered for services. | [operations-1.md](operations-1.md#listdependencies) |
| `ListFailureModeAssessments` | Lists failure mode assessments. | [operations-1.md](operations-1.md#listfailuremodeassessments) |
| `ListFailureModeFindings` | List findings. | [operations-1.md](operations-1.md#listfailuremodefindings) |
| `ListInputSources` | Lists input sources for a service. | [operations-1.md](operations-1.md#listinputsources) |
| `ListPolicies` | Lists resilience policies. | [operations-1.md](operations-1.md#listpolicies) |
| `ListPolicyEvents` | Lists events for a resilience policy, including services that started or stopped using it, changes to cross-account ... | [operations-1.md](operations-1.md#listpolicyevents) |
| `ListReports` | List reports for a service, or all reports owned by the account if serviceArn is not provided. | [operations-1.md](operations-1.md#listreports) |
| `ListResolvedTestRunTargetResources` | Lists the AWS resources that AWS Fault Injection Service (AWS FIS) resolved as targets for a test run. | [operations-1.md](operations-1.md#listresolvedtestruntargetresources) |
| `ListResources` | List resources. | [operations-1.md](operations-1.md#listresources) |
| `ListServiceEvents` | Lists events for a service. | [operations-1.md](operations-1.md#listserviceevents) |
| `ListServiceFunctions` | Lists service functions for a service. | [operations-1.md](operations-1.md#listservicefunctions) |
| `ListServiceScoreEvents` | Lists score events for a service. | [operations-2.md](operations-2.md#listservicescoreevents) |
| `ListServiceTopologyEdges` | Lists topology edges for a service. | [operations-1.md](operations-1.md#listservicetopologyedges) |
| `ListServices` | Lists services. | [operations-1.md](operations-1.md#listservices) |
| `ListSystemEvents` | Lists events for a system. | [operations-1.md](operations-1.md#listsystemevents) |
| `ListSystems` | Lists systems. | [operations-1.md](operations-1.md#listsystems) |
| `ListTagsForResource` | Lists the tags for a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTestRunDependencies` | Lists the dependencies that a test run blocked. | [operations-1.md](operations-1.md#listtestrundependencies) |
| `ListTestRunEvents` | Lists the events in a test run's timeline. | [operations-1.md](operations-1.md#listtestrunevents) |
| `ListTestRunSourceEvents` | Lists the state-change events observed for a test run monitoring source. | [operations-1.md](operations-1.md#listtestrunsourceevents) |
| `ListTestRunSources` | Lists the monitoring source snapshots captured for a test run, optionally filtered by type. | [operations-1.md](operations-1.md#listtestrunsources) |
| `ListTestRuns` | Lists the runs of a test, or all test runs for a service. | [operations-1.md](operations-1.md#listtestruns) |
| `ListTestSources` | Lists the monitoring sources attached to a test, optionally filtered by type. | [operations-1.md](operations-1.md#listtestsources) |
| `ListTestTemplateVersions` | Lists the versions of a test template. | [operations-2.md](operations-2.md#listtesttemplateversions) |
| `ListTestTemplates` | Lists the available resilience test templates. | [operations-2.md](operations-2.md#listtesttemplates) |
| `ListTests` | Lists the tests configured for a service. | [operations-2.md](operations-2.md#listtests) |
| `ListUserJourneys` | Lists user journeys for a system. | [operations-2.md](operations-2.md#listuserjourneys) |
| `PutScoringConfiguration` | Sets the resilience scoring configuration for your account. | [operations-2.md](operations-2.md#putscoringconfiguration) |
| `PutTestSources` | Adds or updates the monitoring sources on a test. | [operations-2.md](operations-2.md#puttestsources) |
| `StartDependencyInsights` | Starts generating dependency insights for a service. | [operations-2.md](operations-2.md#startdependencyinsights) |
| `StartFailureModeAssessment` | Starts a failure mode assessment. | [operations-2.md](operations-2.md#startfailuremodeassessment) |
| `StartTestRun` | Starts a run of a test. | [operations-2.md](operations-2.md#starttestrun) |
| `StopTestRun` | Stops an in-progress test run. | [operations-2.md](operations-2.md#stoptestrun) |
| `TagResource` | Adds tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAssertion` | Updates a resilience assertion. | [operations-2.md](operations-2.md#updateassertion) |
| `UpdateDependency` | Updates a dependency classification. | [operations-2.md](operations-2.md#updatedependency) |
| `UpdateFailureModeFinding` | Updates an existing finding. | [operations-2.md](operations-2.md#updatefailuremodefinding) |
| `UpdatePolicy` | Updates an existing resilience policy. | [operations-2.md](operations-2.md#updatepolicy) |
| `UpdateService` | Updates an existing service. | [operations-2.md](operations-2.md#updateservice) |
| `UpdateServiceFunction` | Updates a service function. | [operations-2.md](operations-2.md#updateservicefunction) |
| `UpdateSystem` | Updates an existing system. | [operations-2.md](operations-2.md#updatesystem) |
| `UpdateTest` | Updates the configuration of an existing test. | [operations-2.md](operations-2.md#updatetest) |
| `UpdateTestTemplate` | Updates the description and organization sharing of a custom test template. | [operations-2.md](operations-2.md#updatetesttemplate) |
| `UpdateUserJourney` | Updates an existing user journey. | [operations-2.md](operations-2.md#updateuserjourney) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `resiliencehubv2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `resiliencehubv2`. | [shapes-2.md](shapes-2.md) |
