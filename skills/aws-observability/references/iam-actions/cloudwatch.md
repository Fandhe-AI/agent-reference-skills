---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html
---

# Amazon CloudWatch IAM actions, resources and condition keys (`cloudwatch`)

## Signature / Usage

Use `cloudwatch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudwatch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/customer-managed-policies-cw.html (lines 28-52 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/customer-managed-policies-cw.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Action": [
        "autoscaling:Describe*",
        "cloudwatch:Describe*",
        "cloudwatch:Get*",
        "cloudwatch:List*",
        "logs:Get*",
        "logs:Describe*",
        "logs:StartQuery",
        "logs:StopQuery",
        "logs:TestMetricFilter",
        "logs:FilterLogEvents",
        "logs:StartLiveTail",
        "logs:StopLiveTail",
        "sns:Get*",
        "sns:List*"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudwatch:AssumeAccessProfile` | Grants permission to assume an access profile | Permissions management, Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:BatchGetOmniSloReport` | Grants permission to get current reports for Omni SLOs | Read | omni-slo\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:BatchGetServiceLevelIndicatorReport` | Grants permission to batch get service level indicator report | Read | not listed | not listed |
| `cloudwatch:BatchGetServiceLevelObjectiveBudgetReport` | Grants permission to batch retrieve a service level objective budget report | Read | slo\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:CompleteExperimentRun` | Grants permission to complete a run of an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateAccessGrant` | Grants permission to create an access grant | Permissions management, Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateAccessProfile` | Grants permission to create an access profile | Permissions management, Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateAlert` | Grants permission to create an alert | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateDomain` | Grants permission to create a domain | Write | not listed | not listed |
| `cloudwatch:CreateDomainAccessGrantForOrganization` | Grants permission to create a domain access grant for an organization | Permissions management, Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateDomainForOrganization` | Grants permission to create a domain for an organization | Write | not listed | not listed |
| `cloudwatch:CreateExperiment` | Grants permission to create an experiment | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateIntegration` | Grants permission to create an integration | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateLookup` | Grants permission to create a lookup | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateOmniAgentAsset` | Grants permission to create an agent asset | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateOmniDashboard` | Grants permission to create an omni dashboard | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateOmniSlo` | Grants permission to create an Omni SLO | Write | omni-slo\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateOmniThread` | Grants permission to create an omni thread | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:CreateOneTimeDeepLinkCode` | Grants permission to create a one-time deep link code | Write | not listed | not listed |
| `cloudwatch:CreateProvisioningRolesForOrganization` | Grants permission to create the provisioning roles for an organization member account | Write | not listed | not listed |
| `cloudwatch:CreateResourceMetricsConfiguration` | Grants permission to create a resource metrics configuration that enables detailed monitoring for a resource | Write | not listed | `cloudwatch:ResourceArn` |
| `cloudwatch:CreateServiceLevelObjective` | Grants permission to create a service level objective | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudwatch:CreateSpace` | Grants permission to create a space | Write | not listed | not listed |
| `cloudwatch:CreateView` | Grants permission to create a view | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteAccessGrant` | Grants permission to delete an access grant | Permissions management, Write | access-grant\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteAccessProfile` | Grants permission to delete an access profile | Permissions management, Write | access-profile\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteAlarmMuteRule` | Grants permission to delete an alarm mute rule | Write | alarm-mute-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteAlarms` | Grants permission to delete a collection of alarms | Write | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteAlert` | Grants permission to delete an alert | Write | alert\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteAnomalyDetector` | Grants permission to delete the specified anomaly detection model from your account | Write | not listed | not listed |
| `cloudwatch:DeleteDashboards` | Grants permission to delete all CloudWatch dashboards that you specify | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteDomain` | Grants permission to delete a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteDomainAccessGrantForOrganization` | Grants permission to delete a domain access grant for an organization | Permissions management, Write | organization-access-grant\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteDomainForOrganization` | Grants permission to delete a domain for an organization | Write | organization-domain\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteExperiment` | Grants permission to delete an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteExperimentRun` | Grants permission to delete a run of an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteInsightRules` | Grants permission to delete a collection of insight rules | Write | insight-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteIntegration` | Grants permission to delete an integration | Write | integration\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteLookup` | Grants permission to delete a lookup | Write | lookup\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteMetricDataQueryDefinition` | Grants permission to delete a CloudWatch metric data query definition | Write | metric-query-definition\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteMetricStream` | Grants permission to delete the CloudWatch metric stream that you specify | Write | metric-stream\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteOmniAgentAsset` | Grants permission to delete an agent asset | Write | omni-agent-asset\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteOmniDashboard` | Grants permission to delete an omni dashboard | Write | omni-dashboard\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteOmniSlo` | Grants permission to delete an Omni SLO | Write | omni-slo\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteOmniThread` | Grants permission to delete an omni thread | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:DeleteResourceMetricsConfiguration` | Grants permission to delete a resource metrics configuration and disable detailed monitoring for a resource | Write | not listed | `cloudwatch:ResourceArn` |
| `cloudwatch:DeleteServiceLevelObjective` | Grants permission to delete a service level objective | Write | slo\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteSpace` | Grants permission to delete a space | Write | space\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DeleteView` | Grants permission to delete a view | Write | view\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:DescribeAlarmHistory` | Grants permission to retrieve the history for the specified alarm | Read | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DescribeAlarms` | Grants permission to describe all alarms, currently owned by the user's account | Read | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DescribeAlarmsForMetric` | Grants permission to describe all alarms configured on the specified metric, currently owned by the user's account | Read | not listed | not listed |
| `cloudwatch:DescribeAnomalyDetectors` | Grants permission to list the anomaly detection models that you have created in your account | Read | not listed | not listed |
| `cloudwatch:DescribeInsightRules` | Grants permission to describe all insight rules, currently owned by the user's account | Read | not listed | not listed |
| `cloudwatch:DisableAlarmActions` | Grants permission to disable actions for a collection of alarms | Write | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DisableInsightRules` | Grants permission to disable a collection of insight rules | Write | insight-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:EnableAlarmActions` | Grants permission to enable actions for a collection of alarms | Write | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:EnableInsightRules` | Grants permission to enable a collection of insight rules | Write | insight-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:EnableTopologyDiscovery` | Grants permission to enable a CloudWatch topology discovery | Write | not listed | not listed |
| `cloudwatch:GenerateQuery` | Grants permission to generate a Metrics Insights or Logs Insights query string from a natural language prompt | Read | not listed | not listed |
| `cloudwatch:GenerateQueryResultsSummary` | Grants permission to generate a summary of CloudWatch LogInsights query results in natural language using generative AI | Read | not listed | not listed |
| `cloudwatch:GetAccessGrant` | Grants permission to get an access grant | Read | access-grant\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetAccessProfile` | Grants permission to get an access profile | Read | access-profile\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetAgentGraph` | Grants permission to get an agent graph | Read | not listed | not listed |
| `cloudwatch:GetAlarmMuteRule` | Grants permission to get an alarm mute rule | Read | alarm-mute-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetAlert` | Grants permission to get an alert | Read | alert\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetContextGraph` | Grants permission to get a context graph | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetDashboard` | Grants permission to display the details of the CloudWatch dashboard you specify | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetDataset` | Grants permission to get a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetDomain` | Grants permission to get a domain | Read | domain\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetDomainAccessGrantForOrganization` | Grants permission to get a domain access grant for an organization | Read | organization-access-grant\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetDomainForOrganization` | Grants permission to get a domain for an organization | Read | organization-domain\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetExperiment` | Grants permission to get an experiment | Read | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetExperimentRun` | Grants permission to get a run of an experiment | Read | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetInsightRuleReport` | Grants permission to return the top-N report of unique contributors over a time range for a given insight rule | Read | insight-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetIntegration` | Grants permission to get an integration | Read | integration\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetIntelligenceConfiguration` | Grants permission to get an intelligence configuration | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetLookup` | Grants permission to get a lookup | Read | lookup\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetMetricData` | Grants permission to retrieve batch amounts of CloudWatch classic metric data and perform metric math on retrieved data; and grants permission to retrieve OTLP metric data using PromQL | Read | dataset | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetMetricDataQueryDefinition` | Grants permission to retrieve a CloudWatch metric data query definition | Read | metric-query-definition\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetMetricStatistics` | Grants permission to retrieve statistics for the specified metric | Read | not listed | not listed |
| `cloudwatch:GetMetricStream` | Grants permission to return the details of a CloudWatch metric stream | Read | metric-stream\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetMetricWidgetImage` | Grants permission to retrieve snapshots of metric widgets | Read | not listed | not listed |
| `cloudwatch:GetMonitoringAssessment` | Grants permission to get the status, progress, scope and retention of a monitoring assessment | Read | not listed | not listed |
| `cloudwatch:GetOmniAgentAsset` | Grants permission to get an agent asset | Read | omni-agent-asset\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetOmniDashboard` | Grants permission to get an omni dashboard | Read | omni-dashboard\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetOmniSlo` | Grants permission to get an Omni SLO | Read | omni-slo\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetOmniThread` | Grants permission to get an omni thread | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetPreferences` | Grants permission to get preferences | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetProfileRecords` | Grants permission to query and retrieve CloudWatch application profiling data. This action is unrelated to CloudWatch access profiles (GetAccessProfile and related actions) | Read | dataset | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetRecords` | Grants permission to fetch logs and traces | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetResourceMetricsConfiguration` | Grants permission to retrieve the resource metrics configuration and detailed monitoring status for a resource | Read | not listed | `cloudwatch:ResourceArn` |
| `cloudwatch:GetService` | Grants permission to retrieve information about a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetServiceLevelObjective` | Grants permission to retrieve information about service level objective | Read | slo\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetSpace` | Grants permission to get a space | Read | space\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetSpaceCredentials` | Grants permission to get space credentials | Read | not listed | not listed |
| `cloudwatch:GetSpaceCredentialsForOrganization` | Grants permission to get space credentials for an organization | Read | not listed | not listed |
| `cloudwatch:GetSpaceDataAccess` | Grants permission to get temporary credentials, limited to the requested actions, for working with data in a space | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetTelemetryQueryResults` | Grants permission to get telemetry query results | Read | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:GetTopologyMap` | Grants permission to retrieve a CloudWatch topology map | Read | not listed | not listed |
| `cloudwatch:GetView` | Grants permission to get a view | Read | view\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:InvokeIntegration` | Grants permission to invoke an integration | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListAccessGrants` | Grants permission to list access grants | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListAccessProfiles` | Grants permission to list access profiles | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListAlarmMuteRules` | Grants permission to retrieve a list of alarm mute rules owned by the user's account | List | alarm-mute-rule\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:ListAlertContributors` | Grants permission to list alert contributors | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListAlerts` | Grants permission to list alerts | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListAnomalies` | Grants permission to list anomalies | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListDashboards` | Grants permission to return a list of all CloudWatch dashboards in your account | List | not listed | not listed |
| `cloudwatch:ListDomainAccessGrantsForOrganization` | Grants permission to list domain access grants for an organization | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListDomains` | Grants permission to list domains | List | not listed | not listed |
| `cloudwatch:ListExperimentRuns` | Grants permission to list the runs of an experiment | List | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListExperiments` | Grants permission to list experiments | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListIntegrationTargets` | Grants permission to list the targets available on an integration | List | integration\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListIntegrations` | Grants permission to list integrations | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListLookups` | Grants permission to list lookups | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListManagedInsightRules` | Grants permission to list available managed Insight Rules for a given Resource ARN | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:requestManagedResourceARNs` |
| `cloudwatch:ListMetricDataQueryDefinitions` | Grants permission to list CloudWatch metric data query definitions | List | not listed | not listed |
| `cloudwatch:ListMetricStreams` | Grants permission to return a list of all CloudWatch metric streams in your account | List | not listed | not listed |
| `cloudwatch:ListMetrics` | Grants permission to retrieve a list of valid metrics stored for the AWS account owner | List | dataset | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListMonitoringAssessmentResults` | Grants permission to list the recommendations produced by a monitoring assessment | List | not listed | not listed |
| `cloudwatch:ListMonitoringAssessments` | Grants permission to list the monitoring assessments in an account | List | not listed | not listed |
| `cloudwatch:ListObservations` | Grants permission to list observations | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListOmniAgentAssets` | Grants permission to list agent assets | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListOmniDashboards` | Grants permission to list omni dashboards | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListOmniSlos` | Grants permission to list Omni SLOs | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListOmniThreads` | Grants permission to list omni threads | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListServiceLevelObjectives` | Grants permission to list service level objectives | List | not listed | not listed |
| `cloudwatch:ListServices` | Grants permission to list services | List | not listed | not listed |
| `cloudwatch:ListSpaceAccess` | Grants permission to list access to a space | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListSpaces` | Grants permission to list spaces | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListSpacesForOrganization` | Grants permission to list spaces for an organization | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListTagsForResource` | Grants permission to list tags for an Amazon CloudWatch resource | List | alarm, alarm-mute-rule, dashboard, dataset, experiment, insight-rule, lookup, metric-query-definition, metric-stream, omni-slo, service, slo | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
|  | \*\*SCENARIO: \*\*CloudWatch-Alarm |  | alarm\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-AlarmMuteRule |  | alarm-mute-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-InsightRule |  | insight-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-ServiceLevelObjective |  | slo\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dashboard |  | dashboard\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dataset |  | dataset\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricStream |  | metric-stream\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Service |  | service\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricQueryDefinition |  | metric-query-definition\* | not listed |
| `cloudwatch:ListTelemetryFields` | Grants permission to list telemetry fields | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListTelemetryQuerySessions` | Grants permission to list telemetry query sessions | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:ListViews` | Grants permission to list views | List | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:PutAlarmMuteRule` | Grants permission to create or update an alarm mute rule | Write | alarm, alarm-mute-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudwatch:PutAnomalyDetector` | Grants permission to create or update an anomaly detection model for a CloudWatch metric | Write | not listed | not listed |
| `cloudwatch:PutCompositeAlarm` | Grants permission to create or update a composite alarm | Write | alarm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:AlarmActions`, `cloudwatch:AlarmTagsPropagationEnabled` |
| `cloudwatch:PutDashboard` | Grants permission to create a CloudWatch dashboard, or update an existing dashboard if it already exists | Write | dashboard\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudwatch:PutExperimentRunResults` | Grants permission to report results for a run of an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:PutInsightRule` | Grants permission to create a new insight rule or replace an existing insight rule | Write | insight-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:requestInsightRuleLogGroups` |
| `cloudwatch:PutIntelligenceConfiguration` | Grants permission to configure an intelligence configuration | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:PutLogAlarm` | Grants permission to create or update a log-based alarm and associate it with a CloudWatch Logs Insights scheduled query | Write | alarm\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:AlarmActions`, `cloudwatch:AlarmTagsPropagationEnabled` |
| `cloudwatch:PutManagedInsightRules` | Grants permission to create managed Insight Rules | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:requestManagedResourceARNs` |
| `cloudwatch:PutMetricAlarm` | Grants permission to create or update an alarm and associates it with the specified Amazon CloudWatch metric | Write | alarm\*, dataset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:AlarmActions`, `cloudwatch:AlarmTagsPropagationEnabled` |
| `cloudwatch:PutMetricData` | Grants permission to publish metric data points to Amazon CloudWatch using CloudWatch and OTLP formats | Write | dataset | `aws:ResourceTag/${TagKey}`, `cloudwatch:namespace` |
| `cloudwatch:PutMetricDataQueryDefinition` | Grants permission to create or update a CloudWatch metric data query definition | Write | metric-query-definition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudwatch:PutMetricStream` | Grants permission to create a CloudWatch metric stream, or update an existing metric stream if it already exists | Write | metric-stream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudwatch:PutProfileRecords` | Grants permission to ingest CloudWatch application profiling data. This action is unrelated to CloudWatch access profiles (GetAccessProfile and related actions) | Write | dataset | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:PutRecords` | Grants permission to put logs and traces | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:QueryTraces` | Grants permission to query traces | Write | not listed | not listed |
| `cloudwatch:SearchPrincipals` | Grants permission to search principals | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:SetAlarmState` | Grants permission to temporarily set the state of an alarm for testing purposes | Write | alarm\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:StartExperimentRun` | Grants permission to start a run of an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:StartMetricStreams` | Grants permission to start all CloudWatch metric streams that you specify | Write | metric-stream\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:StartMonitoringAssessment` | Grants permission to start a monitoring assessment that produces recommendations to improve observability | Read | not listed | not listed |
| `cloudwatch:StartOmniThreadSession` | Grants permission to start an omni thread session | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:StartTelemetryQuery` | Grants permission to start a telemetry query | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:StartTelemetryQuerySession` | Grants permission to start a telemetry query session | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:StopExperimentRun` | Grants permission to stop a run of an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:StopMetricStreams` | Grants permission to stop all CloudWatch metric streams that you specify | Write | metric-stream\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:StopTelemetryQuery` | Grants permission to stop a telemetry query | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:StopTelemetryQuerySession` | Grants permission to stop a telemetry query session | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:SubmitFeedback` | Grants permission to submit feedback | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:TagResource` | Grants permission to add tags to an Amazon CloudWatch resource | Tagging, Write | alarm, alarm-mute-rule, dashboard, dataset, experiment, insight-rule, lookup, metric-query-definition, metric-stream, omni-slo, service, slo | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:HasAccessGrant` |
|  | \*\*SCENARIO: \*\*CloudWatch-Alarm |  | alarm\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-AlarmMuteRule |  | alarm-mute-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-InsightRule |  | insight-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-ServiceLevelObjective |  | slo\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dashboard |  | dashboard\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dataset |  | dataset\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricStream |  | metric-stream\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Service |  | service\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricQueryDefinition |  | metric-query-definition\* | not listed |
| `cloudwatch:UntagResource` | Grants permission to remove a tag from an Amazon CloudWatch resource | Tagging, Write | alarm, alarm-mute-rule, dashboard, dataset, experiment, insight-rule, lookup, metric-query-definition, metric-stream, omni-slo, service, slo | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `cloudwatch:HasAccessGrant` |
|  | \*\*SCENARIO: \*\*CloudWatch-Alarm |  | alarm\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-AlarmMuteRule |  | alarm-mute-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-InsightRule |  | insight-rule\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-ServiceLevelObjective |  | slo\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dashboard |  | dashboard\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Dataset |  | dataset\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricStream |  | metric-stream\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-Service |  | service\* | not listed |
|  | \*\*SCENARIO: \*\*CloudWatch-MetricQueryDefinition |  | metric-query-definition\* | not listed |
| `cloudwatch:UpdateAccessProfile` | Grants permission to update an access profile | Permissions management, Write | access-profile\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateAlert` | Grants permission to update an alert | Write | alert\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateDomain` | Grants permission to update a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:UpdateDomainForOrganization` | Grants permission to update a domain for an organization | Write | organization-domain\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:UpdateExperiment` | Grants permission to update an experiment | Write | experiment\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateIntegration` | Grants permission to update an integration | Write | integration\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateLookup` | Grants permission to update a lookup | Write | lookup\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateOmniAgentAsset` | Grants permission to update an agent asset | Write | omni-agent-asset\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateOmniDashboard` | Grants permission to update an omni dashboard | Write | omni-dashboard\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateOmniSlo` | Grants permission to update an Omni SLO | Write | omni-slo\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateOmniThread` | Grants permission to update an omni thread | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdatePreferences` | Grants permission to update preferences | Write | not listed | `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateResourceMetricsConfiguration` | Grants permission to update the resource metrics configuration for a resource | Write | not listed | `cloudwatch:ResourceArn` |
| `cloudwatch:UpdateServiceLevelObjective` | Grants permission to update a service level objective | Write | slo\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:UpdateSpace` | Grants permission to update a space | Write | space\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:UpdateView` | Grants permission to update a view | Write | view\* | `aws:ResourceTag/${TagKey}`, `cloudwatch:HasAccessGrant` |
| `cloudwatch:CallWithBearerToken` | Grants permission to make API calls to CloudWatch using bearer token authentication | Write | not listed | not listed |
| `cloudwatch:DeletePipelineRule` | Grants permission to delete a pipeline rule for CloudWatch pipelines for OTel metric processing | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:DetectGroupOutliers` | Grants permission to detect outliers within a group of metrics | Read | not listed | not listed |
| `cloudwatch:GetOTelEnrichment` | Grants permission to retrieve the status of OTel Enrichment of vended metrics for PromQL querying | Read | not listed | not listed |
| `cloudwatch:GetServiceData` | Grants permission to retrieve service data | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:GetTopologyDiscoveryStatus` | Grants permission to retrieve a CloudWatch topology discovery status | Read | not listed | not listed |
| `cloudwatch:Link` | Grants permission to share CloudWatch resources with a monitoring account | Write | not listed | not listed |
| `cloudwatch:ListEntitiesForMetric` | Grants permission to retrieve all the entities that are emitting a given metric | List | not listed | not listed |
| `cloudwatch:PutPipelineRule` | Grants permission to create or update a pipeline rule for CloudWatch pipelines for OTel metric processing | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `cloudwatch:StartOTelEnrichment` | Grants permission to enable OTel Enrichment of vended metrics for PromQL querying | Write | not listed | not listed |
| `cloudwatch:StopOTelEnrichment` | Grants permission to disable OTel Enrichment of vended metrics for PromQL querying | Write | not listed | not listed |
| `cloudwatch:SubmitAlarmFeedback` | Grants permission to submit feedback on an anomaly detection alarm to improve its anomaly detection model | Write | not listed | not listed |
| `cloudwatch:UpdateOTelEnrichment` | Grants permission to update the metric filters of OTel Enrichment of vended metrics for PromQL querying | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-grant` | `arn:${Partition}:cloudwatch:${Region}:${Account}:access-grant/${GrantId}` | `aws:ResourceTag/${TagKey}` |
| `access-profile` | `arn:${Partition}:cloudwatch:${Region}:${Account}:access-profile/${ProfileId}` | `aws:ResourceTag/${TagKey}` |
| `alarm` | `arn:${Partition}:cloudwatch:${Region}:${Account}:alarm:${AlarmName}` | `aws:ResourceTag/${TagKey}` |
| `alarm-mute-rule` | `arn:${Partition}:cloudwatch:${Region}:${Account}:alarm-mute-rule:${AlarmMuteRuleName}` | `aws:ResourceTag/${TagKey}` |
| `alert` | `arn:${Partition}:cloudwatch:${Region}:${Account}:alert/${AlertId}` | `aws:ResourceTag/${TagKey}` |
| `dashboard` | `arn:${Partition}:cloudwatch::${Account}:dashboard/${DashboardName}` | `aws:ResourceTag/${TagKey}` |
| `dataset` | `arn:${Partition}:cloudwatch:${Region}:${Account}:dataset/${DatasetId}` | `aws:ResourceTag/${TagKey}` |
| `domain` | `arn:${Partition}:cloudwatch:${Region}:${Account}:domain/${DomainId}` | `aws:ResourceTag/${TagKey}` |
| `experiment` | `arn:${Partition}:cloudwatch:${Region}:${Account}:experiment/${ExperimentId}` | `aws:ResourceTag/${TagKey}` |
| `insight-rule` | `arn:${Partition}:cloudwatch:${Region}:${Account}:insight-rule/${InsightRuleName}` | `aws:ResourceTag/${TagKey}` |
| `integration` | `arn:${Partition}:cloudwatch:${Region}:${Account}:integration/${IntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `lookup` | `arn:${Partition}:cloudwatch:${Region}:${Account}:lookup/${LookupName}/${LookupId}` | `aws:ResourceTag/${TagKey}` |
| `metric-query-definition` | `arn:${Partition}:cloudwatch:${Region}:${Account}:metric-query-definition/${MetricDataQueryDefinitionId}` | `aws:ResourceTag/${TagKey}` |
| `metric-stream` | `arn:${Partition}:cloudwatch:${Region}:${Account}:metric-stream/${MetricStreamName}` | `aws:ResourceTag/${TagKey}` |
| `omni-agent-asset` | `arn:${Partition}:cloudwatch:${Region}:${Account}:omni-agent-asset/${AssetId}` | `aws:ResourceTag/${TagKey}` |
| `omni-dashboard` | `arn:${Partition}:cloudwatch:${Region}:${Account}:omni-dashboard/${DashboardId}` | `aws:ResourceTag/${TagKey}` |
| `omni-slo` | `arn:${Partition}:cloudwatch:${Region}:${Account}:omni-slo/${SloId}` | `aws:ResourceTag/${TagKey}` |
| `organization-access-grant` | `arn:${Partition}:cloudwatch:${Region}:${Account}:organization-access-grant/${GrantId}` | `aws:ResourceTag/${TagKey}` |
| `organization-domain` | `arn:${Partition}:cloudwatch:${Region}:${Account}:organization-domain/${DomainId}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:cloudwatch:${Region}:${Account}:service/${ServiceName}-${UniqueAttributesHex}` | `aws:ResourceTag/${TagKey}` |
| `slo` | `arn:${Partition}:cloudwatch:${Region}:${Account}:slo/${SloName}` | `aws:ResourceTag/${TagKey}` |
| `space` | `arn:${Partition}:cloudwatch:${Region}:${Account}:space/${SpaceId}` | `aws:ResourceTag/${TagKey}` |
| `view` | `arn:${Partition}:cloudwatch:${Region}:${Account}:view/${ViewName}/${ViewId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tags in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of tags in the request | ArrayOfString |
| `cloudwatch:AlarmActions` | Filters access by defined alarm actions | ArrayOfString |
| `cloudwatch:AlarmTagsPropagationEnabled` | Filters access by whether the request enables propagation of the alarm's tags in notification payloads | Bool |
| `cloudwatch:HasAccessGrant` | Filters access by the presence of access grants associated with the request | String |
| `cloudwatch:ResourceArn` | Filters access by the ARN of the AWS resource that a resource metrics configuration request targets | ARN |
| `cloudwatch:namespace` | Filters access by the presence of optional namespace values | String |
| `cloudwatch:requestInsightRuleLogGroups` | Filters access by the Log Groups specified in an Insight Rule | ArrayOfString |
| `cloudwatch:requestManagedResourceARNs` | Filters access by the Resource ARNs specified in a managed Insight Rule | ArrayOfARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateResourceMetricsConfiguration` | `cloudwatch` | `cloudwatch:CreateResourceMetricsConfiguration` |
| `DeleteAlarmMuteRule` | `cloudwatch` | `cloudwatch:DeleteAlarmMuteRule` |
| `DeleteAlarms` | `cloudwatch` | `cloudwatch:DeleteAlarms` |
| `DeleteAnomalyDetector` | `cloudwatch` | `cloudwatch:DeleteAnomalyDetector` |
| `DeleteDashboards` | `cloudwatch` | `cloudwatch:DeleteDashboards` |
| `DeleteInsightRules` | `cloudwatch` | `cloudwatch:DeleteInsightRules` |
| `DeleteMetricDataQueryDefinition` | `cloudwatch` | `cloudwatch:DeleteMetricDataQueryDefinition` |
| `DeleteMetricStream` | `cloudwatch` | `cloudwatch:DeleteMetricStream` |
| `DeleteResourceMetricsConfiguration` | `cloudwatch` | `cloudwatch:DeleteResourceMetricsConfiguration` |
| `DescribeAlarmHistory` | `cloudwatch` | `cloudwatch:DescribeAlarmHistory` |
| `DescribeAlarms` | `cloudwatch` | `cloudwatch:DescribeAlarms` |
| `DescribeAlarmsForMetric` | `cloudwatch` | `cloudwatch:DescribeAlarmsForMetric` |
| `DescribeAnomalyDetectors` | `cloudwatch` | `cloudwatch:DescribeAnomalyDetectors` |
| `DescribeInsightRules` | `cloudwatch` | `cloudwatch:DescribeInsightRules` |
| `DisableAlarmActions` | `cloudwatch` | `cloudwatch:DisableAlarmActions` |
| `DisableInsightRules` | `cloudwatch` | `cloudwatch:DisableInsightRules` |
| `EnableAlarmActions` | `cloudwatch` | `cloudwatch:EnableAlarmActions` |
| `EnableInsightRules` | `cloudwatch` | `cloudwatch:EnableInsightRules` |
| `GetAlarmMuteRule` | `cloudwatch` | `cloudwatch:GetAlarmMuteRule` |
| `GetDashboard` | `cloudwatch` | `cloudwatch:GetDashboard` |
| `GetDataset` | `cloudwatch` | `cloudwatch:GetDataset` |
| `GetInsightRuleReport` | `cloudwatch` | `cloudwatch:GetInsightRuleReport` |
| `GetMetricData` | `cloudwatch` | `cloudwatch:GetMetricData` |
| `GetMetricDataQueryDefinition` | `cloudwatch` | `cloudwatch:GetMetricDataQueryDefinition` |
| `GetMetricStatistics` | `cloudwatch` | `cloudwatch:GetMetricStatistics` |
| `GetMetricStream` | `cloudwatch` | `cloudwatch:GetMetricStream` |
| `GetMetricWidgetImage` | `cloudwatch` | `cloudwatch:GetMetricWidgetImage` |
| `GetOTelEnrichment` | `cloudwatch` | `cloudwatch:GetOTelEnrichment` |
| `GetResourceMetricsConfiguration` | `cloudwatch` | `cloudwatch:GetResourceMetricsConfiguration` |
| `ListAlarmMuteRules` | `cloudwatch` | `cloudwatch:ListAlarmMuteRules` |
| `ListDashboards` | `cloudwatch` | `cloudwatch:ListDashboards` |
| `ListManagedInsightRules` | `cloudwatch` | `cloudwatch:ListManagedInsightRules` |
| `ListMetricDataQueryDefinitions` | `cloudwatch` | `cloudwatch:ListMetricDataQueryDefinitions` |
| `ListMetricStreams` | `cloudwatch` | `cloudwatch:ListMetricStreams` |
| `ListMetrics` | `cloudwatch` | `cloudwatch:ListMetrics` |
| `ListTagsForResource` | `cloudwatch` | `cloudwatch:ListTagsForResource` |
| `PutAlarmMuteRule` | `cloudwatch` | `cloudwatch:PutAlarmMuteRule`, `cloudwatch:TagResource` |
| `PutAnomalyDetector` | `cloudwatch` | `cloudwatch:PutAnomalyDetector` |
| `PutCompositeAlarm` | `cloudwatch` | `cloudwatch:ListTagsForResource`, `cloudwatch:PutCompositeAlarm`, `cloudwatch:TagResource` |
| `PutDashboard` | `cloudwatch` | `cloudwatch:PutDashboard`, `cloudwatch:TagResource` |
| `PutInsightRule` | `cloudwatch` | `cloudwatch:PutInsightRule`, `cloudwatch:TagResource` |
| `PutLogAlarm` | `cloudwatch` | `cloudwatch:ListTagsForResource`, `cloudwatch:PutLogAlarm`, `cloudwatch:TagResource`, `iam:PassRole` |
| `PutManagedInsightRules` | `cloudwatch` | `cloudwatch:PutManagedInsightRules` |
| `PutMetricAlarm` | `cloudwatch` | `cloudwatch:ListTagsForResource`, `cloudwatch:PutMetricAlarm`, `cloudwatch:TagResource` |
| `PutMetricData` | `cloudwatch` | `cloudwatch:PutMetricData` |
| `PutMetricDataQueryDefinition` | `cloudwatch` | `cloudwatch:PutMetricDataQueryDefinition`, `cloudwatch:TagResource` |
| `PutMetricStream` | `cloudwatch` | `cloudwatch:PutMetricStream`, `cloudwatch:TagResource`, `iam:PassRole` |
| `SetAlarmState` | `cloudwatch` | `cloudwatch:SetAlarmState` |
| `StartMetricStreams` | `cloudwatch` | `cloudwatch:StartMetricStreams` |
| `StartOTelEnrichment` | `cloudwatch` | `cloudwatch:StartOTelEnrichment` |
| `StopMetricStreams` | `cloudwatch` | `cloudwatch:StopMetricStreams` |
| `StopOTelEnrichment` | `cloudwatch` | `cloudwatch:StopOTelEnrichment` |
| `TagResource` | `cloudwatch` | `cloudwatch:TagResource` |
| `UntagResource` | `cloudwatch` | `cloudwatch:UntagResource` |
| `UpdateOTelEnrichment` | `cloudwatch` | `cloudwatch:UpdateOTelEnrichment` |
| `UpdateResourceMetricsConfiguration` | `cloudwatch` | `cloudwatch:UpdateResourceMetricsConfiguration` |
| `BatchGetOmniSloReport` | `cloudwatchomni` | `cloudwatch:BatchGetOmniSloReport` |
| `CompleteExperimentRun` | `cloudwatchomni` | `cloudwatch:CompleteExperimentRun` |
| `CreateAccessGrant` | `cloudwatchomni` | `cloudwatch:CreateAccessGrant`, `cloudwatch:TagResource` |
| `CreateAccessProfile` | `cloudwatchomni` | `cloudwatch:CreateAccessProfile`, `cloudwatch:TagResource` |
| `CreateDomain` | `cloudwatchomni` | `cloudwatch:CreateDomain`, `cloudwatch:TagResource` |
| `CreateDomainAccessGrantForOrganization` | `cloudwatchomni` | `cloudwatch:CreateDomainAccessGrantForOrganization`, `cloudwatch:TagResource` |
| `CreateDomainForOrganization` | `cloudwatchomni` | `cloudwatch:CreateDomainForOrganization`, `cloudwatch:TagResource`, `iam:PassRole` |
| `CreateExperiment` | `cloudwatchomni` | `cloudwatch:CreateExperiment`, `cloudwatch:TagResource`, `iam:PassRole` |
| `CreateIntegration` | `cloudwatchomni` | `cloudwatch:CreateIntegration`, `cloudwatch:PutRecords`, `cloudwatch:TagResource`, `iam:PassRole` |
| `CreateLookup` | `cloudwatchomni` | `cloudwatch:CreateLookup`, `cloudwatch:GetTelemetryQueryResults`, `cloudwatch:TagResource` |
| `CreateOmniDashboard` | `cloudwatchomni` | `cloudwatch:CreateOmniDashboard`, `cloudwatch:TagResource` |
| `CreateOmniSlo` | `cloudwatchomni` | `cloudwatch:CreateOmniSlo`, `cloudwatch:TagResource` |
| `CreateOneTimeDeepLinkCode` | `cloudwatchomni` | `cloudwatch:CreateOneTimeDeepLinkCode` |
| `CreateProvisioningRolesForOrganization` | `cloudwatchomni` | `cloudwatch:CreateProvisioningRolesForOrganization` |
| `CreateSpace` | `cloudwatchomni` | `cloudwatch:CreateSpace`, `cloudwatch:TagResource`, `iam:PassRole` |
| `CreateView` | `cloudwatchomni` | `cloudwatch:CreateView`, `cloudwatch:TagResource` |
| `DeleteAccessGrant` | `cloudwatchomni` | `cloudwatch:DeleteAccessGrant` |
| `DeleteAccessProfile` | `cloudwatchomni` | `cloudwatch:DeleteAccessProfile` |
| `DeleteAlert` | `cloudwatchomni` | `cloudwatch:DeleteAlert` |
| `DeleteDomain` | `cloudwatchomni` | `cloudwatch:DeleteDomain` |
| `DeleteDomainAccessGrantForOrganization` | `cloudwatchomni` | `cloudwatch:DeleteDomainAccessGrantForOrganization` |
| `DeleteDomainForOrganization` | `cloudwatchomni` | `cloudwatch:DeleteDomainForOrganization` |
| `DeleteExperiment` | `cloudwatchomni` | `cloudwatch:DeleteExperiment` |
| `DeleteExperimentRun` | `cloudwatchomni` | `cloudwatch:DeleteExperimentRun` |
| `DeleteIntegration` | `cloudwatchomni` | `cloudwatch:DeleteIntegration` |
| `DeleteLookup` | `cloudwatchomni` | `cloudwatch:DeleteLookup` |
| `DeleteOmniDashboard` | `cloudwatchomni` | `cloudwatch:DeleteOmniDashboard` |
| `DeleteOmniSlo` | `cloudwatchomni` | `cloudwatch:DeleteOmniSlo` |
| `DeleteSpace` | `cloudwatchomni` | `cloudwatch:DeleteSpace` |
| `DeleteView` | `cloudwatchomni` | `cloudwatch:DeleteView` |
| `GetAccessGrant` | `cloudwatchomni` | `cloudwatch:GetAccessGrant` |
| `GetAccessProfile` | `cloudwatchomni` | `cloudwatch:GetAccessProfile` |
| `GetAlert` | `cloudwatchomni` | `cloudwatch:GetAlert` |
| `GetContextGraph` | `cloudwatchomni` | `cloudwatch:GetContextGraph` |
| `GetDomain` | `cloudwatchomni` | `cloudwatch:GetDomain` |
| `GetDomainAccessGrantForOrganization` | `cloudwatchomni` | `cloudwatch:GetDomainAccessGrantForOrganization` |
| `GetDomainForOrganization` | `cloudwatchomni` | `cloudwatch:GetDomainForOrganization` |
| `GetExperiment` | `cloudwatchomni` | `cloudwatch:GetExperiment` |
| `GetExperimentRun` | `cloudwatchomni` | `cloudwatch:GetExperimentRun` |
| `GetIntegration` | `cloudwatchomni` | `cloudwatch:GetIntegration` |
| `GetIntelligenceConfiguration` | `cloudwatchomni` | `cloudwatch:GetIntelligenceConfiguration` |
| `GetLookup` | `cloudwatchomni` | `cloudwatch:GetLookup` |
| `GetLookupData` | `cloudwatchomni` | `cloudwatch:GetLookup` |
| `GetOmniDashboard` | `cloudwatchomni` | `cloudwatch:GetOmniDashboard` |
| `GetOmniSlo` | `cloudwatchomni` | `cloudwatch:GetOmniSlo` |
| `GetSpace` | `cloudwatchomni` | `cloudwatch:GetSpace` |
| `GetSpaceCredentialsForOrganization` | `cloudwatchomni` | `cloudwatch:GetSpaceCredentialsForOrganization` |
| `GetSpaceDataAccess` | `cloudwatchomni` | `cloudwatch:GetSpaceDataAccess` |
| `GetTelemetryQueryResults` | `cloudwatchomni` | `cloudwatch:GetTelemetryQueryResults` |
| `GetView` | `cloudwatchomni` | `cloudwatch:GetView` |
| `ListAccessGrants` | `cloudwatchomni` | `cloudwatch:ListAccessGrants` |
| `ListAccessProfiles` | `cloudwatchomni` | `cloudwatch:ListAccessProfiles` |
| `ListAlerts` | `cloudwatchomni` | `cloudwatch:ListAlerts` |
| `ListAnomalies` | `cloudwatchomni` | `cloudwatch:ListAnomalies` |
| `ListDomainAccessGrantsForOrganization` | `cloudwatchomni` | `cloudwatch:ListDomainAccessGrantsForOrganization` |
| `ListDomains` | `cloudwatchomni` | `cloudwatch:ListDomains` |
| `ListExperimentRuns` | `cloudwatchomni` | `cloudwatch:ListExperimentRuns` |
| `ListExperiments` | `cloudwatchomni` | `cloudwatch:ListExperiments` |
| `ListIntegrations` | `cloudwatchomni` | `cloudwatch:ListIntegrations` |
| `ListLookups` | `cloudwatchomni` | `cloudwatch:ListLookups` |
| `ListObservations` | `cloudwatchomni` | `cloudwatch:ListObservations` |
| `ListOmniDashboards` | `cloudwatchomni` | `cloudwatch:ListOmniDashboards` |
| `ListOmniSlos` | `cloudwatchomni` | `cloudwatch:ListOmniSlos` |
| `ListSpaces` | `cloudwatchomni` | `cloudwatch:ListSpaces` |
| `ListSpacesForOrganization` | `cloudwatchomni` | `cloudwatch:ListSpacesForOrganization` |
| `ListTelemetryFields` | `cloudwatchomni` | `cloudwatch:GetRecords`, `cloudwatch:ListMetrics`, `cloudwatch:ListTelemetryFields` |
| `ListTelemetryQuerySessions` | `cloudwatchomni` | `cloudwatch:ListTelemetryQuerySessions` |
| `ListViews` | `cloudwatchomni` | `cloudwatch:ListViews` |
| `PutExperimentRunResults` | `cloudwatchomni` | `cloudwatch:PutExperimentRunResults` |
| `PutIntelligenceConfiguration` | `cloudwatchomni` | `cloudwatch:PutIntelligenceConfiguration` |
| `SearchPrincipals` | `cloudwatchomni` | `cloudwatch:SearchPrincipals` |
| `StartExperimentRun` | `cloudwatchomni` | `cloudwatch:StartExperimentRun` |
| `StartTelemetryQuery` | `cloudwatchomni` | `cloudwatch:GetMetricData`, `cloudwatch:GetRecords`, `cloudwatch:ListMetrics`, `cloudwatch:StartTelemetryQuery` |
| `StartTelemetryQuerySession` | `cloudwatchomni` | `cloudwatch:StartTelemetryQuerySession` |
| `StopExperimentRun` | `cloudwatchomni` | `cloudwatch:StopExperimentRun` |
| `StopTelemetryQuery` | `cloudwatchomni` | `cloudwatch:StopTelemetryQuery` |
| `StopTelemetryQuerySession` | `cloudwatchomni` | `cloudwatch:StopTelemetryQuerySession` |
| `SubmitFeedback` | `cloudwatchomni` | `cloudwatch:SubmitFeedback` |
| `UpdateAccessProfile` | `cloudwatchomni` | `cloudwatch:UpdateAccessProfile` |
| `UpdateAlert` | `cloudwatchomni` | `cloudwatch:UpdateAlert` |
| `UpdateDomain` | `cloudwatchomni` | `cloudwatch:UpdateDomain` |
| `UpdateDomainForOrganization` | `cloudwatchomni` | `cloudwatch:UpdateDomainForOrganization` |
| `UpdateExperiment` | `cloudwatchomni` | `cloudwatch:UpdateExperiment`, `iam:PassRole` |
| `UpdateIntegration` | `cloudwatchomni` | `cloudwatch:UpdateIntegration`, `iam:PassRole` |
| `UpdateLookup` | `cloudwatchomni` | `cloudwatch:UpdateLookup` |
| `UpdateOmniDashboard` | `cloudwatchomni` | `cloudwatch:UpdateOmniDashboard` |
| `UpdateOmniSlo` | `cloudwatchomni` | `cloudwatch:UpdateOmniSlo` |
| `UpdateSpace` | `cloudwatchomni` | `cloudwatch:UpdateSpace`, `iam:PassRole` |
| `UpdateView` | `cloudwatchomni` | `cloudwatch:UpdateView` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" and "Added from the actions table" below. "not listed" means the documentation has no value.
- A row with an empty Action cell continues the action above it: SCENARIO rows of the Service Authorization Reference (no Access level of their own).
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/customer-managed-policies-cw.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/customer-managed-policies-cw.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `ListTagsForResource` (SDK client `cloudwatch`), `TagResource` (SDK client `cloudwatch`), `UntagResource` (SDK client `cloudwatch`), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `ListTelemetryFields` (SDK client `cloudwatchomni`): `cloudwatch:ListTelemetryFields` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListTelemetryFields.html) | `StartTelemetryQuery` (SDK client `cloudwatchomni`): `cloudwatch:StartTelemetryQuery` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StartTelemetryQuery.html).
- API operations without an entry: the "API operations defined by" section of the reference has 145 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
