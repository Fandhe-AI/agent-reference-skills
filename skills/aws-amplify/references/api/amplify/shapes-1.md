---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplify/service/2017-07-25/amplify-2017-07-25.json
---

# AWS Amplify data types (amplify)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amplify`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplify/service/2017-07-25/amplify-2017-07-25.json#L1680-L1692 (shape `BadRequestException`, lines 1680-1692 of the model file, verbatim):

```json
    "com.amazonaws.amplify#BadRequestException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.amplify#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A request contains unexpected data. </p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### App

- Kind: structure
- Represents the different branches of a repository for building, deploying, and hosting an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID of the Amplify app. |
| `appArn` | string | yes | length 0..1000 | The Amazon Resource Name (ARN) of the Amplify app. |
| `name` | string | yes | length 1..255; pattern `^(?s).+$` | The name for the Amplify app. |
| `tags` | map<string, string> | no | length 0..50 | The tag for the Amplify app. |
| `description` | string | yes | length 0..1000; pattern `^(?s)` | The description for the Amplify app. |
| `repository` | string | yes | length 0..1000; pattern `^(?s)` | The Git repository for the Amplify app. |
| `platform` | [Platform](shapes-1.md#platform) | yes |  | The platform for the Amplify app. For a static app, set the platform type to `WEB`. For a dynamic server-side rendered (SSR) app, set the platform type to `WEB_COMPUTE`. For an app requiring Amplify Hosting's original SSR support only, set the platform type to `WEB_DYNAMIC`.<br>If you are deploying an SSG only app with Next.js 14 or later, you must use the platform type `WEB_COMPUTE`. |
| `createTime` | timestamp | yes |  | A timestamp of when Amplify created the application. |
| `updateTime` | timestamp | yes |  | A timestamp of when Amplify updated the application. |
| `computeRoleArn` | string | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role for an SSR app. The Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |
| `iamServiceRoleArn` | string | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM service role for the Amplify app. |
| `environmentVariables` | map<string, string> | yes |  | The environment variables for the Amplify app.<br>For a list of the environment variables that are accessible to Amplify by default, see [Amplify Environment variables](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-console-environment-variables.html) in the Amplify Hosting User Guide. |
| `defaultDomain` | string | yes | length 1..1000 | The default domain for the Amplify app. |
| `enableBranchAutoBuild` | boolean | yes |  | Enables the auto-building of branches for the Amplify app. |
| `enableBranchAutoDeletion` | boolean | no |  | Automatically disconnect a branch in the Amplify console when you delete a branch from your Git repository. |
| `enableBasicAuth` | boolean | yes |  | Enables basic authorization for the Amplify app's branches. |
| `basicAuthCredentials` | string | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for branches for the Amplify app. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `customRules` | list<[CustomRule](shapes-1.md#customrule)> | no |  | Describes the custom redirect and rewrite rules for the Amplify app. |
| `productionBranch` | [ProductionBranch](shapes-1.md#productionbranch) | no |  | Describes the information about a production branch of the Amplify app. |
| `buildSpec` | string | no | length 1..25000; pattern `^(?s).+$`; sensitive | Describes the content of the build specification (build spec) for the Amplify app. |
| `customHeaders` | string | no | length 0..25000; pattern `^(?s)` | Describes the custom HTTP headers for the Amplify app. |
| `enableAutoBranchCreation` | boolean | no |  | Enables automated branch creation for the Amplify app. |
| `autoBranchCreationPatterns` | list<string> | no |  | Describes the automated branch creation glob patterns for the Amplify app. |
| `autoBranchCreationConfig` | [AutoBranchCreationConfig](shapes-1.md#autobranchcreationconfig) | no |  | Describes the automated branch creation configuration for the Amplify app. |
| `repositoryCloneMethod` | [RepositoryCloneMethod](shapes-1.md#repositoryclonemethod) | no |  | Note:<br>This is for internal use.<br>The Amplify service uses this parameter to specify the authentication protocol to use to access the Git repository for an Amplify app. Amplify specifies `TOKEN` for a GitHub repository, `SIGV4` for an Amazon Web Services CodeCommit repository, and `SSH` for GitLab and Bitbucket repositories. |
| `cacheConfig` | [CacheConfig](shapes-1.md#cacheconfig) | no |  | The cache configuration for the Amplify app. If you don't specify the cache configuration `type`, Amplify uses the default `AMPLIFY_MANAGED` setting. |
| `webhookCreateTime` | timestamp | no |  | A timestamp of when Amplify created the webhook in your Git repository. |
| `wafConfiguration` | [WafConfiguration](shapes-1.md#wafconfiguration) | no |  | Describes the Firewall configuration for the Amplify app. Firewall support enables you to protect your hosted applications with a direct integration with WAF. |
| `jobConfig` | [JobConfig](shapes-1.md#jobconfig) | no |  | The configuration details that apply to the jobs for an Amplify app. |

### Artifact

- Kind: structure
- Describes an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `artifactFileName` | string | yes | length 0..1000 | The file name for the artifact. |
| `artifactId` | string | yes | length 0..255; pattern `^(?s)` | The unique ID for the artifact. |

### AutoBranchCreationConfig

- Kind: structure
- Describes the automated branch creation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stage` | [Stage](shapes-1.md#stage) | no |  | Describes the current stage for the autocreated branch. |
| `framework` | string | no | length 0..255; pattern `^(?s)` | The framework for the autocreated branch. |
| `enableAutoBuild` | boolean | no |  | Enables auto building for the autocreated branch. |
| `environmentVariables` | map<string, string> | no |  | The environment variables for the autocreated branch. |
| `basicAuthCredentials` | string | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for the autocreated branch. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `enableBasicAuth` | boolean | no |  | Enables basic authorization for the autocreated branch. |
| `enablePerformanceMode` | boolean | no |  | Enables performance mode for the branch.<br>Performance mode optimizes for faster hosting performance by keeping content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code changes can take up to 10 minutes to roll out. |
| `buildSpec` | string | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) for the autocreated branch. |
| `enablePullRequestPreview` | boolean | no |  | Enables pull request previews for the autocreated branch. |
| `pullRequestEnvironmentName` | string | no | length 0..20; pattern `^(?s)` | The Amplify environment name for the pull request. |

