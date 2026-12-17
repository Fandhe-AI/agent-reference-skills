---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplify/service/2017-07-25/amplify-2017-07-25.json
---

# AWS Amplify operations (amplify)

## Signature / Usage

Operations of `amplify` (sdkId `Amplify`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateApp`, built from the `smithy.api#http` trait; no values or body.

```http
POST /apps HTTP/1.1
```

## Options / Props

### `CreateApp`

- Creates a new Amplify app.
- HTTP: `POST /apps` (success 200)
- CLI: `aws amplify create-app`
- boto3: `create_app` (client `amplify`)
- IAM actions: `amplify:CreateApp`, `amplify:TagResource`, `iam:PassRole`

Request (`CreateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^(?s).+$` | The name of the Amplify app. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description of the Amplify app. |
| `repository` | string | body | no | length 0..1000; pattern `^(?s)` | The Git repository for the Amplify app. |
| `platform` | [Platform](shapes-1.md#platform) | body | no |  | The platform for the Amplify app. For a static app, set the platform type to `WEB`. For a dynamic server-side rendered (SSR) app, set the platform type to `WEB_COMPUTE`. For an app requiring Amplify Hosting's original SSR support only, set the platform type to `WEB_DYNAMIC`.<br>If you are deploying an SSG only app with Next.js version 14 or later, you must set the platform type to `WEB_COMPUTE` and set the artifacts `baseDirectory` to `.next` in the application's build settings. For an example of the build specification settings, see [Amplify build settings for a Next.js 14 SSG application](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-nextjs-app.html#build-setting-detection-ssg-14) in the Amplify Hosting User Guide. |
| `computeRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role to assign to an SSR app. The SSR Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |
| `iamServiceRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM service role for the Amplify app. |
| `oauthToken` | string | body | no | length 0..4096; pattern `^(?s)`; sensitive | The OAuth token for a third-party source control system for an Amplify app. The OAuth token is used to create a webhook and a read-only deploy key using SSH cloning. The OAuth token is not stored.<br>Use `oauthToken` for repository providers other than GitHub, such as Bitbucket or CodeCommit. To authorize access to GitHub as your repository provider, use `accessToken`.<br>You must specify either `oauthToken` or `accessToken` when you create a new app.<br>Existing Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you migrate these apps to use the GitHub App. For more information, see [Migrating an existing OAuth app to the Amplify GitHub App](https://docs.aws.amazon.com/amplify/latest/userguide/setting-up-GitHub-access.html#migrating-to-github-app-auth) in the Amplify User Guide . |
| `accessToken` | string | body | no | length 1..4096; pattern `^(?s).+$`; sensitive | The personal access token for a GitHub repository for an Amplify app. The personal access token is used to authorize access to a GitHub repository using the Amplify GitHub App. The token is not stored.<br>Use `accessToken` for GitHub repositories only. To authorize access to a repository provider such as Bitbucket or CodeCommit, use `oauthToken`.<br>You must specify either `accessToken` or `oauthToken` when you create a new app.<br>Existing Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you migrate these apps to use the GitHub App. For more information, see [Migrating an existing OAuth app to the Amplify GitHub App](https://docs.aws.amazon.com/amplify/latest/userguide/setting-up-GitHub-access.html#migrating-to-github-app-auth) in the Amplify User Guide . |
| `environmentVariables` | map<string, string> | body | no |  | The environment variables map for an Amplify app.<br>For a list of the environment variables that are accessible to Amplify by default, see [Amplify Environment variables](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-console-environment-variables.html) in the Amplify Hosting User Guide. |
| `enableBranchAutoBuild` | boolean | body | no |  | Enables the auto building of branches for an Amplify app. |
| `enableBranchAutoDeletion` | boolean | body | no |  | Automatically disconnects a branch in the Amplify console when you delete a branch from your Git repository. |
| `enableBasicAuth` | boolean | body | no |  | Enables basic authorization for an Amplify app. This will apply to all branches that are part of this app. |
| `basicAuthCredentials` | string | body | no | length 0..2000; pattern `^(?s)`; sensitive | The credentials for basic authorization for an Amplify app. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `customRules` | list<[CustomRule](shapes-1.md#customrule)> | body | no |  | The custom rewrite and redirect rules for an Amplify app. |
| `tags` | map<string, string> | body | no | length 0..50 | The tag for an Amplify app. |
| `buildSpec` | string | body | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) for an Amplify app. |
| `customHeaders` | string | body | no | length 0..25000; pattern `^(?s)` | The custom HTTP headers for an Amplify app. |
| `enableAutoBranchCreation` | boolean | body | no |  | Enables automated branch creation for an Amplify app. |
| `autoBranchCreationPatterns` | list<string> | body | no |  | The automated branch creation glob patterns for an Amplify app. |
| `autoBranchCreationConfig` | [AutoBranchCreationConfig](shapes-1.md#autobranchcreationconfig) | body | no |  | The automated branch creation configuration for an Amplify app. |
| `jobConfig` | [JobConfig](shapes-1.md#jobconfig) | body | no |  | Describes the configuration details that apply to the jobs for an Amplify app. |
| `cacheConfig` | [CacheConfig](shapes-1.md#cacheconfig) | body | no |  | The cache configuration for the Amplify app. |

Response (`CreateAppResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateBackendEnvironment`

- Creates a new backend environment for an Amplify app.<br>This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.
- HTTP: `POST /apps/{appId}/backendenvironments` (success 200)
- CLI: `aws amplify create-backend-environment`
- boto3: `create_backend_environment` (client `amplify`)
- IAM actions: `amplify:CreateBackendEnvironment`

Request (`CreateBackendEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `environmentName` | string | body | yes | length 1..255; pattern `^(?s).+$` | The name for the backend environment. |
| `stackName` | string | body | no | length 1..255; pattern `^(?s).+$` | The AWS CloudFormation stack name of a backend environment. |
| `deploymentArtifacts` | string | body | no | length 1..1000; pattern `^(?s).+$` | The name of deployment artifacts. |

Response (`CreateBackendEnvironmentResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `backendEnvironment` | [BackendEnvironment](shapes-1.md#backendenvironment) | body |  | Describes the backend environment for an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateBranch`

- Creates a new branch for an Amplify app.
- HTTP: `POST /apps/{appId}/branches` (success 200)
- CLI: `aws amplify create-branch`
- boto3: `create_branch` (client `amplify`)
- IAM actions: `amplify:CreateBranch`, `amplify:TagResource`, `iam:PassRole`

Request (`CreateBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | body | yes | length 1..255; pattern `^(?s).+$` | The name for the branch. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description for the branch. |
| `stage` | [Stage](shapes-1.md#stage) | body | no |  | Describes the current stage for the branch. |
| `framework` | string | body | no | length 0..255; pattern `^(?s)` | The framework for the branch. |
| `enableNotification` | boolean | body | no |  | Enables notifications for the branch. |
| `enableAutoBuild` | boolean | body | no |  | Enables auto building for the branch. |
| `enableSkewProtection` | boolean | body | no |  | Specifies whether the skew protection feature is enabled for the branch.<br>Deployment skew protection is available to Amplify applications to eliminate version skew issues between client and servers in web applications. When you apply skew protection to a branch, you can ensure that your clients always interact with the correct version of server-side assets, regardless of when a deployment occurs. For more information about skew protection, see [Skew protection for Amplify deployments](https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.html) in the Amplify User Guide. |
| `environmentVariables` | map<string, string> | body | no |  | The environment variables for the branch. |
| `basicAuthCredentials` | string | body | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for the branch. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `enableBasicAuth` | boolean | body | no |  | Enables basic authorization for the branch. |
| `enablePerformanceMode` | boolean | body | no |  | Enables performance mode for the branch.<br>Performance mode optimizes for faster hosting performance by keeping content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code changes can take up to 10 minutes to roll out. |
| `tags` | map<string, string> | body | no | length 0..50 | The tag for the branch. |
| `buildSpec` | string | body | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) for the branch. |
| `ttl` | string | body | no | length 0..32; pattern `^\d*$` | The content Time To Live (TTL) for the website in seconds. |
| `displayName` | string | body | no | length 0..255; pattern `^(?s)` | The display name for a branch. This is used as the default domain prefix. |
| `enablePullRequestPreview` | boolean | body | no |  | Enables pull request previews for this branch. |
| `pullRequestEnvironmentName` | string | body | no | length 0..20; pattern `^(?s)` | The Amplify environment name for the pull request. |
| `backendEnvironmentArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) for a backend environment that is part of a Gen 1 Amplify app.<br>This field is available to Amplify Gen 1 apps only where the backend is created using Amplify Studio or the Amplify command line interface (CLI). |
| `backend` | [Backend](shapes-1.md#backend) | body | no |  | The backend for a `Branch` of an Amplify app. Use for a backend created from an CloudFormation stack.<br>This field is available to Amplify Gen 2 apps only. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code. |
| `computeRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role to assign to a branch of an SSR app. The SSR Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |

Response (`CreateBranchResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `branch` | [Branch](shapes-1.md#branch) | body |  | Describes the branch for an Amplify app, which maps to a third-party repository branch. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDeployment`

- Creates a deployment for a manually deployed Amplify app. Manually deployed apps are not connected to a Git repository.<br>The maximum duration between the `CreateDeployment` call and the `StartDeployment` call cannot exceed 8 hours. If the duration exceeds 8 hours, the `StartDeployment` call and the associated `Job` will fail.
- HTTP: `POST /apps/{appId}/branches/{branchName}/deployments` (success 200)
- CLI: `aws amplify create-deployment`
- boto3: `create_deployment` (client `amplify`)
- IAM actions: `amplify:CreateDeployment`

Request (`CreateDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the job. |
| `fileMap` | map<string, string> | body | no |  | An optional file map that contains the file name as the key and the file content md5 hash as the value. If this argument is provided, the service will generate a unique upload URL per file. Otherwise, the service will only generate a single upload URL for the zipped files. |

Response (`CreateDeploymentResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body | length 0..255; pattern `^[0-9]+$` | The job ID for this deployment. will supply to start deployment api. |
| `fileUploadUrls` | map<string, string> | body |  | When the `fileMap` argument is provided in the request, `fileUploadUrls` will contain a map of file names to upload URLs. |
| `zipUploadUrl` | string | body | length 0..1000 | When the `fileMap` argument is not provided in the request, this `zipUploadUrl` is returned. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateDomainAssociation`

- Creates a new domain association for an Amplify app. This action associates a custom domain with the Amplify app
- HTTP: `POST /apps/{appId}/domains` (success 200)
- CLI: `aws amplify create-domain-association`
- boto3: `create_domain_association` (client `amplify`)
- IAM actions: `amplify:CreateDomainAssociation`, `iam:PassRole`

Request (`CreateDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `domainName` | string | body | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The domain name for the domain association. |
| `enableAutoSubDomain` | boolean | body | no |  | Enables the automated creation of subdomains for branches. |
| `subDomainSettings` | list<[SubDomainSetting](shapes-1.md#subdomainsetting)> | body | yes | length 0..500 | The setting for the subdomain. |
| `autoSubDomainCreationPatterns` | list<string> | body | no |  | Sets the branch patterns for automatic subdomain creation. |
| `autoSubDomainIAMRole` | string | body | no | length 0..1000; pattern `^$\|^arn:aws:iam::\d{12}:role.+$` | The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for automatically creating subdomains. |
| `certificateSettings` | [CertificateSettings](shapes-1.md#certificatesettings) | body | no |  | The type of SSL/TLS certificate to use for your custom domain. If you don't specify a certificate type, Amplify uses the default certificate that it provisions and manages for you. |

Response (`CreateDomainAssociationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainAssociation` | [DomainAssociation](shapes-1.md#domainassociation) | body |  | Describes the structure of a domain association, which associates a custom domain with an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `CreateWebhook`

- Creates a new webhook on an Amplify app.
- HTTP: `POST /apps/{appId}/webhooks` (success 200)
- CLI: `aws amplify create-webhook`
- boto3: `create_webhook` (client `amplify`)
- IAM actions: `amplify:CreateWebHook`

Request (`CreateWebhookRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | body | yes | length 1..255; pattern `^(?s).+$` | The name for a branch that is part of an Amplify app. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description for a webhook. |

Response (`CreateWebhookResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhook` | [Webhook](shapes-1.md#webhook) | body |  | Describes a webhook that connects repository events to an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteApp`

- Deletes an existing Amplify app specified by an app ID.
- HTTP: `DELETE /apps/{appId}` (success 200)
- CLI: `aws amplify delete-app`
- boto3: `delete_app` (client `amplify`)
- IAM actions: `amplify:DeleteApp`

Request (`DeleteAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |

Response (`DeleteAppResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteBackendEnvironment`

- Deletes a backend environment for an Amplify app.<br>This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.
- HTTP: `DELETE /apps/{appId}/backendenvironments/{environmentName}` (success 200)
- CLI: `aws amplify delete-backend-environment`
- boto3: `delete_backend_environment` (client `amplify`)
- IAM actions: `amplify:DeleteBackendEnvironment`

Request (`DeleteBackendEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID of an Amplify app. |
| `environmentName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of a backend environment of an Amplify app. |

Response (`DeleteBackendEnvironmentResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `backendEnvironment` | [BackendEnvironment](shapes-1.md#backendenvironment) | body |  | Describes the backend environment for an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteBranch`

- Deletes a branch for an Amplify app.
- HTTP: `DELETE /apps/{appId}/branches/{branchName}` (success 200)
- CLI: `aws amplify delete-branch`
- boto3: `delete_branch` (client `amplify`)
- IAM actions: `amplify:DeleteBranch`

Request (`DeleteBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch. |

Response (`DeleteBranchResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `branch` | [Branch](shapes-1.md#branch) | body |  | The branch for an Amplify app, which maps to a third-party repository branch. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteDomainAssociation`

- Deletes a domain association for an Amplify app.
- HTTP: `DELETE /apps/{appId}/domains/{domainName}` (success 200)
- CLI: `aws amplify delete-domain-association`
- boto3: `delete_domain_association` (client `amplify`)
- IAM actions: `amplify:DeleteDomainAssociation`

Request (`DeleteDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique id for an Amplify app. |
| `domainName` | string | uri | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The name of the domain. |

Response (`DeleteDomainAssociationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainAssociation` | [DomainAssociation](shapes-1.md#domainassociation) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteJob`

- Deletes a job for a branch of an Amplify app.
- HTTP: `DELETE /apps/{appId}/branches/{branchName}/jobs/{jobId}` (success 200)
- CLI: `aws amplify delete-job`
- boto3: `delete_job` (client `amplify`)
- IAM actions: `amplify:DeleteJob`

Request (`DeleteJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the job. |
| `jobId` | string | uri | yes | length 0..255; pattern `^[0-9]+$` | The unique ID for the job. |

Response (`DeleteJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummary` | [JobSummary](shapes-1.md#jobsummary) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `DeleteWebhook`

- Deletes a webhook.
- HTTP: `DELETE /webhooks/{webhookId}` (success 200)
- CLI: `aws amplify delete-webhook`
- boto3: `delete_webhook` (client `amplify`)
- IAM actions: `amplify:DeleteWebHook`

Request (`DeleteWebhookRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `webhookId` | string | uri | yes | length 0..255; pattern `^(?s)` | The unique ID for a webhook. |

Response (`DeleteWebhookResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhook` | [Webhook](shapes-1.md#webhook) | body |  | Describes a webhook that connects repository events to an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GenerateAccessLogs`

- Returns the website access logs for a specific time range using a presigned URL.
- HTTP: `POST /apps/{appId}/accesslogs` (success 200)
- CLI: `aws amplify generate-access-logs`
- boto3: `generate_access_logs` (client `amplify`)
- IAM actions: `amplify:GenerateAccessLogs`

Request (`GenerateAccessLogsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `startTime` | timestamp | body | no |  | The time at which the logs should start. The time range specified is inclusive of the start time. |
| `endTime` | timestamp | body | no |  | The time at which the logs should end. The time range specified is inclusive of the end time. |
| `domainName` | string | body | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The name of the domain. |
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |

Response (`GenerateAccessLogsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `logUrl` | string | body | length 0..1000 | The pre-signed URL for the requested access logs. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetApp`

- Returns an existing Amplify app specified by an app ID.
- HTTP: `GET /apps/{appId}` (success 200)
- CLI: `aws amplify get-app`
- boto3: `get_app` (client `amplify`)
- IAM actions: `amplify:GetApp`

Request (`GetAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |

Response (`GetAppResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetArtifactUrl`

- Returns the artifact info that corresponds to an artifact id.
- HTTP: `GET /artifacts/{artifactId}` (success 200)
- CLI: `aws amplify get-artifact-url`
- boto3: `get_artifact_url` (client `amplify`)
- IAM actions: `amplify:GetArtifactUrl`

Request (`GetArtifactUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `artifactId` | string | uri | yes | length 0..255; pattern `^(?s)` | The unique ID for an artifact. |

Response (`GetArtifactUrlResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifactId` | string | body | length 0..255; pattern `^(?s)` | The unique ID for an artifact. |
| `artifactUrl` | string | body | length 0..1000 | The presigned URL for the artifact. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetBackendEnvironment`

- Returns a backend environment for an Amplify app.<br>This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.
- HTTP: `GET /apps/{appId}/backendenvironments/{environmentName}` (success 200)
- CLI: `aws amplify get-backend-environment`
- boto3: `get_backend_environment` (client `amplify`)
- IAM actions: `amplify:GetBackendEnvironment`

Request (`GetBackendEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique id for an Amplify app. |
| `environmentName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name for the backend environment. |

Response (`GetBackendEnvironmentResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `backendEnvironment` | [BackendEnvironment](shapes-1.md#backendenvironment) | body |  | Describes the backend environment for an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetBranch`

- Returns a branch for an Amplify app.
- HTTP: `GET /apps/{appId}/branches/{branchName}` (success 200)
- CLI: `aws amplify get-branch`
- boto3: `get_branch` (client `amplify`)
- IAM actions: `amplify:GetBranch`

Request (`GetBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch. |

Response (`GetBranchResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `branch` | [Branch](shapes-1.md#branch) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetDomainAssociation`

- Returns the domain information for an Amplify app.
- HTTP: `GET /apps/{appId}/domains/{domainName}` (success 200)
- CLI: `aws amplify get-domain-association`
- boto3: `get_domain_association` (client `amplify`)
- IAM actions: `amplify:GetDomainAssociation`

Request (`GetDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique id for an Amplify app. |
| `domainName` | string | uri | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The name of the domain. |

Response (`GetDomainAssociationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainAssociation` | [DomainAssociation](shapes-1.md#domainassociation) | body |  | Describes the structure of a domain association, which associates a custom domain with an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetJob`

- Returns a job for a branch of an Amplify app.
- HTTP: `GET /apps/{appId}/branches/{branchName}/jobs/{jobId}` (success 200)
- CLI: `aws amplify get-job`
- boto3: `get_job` (client `amplify`)
- IAM actions: `amplify:GetJob`

Request (`GetJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the job. |
| `jobId` | string | uri | yes | length 0..255; pattern `^[0-9]+$` | The unique ID for the job. |

Response (`GetJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetWebhook`

- Returns the webhook information that corresponds to a specified webhook ID.
- HTTP: `GET /webhooks/{webhookId}` (success 200)
- CLI: `aws amplify get-webhook`
- boto3: `get_webhook` (client `amplify`)
- IAM actions: `amplify:GetWebHook`

Request (`GetWebhookRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `webhookId` | string | uri | yes | length 0..255; pattern `^(?s)` | The unique ID for a webhook. |

Response (`GetWebhookResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhook` | [Webhook](shapes-1.md#webhook) | body |  | Describes the structure of a webhook. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListApps`

- Returns a list of the existing Amplify apps.
- HTTP: `GET /apps` (success 200)
- CLI: `aws amplify list-apps`
- boto3: `list_apps` (client `amplify`)
- IAM actions: `amplify:ListApps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `apps`, pageSize `maxResults`

Request (`ListAppsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. If non-null, the pagination token is returned in a result. Pass its value in another request to retrieve more entries. |
| `maxResults` | integer | query `maxResults` | no | range 0..100; model default `0` | The maximum number of records to list in a single response. |

Response (`ListAppsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apps` | list<[App](shapes-1.md#app)> | body |  | A list of Amplify apps. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing apps from start. If non-null, the pagination token is returned in a result. Pass its value in here to list more projects. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListArtifacts`

- Returns a list of end-to-end testing artifacts for a specified app, branch, and job.<br>To return the build artifacts, use the [GetJob](https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetJob.html) API.<br>For more information about Amplify testing support, see [Setting up end-to-end Cypress tests for your Amplify application](https://docs.aws.amazon.com/amplify/latest/userguide/running-tests.html) in the Amplify Hosting User Guide.
- HTTP: `GET /apps/{appId}/branches/{branchName}/jobs/{jobId}/artifacts` (success 200)
- CLI: `aws amplify list-artifacts`
- boto3: `list_artifacts` (client `amplify`)
- IAM actions: `amplify:ListArtifacts`

Request (`ListArtifactsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of a branch that is part of an Amplify app. |
| `jobId` | string | uri | yes | length 0..255; pattern `^[0-9]+$` | The unique ID for a job. |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing artifacts from start. If a non-null pagination token is returned in a result, pass its value in here to list more artifacts. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListArtifactsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `artifacts` | list<[Artifact](shapes-1.md#artifact)> | body |  | A list of artifacts. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListBackendEnvironments`

- Lists the backend environments for an Amplify app.<br>This API is available only to Amplify Gen 1 applications where the backend is created using Amplify Studio or the Amplify command line interface (CLI). This API isn’t available to Amplify Gen 2 applications. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.
- HTTP: `GET /apps/{appId}/backendenvironments` (success 200)
- CLI: `aws amplify list-backend-environments`
- boto3: `list_backend_environments` (client `amplify`)
- IAM actions: `amplify:ListBackendEnvironments`

Request (`ListBackendEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `environmentName` | string | query `environmentName` | no | length 1..255; pattern `^(?s).+$` | The name of the backend environment |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing backend environments from the start. If a non-null pagination token is returned in a result, pass its value in here to list more backend environments. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListBackendEnvironmentsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `backendEnvironments` | list<[BackendEnvironment](shapes-1.md#backendenvironment)> | body |  | The list of backend environments for an Amplify app. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListBranches`

- Lists the branches of an Amplify app.
- HTTP: `GET /apps/{appId}/branches` (success 200)
- CLI: `aws amplify list-branches`
- boto3: `list_branches` (client `amplify`)
- IAM actions: `amplify:ListBranches`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `branches`, pageSize `maxResults`

Request (`ListBranchesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing branches from the start. If a non-null pagination token is returned in a result, pass its value in here to list more branches. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListBranchesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `branches` | list<[Branch](shapes-1.md#branch)> | body | length 0..255 | A list of branches for an Amplify app. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListDomainAssociations`

- Returns the domain associations for an Amplify app.
- HTTP: `GET /apps/{appId}/domains` (success 200)
- CLI: `aws amplify list-domain-associations`
- boto3: `list_domain_associations` (client `amplify`)
- IAM actions: `amplify:ListDomainAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `domainAssociations`, pageSize `maxResults`

Request (`ListDomainAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing apps from the start. If non-null, a pagination token is returned in a result. Pass its value in here to list more projects. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListDomainAssociationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainAssociations` | list<[DomainAssociation](shapes-1.md#domainassociation)> | body | length 0..255 | A list of domain associations. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If non-null, a pagination token is returned in a result. Pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListJobs`

- Lists the jobs for a branch of an Amplify app.
- HTTP: `GET /apps/{appId}/branches/{branchName}/jobs` (success 200)
- CLI: `aws amplify list-jobs`
- boto3: `list_jobs` (client `amplify`)
- IAM actions: `amplify:ListJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobSummaries`, pageSize `maxResults`

Request (`ListJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the request. |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing steps from the start. If a non-null pagination token is returned in a result, pass its value in here to list more steps. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListJobsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummaries` | list<[JobSummary](shapes-1.md#jobsummary)> | body |  | The result structure for the list job result request. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If non-null the pagination token is returned in a result. Pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListTagsForResource`

- Returns a list of tags for a specified Amazon Resource Name (ARN).
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws amplify list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `amplify`)
- IAM actions: `amplify:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws:amplify:` | The Amazon Resource Name (ARN) to use to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | A list of tags for the specified The Amazon Resource Name (ARN). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListWebhooks`

- Returns a list of webhooks for an Amplify app.
- HTTP: `GET /apps/{appId}/webhooks` (success 200)
- CLI: `aws amplify list-webhooks`
- boto3: `list_webhooks` (client `amplify`)
- IAM actions: `amplify:ListWebHooks`

Request (`ListWebhooksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `nextToken` | string | query `nextToken` | no | length 0..2000; pattern `^(?s)` | A pagination token. Set to null to start listing webhooks from the start. If non-null,the pagination token is returned in a result. Pass its value in here to list more webhooks. |
| `maxResults` | integer | query `maxResults` | no | range 0..50; model default `0` | The maximum number of records to list in a single response. |

Response (`ListWebhooksResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhooks` | list<[Webhook](shapes-1.md#webhook)> | body |  | A list of webhooks. |
| `nextToken` | string | body | length 0..2000; pattern `^(?s)` | A pagination token. If non-null, the pagination token is returned in a result. Pass its value in another request to retrieve more entries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StartDeployment`

- Starts a deployment for a manually deployed app. Manually deployed apps are not connected to a Git repository.<br>The maximum duration between the `CreateDeployment` call and the `StartDeployment` call cannot exceed 8 hours. If the duration exceeds 8 hours, the `StartDeployment` call and the associated `Job` will fail.
- HTTP: `POST /apps/{appId}/branches/{branchName}/deployments/start` (success 200)
- CLI: `aws amplify start-deployment`
- boto3: `start_deployment` (client `amplify`)
- IAM actions: `amplify:StartDeployment`

Request (`StartDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the deployment job. |
| `jobId` | string | body | no | length 0..255; pattern `^[0-9]+$` | The job ID for this deployment that is generated by the `CreateDeployment` request. |
| `sourceUrl` | string | body | no | length 0..3000; pattern `^(s3\|https\|http)://` | The source URL for the deployment that is used when calling `StartDeployment` without `CreateDeployment`. The source URL can be either an HTTP GET URL that is publicly accessible and downloads a single .zip file, or an Amazon S3 bucket and prefix. |
| `sourceUrlType` | [SourceUrlType](shapes-1.md#sourceurltype) | body | no |  | The type of source specified by the `sourceURL`. If the value is `ZIP`, the source is a .zip file. If the value is `BUCKET_PREFIX`, the source is an Amazon S3 bucket and prefix. If no value is specified, the default is `ZIP`. |

Response (`StartDeploymentResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummary` | [JobSummary](shapes-1.md#jobsummary) | body |  | The summary for the job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StartJob`

- Starts a new job for a branch of an Amplify app.
- HTTP: `POST /apps/{appId}/branches/{branchName}/jobs` (success 200)
- CLI: `aws amplify start-job`
- boto3: `start_job` (client `amplify`)
- IAM actions: `amplify:StartJob`

Request (`StartJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the job. |
| `jobId` | string | body | no | length 0..255; pattern `^[0-9]+$` | The unique ID for an existing job. This is required if the value of `jobType` is `RETRY`. |
| `jobType` | [JobType](shapes-1.md#jobtype) | body | yes | length 0..10 | Describes the type for the job. The job type `RELEASE` starts a new job with the latest change from the specified branch. This value is available only for apps that are connected to a repository.<br>The job type `RETRY` retries an existing job. If the job type value is `RETRY`, the `jobId` is also required. |
| `jobReason` | string | body | no | length 0..255; pattern `^(?s)` | A descriptive reason for starting the job. |
| `commitId` | string | body | no | length 0..255; pattern `^(?s)` | The commit ID from a third-party repository provider for the job. |
| `commitMessage` | string | body | no | length 0..10000; pattern `^(?s)` | The commit message from a third-party repository provider for the job. |
| `commitTime` | timestamp | body | no |  | The commit date and time for the job. |

Response (`StartJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummary` | [JobSummary](shapes-1.md#jobsummary) | body |  | The summary for the job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `StopJob`

- Stops a job that is in progress for a branch of an Amplify app.
- HTTP: `DELETE /apps/{appId}/branches/{branchName}/jobs/{jobId}/stop` (success 200)
- CLI: `aws amplify stop-job`
- boto3: `stop_job` (client `amplify`)
- IAM actions: `amplify:StopJob`

Request (`StopJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch to use for the stop job request. |
| `jobId` | string | uri | yes | length 0..255; pattern `^[0-9]+$` | The unique id for the job. |

Response (`StopJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummary` | [JobSummary](shapes-1.md#jobsummary) | body |  | The summary for the job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `TagResource`

- Tags the resource with a tag key and value.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws amplify tag-resource`
- boto3: `tag_resource` (client `amplify`)
- IAM actions: `amplify:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws:amplify:` | The Amazon Resource Name (ARN) to use to tag a resource. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags used to tag the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Untags a resource with a specified Amazon Resource Name (ARN).
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws amplify untag-resource`
- boto3: `untag_resource` (client `amplify`)
- IAM actions: `amplify:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 0..2048; pattern `^arn:aws:amplify:` | The Amazon Resource Name (ARN) to use to untag a resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The tag keys to use to untag a resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateApp`

- Updates an existing Amplify app.
- HTTP: `POST /apps/{appId}` (success 200)
- CLI: `aws amplify update-app`
- boto3: `update_app` (client `amplify`)
- IAM actions: `amplify:UpdateApp`, `iam:PassRole`

Request (`UpdateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `name` | string | body | no | length 1..255; pattern `^(?s).+$` | The name for an Amplify app. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description for an Amplify app. |
| `platform` | [Platform](shapes-1.md#platform) | body | no |  | The platform for the Amplify app. For a static app, set the platform type to `WEB`. For a dynamic server-side rendered (SSR) app, set the platform type to `WEB_COMPUTE`. For an app requiring Amplify Hosting's original SSR support only, set the platform type to `WEB_DYNAMIC`.<br>If you are deploying an SSG only app with Next.js version 14 or later, you must set the platform type to `WEB_COMPUTE`. |
| `computeRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role to assign to an SSR app. The SSR Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |
| `iamServiceRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM service role for the Amplify app. |
| `environmentVariables` | map<string, string> | body | no |  | The environment variables for an Amplify app. |
| `enableBranchAutoBuild` | boolean | body | no |  | Enables branch auto-building for an Amplify app. |
| `enableBranchAutoDeletion` | boolean | body | no |  | Automatically disconnects a branch in the Amplify console when you delete a branch from your Git repository. |
| `enableBasicAuth` | boolean | body | no |  | Enables basic authorization for an Amplify app. |
| `basicAuthCredentials` | string | body | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for an Amplify app. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `customRules` | list<[CustomRule](shapes-1.md#customrule)> | body | no |  | The custom redirect and rewrite rules for an Amplify app. |
| `buildSpec` | string | body | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) for an Amplify app. |
| `customHeaders` | string | body | no | length 0..25000; pattern `^(?s)` | The custom HTTP headers for an Amplify app. |
| `enableAutoBranchCreation` | boolean | body | no |  | Enables automated branch creation for an Amplify app. |
| `autoBranchCreationPatterns` | list<string> | body | no |  | Describes the automated branch creation glob patterns for an Amplify app. |
| `autoBranchCreationConfig` | [AutoBranchCreationConfig](shapes-1.md#autobranchcreationconfig) | body | no |  | The automated branch creation configuration for an Amplify app. |
| `repository` | string | body | no | length 0..1000; pattern `^(?s)` | The name of the Git repository for an Amplify app. |
| `oauthToken` | string | body | no | length 0..4096; pattern `^(?s)`; sensitive | The OAuth token for a third-party source control system for an Amplify app. The OAuth token is used to create a webhook and a read-only deploy key using SSH cloning. The OAuth token is not stored.<br>Use `oauthToken` for repository providers other than GitHub, such as Bitbucket or CodeCommit.<br>To authorize access to GitHub as your repository provider, use `accessToken`.<br>You must specify either `oauthToken` or `accessToken` when you update an app.<br>Existing Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you migrate these apps to use the GitHub App. For more information, see [Migrating an existing OAuth app to the Amplify GitHub App](https://docs.aws.amazon.com/amplify/latest/userguide/setting-up-GitHub-access.html#migrating-to-github-app-auth) in the Amplify User Guide . |
| `accessToken` | string | body | no | length 1..4096; pattern `^(?s).+$`; sensitive | The personal access token for a GitHub repository for an Amplify app. The personal access token is used to authorize access to a GitHub repository using the Amplify GitHub App. The token is not stored.<br>Use `accessToken` for GitHub repositories only. To authorize access to a repository provider such as Bitbucket or CodeCommit, use `oauthToken`.<br>You must specify either `accessToken` or `oauthToken` when you update an app.<br>Existing Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you migrate these apps to use the GitHub App. For more information, see [Migrating an existing OAuth app to the Amplify GitHub App](https://docs.aws.amazon.com/amplify/latest/userguide/setting-up-GitHub-access.html#migrating-to-github-app-auth) in the Amplify User Guide . |
| `jobConfig` | [JobConfig](shapes-1.md#jobconfig) | body | no |  | Describes the configuration details that apply to the jobs for an Amplify app. |
| `cacheConfig` | [CacheConfig](shapes-1.md#cacheconfig) | body | no |  | The cache configuration for the Amplify app. |

Response (`UpdateAppResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  | Represents the updated Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateBranch`

- Updates a branch for an Amplify app.
- HTTP: `POST /apps/{appId}/branches/{branchName}` (success 200)
- CLI: `aws amplify update-branch`
- boto3: `update_branch` (client `amplify`)
- IAM actions: `amplify:UpdateBranch`, `iam:PassRole`

Request (`UpdateBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `branchName` | string | uri | yes | length 1..255; pattern `^(?s).+$` | The name of the branch. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description for the branch. |
| `framework` | string | body | no | length 0..255; pattern `^(?s)` | The framework for the branch. |
| `stage` | [Stage](shapes-1.md#stage) | body | no |  | Describes the current stage for the branch. |
| `enableNotification` | boolean | body | no |  | Enables notifications for the branch. |
| `enableAutoBuild` | boolean | body | no |  | Enables auto building for the branch. |
| `enableSkewProtection` | boolean | body | no |  | Specifies whether the skew protection feature is enabled for the branch.<br>Deployment skew protection is available to Amplify applications to eliminate version skew issues between client and servers in web applications. When you apply skew protection to a branch, you can ensure that your clients always interact with the correct version of server-side assets, regardless of when a deployment occurs. For more information about skew protection, see [Skew protection for Amplify deployments](https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.html) in the Amplify User Guide. |
| `environmentVariables` | map<string, string> | body | no |  | The environment variables for the branch. |
| `basicAuthCredentials` | string | body | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for the branch. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `enableBasicAuth` | boolean | body | no |  | Enables basic authorization for the branch. |
| `enablePerformanceMode` | boolean | body | no |  | Enables performance mode for the branch.<br>Performance mode optimizes for faster hosting performance by keeping content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code changes can take up to 10 minutes to roll out. |
| `buildSpec` | string | body | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) for the branch. |
| `ttl` | string | body | no | length 0..32; pattern `^\d*$` | The content Time to Live (TTL) for the website in seconds. |
| `displayName` | string | body | no | length 0..255; pattern `^(?s)` | The display name for a branch. This is used as the default domain prefix. |
| `enablePullRequestPreview` | boolean | body | no |  | Enables pull request previews for this branch. |
| `pullRequestEnvironmentName` | string | body | no | length 0..20; pattern `^(?s)` | The Amplify environment name for the pull request. |
| `backendEnvironmentArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) for a backend environment that is part of a Gen 1 Amplify app.<br>This field is available to Amplify Gen 1 apps only where the backend is created using Amplify Studio or the Amplify command line interface (CLI). |
| `backend` | [Backend](shapes-1.md#backend) | body | no |  | The backend for a `Branch` of an Amplify app. Use for a backend created from an CloudFormation stack.<br>This field is available to Amplify Gen 2 apps only. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code. |
| `computeRoleArn` | string | body | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role to assign to a branch of an SSR app. The SSR Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |

Response (`UpdateBranchResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `branch` | [Branch](shapes-1.md#branch) | body |  | The branch for an Amplify app, which maps to a third-party repository branch. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateDomainAssociation`

- Creates a new domain association for an Amplify app.
- HTTP: `POST /apps/{appId}/domains/{domainName}` (success 200)
- CLI: `aws amplify update-domain-association`
- boto3: `update_domain_association` (client `amplify`)
- IAM actions: `amplify:UpdateDomainAssociation`, `iam:PassRole`

Request (`UpdateDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for an Amplify app. |
| `domainName` | string | uri | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The name of the domain. |
| `enableAutoSubDomain` | boolean | body | no |  | Enables the automated creation of subdomains for branches. |
| `subDomainSettings` | list<[SubDomainSetting](shapes-1.md#subdomainsetting)> | body | no | length 0..500 | Describes the settings for the subdomain. |
| `autoSubDomainCreationPatterns` | list<string> | body | no |  | Sets the branch patterns for automatic subdomain creation. |
| `autoSubDomainIAMRole` | string | body | no | length 0..1000; pattern `^$\|^arn:aws:iam::\d{12}:role.+$` | The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for automatically creating subdomains. |
| `certificateSettings` | [CertificateSettings](shapes-1.md#certificatesettings) | body | no |  | The type of SSL/TLS certificate to use for your custom domain. |

Response (`UpdateDomainAssociationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainAssociation` | [DomainAssociation](shapes-1.md#domainassociation) | body |  | Describes a domain association, which associates a custom domain with an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateWebhook`

- Updates a webhook.
- HTTP: `POST /webhooks/{webhookId}` (success 200)
- CLI: `aws amplify update-webhook`
- boto3: `update_webhook` (client `amplify`)
- IAM actions: `amplify:UpdateWebHook`

Request (`UpdateWebhookRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `webhookId` | string | uri | yes | length 0..255; pattern `^(?s)` | The unique ID for a webhook. |
| `branchName` | string | body | no | length 1..255; pattern `^(?s).+$` | The name for a branch that is part of an Amplify app. |
| `description` | string | body | no | length 0..1000; pattern `^(?s)` | The description for a webhook. |

Response (`UpdateWebhookResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webhook` | [Webhook](shapes-1.md#webhook) | body |  | Describes a webhook that connects repository events to an Amplify app. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`DependentServiceFailureException`](shapes-1.md#dependentservicefailureexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplify/service/2017-07-25/amplify-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/amplify/2017-07-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplify/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
