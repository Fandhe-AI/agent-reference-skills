---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html
---

# AWS CodeBuild IAM actions, resources and condition keys (`codebuild`)

## Signature / Usage

Use `codebuild:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codebuild` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (lines 228-247 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Stmt1487980617000",
            "Effect": "Allow",
            "Action": [
                "codebuild:*",
                "codecommit:*",
                "codedeploy:*"
            ],
            "Resource": [
                "arn:aws:codebuild:us-east-2:123456789012:project/my-demo-project",
                "arn:aws:codecommit:us-east-2:123456789012:MyDemoRepo",
                "arn:aws:codedeploy:us-east-2:123456789012:application:WordPress_App",
                "arn:aws:codedeploy:us-east-2:123456789012:instance/AssetTag*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codebuild:BatchDeleteBuilds` | Grants permission to delete one or more builds | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetBuildBatches` | Grants permission to get information about one or more build batches | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetBuilds` | Grants permission to get information about one or more builds | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetCommandExecutions` | Grants permission to get information about one or more command executions | Read | sandbox\* | not listed |
| `codebuild:BatchGetFleets` | Grants permission to return an array of the Fleet objects specified by the input parameter | Read | fleet\* | not listed |
| `codebuild:BatchGetProjects` | Grants permission to get information about one or more build projects | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetReportGroups` | Grants permission to return an array of ReportGroup objects that are specified by the input reportGroupArns parameter | Read | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetReports` | Grants permission to return an array of the Report objects specified by the input reportArns parameter | Read | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchGetSandboxes` | Grants permission to get information about one or more sandboxes | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:CreateFleet` | Grants permission to create a compute fleet | Write | fleet\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codebuild:computeConfiguration`, `codebuild:computeConfiguration.disk`, `codebuild:computeConfiguration.instanceType`, `codebuild:computeConfiguration.machineType`, `codebuild:computeConfiguration.memory`, `codebuild:computeConfiguration.vCpu`, `codebuild:computeType`, `codebuild:environmentType`, `codebuild:fleetServiceRole`, `codebuild:imageId`, `codebuild:vpcConfig`, `codebuild:vpcConfig.securityGroupIds`, `codebuild:vpcConfig.subnets`, `codebuild:vpcConfig.vpcId` |
| `codebuild:CreateProject` | Grants permission to create a build project | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codebuild:artifacts`, `codebuild:artifacts.bucketOwnerAccess`, `codebuild:artifacts.encryptionDisabled`, `codebuild:artifacts.location`, `codebuild:autoRetryLimit`, `codebuild:buildBatchConfig`, `codebuild:buildBatchConfig.restrictions.computeTypesAllowed`, `codebuild:buildBatchConfig.restrictions.fleetsAllowed`, `codebuild:buildBatchConfig.serviceRole`, `codebuild:cache`, `codebuild:cache.location`, `codebuild:cache.modes`, `codebuild:cache.type`, `codebuild:concurrentBuildLimit`, `codebuild:encryptionKey`, `codebuild:environment`, `codebuild:environment.certificate`, `codebuild:environment.computeConfiguration`, `codebuild:environment.computeConfiguration.disk`, `codebuild:environment.computeConfiguration.instanceType`, `codebuild:environment.computeConfiguration.machineType`, `codebuild:environment.computeConfiguration.memory`, `codebuild:environment.computeConfiguration.vCpu`, `codebuild:environment.computeType`, `codebuild:environment.environmentVariables`, `codebuild:environment.environmentVariables.name`, `codebuild:environment.environmentVariables.value`, `codebuild:environment.environmentVariables/${name}.value`, `codebuild:environment.fleet.fleetArn`, `codebuild:environment.image`, `codebuild:environment.imagePullCredentialsType`, `codebuild:environment.privilegedMode`, `codebuild:environment.registryCredential`, `codebuild:environment.registryCredential.credential`, `codebuild:environment.registryCredential.credentialProvider`, `codebuild:environment.type`, `codebuild:fileSystemLocations.identifier`, `codebuild:fileSystemLocations.location`, `codebuild:fileSystemLocations.type`, `codebuild:fileSystemLocations/${identifier}.location`, `codebuild:fileSystemLocations/${identifier}.type`, `codebuild:logsConfig`, `codebuild:logsConfig.s3Logs`, `codebuild:logsConfig.s3Logs.bucketOwnerAccess`, `codebuild:logsConfig.s3Logs.encryptionDisabled`, `codebuild:logsConfig.s3Logs.location`, `codebuild:logsConfig.s3Logs.status`, `codebuild:secondaryArtifacts`, `codebuild:secondaryArtifacts.artifactIdentifier`, `codebuild:secondaryArtifacts.bucketOwnerAccess`, `codebuild:secondaryArtifacts.encryptionDisabled`, `codebuild:secondaryArtifacts.location`, `codebuild:secondaryArtifacts/${artifactIdentifier}.bucketOwnerAccess`, `codebuild:secondaryArtifacts/${artifactIdentifier}.encryptionDisabled`, `codebuild:secondaryArtifacts/${artifactIdentifier}.location`, `codebuild:secondarySources`, `codebuild:secondarySources.auth.resource`, `codebuild:secondarySources.auth.type`, `codebuild:secondarySources.buildspec`, `codebuild:secondarySources.buildStatusConfig.context`, `codebuild:secondarySources.buildStatusConfig.targetUrl`, `codebuild:secondarySources.insecureSsl`, `codebuild:secondarySources.location`, `codebuild:secondarySources.sourceIdentifier`, `codebuild:secondarySources/${sourceIdentifier}.auth.resource`, `codebuild:secondarySources/${sourceIdentifier}.auth.type`, `codebuild:secondarySources/${sourceIdentifier}.buildspec`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.context`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.targetUrl`, `codebuild:secondarySources/${sourceIdentifier}.insecureSsl`, `codebuild:secondarySources/${sourceIdentifier}.location`, `codebuild:serviceRole`, `codebuild:source`, `codebuild:source.auth.resource`, `codebuild:source.auth.type`, `codebuild:source.buildspec`, `codebuild:source.buildStatusConfig.context`, `codebuild:source.buildStatusConfig.targetUrl`, `codebuild:source.insecureSsl`, `codebuild:source.location`, `codebuild:vpcConfig`, `codebuild:vpcConfig.securityGroupIds`, `codebuild:vpcConfig.subnets`, `codebuild:vpcConfig.vpcId` |
| `codebuild:CreateReportGroup` | Grants permission to create a report group | Write | report-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codebuild:exportConfig.s3Destination.bucket`, `codebuild:exportConfig.s3Destination.bucketOwner`, `codebuild:exportConfig.s3Destination.encryptionDisabled`, `codebuild:exportConfig.s3Destination.encryptionKey`, `codebuild:exportConfig.s3Destination.path` |
| `codebuild:CreateWebhook` | Grants permission to create webhook. For an existing AWS CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, enables AWS CodeBuild to start rebuilding the source code every time a code change is pushed to the repository | Write | project\* | `aws:ResourceTag/${TagKey}`, `codebuild:buildType`, `codebuild:manualCreation`, `codebuild:scopeConfiguration.domain`, `codebuild:scopeConfiguration.name`, `codebuild:scopeConfiguration.scope` |
| `codebuild:DeleteBuildBatch` | Grants permission to delete a build batch | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteFleet` | Grants permission to delete a compute fleet | Write | fleet\* | not listed |
| `codebuild:DeleteProject` | Grants permission to delete a build project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteReport` | Grants permission to delete a report | Write | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteReportGroup` | Grants permission to delete a report group | Write | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteResourcePolicy` | Grants permission to delete a resource policy for the associated project or report group | Permissions management, Write | project, report-group | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteSourceCredentials` | Grants permission to delete a set of GitHub, GitHub Enterprise, or Bitbucket source credentials | Write | not listed | not listed |
| `codebuild:DeleteWebhook` | Grants permission to delete webhook. For an existing AWS CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, stops AWS CodeBuild from rebuilding the source code every time a code change is pushed to the repository | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DescribeCodeCoverages` | Grants permission to return an array of CodeCoverage objects | Read | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DescribeTestCases` | Grants permission to return an array of TestCase objects | Read | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:GetReportGroupTrend` | Grants permission to analyze and accumulate test report values for the test reports in the specified report group | Read | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:GetResourcePolicy` | Grants permission to return a resource policy for the specified project or report group | Read | project, report-group | `aws:ResourceTag/${TagKey}` |
| `codebuild:ImportSourceCredentials` | Grants permission to import the source repository credentials for an AWS CodeBuild project that has its source code stored in a GitHub, GitHub Enterprise, or Bitbucket repository | Write | not listed | `codebuild:authType`, `codebuild:serverType`, `codebuild:shouldOverwrite`, `codebuild:token`, `codebuild:username` |
| `codebuild:InvalidateProjectCache` | Grants permission to reset the cache for a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:ListBuildBatches` | Grants permission to get a list of build batch IDs, with each build batch ID representing a single build batch | List | not listed | not listed |
| `codebuild:ListBuildBatchesForProject` | Grants permission to get a list of build batch IDs for the specified build project, with each build batch ID representing a single build batch | List | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:ListBuilds` | Grants permission to get a list of build IDs, with each build ID representing a single build | List | not listed | not listed |
| `codebuild:ListBuildsForProject` | Grants permission to get a list of build IDs for the specified build project, with each build ID representing a single build | List | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:ListCommandExecutionsForSandbox` | Grants permission to get a list of command execution IDs for the specified sandbox, with each command execution ID representing a single command execution | List | sandbox\* | not listed |
| `codebuild:ListCuratedEnvironmentImages` | Grants permission to get information about Docker images that are managed by AWS CodeBuild | List | not listed | not listed |
| `codebuild:ListFleets` | Grants permission to get a list of compute fleet ARNs, with each compute fleet ARN representing a single fleet | List | not listed | not listed |
| `codebuild:ListProjects` | Grants permission to get a list of build project names, with each build project name representing a single build project | List | not listed | not listed |
| `codebuild:ListReportGroups` | Grants permission to return a list of report group ARNs. Each report group ARN represents one report group | List | not listed | not listed |
| `codebuild:ListReports` | Grants permission to return a list of report ARNs. Each report ARN representing one report | List | not listed | not listed |
| `codebuild:ListReportsForReportGroup` | Grants permission to return a list of report ARNs that belong to the specified report group. Each report ARN represents one report | List | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:ListSandboxes` | Grants permission to get a list of sandbox IDs, with each sandbox ID representing a single sandbox | List | not listed | not listed |
| `codebuild:ListSandboxesForProject` | Grants permission to get a list of sandbox IDs for the specified sandbox project, with each sandbox ID representing a single sandbox | List | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:ListSharedProjects` | Grants permission to return a list of project ARNs that have been shared with the requester. Each project ARN represents one project | List | not listed | not listed |
| `codebuild:ListSharedReportGroups` | Grants permission to return a list of report group ARNs that have been shared with the requester. Each report group ARN represents one report group | List | not listed | not listed |
| `codebuild:ListSourceCredentials` | Grants permission to return a list of SourceCredentialsInfo objects | List | not listed | not listed |
| `codebuild:PutResourcePolicy` | Grants permission to create a resource policy for the associated project or report group | Permissions management, Write | project, report-group | `aws:ResourceTag/${TagKey}` |
| `codebuild:RetryBuild` | Grants permission to retry a build | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:RetryBuildBatch` | Grants permission to retry a build batch | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:StartBuild` | Grants permission to start running a build | Write | project\* | `aws:ResourceTag/${TagKey}`, `codebuild:artifacts`, `codebuild:artifacts.bucketOwnerAccess`, `codebuild:artifacts.encryptionDisabled`, `codebuild:artifacts.location`, `codebuild:autoRetryLimit`, `codebuild:cache`, `codebuild:cache.location`, `codebuild:cache.modes`, `codebuild:cache.type`, `codebuild:encryptionKey`, `codebuild:environment`, `codebuild:environment.certificate`, `codebuild:environment.computeType`, `codebuild:environment.environmentVariables`, `codebuild:environment.environmentVariables.name`, `codebuild:environment.environmentVariables.value`, `codebuild:environment.environmentVariables/${name}.value`, `codebuild:environment.fleet.fleetArn`, `codebuild:environment.image`, `codebuild:environment.imagePullCredentialsType`, `codebuild:environment.privilegedMode`, `codebuild:environment.registryCredential`, `codebuild:environment.registryCredential.credential`, `codebuild:environment.registryCredential.credentialProvider`, `codebuild:environment.type`, `codebuild:logsConfig`, `codebuild:logsConfig.s3Logs`, `codebuild:logsConfig.s3Logs.bucketOwnerAccess`, `codebuild:logsConfig.s3Logs.encryptionDisabled`, `codebuild:logsConfig.s3Logs.location`, `codebuild:logsConfig.s3Logs.status`, `codebuild:secondaryArtifacts`, `codebuild:secondaryArtifacts.artifactIdentifier`, `codebuild:secondaryArtifacts.bucketOwnerAccess`, `codebuild:secondaryArtifacts.encryptionDisabled`, `codebuild:secondaryArtifacts.location`, `codebuild:secondaryArtifacts/${artifactIdentifier}.bucketOwnerAccess`, `codebuild:secondaryArtifacts/${artifactIdentifier}.encryptionDisabled`, `codebuild:secondaryArtifacts/${artifactIdentifier}.location`, `codebuild:secondarySources`, `codebuild:secondarySources.auth.resource`, `codebuild:secondarySources.auth.type`, `codebuild:secondarySources.buildspec`, `codebuild:secondarySources.buildStatusConfig.context`, `codebuild:secondarySources.buildStatusConfig.targetUrl`, `codebuild:secondarySources.insecureSsl`, `codebuild:secondarySources.location`, `codebuild:secondarySources.sourceIdentifier`, `codebuild:secondarySources/${sourceIdentifier}.auth.resource`, `codebuild:secondarySources/${sourceIdentifier}.auth.type`, `codebuild:secondarySources/${sourceIdentifier}.buildspec`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.context`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.targetUrl`, `codebuild:secondarySources/${sourceIdentifier}.insecureSsl`, `codebuild:secondarySources/${sourceIdentifier}.location`, `codebuild:serviceRole`, `codebuild:source`, `codebuild:source.auth.resource`, `codebuild:source.auth.type`, `codebuild:source.buildspec`, `codebuild:source.buildStatusConfig.context`, `codebuild:source.buildStatusConfig.targetUrl`, `codebuild:source.insecureSsl`, `codebuild:source.location` |
| `codebuild:StartBuildBatch` | Grants permission to start running a build batch | Write | project\* | `aws:ResourceTag/${TagKey}`, `codebuild:artifacts`, `codebuild:artifacts.bucketOwnerAccess`, `codebuild:artifacts.encryptionDisabled`, `codebuild:artifacts.location`, `codebuild:buildBatchConfig`, `codebuild:buildBatchConfig.restrictions.computeTypesAllowed`, `codebuild:buildBatchConfig.restrictions.fleetsAllowed`, `codebuild:buildBatchConfig.serviceRole`, `codebuild:cache`, `codebuild:cache.location`, `codebuild:cache.modes`, `codebuild:cache.type`, `codebuild:encryptionKey`, `codebuild:environment`, `codebuild:environment.certificate`, `codebuild:environment.computeType`, `codebuild:environment.environmentVariables`, `codebuild:environment.environmentVariables.name`, `codebuild:environment.environmentVariables.value`, `codebuild:environment.environmentVariables/${name}.value`, `codebuild:environment.image`, `codebuild:environment.imagePullCredentialsType`, `codebuild:environment.privilegedMode`, `codebuild:environment.registryCredential`, `codebuild:environment.registryCredential.credential`, `codebuild:environment.registryCredential.credentialProvider`, `codebuild:environment.type`, `codebuild:logsConfig`, `codebuild:logsConfig.s3Logs`, `codebuild:logsConfig.s3Logs.bucketOwnerAccess`, `codebuild:logsConfig.s3Logs.encryptionDisabled`, `codebuild:logsConfig.s3Logs.location`, `codebuild:logsConfig.s3Logs.status`, `codebuild:secondaryArtifacts`, `codebuild:secondaryArtifacts.artifactIdentifier`, `codebuild:secondaryArtifacts.bucketOwnerAccess`, `codebuild:secondaryArtifacts.encryptionDisabled`, `codebuild:secondaryArtifacts.location`, `codebuild:secondaryArtifacts/${artifactIdentifier}.bucketOwnerAccess`, `codebuild:secondaryArtifacts/${artifactIdentifier}.encryptionDisabled`, `codebuild:secondaryArtifacts/${artifactIdentifier}.location`, `codebuild:secondarySources`, `codebuild:secondarySources.auth.resource`, `codebuild:secondarySources.auth.type`, `codebuild:secondarySources.buildspec`, `codebuild:secondarySources.buildStatusConfig.context`, `codebuild:secondarySources.buildStatusConfig.targetUrl`, `codebuild:secondarySources.insecureSsl`, `codebuild:secondarySources.location`, `codebuild:secondarySources.sourceIdentifier`, `codebuild:secondarySources/${sourceIdentifier}.auth.resource`, `codebuild:secondarySources/${sourceIdentifier}.auth.type`, `codebuild:secondarySources/${sourceIdentifier}.buildspec`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.context`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.targetUrl`, `codebuild:secondarySources/${sourceIdentifier}.insecureSsl`, `codebuild:secondarySources/${sourceIdentifier}.location`, `codebuild:serviceRole`, `codebuild:source`, `codebuild:source.auth.resource`, `codebuild:source.auth.type`, `codebuild:source.buildspec`, `codebuild:source.insecureSsl`, `codebuild:source.location` |
| `codebuild:StartCommandExecution` | Grants permission to start running a command execution | Write | sandbox\* | not listed |
| `codebuild:StartSandbox` | Grants permission to start running a sandbox | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:StartSandboxConnection` | Grants permission to establish a connection to the sandbox | Write | sandbox\* | not listed |
| `codebuild:StopBuild` | Grants permission to attempt to stop running a build | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:StopBuildBatch` | Grants permission to attempt to stop running a build batch | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:StopSandbox` | Grants permission to attempt to stop running a sandbox | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:UpdateFleet` | Grants permission to change the settings of an existing compute fleet | Write | fleet\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codebuild:computeConfiguration`, `codebuild:computeConfiguration.disk`, `codebuild:computeConfiguration.instanceType`, `codebuild:computeConfiguration.machineType`, `codebuild:computeConfiguration.memory`, `codebuild:computeConfiguration.vCpu`, `codebuild:computeType`, `codebuild:environmentType`, `codebuild:fleetServiceRole`, `codebuild:imageId`, `codebuild:vpcConfig`, `codebuild:vpcConfig.securityGroupIds`, `codebuild:vpcConfig.subnets`, `codebuild:vpcConfig.vpcId` |
| `codebuild:UpdateProject` | Grants permission to change the settings of an existing build project | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codebuild:artifacts`, `codebuild:artifacts.bucketOwnerAccess`, `codebuild:artifacts.encryptionDisabled`, `codebuild:artifacts.location`, `codebuild:autoRetryLimit`, `codebuild:buildBatchConfig`, `codebuild:buildBatchConfig.restrictions.computeTypesAllowed`, `codebuild:buildBatchConfig.restrictions.fleetsAllowed`, `codebuild:buildBatchConfig.serviceRole`, `codebuild:cache`, `codebuild:cache.location`, `codebuild:cache.modes`, `codebuild:cache.type`, `codebuild:concurrentBuildLimit`, `codebuild:encryptionKey`, `codebuild:environment`, `codebuild:environment.certificate`, `codebuild:environment.computeConfiguration`, `codebuild:environment.computeConfiguration.disk`, `codebuild:environment.computeConfiguration.instanceType`, `codebuild:environment.computeConfiguration.machineType`, `codebuild:environment.computeConfiguration.memory`, `codebuild:environment.computeConfiguration.vCpu`, `codebuild:environment.computeType`, `codebuild:environment.environmentVariables`, `codebuild:environment.environmentVariables.name`, `codebuild:environment.environmentVariables.value`, `codebuild:environment.environmentVariables/${name}.value`, `codebuild:environment.fleet.fleetArn`, `codebuild:environment.image`, `codebuild:environment.imagePullCredentialsType`, `codebuild:environment.privilegedMode`, `codebuild:environment.registryCredential`, `codebuild:environment.registryCredential.credential`, `codebuild:environment.registryCredential.credentialProvider`, `codebuild:environment.type`, `codebuild:fileSystemLocations.identifier`, `codebuild:fileSystemLocations.location`, `codebuild:fileSystemLocations.type`, `codebuild:fileSystemLocations/${identifier}.location`, `codebuild:fileSystemLocations/${identifier}.type`, `codebuild:logsConfig`, `codebuild:logsConfig.s3Logs`, `codebuild:logsConfig.s3Logs.bucketOwnerAccess`, `codebuild:logsConfig.s3Logs.encryptionDisabled`, `codebuild:logsConfig.s3Logs.location`, `codebuild:logsConfig.s3Logs.status`, `codebuild:secondaryArtifacts`, `codebuild:secondaryArtifacts.artifactIdentifier`, `codebuild:secondaryArtifacts.bucketOwnerAccess`, `codebuild:secondaryArtifacts.encryptionDisabled`, `codebuild:secondaryArtifacts.location`, `codebuild:secondaryArtifacts/${artifactIdentifier}.bucketOwnerAccess`, `codebuild:secondaryArtifacts/${artifactIdentifier}.encryptionDisabled`, `codebuild:secondaryArtifacts/${artifactIdentifier}.location`, `codebuild:secondarySources`, `codebuild:secondarySources.auth.resource`, `codebuild:secondarySources.auth.type`, `codebuild:secondarySources.buildspec`, `codebuild:secondarySources.buildStatusConfig.context`, `codebuild:secondarySources.buildStatusConfig.targetUrl`, `codebuild:secondarySources.insecureSsl`, `codebuild:secondarySources.location`, `codebuild:secondarySources.sourceIdentifier`, `codebuild:secondarySources/${sourceIdentifier}.auth.resource`, `codebuild:secondarySources/${sourceIdentifier}.auth.type`, `codebuild:secondarySources/${sourceIdentifier}.buildspec`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.context`, `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.targetUrl`, `codebuild:secondarySources/${sourceIdentifier}.insecureSsl`, `codebuild:secondarySources/${sourceIdentifier}.location`, `codebuild:serviceRole`, `codebuild:source`, `codebuild:source.auth.resource`, `codebuild:source.auth.type`, `codebuild:source.buildspec`, `codebuild:source.buildStatusConfig.context`, `codebuild:source.buildStatusConfig.targetUrl`, `codebuild:source.insecureSsl`, `codebuild:source.location`, `codebuild:vpcConfig`, `codebuild:vpcConfig.securityGroupIds`, `codebuild:vpcConfig.subnets`, `codebuild:vpcConfig.vpcId` |
| `codebuild:UpdateProjectVisibility` | Grants permission to change the public visibility of a project and its builds | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codebuild:projectVisibility` |
| `codebuild:UpdateReportGroup` | Grants permission to change the settings of an existing report group | Write | report-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `codebuild:exportConfig.s3Destination.bucket`, `codebuild:exportConfig.s3Destination.bucketOwner`, `codebuild:exportConfig.s3Destination.encryptionDisabled`, `codebuild:exportConfig.s3Destination.encryptionKey`, `codebuild:exportConfig.s3Destination.path` |
| `codebuild:UpdateWebhook` | Grants permission to update the webhook associated with an AWS CodeBuild build project | Write | project\* | `aws:ResourceTag/${TagKey}`, `codebuild:buildType`, `codebuild:manualCreation`, `codebuild:scopeConfiguration.domain`, `codebuild:scopeConfiguration.name`, `codebuild:scopeConfiguration.scope` |
| `codebuild:BatchPutCodeCoverages` | Grants permission to add or update information about a report | Write | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:BatchPutTestCases` | Grants permission to add or update information about a report | Write | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:CreateReport` | Grants permission to create a report. A report is created when tests specified in the buildspec file for a report groups run during the build of a project | Write | report-group\* | `aws:ResourceTag/${TagKey}` |
| `codebuild:DeleteOAuthToken` | Grants permission to delete an OAuth token from a connected third-party OAuth provider. Only used in the AWS CodeBuild console | Write | not listed | not listed |
| `codebuild:ListConnectedOAuthAccounts` | Grants permission to list connected third-party OAuth providers. Only used in the AWS CodeBuild console | List | not listed | not listed |
| `codebuild:ListRepositories` | Grants permission to list source code repositories from a connected third-party OAuth provider. Only used in the AWS CodeBuild console | List | not listed | not listed |
| `codebuild:PersistOAuthToken` | Grants permission to save an OAuth token from a connected third-party OAuth provider. Only used in the AWS CodeBuild console | Write | not listed | not listed |
| `codebuild:UpdateReport` | Grants permission to update information about a report | Write | report-group\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `build` | `arn:${Partition}:codebuild:${Region}:${Account}:build/${BuildId}` | not listed |
| `build-batch` | `arn:${Partition}:codebuild:${Region}:${Account}:build-batch/${BuildBatchId}` | not listed |
| `fleet` | `arn:${Partition}:codebuild:${Region}:${Account}:fleet/${FleetName}:${FleetId}` | not listed |
| `project` | `arn:${Partition}:codebuild:${Region}:${Account}:project/${ProjectName}` | `aws:ResourceTag/${TagKey}` |
| `report` | `arn:${Partition}:codebuild:${Region}:${Account}:report/${ReportGroupName}:${ReportId}` | not listed |
| `report-group` | `arn:${Partition}:codebuild:${Region}:${Account}:report-group/${ReportGroupName}` | `aws:ResourceTag/${TagKey}` |
| `sandbox` | `arn:${Partition}:codebuild:${Region}:${Account}:sandbox/${SandboxId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of tag keys in the request | ArrayOfString |
| `codebuild:artifacts` | Filters access by the API corresponding argument value | Bool |
| `codebuild:artifacts.bucketOwnerAccess` | Filters access by the API corresponding argument value | String |
| `codebuild:artifacts.encryptionDisabled` | Filters access by the API corresponding argument value | Bool |
| `codebuild:artifacts.location` | Filters access by the API corresponding argument value | String |
| `codebuild:authType` | Filters access by the API corresponding argument value | String |
| `codebuild:autoRetryLimit` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:buildArn` | Filters access by the ARN of the AWS CodeBuild build from which the request originated | ARN |
| `codebuild:buildBatchConfig` | Filters access by the API corresponding argument value | Bool |
| `codebuild:buildBatchConfig.restrictions.computeTypesAllowed` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:buildBatchConfig.restrictions.fleetsAllowed` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:buildBatchConfig.serviceRole` | Filters access by the API corresponding argument value | String |
| `codebuild:buildType` | Filters access by the API corresponding argument value | String |
| `codebuild:cache` | Filters access by the API corresponding argument value | Bool |
| `codebuild:cache.location` | Filters access by the API corresponding argument value | String |
| `codebuild:cache.modes` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:cache.type` | Filters access by the API corresponding argument value | String |
| `codebuild:computeConfiguration` | Filters access by the API corresponding argument value | Bool |
| `codebuild:computeConfiguration.disk` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:computeConfiguration.instanceType` | Filters access by the API corresponding argument value | String |
| `codebuild:computeConfiguration.machineType` | Filters access by the API corresponding argument value | String |
| `codebuild:computeConfiguration.memory` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:computeConfiguration.vCpu` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:computeType` | Filters access by the API corresponding argument value | String |
| `codebuild:concurrentBuildLimit` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:encryptionKey` | Filters access by the API corresponding argument value | String |
| `codebuild:environment` | Filters access by the API corresponding argument value | Bool |
| `codebuild:environment.certificate` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.computeConfiguration` | Filters access by the API corresponding argument value | Bool |
| `codebuild:environment.computeConfiguration.disk` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:environment.computeConfiguration.instanceType` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.computeConfiguration.machineType` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.computeConfiguration.memory` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:environment.computeConfiguration.vCpu` | Filters access by the API corresponding argument value | Numeric |
| `codebuild:environment.computeType` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.environmentVariables` | Filters access by the API corresponding argument value | Bool |
| `codebuild:environment.environmentVariables.name` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:environment.environmentVariables.value` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:environment.environmentVariables/${name}.value` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.fleet.fleetArn` | Filters access by the API corresponding argument value | ARN |
| `codebuild:environment.image` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.imagePullCredentialsType` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.privilegedMode` | Filters access by the API corresponding argument value | Bool |
| `codebuild:environment.registryCredential` | Filters access by the API corresponding argument value | Bool |
| `codebuild:environment.registryCredential.credential` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.registryCredential.credentialProvider` | Filters access by the API corresponding argument value | String |
| `codebuild:environment.type` | Filters access by the API corresponding argument value | String |
| `codebuild:environmentType` | Filters access by the API corresponding argument value | String |
| `codebuild:exportConfig.s3Destination.bucket` | Filters access by the API corresponding argument value | String |
| `codebuild:exportConfig.s3Destination.bucketOwner` | Filters access by the API corresponding argument value | String |
| `codebuild:exportConfig.s3Destination.encryptionDisabled` | Filters access by the API corresponding argument value | Bool |
| `codebuild:exportConfig.s3Destination.encryptionKey` | Filters access by the API corresponding argument value | String |
| `codebuild:exportConfig.s3Destination.path` | Filters access by the API corresponding argument value | String |
| `codebuild:fileSystemLocations.identifier` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:fileSystemLocations.location` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:fileSystemLocations.type` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:fileSystemLocations/${identifier}.location` | Filters access by the API corresponding argument value | String |
| `codebuild:fileSystemLocations/${identifier}.type` | Filters access by the API corresponding argument value | String |
| `codebuild:fleetServiceRole` | Filters access by the API corresponding argument value | String |
| `codebuild:imageId` | Filters access by the API corresponding argument value | String |
| `codebuild:logsConfig` | Filters access by the API corresponding argument value | Bool |
| `codebuild:logsConfig.s3Logs` | Filters access by the API corresponding argument value | Bool |
| `codebuild:logsConfig.s3Logs.bucketOwnerAccess` | Filters access by the API corresponding argument value | String |
| `codebuild:logsConfig.s3Logs.encryptionDisabled` | Filters access by the API corresponding argument value | Bool |
| `codebuild:logsConfig.s3Logs.location` | Filters access by the API corresponding argument value | String |
| `codebuild:logsConfig.s3Logs.status` | Filters access by the API corresponding argument value | String |
| `codebuild:manualCreation` | Filters access by the API corresponding argument value | Bool |
| `codebuild:projectArn` | Filters access by the ARN of the AWS CodeBuild project from which the request originated | ARN |
| `codebuild:projectVisibility` | Filters access by the API corresponding argument value | String |
| `codebuild:scopeConfiguration.domain` | Filters access by the API corresponding argument value | String |
| `codebuild:scopeConfiguration.name` | Filters access by the API corresponding argument value | String |
| `codebuild:scopeConfiguration.scope` | Filters access by the API corresponding argument value | String |
| `codebuild:secondaryArtifacts` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondaryArtifacts.artifactIdentifier` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondaryArtifacts.bucketOwnerAccess` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondaryArtifacts.encryptionDisabled` | Filters access by the API corresponding argument value | ArrayOfBool |
| `codebuild:secondaryArtifacts.location` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondaryArtifacts/${artifactIdentifier}.bucketOwnerAccess` | Filters access by the API corresponding argument value | String |
| `codebuild:secondaryArtifacts/${artifactIdentifier}.encryptionDisabled` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondaryArtifacts/${artifactIdentifier}.location` | Filters access by the API corresponding argument value | String |
| `codebuild:secondarySources` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondarySources.auth.resource` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources.auth.type` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources.buildStatusConfig.context` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources.buildStatusConfig.targetUrl` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources.buildspec` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondarySources.insecureSsl` | Filters access by the API corresponding argument value | ArrayOfBool |
| `codebuild:secondarySources.location` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources.sourceIdentifier` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:secondarySources/${sourceIdentifier}.auth.resource` | Filters access by the API corresponding argument value | String |
| `codebuild:secondarySources/${sourceIdentifier}.auth.type` | Filters access by the API corresponding argument value | String |
| `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.context` | Filters access by the API corresponding argument value | String |
| `codebuild:secondarySources/${sourceIdentifier}.buildStatusConfig.targetUrl` | Filters access by the API corresponding argument value | String |
| `codebuild:secondarySources/${sourceIdentifier}.buildspec` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondarySources/${sourceIdentifier}.insecureSsl` | Filters access by the API corresponding argument value | Bool |
| `codebuild:secondarySources/${sourceIdentifier}.location` | Filters access by the API corresponding argument value | String |
| `codebuild:serverType` | Filters access by the API corresponding argument value | String |
| `codebuild:serviceRole` | Filters access by the API corresponding argument value | String |
| `codebuild:shouldOverwrite` | Filters access by the API corresponding argument value | Bool |
| `codebuild:source` | Filters access by the API corresponding argument value | Bool |
| `codebuild:source.auth.resource` | Filters access by the API corresponding argument value | String |
| `codebuild:source.auth.type` | Filters access by the API corresponding argument value | String |
| `codebuild:source.buildStatusConfig.context` | Filters access by the API corresponding argument value | String |
| `codebuild:source.buildStatusConfig.targetUrl` | Filters access by the API corresponding argument value | String |
| `codebuild:source.buildspec` | Filters access by the API corresponding argument value | Bool |
| `codebuild:source.insecureSsl` | Filters access by the API corresponding argument value | Bool |
| `codebuild:source.location` | Filters access by the API corresponding argument value | String |
| `codebuild:token` | Filters access by the API corresponding argument value | String |
| `codebuild:username` | Filters access by the API corresponding argument value | String |
| `codebuild:vpcConfig` | Filters access by the API corresponding argument value | Bool |
| `codebuild:vpcConfig.securityGroupIds` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:vpcConfig.subnets` | Filters access by the API corresponding argument value | ArrayOfString |
| `codebuild:vpcConfig.vpcId` | Filters access by the API corresponding argument value | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDeleteBuilds` | not listed | `codebuild:BatchDeleteBuilds` |
| `BatchGetBuildBatches` | not listed | `codebuild:BatchGetBuildBatches` |
| `BatchGetBuilds` | not listed | `codebuild:BatchGetBuilds` |
| `BatchGetCommandExecutions` | not listed | `codebuild:BatchGetCommandExecutions` |
| `BatchGetFleets` | not listed | `codebuild:BatchGetFleets` |
| `BatchGetProjects` | not listed | `codebuild:BatchGetProjects` |
| `BatchGetReportGroups` | not listed | `codebuild:BatchGetReportGroups` |
| `BatchGetReports` | not listed | `codebuild:BatchGetReports` |
| `BatchGetSandboxes` | not listed | `codebuild:BatchGetSandboxes` |
| `CreateFleet` | not listed | `codebuild:CreateFleet`, `iam:PassRole` |
| `CreateProject` | not listed | `codebuild:CreateProject`, `iam:PassRole`, `secretsmanager:DescribeSecret` |
| `CreateReportGroup` | not listed | `codebuild:CreateReportGroup` |
| `CreateWebhook` | not listed | `codebuild:CreateWebhook` |
| `DeleteBuildBatch` | not listed | `codebuild:DeleteBuildBatch` |
| `DeleteFleet` | not listed | `codebuild:DeleteFleet` |
| `DeleteProject` | not listed | `codebuild:DeleteProject` |
| `DeleteReport` | not listed | `codebuild:DeleteReport` |
| `DeleteReportGroup` | not listed | `codebuild:DeleteReportGroup` |
| `DeleteResourcePolicy` | not listed | `codebuild:DeleteResourcePolicy` |
| `DeleteSourceCredentials` | not listed | `codebuild:DeleteSourceCredentials` |
| `DeleteWebhook` | not listed | `codebuild:DeleteWebhook` |
| `DescribeCodeCoverages` | not listed | `codebuild:DescribeCodeCoverages` |
| `DescribeTestCases` | not listed | `codebuild:DescribeTestCases` |
| `GetReportGroupTrend` | not listed | `codebuild:GetReportGroupTrend` |
| `GetResourcePolicy` | not listed | `codebuild:GetResourcePolicy` |
| `ImportSourceCredentials` | not listed | `codebuild:ImportSourceCredentials` |
| `InvalidateProjectCache` | not listed | `codebuild:InvalidateProjectCache` |
| `ListBuildBatches` | not listed | `codebuild:ListBuildBatches` |
| `ListBuildBatchesForProject` | not listed | `codebuild:ListBuildBatchesForProject` |
| `ListBuilds` | not listed | `codebuild:ListBuilds` |
| `ListBuildsForProject` | not listed | `codebuild:ListBuildsForProject` |
| `ListCommandExecutionsForSandbox` | not listed | `codebuild:ListCommandExecutionsForSandbox` |
| `ListCuratedEnvironmentImages` | not listed | `codebuild:ListCuratedEnvironmentImages` |
| `ListFleets` | not listed | `codebuild:ListFleets` |
| `ListProjects` | not listed | `codebuild:ListProjects` |
| `ListReportGroups` | not listed | `codebuild:ListReportGroups` |
| `ListReports` | not listed | `codebuild:ListReports` |
| `ListReportsForReportGroup` | not listed | `codebuild:ListReportsForReportGroup` |
| `ListSandboxes` | not listed | `codebuild:ListSandboxes` |
| `ListSandboxesForProject` | not listed | `codebuild:ListSandboxesForProject` |
| `ListSharedProjects` | not listed | `codebuild:ListSharedProjects` |
| `ListSharedReportGroups` | not listed | `codebuild:ListSharedReportGroups` |
| `ListSourceCredentials` | not listed | `codebuild:ListSourceCredentials` |
| `PutResourcePolicy` | not listed | `codebuild:PutResourcePolicy` |
| `RetryBuild` | not listed | `codebuild:RetryBuild` |
| `RetryBuildBatch` | not listed | `codebuild:RetryBuildBatch` |
| `StartBuild` | not listed | `codebuild:StartBuild`, `iam:PassRole` |
| `StartBuildBatch` | not listed | `codebuild:StartBuildBatch`, `iam:PassRole` |
| `StartCommandExecution` | not listed | `codebuild:StartCommandExecution` |
| `StartSandbox` | not listed | `codebuild:StartSandbox` |
| `StartSandboxConnection` | not listed | `codebuild:StartSandboxConnection` |
| `StopBuild` | not listed | `codebuild:StopBuild` |
| `StopBuildBatch` | not listed | `codebuild:StopBuildBatch` |
| `StopSandbox` | not listed | `codebuild:StopSandbox` |
| `UpdateFleet` | not listed | `codebuild:UpdateFleet`, `iam:PassRole` |
| `UpdateProject` | not listed | `codebuild:UpdateProject`, `iam:PassRole`, `secretsmanager:DescribeSecret` |
| `UpdateProjectVisibility` | not listed | `codebuild:UpdateProjectVisibility`, `iam:PassRole` |
| `UpdateReportGroup` | not listed | `codebuild:UpdateReportGroup` |
| `UpdateWebhook` | not listed | `codebuild:UpdateWebhook` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