### Backend

- Kind: structure
- Describes the backend associated with an Amplify `Branch`.<br>This property is available to Amplify Gen 2 apps only. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stackArn` | string | no | length 20..2048; pattern `^arn:aws:cloudformation:[a-z0-9-]+:\d{12}:stack/.+/.+$` | The Amazon Resource Name (ARN) for the CloudFormation stack. |

### BackendEnvironment

- Kind: structure
- Describes the backend environment associated with a `Branch` of a Gen 1 Amplify app. Amplify Gen 1 applications are created using Amplify Studio or the Amplify command line interface (CLI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `backendEnvironmentArn` | string | yes | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) for a backend environment that is part of an Amplify app. |
| `environmentName` | string | yes | length 1..255; pattern `^(?s).+$` | The name for a backend environment that is part of an Amplify app. |
| `stackName` | string | no | length 1..255; pattern `^(?s).+$` | The AWS CloudFormation stack name of a backend environment. |
| `deploymentArtifacts` | string | no | length 1..1000; pattern `^(?s).+$` | The name of deployment artifacts. |
| `createTime` | timestamp | yes |  | The creation date and time for a backend environment that is part of an Amplify app. |
| `updateTime` | timestamp | yes |  | The last updated date and time for a backend environment that is part of an Amplify app. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- A request contains unexpected data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### Branch

- Kind: structure
- The branch for an Amplify app, which maps to a third-party repository branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `branchArn` | string | yes | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) for a branch that is part of an Amplify app. |
| `branchName` | string | yes | length 1..255; pattern `^(?s).+$` | The name for the branch that is part of an Amplify app. |
| `description` | string | yes | length 0..1000; pattern `^(?s)` | The description for the branch that is part of an Amplify app. |
| `tags` | map<string, string> | no | length 0..50 | The tag for the branch of an Amplify app. |
| `stage` | [Stage](shapes-1.md#stage) | yes |  | The current stage for the branch that is part of an Amplify app. |
| `displayName` | string | yes | length 0..255; pattern `^(?s)` | The display name for the branch. This is used as the default domain prefix. |
| `enableNotification` | boolean | yes |  | Enables notifications for a branch that is part of an Amplify app. |
| `createTime` | timestamp | yes |  | A timestamp of when Amplify created the branch. |
| `updateTime` | timestamp | yes |  | A timestamp for the last updated time for a branch. |
| `environmentVariables` | map<string, string> | yes |  | The environment variables specific to a branch of an Amplify app. |
| `enableAutoBuild` | boolean | yes |  | Enables auto-building on push for a branch of an Amplify app. |
| `enableSkewProtection` | boolean | no |  | Specifies whether the skew protection feature is enabled for the branch.<br>Deployment skew protection is available to Amplify applications to eliminate version skew issues between client and servers in web applications. When you apply skew protection to a branch, you can ensure that your clients always interact with the correct version of server-side assets, regardless of when a deployment occurs. For more information about skew protection, see [Skew protection for Amplify deployments](https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.html) in the Amplify User Guide. |
| `customDomains` | list<string> | yes | length 0..255 | The custom domains for a branch of an Amplify app. |
| `framework` | string | yes | length 0..255; pattern `^(?s)` | The framework for a branch of an Amplify app. |
| `activeJobId` | string | yes | length 0..1000 | The ID of the active job for a branch of an Amplify app. |
| `totalNumberOfJobs` | string | yes | length 0..1000 | The total number of jobs that are part of an Amplify app. |
| `enableBasicAuth` | boolean | yes |  | Enables basic authorization for a branch of an Amplify app. |
| `enablePerformanceMode` | boolean | no |  | Enables performance mode for the branch.<br>Performance mode optimizes for faster hosting performance by keeping content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code changes can take up to 10 minutes to roll out. |
| `thumbnailUrl` | string | no | length 1..2000 | The thumbnail URL for the branch of an Amplify app. |
| `basicAuthCredentials` | string | no | length 0..2000; pattern `^(?s)`; sensitive | The basic authorization credentials for a branch of an Amplify app. You must base64-encode the authorization credentials and provide them in the format `user:password`. |
| `buildSpec` | string | no | length 1..25000; pattern `^(?s).+$`; sensitive | The build specification (build spec) content for the branch of an Amplify app. |
| `ttl` | string | yes | length 0..32; pattern `^\d*$` | The content Time to Live (TTL) for the website in seconds. |
| `associatedResources` | list<string> | no |  | A list of custom resources that are linked to this branch. |
| `enablePullRequestPreview` | boolean | yes |  | Enables pull request previews for the branch. |
| `pullRequestEnvironmentName` | string | no | length 0..20; pattern `^(?s)` | The Amplify environment name for the pull request. |
| `destinationBranch` | string | no | length 1..255; pattern `^(?s).+$` | The destination branch if the branch is a pull request branch. |
| `sourceBranch` | string | no | length 1..255; pattern `^(?s).+$` | The source branch if the branch is a pull request branch. |
| `backendEnvironmentArn` | string | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) for a backend environment that is part of an Amplify app.<br>This property is available to Amplify Gen 1 apps only. When you deploy an application with Amplify Gen 2, you provision the app's backend infrastructure using Typescript code. |
| `backend` | [Backend](shapes-1.md#backend) | no |  |  |
| `computeRoleArn` | string | no | length 0..1000; pattern `^(?s)` | The Amazon Resource Name (ARN) of the IAM role for a branch of an SSR app. The Compute role allows the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more information about the SSR Compute role, see [Adding an SSR Compute role](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-SSR-compute-role.html) in the Amplify User Guide. |

### BuildComputeType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD_8GB` |  |
| `LARGE_16GB` |  |
| `XLARGE_72GB` |  |

