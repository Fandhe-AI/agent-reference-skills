---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html
---

# AWS Resilience Hub IAM actions, resources and condition keys (`resiliencehub`)

## Signature / Usage

Use `resiliencehub:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `resiliencehub` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/resilience-hub/latest/userguide/security_iam_id-based-policy-examples.html (lines 51-63 of its Markdown twin https://docs.aws.amazon.com/resilience-hub/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
     "Version":"2012-10-17",
     "Statement": [
         {
             "Effect": "Allow",
             "Action": [
                 "resiliencehub:List*",
                 "resiliencehub:Describe*"
             ],
             "Resource": "*"
         }
     ]
 }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `resiliencehub:AcceptResourceGroupingRecommendations` | Grants permission to accept resource grouping recommendations | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:AddDraftAppVersionResourceMappings` | Grants permission to add draft application version resource mappings | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:BatchUpdateRecommendationStatus` | Grants permission to include or exclude one or more operational recommendations | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateApp` | Grants permission to create application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateAppVersionAppComponent` | Grants permission to create application app component | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateAppVersionResource` | Grants permission to create application resource | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateAssertion` | Grants permission to create an assertion for a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateInputSource` | Grants permission to create an input source for a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreatePolicy` | Grants permission to create a resilience policy that defines availability and disaster recovery requirements | Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateRecommendationTemplate` | Grants permission to create recommendation template | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateReport` | Grants permission to create a report for a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateResiliencyPolicy` | Grants permission to create resiliency policy | Write | resiliency-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateService` | Grants permission to create a service | Write | policy, service\*, system | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateServiceFunction` | Grants permission to create a service function | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateServiceFunctionResources` | Grants permission to create service function resources | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateSystem` | Grants permission to create a system that represents a logical grouping of services | Write | system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateTest` | Grants permission to create a test instance | Write | service\*, test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateTestTemplate` | Grants permission to create a custom test template | Write | test-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:CreateTestTemplateVersion` | Grants permission to create a new version of a test template | Write | test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:CreateUserJourney` | Grants permission to create a user journey within a system | Write | policy, system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteApp` | Grants permission to batch delete application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteAppAssessment` | Grants permission to batch delete application assessment | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteAppInputSource` | Grants permission to remove application input source | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteAppVersionAppComponent` | Grants permission to delete application app component | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteAppVersionResource` | Grants permission to delete application resource | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteAssertion` | Grants permission to delete an assertion | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteInputSource` | Grants permission to delete an input source | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeletePolicy` | Grants permission to delete a resilience policy | Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteRecommendationTemplate` | Grants permission to batch delete recommendation template | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteResiliencyPolicy` | Grants permission to batch delete resiliency policy | Write | resiliency-policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteService` | Grants permission to delete a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteServiceFunction` | Grants permission to delete a service function | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteServiceFunctionResources` | Grants permission to delete service function resources | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteSystem` | Grants permission to delete a system | Write | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteTest` | Grants permission to delete a test | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteTestSources` | Grants permission to delete test sources from a test | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteTestTemplate` | Grants permission to delete a test template | Write | test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DeleteUserJourney` | Grants permission to delete a user journey | Write | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeApp` | Grants permission to describe application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppAssessment` | Grants permission to describe application assessment | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppVersion` | Grants permission to describe application version | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppVersionAppComponent` | Grants permission to describe application version app component | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppVersionResource` | Grants permission to describe application version resource | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppVersionResourcesResolutionStatus` | Grants permission to describe application resolution | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeAppVersionTemplate` | Grants permission to describe application version template | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeDraftAppVersionResourcesImportStatus` | Grants permission to describe draft application version resources import status | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeMetricsExport` | Grants permission to describe metrics export | Read | not listed | not listed |
| `resiliencehub:DescribeResiliencyPolicy` | Grants permission to describe resiliency policy | Read | resiliency-policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:DescribeResourceGroupingRecommendationTask` | Grants permission to describe the latest status of the grouping recommendation process | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetDependencyInsights` | Grants permission to retrieve dependency insights for a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetFailureModeFinding` | Grants permission to retrieve a failure mode finding | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetPolicy` | Grants permission to retrieve a resilience policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetResilienceScore` | Grants permission to get the resilience score of a service, or its score under a proposed scoring configuration | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetScoringConfiguration` | Grants permission to get the active resilience scoring configuration for the account | Read | not listed | not listed |
| `resiliencehub:GetService` | Grants permission to retrieve a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetSystem` | Grants permission to retrieve a system | Read | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetTest` | Grants permission to retrieve a test | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetTestRun` | Grants permission to retrieve a test run | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetTestTemplate` | Grants permission to retrieve a test template | Read | test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:GetUserJourney` | Grants permission to retrieve a user journey | Read | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ImportApp` | Grants permission to import a V1 app into the V2 resource model | Write | application\*, service\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:ImportPolicy` | Grants permission to import a V1 policy into V2 | Write | policy\*, resiliency-policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:ImportResourcesToDraftAppVersion` | Grants permission to import resources to draft application version | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAlarmRecommendations` | Grants permission to list alarm recommendation | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppAssessmentComplianceDrifts` | Grants permission to list compliance drifts that were detected while running an assessment | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppAssessmentResourceDrifts` | Grants permission to list resource drifts that were detected while running an assessment | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppAssessments` | Grants permission to list application assessment | List | not listed | not listed |
| `resiliencehub:ListAppComponentCompliances` | Grants permission to list app component compliances | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppComponentRecommendations` | Grants permission to list app component recommendations | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppInputSources` | Grants permission to list application input sources | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppVersionAppComponents` | Grants permission to list application version app components | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppVersionResourceMappings` | Grants permission to application version resource mappings | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppVersionResources` | Grants permission to list application resources | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListAppVersions` | Grants permission to list application version | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListApps` | Grants permission to list applications | List | not listed | not listed |
| `resiliencehub:ListAssertions` | Grants permission to list assertions for a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListDependencies` | Grants permission to list dependencies discovered for services | Read | not listed | not listed |
| `resiliencehub:ListFailureModeAssessments` | Grants permission to list failure mode assessments | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListFailureModeFindings` | Grants permission to list failure mode findings | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListInputSources` | Grants permission to list input sources for a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListMetrics` | Grants permission to list metrics | List | not listed | not listed |
| `resiliencehub:ListPolicies` | Grants permission to list resilience policies | Read | not listed | not listed |
| `resiliencehub:ListPolicyEvents` | Grants permission to list events for a resilience policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListRecommendationTemplates` | Grants permission to list recommendation templates | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListReports` | Grants permission to list reports | Read | service | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListResiliencyPolicies` | Grants permission to list resiliency policies | List | not listed | not listed |
| `resiliencehub:ListResolvedTestRunTargetResources` | Grants permission to list resolved target resources for a test run | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListResourceGroupingRecommendations` | Grants permission to list resource grouping recommendations | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListResources` | Grants permission to list resources for a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListServiceEvents` | Grants permission to list events for a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListServiceFunctions` | Grants permission to list service functions | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListServiceScoreEvents` | Grants permission to list the resilience score events of a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListServiceTopologyEdges` | Grants permission to list service topology edges | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListServices` | Grants permission to list services | Read | not listed | not listed |
| `resiliencehub:ListSopRecommendations` | Grants permission to list SOP recommendations | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListSuggestedResiliencyPolicies` | Grants permission to list suggested resiliency policies | List | not listed | not listed |
| `resiliencehub:ListSystemEvents` | Grants permission to list events for a system | Read | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListSystems` | Grants permission to list systems | Read | not listed | not listed |
| `resiliencehub:ListTagsForResource` | Grants permission to list tags for a resource | Read | app-assessment, application, policy, recommendation-template, resiliency-policy, service, system, test-template | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRecommendations` | Grants permission to list test recommendations | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRunDependencies` | Grants permission to list snapshotted dependencies for a test run | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRunEvents` | Grants permission to list events for a test run | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRunSourceEvents` | Grants permission to list source events for a test run | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRunSources` | Grants permission to list test run source snapshots | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestRuns` | Grants permission to list test runs for a target | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestSources` | Grants permission to list test sources on a test | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestTemplateVersions` | Grants permission to list the versions of a test template | Read | test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListTestTemplates` | Grants permission to list available test templates | Read | not listed | not listed |
| `resiliencehub:ListTests` | Grants permission to list tests for a target | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListUnsupportedAppVersionResources` | Grants permission to list unsupported application version resources | List | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ListUserJourneys` | Grants permission to list user journeys for a system | Read | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:PublishAppVersion` | Grants permission to publish application version | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:PutDraftAppVersionTemplate` | Grants permission to put draft application version template | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:PutScoringConfiguration` | Grants permission to set the resilience scoring configuration for the account | Write | not listed | not listed |
| `resiliencehub:PutTestSources` | Grants permission to put test sources on a test | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:RejectResourceGroupingRecommendations` | Grants permission to reject resource grouping recommendations | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:RemoveDraftAppVersionResourceMappings` | Grants permission to remove draft application version mappings | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:ResolveAppVersionResources` | Grants permission to resolve application version resources | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:StartAppAssessment` | Grants permission to create application assessment | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:StartDependencyInsights` | Grants permission to start generating dependency insights for a service | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:StartFailureModeAssessment` | Grants permission to start a failure mode assessment | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:StartMetricsExport` | Grants permission to start the metrics export | Write | not listed | not listed |
| `resiliencehub:StartResourceGroupingRecommendationTask` | Grants permission to start the grouping recommendation generation process | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:StartTestRun` | Grants permission to start a test run | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:StopTestRun` | Grants permission to stop a test run | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:TagResource` | Grants permission to assign a resource tag | Tagging, Write | app-assessment, application, policy, recommendation-template, resiliency-policy, service, system, test-template | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:UntagResource` | Grants permission to untag a resource | Tagging, Write | app-assessment, application, policy, recommendation-template, resiliency-policy, service, system, test-template | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `resiliencehub:UpdateApp` | Grants permission to update application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateAppVersion` | Grants permission to update application version | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateAppVersionAppComponent` | Grants permission to update application app component | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateAppVersionResource` | Grants permission to update application resource | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateAssertion` | Grants permission to update an assertion | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateDependency` | Grants permission to update a dependency classification | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateFailureModeFinding` | Grants permission to update a failure mode finding | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdatePolicy` | Grants permission to update a resilience policy | Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateResiliencyPolicy` | Grants permission to update resiliency policy | Write | resiliency-policy\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateService` | Grants permission to update a service | Write | policy, service\*, system | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateServiceFunction` | Grants permission to update a service function | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateSystem` | Grants permission to update a system | Write | system\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateTest` | Grants permission to update a test | Write | service\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateTestTemplate` | Grants permission to update the description and sharing of a test template | Write | test-template\* | `aws:ResourceTag/${TagKey}` |
| `resiliencehub:UpdateUserJourney` | Grants permission to update a user journey | Write | policy, system\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `app-assessment` | `arn:${Partition}:resiliencehub:${Region}:${Account}:app-assessment/${AppAssessmentId}` | `aws:ResourceTag/${TagKey}` |
| `application` | `arn:${Partition}:resiliencehub:${Region}:${Account}:app/${AppId}` | `aws:ResourceTag/${TagKey}` |
| `policy` | `arn:${Partition}:resiliencehub:${Region}:${Account}:policy/${PolicyId}` | `aws:ResourceTag/${TagKey}` |
| `recommendation-template` | `arn:${Partition}:resiliencehub:${Region}:${Account}:recommendation-template/${RecommendationTemplateId}` | `aws:ResourceTag/${TagKey}` |
| `resiliency-policy` | `arn:${Partition}:resiliencehub:${Region}:${Account}:resiliency-policy/${ResiliencyPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:resiliencehub:${Region}:${Account}:service/${ServiceId}` | `aws:ResourceTag/${TagKey}` |
| `system` | `arn:${Partition}:resiliencehub:${Region}:${Account}:system/${SystemId}` | `aws:ResourceTag/${TagKey}` |
| `test-template` | `arn:${Partition}:resiliencehub:${Region}:${Account}:test-template/${TestTemplateId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptResourceGroupingRecommendations` | `resiliencehub` | `resiliencehub:AcceptResourceGroupingRecommendations` |
| `AddDraftAppVersionResourceMappings` | `resiliencehub` | `resiliencehub:AddDraftAppVersionResourceMappings` |
| `BatchUpdateRecommendationStatus` | `resiliencehub` | `resiliencehub:BatchUpdateRecommendationStatus` |
| `CreateApp` | `resiliencehub` | `resiliencehub:CreateApp`, `resiliencehub:TagResource`, `iam:PassRole` |
| `CreateAppVersionAppComponent` | `resiliencehub` | `resiliencehub:CreateAppVersionAppComponent` |
| `CreateAppVersionResource` | `resiliencehub` | `resiliencehub:CreateAppVersionResource` |
| `CreateRecommendationTemplate` | `resiliencehub` | `resiliencehub:CreateRecommendationTemplate`, `resiliencehub:TagResource` |
| `CreateResiliencyPolicy` | `resiliencehub` | `resiliencehub:CreateResiliencyPolicy`, `resiliencehub:TagResource` |
| `DeleteApp` | `resiliencehub` | `resiliencehub:DeleteApp` |
| `DeleteAppAssessment` | `resiliencehub` | `resiliencehub:DeleteAppAssessment` |
| `DeleteAppInputSource` | `resiliencehub` | `resiliencehub:DeleteAppInputSource` |
| `DeleteAppVersionAppComponent` | `resiliencehub` | `resiliencehub:DeleteAppVersionAppComponent` |
| `DeleteAppVersionResource` | `resiliencehub` | `resiliencehub:DeleteAppVersionResource` |
| `DeleteRecommendationTemplate` | `resiliencehub` | `resiliencehub:DeleteRecommendationTemplate` |
| `DeleteResiliencyPolicy` | `resiliencehub` | `resiliencehub:DeleteResiliencyPolicy` |
| `DescribeApp` | `resiliencehub` | `resiliencehub:DescribeApp` |
| `DescribeAppAssessment` | `resiliencehub` | `resiliencehub:DescribeAppAssessment` |
| `DescribeAppVersion` | `resiliencehub` | `resiliencehub:DescribeAppVersion` |
| `DescribeAppVersionAppComponent` | `resiliencehub` | `resiliencehub:DescribeAppVersionAppComponent` |
| `DescribeAppVersionResource` | `resiliencehub` | `resiliencehub:DescribeAppVersionResource` |
| `DescribeAppVersionResourcesResolutionStatus` | `resiliencehub` | `resiliencehub:DescribeAppVersionResourcesResolutionStatus` |
| `DescribeAppVersionTemplate` | `resiliencehub` | `resiliencehub:DescribeAppVersionTemplate` |
| `DescribeDraftAppVersionResourcesImportStatus` | `resiliencehub` | `resiliencehub:DescribeDraftAppVersionResourcesImportStatus` |
| `DescribeMetricsExport` | `resiliencehub` | `resiliencehub:DescribeMetricsExport` |
| `DescribeResiliencyPolicy` | `resiliencehub` | `resiliencehub:DescribeResiliencyPolicy` |
| `DescribeResourceGroupingRecommendationTask` | `resiliencehub` | `resiliencehub:DescribeResourceGroupingRecommendationTask` |
| `ImportResourcesToDraftAppVersion` | `resiliencehub` | `resiliencehub:ImportResourcesToDraftAppVersion` |
| `ListAlarmRecommendations` | `resiliencehub` | `resiliencehub:ListAlarmRecommendations` |
| `ListAppAssessmentComplianceDrifts` | `resiliencehub` | `resiliencehub:ListAppAssessmentComplianceDrifts` |
| `ListAppAssessmentResourceDrifts` | `resiliencehub` | `resiliencehub:ListAppAssessmentResourceDrifts` |
| `ListAppAssessments` | `resiliencehub` | `resiliencehub:ListAppAssessments` |
| `ListAppComponentCompliances` | `resiliencehub` | `resiliencehub:ListAppComponentCompliances` |
| `ListAppComponentRecommendations` | `resiliencehub` | `resiliencehub:ListAppComponentRecommendations` |
| `ListAppInputSources` | `resiliencehub` | `resiliencehub:ListAppInputSources` |
| `ListAppVersionAppComponents` | `resiliencehub` | `resiliencehub:ListAppVersionAppComponents` |
| `ListAppVersionResourceMappings` | `resiliencehub` | `resiliencehub:ListAppVersionResourceMappings` |
| `ListAppVersionResources` | `resiliencehub` | `resiliencehub:ListAppVersionResources` |
| `ListAppVersions` | `resiliencehub` | `resiliencehub:ListAppVersions` |
| `ListApps` | `resiliencehub` | `resiliencehub:ListApps` |
| `ListMetrics` | `resiliencehub` | `resiliencehub:ListMetrics` |
| `ListRecommendationTemplates` | `resiliencehub` | `resiliencehub:ListRecommendationTemplates` |
| `ListResiliencyPolicies` | `resiliencehub` | `resiliencehub:ListResiliencyPolicies` |
| `ListResourceGroupingRecommendations` | `resiliencehub` | `resiliencehub:ListResourceGroupingRecommendations` |
| `ListSopRecommendations` | `resiliencehub` | `resiliencehub:ListSopRecommendations` |
| `ListSuggestedResiliencyPolicies` | `resiliencehub` | `resiliencehub:ListSuggestedResiliencyPolicies` |
| `ListTagsForResource` | `resiliencehub` | not listed |
| `ListTestRecommendations` | `resiliencehub` | `resiliencehub:ListTestRecommendations` |
| `ListUnsupportedAppVersionResources` | `resiliencehub` | `resiliencehub:ListUnsupportedAppVersionResources` |
| `PublishAppVersion` | `resiliencehub` | `resiliencehub:PublishAppVersion` |
| `PutDraftAppVersionTemplate` | `resiliencehub` | `resiliencehub:PutDraftAppVersionTemplate` |
| `RejectResourceGroupingRecommendations` | `resiliencehub` | `resiliencehub:RejectResourceGroupingRecommendations` |
| `RemoveDraftAppVersionResourceMappings` | `resiliencehub` | `resiliencehub:RemoveDraftAppVersionResourceMappings` |
| `ResolveAppVersionResources` | `resiliencehub` | `resiliencehub:ResolveAppVersionResources` |
| `StartAppAssessment` | `resiliencehub` | `resiliencehub:StartAppAssessment`, `resiliencehub:TagResource` |
| `StartMetricsExport` | `resiliencehub` | `resiliencehub:StartMetricsExport` |
| `StartResourceGroupingRecommendationTask` | `resiliencehub` | `resiliencehub:StartResourceGroupingRecommendationTask` |
| `TagResource` | `resiliencehub` | not listed |
| `UntagResource` | `resiliencehub` | not listed |
| `UpdateApp` | `resiliencehub` | `resiliencehub:UpdateApp`, `iam:PassRole` |
| `UpdateAppVersion` | `resiliencehub` | `resiliencehub:UpdateAppVersion` |
| `UpdateAppVersionAppComponent` | `resiliencehub` | `resiliencehub:UpdateAppVersionAppComponent` |
| `UpdateAppVersionResource` | `resiliencehub` | `resiliencehub:UpdateAppVersionResource` |
| `UpdateResiliencyPolicy` | `resiliencehub` | `resiliencehub:UpdateResiliencyPolicy` |
| `CreateAssertion` | `resiliencehubv2` | `resiliencehub:CreateAssertion` |
| `CreateInputSource` | `resiliencehubv2` | `resiliencehub:CreateInputSource` |
| `CreatePolicy` | `resiliencehubv2` | `resiliencehub:CreatePolicy`, `resiliencehub:TagResource` |
| `CreateReport` | `resiliencehubv2` | `resiliencehub:CreateReport` |
| `CreateService` | `resiliencehubv2` | `resiliencehub:CreateService`, `resiliencehub:TagResource`, `iam:PassRole` |
| `CreateServiceFunction` | `resiliencehubv2` | `resiliencehub:CreateServiceFunction` |
| `CreateServiceFunctionResources` | `resiliencehubv2` | `resiliencehub:CreateServiceFunctionResources` |
| `CreateSystem` | `resiliencehubv2` | `resiliencehub:CreateSystem`, `resiliencehub:TagResource` |
| `CreateTest` | `resiliencehubv2` | `resiliencehub:CreateTest`, `iam:PassRole` |
| `CreateTestTemplate` | `resiliencehubv2` | `resiliencehub:CreateTestTemplate`, `resiliencehub:TagResource` |
| `CreateTestTemplateVersion` | `resiliencehubv2` | `resiliencehub:CreateTestTemplateVersion` |
| `CreateUserJourney` | `resiliencehubv2` | `resiliencehub:CreateUserJourney` |
| `DeleteAssertion` | `resiliencehubv2` | `resiliencehub:DeleteAssertion` |
| `DeleteInputSource` | `resiliencehubv2` | `resiliencehub:DeleteInputSource` |
| `DeletePolicy` | `resiliencehubv2` | `resiliencehub:DeletePolicy` |
| `DeleteService` | `resiliencehubv2` | `resiliencehub:DeleteService` |
| `DeleteServiceFunction` | `resiliencehubv2` | `resiliencehub:DeleteServiceFunction` |
| `DeleteServiceFunctionResources` | `resiliencehubv2` | `resiliencehub:DeleteServiceFunctionResources` |
| `DeleteSystem` | `resiliencehubv2` | `resiliencehub:DeleteSystem` |
| `DeleteTest` | `resiliencehubv2` | `resiliencehub:DeleteTest` |
| `DeleteTestSources` | `resiliencehubv2` | `resiliencehub:DeleteTestSources` |
| `DeleteTestTemplate` | `resiliencehubv2` | `resiliencehub:DeleteTestTemplate` |
| `DeleteUserJourney` | `resiliencehubv2` | `resiliencehub:DeleteUserJourney` |
| `GetDependencyInsights` | `resiliencehubv2` | `resiliencehub:GetDependencyInsights` |
| `GetFailureModeFinding` | `resiliencehubv2` | `resiliencehub:GetFailureModeFinding` |
| `GetPolicy` | `resiliencehubv2` | `resiliencehub:GetPolicy` |
| `GetResilienceScore` | `resiliencehubv2` | `resiliencehub:GetResilienceScore` |
| `GetScoringConfiguration` | `resiliencehubv2` | `resiliencehub:GetScoringConfiguration` |
| `GetService` | `resiliencehubv2` | `resiliencehub:GetService` |
| `GetSystem` | `resiliencehubv2` | `resiliencehub:GetSystem` |
| `GetTest` | `resiliencehubv2` | `resiliencehub:GetTest` |
| `GetTestRun` | `resiliencehubv2` | `resiliencehub:GetTestRun` |
| `GetTestTemplate` | `resiliencehubv2` | `resiliencehub:GetTestTemplate` |
| `GetUserJourney` | `resiliencehubv2` | `resiliencehub:GetUserJourney` |
| `ImportApp` | `resiliencehubv2` | `resiliencehub:ImportApp`, `resiliencehub:TagResource` |
| `ImportPolicy` | `resiliencehubv2` | `resiliencehub:ImportPolicy`, `resiliencehub:TagResource` |
| `ListAssertions` | `resiliencehubv2` | `resiliencehub:ListAssertions` |
| `ListDependencies` | `resiliencehubv2` | `resiliencehub:ListDependencies` |
| `ListFailureModeAssessments` | `resiliencehubv2` | `resiliencehub:ListFailureModeAssessments` |
| `ListFailureModeFindings` | `resiliencehubv2` | `resiliencehub:ListFailureModeFindings` |
| `ListInputSources` | `resiliencehubv2` | `resiliencehub:ListInputSources` |
| `ListPolicies` | `resiliencehubv2` | `resiliencehub:ListPolicies` |
| `ListPolicyEvents` | `resiliencehubv2` | `resiliencehub:ListPolicyEvents` |
| `ListReports` | `resiliencehubv2` | `resiliencehub:ListReports` |
| `ListResolvedTestRunTargetResources` | `resiliencehubv2` | `resiliencehub:ListResolvedTestRunTargetResources` |
| `ListResources` | `resiliencehubv2` | `resiliencehub:ListResources` |
| `ListServiceEvents` | `resiliencehubv2` | `resiliencehub:ListServiceEvents` |
| `ListServiceFunctions` | `resiliencehubv2` | `resiliencehub:ListServiceFunctions` |
| `ListServiceScoreEvents` | `resiliencehubv2` | `resiliencehub:ListServiceScoreEvents` |
| `ListServiceTopologyEdges` | `resiliencehubv2` | `resiliencehub:ListServiceTopologyEdges` |
| `ListServices` | `resiliencehubv2` | `resiliencehub:ListServices` |
| `ListSystemEvents` | `resiliencehubv2` | `resiliencehub:ListSystemEvents` |
| `ListSystems` | `resiliencehubv2` | `resiliencehub:ListSystems` |
| `ListTagsForResource` | `resiliencehubv2` | `resiliencehub:ListTagsForResource` |
| `ListTestRunDependencies` | `resiliencehubv2` | `resiliencehub:ListTestRunDependencies` |
| `ListTestRunEvents` | `resiliencehubv2` | `resiliencehub:ListTestRunEvents` |
| `ListTestRunSourceEvents` | `resiliencehubv2` | `resiliencehub:ListTestRunSourceEvents` |
| `ListTestRunSources` | `resiliencehubv2` | `resiliencehub:ListTestRunSources` |
| `ListTestRuns` | `resiliencehubv2` | `resiliencehub:ListTestRuns` |
| `ListTestSources` | `resiliencehubv2` | `resiliencehub:ListTestSources` |
| `ListTestTemplateVersions` | `resiliencehubv2` | `resiliencehub:ListTestTemplateVersions` |
| `ListTestTemplates` | `resiliencehubv2` | `resiliencehub:ListTestTemplates` |
| `ListTests` | `resiliencehubv2` | `resiliencehub:ListTests` |
| `ListUserJourneys` | `resiliencehubv2` | `resiliencehub:ListUserJourneys` |
| `PutScoringConfiguration` | `resiliencehubv2` | `resiliencehub:PutScoringConfiguration` |
| `PutTestSources` | `resiliencehubv2` | `resiliencehub:PutTestSources` |
| `StartDependencyInsights` | `resiliencehubv2` | `resiliencehub:StartDependencyInsights` |
| `StartFailureModeAssessment` | `resiliencehubv2` | `resiliencehub:StartFailureModeAssessment` |
| `StartTestRun` | `resiliencehubv2` | `resiliencehub:StartTestRun` |
| `StopTestRun` | `resiliencehubv2` | `resiliencehub:StopTestRun` |
| `TagResource` | `resiliencehubv2` | `resiliencehub:TagResource` |
| `UntagResource` | `resiliencehubv2` | `resiliencehub:UntagResource` |
| `UpdateAssertion` | `resiliencehubv2` | `resiliencehub:UpdateAssertion` |
| `UpdateDependency` | `resiliencehubv2` | `resiliencehub:UpdateDependency` |
| `UpdateFailureModeFinding` | `resiliencehubv2` | `resiliencehub:UpdateFailureModeFinding` |
| `UpdatePolicy` | `resiliencehubv2` | `resiliencehub:UpdatePolicy` |
| `UpdateService` | `resiliencehubv2` | `resiliencehub:UpdateService`, `iam:PassRole` |
| `UpdateServiceFunction` | `resiliencehubv2` | `resiliencehub:UpdateServiceFunction` |
| `UpdateSystem` | `resiliencehubv2` | `resiliencehub:UpdateSystem` |
| `UpdateTest` | `resiliencehubv2` | `resiliencehub:UpdateTest`, `iam:PassRole` |
| `UpdateTestTemplate` | `resiliencehubv2` | `resiliencehub:UpdateTestTemplate` |
| `UpdateUserJourney` | `resiliencehubv2` | `resiliencehub:UpdateUserJourney` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/resilience-hub/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/resilience-hub/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `ListTagsForResource` (SDK client `resiliencehub`), `TagResource` (SDK client `resiliencehub`), `UntagResource` (SDK client `resiliencehub`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.

## Related

- [README](README.md)