### CacheConfig

- Kind: structure
- Describes the cache configuration for an Amplify app.<br>For more information about how Amplify applies an optimal cache configuration for your app based on the type of content that is being served, see [Managing cache configuration](https://docs.aws.amazon.com/amplify/latest/userguide/managing-cache-configuration) in the Amplify User guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CacheConfigType](shapes-1.md#cacheconfigtype) | yes |  | The type of cache configuration to use for an Amplify app.<br>The `AMPLIFY_MANAGED` cache configuration automatically applies an optimized cache configuration for your app based on its platform, routing rules, and rewrite rules.<br>The `AMPLIFY_MANAGED_NO_COOKIES` cache configuration type is the same as `AMPLIFY_MANAGED`, except that it excludes all cookies from the cache key. This is the default setting. |

### CacheConfigType

- Kind: enum

| Value | Description |
|---|---|
| `AMPLIFY_MANAGED` |  |
| `AMPLIFY_MANAGED_NO_COOKIES` |  |

### Certificate

- Kind: structure
- Describes the current SSL/TLS certificate that is in use for the domain. If you are using `CreateDomainAssociation` to create a new domain association, `Certificate` describes the new certificate that you are creating.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CertificateType](shapes-1.md#certificatetype) | yes |  | The type of SSL/TLS certificate that you want to use.<br>Specify `AMPLIFY_MANAGED` to use the default certificate that Amplify provisions for you.<br>Specify `CUSTOM` to use your own certificate that you have already added to Certificate Manager in your Amazon Web Services account. Make sure you request (or import) the certificate in the US East (N. Virginia) Region (us-east-1). For more information about using ACM, see [Importing certificates into Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the ACM User guide. |
| `customCertificateArn` | string | no | length 0..1000; pattern `^arn:aws:acm:[a-z0-9-]+:\d{12}:certificate\/.+$` | The Amazon resource name (ARN) for a custom certificate that you have already added to Certificate Manager in your Amazon Web Services account.<br>This field is required only when the certificate type is `CUSTOM`. |
| `certificateVerificationDNSRecord` | string | no | length 0..1000 | The DNS record for certificate verification. |

### CertificateSettings

- Kind: structure
- The type of SSL/TLS certificate to use for your custom domain. If a certificate type isn't specified, Amplify uses the default `AMPLIFY_MANAGED` certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CertificateType](shapes-1.md#certificatetype) | yes |  | The certificate type.<br>Specify `AMPLIFY_MANAGED` to use the default certificate that Amplify provisions for you.<br>Specify `CUSTOM` to use your own certificate that you have already added to Certificate Manager in your Amazon Web Services account. Make sure you request (or import) the certificate in the US East (N. Virginia) Region (us-east-1). For more information about using ACM, see [Importing certificates into Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the ACM User guide. |
| `customCertificateArn` | string | no | length 0..1000; pattern `^arn:aws:acm:[a-z0-9-]+:\d{12}:certificate\/.+$` | The Amazon resource name (ARN) for the custom certificate that you have already added to Certificate Manager in your Amazon Web Services account.<br>This field is required only when the certificate type is `CUSTOM`. |

### CertificateType

- Kind: enum

| Value | Description |
|---|---|
| `AMPLIFY_MANAGED` |  |
| `CUSTOM` |  |

### CustomRule

- Kind: structure
- Describes a custom rewrite or redirect rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 1..2048; pattern `^(?s).+$` | The source pattern for a URL rewrite or redirect rule. |
| `target` | string | yes | length 1..2048; pattern `^(?s).+$` | The target pattern for a URL rewrite or redirect rule. |
| `status` | string | no | length 3..7; pattern `^.{3,7}$` | The status code for a URL rewrite or redirect rule.<br>200<br>Represents a 200 rewrite rule.<br>301<br>Represents a 301 (moved permanently) redirect rule. This and all future requests should be directed to the target URL.<br>302<br>Represents a 302 temporary redirect rule.<br>404<br>Represents a 404 redirect rule.<br>404-200<br>Represents a 404 rewrite rule. |
| `condition` | string | no | length 0..2048; pattern `^(?s)` | The condition for a URL rewrite or redirect rule, such as a country code. |

### DependentServiceFailureException

- Kind: structure (error, server, HTTP 503)
- An operation failed because a dependent service threw an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### DomainAssociation

- Kind: structure
- Describes the association between a custom domain and an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainAssociationArn` | string | yes | length 0..1000 | The Amazon Resource Name (ARN) for the domain association. |
| `domainName` | string | yes | length 0..64; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])(\.)?$` | The name of the domain. |
| `enableAutoSubDomain` | boolean | yes |  | Enables the automated creation of subdomains for branches. |
| `autoSubDomainCreationPatterns` | list<string> | no |  | Sets branch patterns for automatic subdomain creation. |
| `autoSubDomainIAMRole` | string | no | length 0..1000; pattern `^$\|^arn:aws:iam::\d{12}:role.+$` | The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for automatically creating subdomains. |
| `domainStatus` | [DomainStatus](shapes-1.md#domainstatus) | yes |  | The current status of the domain association. |
| `updateStatus` | [UpdateStatus](shapes-1.md#updatestatus) | no |  | The status of the domain update operation that is currently in progress. The following list describes the valid update states.<br>REQUESTING_CERTIFICATE<br>The certificate is in the process of being updated.<br>PENDING_VERIFICATION<br>Indicates that an Amplify managed certificate is in the process of being verified. This occurs during the creation of a custom domain or when a custom domain is updated to use a managed certificate.<br>IMPORTING_CUSTOM_CERTIFICATE<br>Indicates that an Amplify custom certificate is in the process of being imported. This occurs during the creation of a custom domain or when a custom domain is updated to use a custom certificate.<br>PENDING_DEPLOYMENT<br>Indicates that the subdomain or certificate changes are being propagated.<br>AWAITING_APP_CNAME<br>Amplify is waiting for CNAME records corresponding to subdomains to be propagated. If your custom domain is on Route 53, Amplify handles this for you automatically. For more information about custom domains, see [Setting up custom domains](https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html) in the Amplify Hosting User Guide.<br>UPDATE_COMPLETE<br>The certificate has been associated with a domain.<br>UPDATE_FAILED<br>The certificate has failed to be provisioned or associated, and there is no existing active certificate to roll back to. |
| `statusReason` | string | yes | length 0..1000 | Additional information that describes why the domain association is in the current state. |
| `certificateVerificationDNSRecord` | string | no | length 0..1000 | The DNS record for certificate verification. |
| `subDomains` | list<[SubDomain](shapes-1.md#subdomain)> | yes | length 0..500 | The subdomains for the domain association. |
| `certificate` | [Certificate](shapes-1.md#certificate) | no |  | Describes the SSL/TLS certificate for the domain association. This can be your own custom certificate or the default certificate that Amplify provisions for you.<br>If you are updating your domain to use a different certificate, `certificate` points to the new certificate that is being created instead of the current active certificate. Otherwise, `certificate` points to the current active certificate. |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `IN_PROGRESS` |  |
| `AVAILABLE` |  |
| `IMPORTING_CUSTOM_CERTIFICATE` |  |
| `PENDING_DEPLOYMENT` |  |
| `AWAITING_APP_CNAME` |  |
| `FAILED` |  |
| `CREATING` |  |
| `REQUESTING_CERTIFICATE` |  |
| `UPDATING` |  |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- The service failed to perform an operation due to an internal issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### Job

- Kind: structure
- Describes an execution job for an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | [JobSummary](shapes-1.md#jobsummary) | yes |  | Describes the summary for an execution job for an Amplify app. |
| `steps` | list<[Step](shapes-1.md#step)> | yes |  | The execution steps for an execution job, for an Amplify app. |

### JobConfig

- Kind: structure
- Describes the configuration details that apply to the jobs for an Amplify app.<br>Use `JobConfig` to apply configuration to jobs, such as customizing the build instance size when you create or update an Amplify app. For more information about customizable build instances, see [Custom build instances](https://docs.aws.amazon.com/amplify/latest/userguide/custom-build-instance.html) in the Amplify User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `buildComputeType` | [BuildComputeType](shapes-1.md#buildcomputetype) | yes |  | Specifies the size of the build instance. Amplify supports three instance sizes: `STANDARD_8GB`, `LARGE_16GB`, and `XLARGE_72GB`. If you don't specify a value, Amplify uses the `STANDARD_8GB` default.<br>The following list describes the CPU, memory, and storage capacity for each build instance type:<br>STANDARD_8GB<br>- vCPUs: 4<br>- Memory: 8 GiB<br>- Disk space: 128 GB<br>LARGE_16GB<br>- vCPUs: 8<br>- Memory: 16 GiB<br>- Disk space: 128 GB<br>XLARGE_72GB<br>- vCPUs: 36<br>- Memory: 72 GiB<br>- Disk space: 256 GB |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `PENDING` |  |
| `PROVISIONING` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `SUCCEED` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |

### JobSummary

- Kind: structure
- Describes the summary for an execution job for an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length 0..1000 | The Amazon Resource Name (ARN) for the job. |
| `jobId` | string | yes | length 0..255; pattern `^[0-9]+$` | The unique ID for the job. |
| `commitId` | string | yes | length 0..255; pattern `^(?s)` | The commit ID from a third-party repository provider for the job. |
| `commitMessage` | string | yes | length 0..10000; pattern `^(?s)` | The commit message from a third-party repository provider for the job. |
| `commitTime` | timestamp | yes |  | The commit date and time for the job. |
| `startTime` | timestamp | yes |  | The start date and time for the job. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | yes |  | The current status for the job. |
| `endTime` | timestamp | no |  | The end date and time for the job. |
| `jobType` | [JobType](shapes-1.md#jobtype) | yes | length 0..10 | The type for the job. If the value is `RELEASE`, the job was manually released from its source by using the `StartJob` API. This value is available only for apps that are connected to a repository.<br>If the value is `RETRY`, the job was manually retried using the `StartJob` API. If the value is `WEB_HOOK`, the job was automatically triggered by webhooks. If the value is `MANUAL`, the job is for a manually deployed app. Manually deployed apps are not connected to a Git repository. |
| `sourceUrl` | string | no | length 0..3000; pattern `^(s3\|https\|http)://` | The source URL for the files to deploy. The source URL can be either an HTTP GET URL that is publicly accessible and downloads a single .zip file, or an Amazon S3 bucket and prefix. |
| `sourceUrlType` | [SourceUrlType](shapes-1.md#sourceurltype) | no |  | The type of source specified by the `sourceURL`. If the value is `ZIP`, the source is a .zip file. If the value is `BUCKET_PREFIX`, the source is an Amazon S3 bucket and prefix. If no value is specified, the default is `ZIP`. |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `RELEASE` |  |
| `RETRY` |  |
| `MANUAL` |  |
| `WEB_HOOK` |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- A resource could not be created because service quotas were exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- An entity was not found during an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### Platform

- Kind: enum

| Value | Description |
|---|---|
| `WEB` |  |
| `WEB_DYNAMIC` |  |
| `WEB_COMPUTE` |  |

### ProductionBranch

- Kind: structure
- Describes the information about a production branch for an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastDeployTime` | timestamp | no |  | The last deploy time of the production branch. |
| `status` | string | no | length 3..7; pattern `^.{3,7}$` | The status of the production branch. |
| `thumbnailUrl` | string | no | length 1..2000 | The thumbnail URL for the production branch. |
| `branchName` | string | no | length 1..255; pattern `^(?s).+$` | The branch name for the production branch. |

### RepositoryCloneMethod

- Kind: enum

| Value | Description |
|---|---|
| `SSH` |  |
| `TOKEN` |  |
| `SIGV4` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- An operation failed due to a non-existent resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |
| `message` | string | yes | length 0..255 |  |

### SourceUrlType

- Kind: enum

| Value | Description |
|---|---|
| `ZIP` |  |
| `BUCKET_PREFIX` |  |

### Stage

- Kind: enum

| Value | Description |
|---|---|
| `PRODUCTION` |  |
| `BETA` |  |
| `DEVELOPMENT` |  |
| `EXPERIMENTAL` |  |
| `PULL_REQUEST` |  |

### Step

- Kind: structure
- Describes an execution step, for an execution job, for an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stepName` | string | yes | length 0..255 | The name of the execution step. |
| `startTime` | timestamp | yes |  | The start date and time of the execution step. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | yes |  | The status of the execution step. |
| `endTime` | timestamp | yes |  | The end date and time of the execution step. |
| `logUrl` | string | no | length 0..1000 | The URL to the logs for the execution step. |
| `artifactsUrl` | string | no | length 0..1000 | The URL to the build artifact for the execution step. |
| `testArtifactsUrl` | string | no | length 0..1000 | The URL to the test artifact for the execution step. |
| `testConfigUrl` | string | no | length 0..1000 | The URL to the test configuration for the execution step. |
| `screenshots` | map<string, string> | no |  | The list of screenshot URLs for the execution step, if relevant. |
| `statusReason` | string | no | length 0..1000 | The reason for the current step status. |
| `context` | string | no |  | The context for the current step. Includes a build image if the step is build. |

### SubDomain

- Kind: structure
- The subdomain for the domain association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subDomainSetting` | [SubDomainSetting](shapes-1.md#subdomainsetting) | yes |  | Describes the settings for the subdomain. |
| `verified` | boolean | yes |  | The verified status of the subdomain |
| `dnsRecord` | string | yes | length 0..1000 | The DNS record for the subdomain. |

### SubDomainSetting

- Kind: structure
- Describes the settings for the subdomain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | length 0..255; pattern `^(?s)` | The prefix setting for the subdomain. |
| `branchName` | string | yes | length 1..255; pattern `^(?s).+$` | The branch name setting for the subdomain. |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- An operation failed due to a lack of access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..255 |  |

### UpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `REQUESTING_CERTIFICATE` |  |
| `PENDING_VERIFICATION` |  |
| `IMPORTING_CUSTOM_CERTIFICATE` |  |
| `PENDING_DEPLOYMENT` |  |
| `AWAITING_APP_CNAME` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |

### WafConfiguration

- Kind: structure
- Describes the Firewall configuration for a hosted Amplify application. Firewall support enables you to protect your web applications with a direct integration with WAF. For more information about using WAF protections for an Amplify application, see [Firewall support for hosted sites](https://docs.aws.amazon.com/amplify/latest/userguide/WAF-integration.html) in the Amplify User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webAclArn` | string | no | length 0..512; pattern `^arn:aws:wafv2:` | The Amazon Resource Name (ARN) for the web ACL associated with an Amplify app. |
| `wafStatus` | [WafStatus](shapes-1.md#wafstatus) | no |  | The status of the process to associate or disassociate a web ACL to an Amplify app. |
| `statusReason` | string | no | length 0..1000 | The reason for the current status of the Firewall configuration. |

### WafStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATION_FAILED` |  |
| `ASSOCIATION_SUCCESS` |  |
| `DISASSOCIATING` |  |
| `DISASSOCIATION_FAILED` |  |

### Webhook

- Kind: structure
- Describes a webhook that connects repository events to an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `webhookArn` | string | yes | length 0..1000 | The Amazon Resource Name (ARN) for the webhook. |
| `webhookId` | string | yes | length 0..255; pattern `^(?s)` | The ID of the webhook. |
| `webhookUrl` | string | yes | length 0..1000 | The URL of the webhook. |
| `appId` | string | no | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID of an Amplify app. |
| `branchName` | string | yes | length 1..255; pattern `^(?s).+$` | The name for a branch that is part of an Amplify app. |
| `description` | string | yes | length 0..1000; pattern `^(?s)` | The description for a webhook. |
| `createTime` | timestamp | yes |  | A timestamp of when Amplify created the webhook in your Git repository. |
| `updateTime` | timestamp | yes |  | A timestamp of when Amplify updated the webhook in your Git repository. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplify/service/2017-07-25/amplify-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
