---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json
---

# AWS Resilience Hub operations (resiliencehub) (part 1/2)

## Signature / Usage

Operations of `resiliencehub` (sdkId `resiliencehub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptResourceGroupingRecommendations`, built from the `smithy.api#http` trait; no values or body.

```http
POST /accept-resource-grouping-recommendations HTTP/1.1
```

## Options / Props

### `AcceptResourceGroupingRecommendations`

- Accepts the resource grouping recommendations suggested by Resilience Hub for your application.
- HTTP: `POST /accept-resource-grouping-recommendations` (success 200)
- CLI: `aws resiliencehub accept-resource-grouping-recommendations`
- boto3: `accept_resource_grouping_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:AcceptResourceGroupingRecommendations`

Request (`AcceptResourceGroupingRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `entries` | list<[AcceptGroupingRecommendationEntry](shapes-1.md#acceptgroupingrecommendationentry)> | body | yes | length 1..30 | List of resource grouping recommendations you want to include in your application. |

Response (`AcceptResourceGroupingRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `failedEntries` | list<[FailedGroupingRecommendationEntry](shapes-1.md#failedgroupingrecommendationentry)> | body |  | List of resource grouping recommendations that could not be included in your application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AddDraftAppVersionResourceMappings`

- Adds the source of resource-maps to the draft version of an application. During assessment, Resilience Hub will use these resource-maps to resolve the latest physical ID for each resource in the application template. For more information about different types of resources supported by Resilience Hub and how to add them in your application, see [Step 2: How is your application managed?](https://docs.aws.amazon.com/resilience-hub/latest/userguide/how-app-manage.html) in the Resilience Hub User Guide.
- HTTP: `POST /add-draft-app-version-resource-mappings` (success 200)
- CLI: `aws resiliencehub add-draft-app-version-resource-mappings`
- boto3: `add_draft_app_version_resource_mappings` (client `resiliencehub`)
- IAM actions: `resiliencehub:AddDraftAppVersionResourceMappings`

Request (`AddDraftAppVersionResourceMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `resourceMappings` | list<[ResourceMapping](shapes-1.md#resourcemapping)> | body | yes |  | Mappings used to map logical resources from the template to physical resources. You can use the mapping type `CFN_STACK` if the application template uses a logical stack name. Or you can map individual resources by using the mapping type `RESOURCE`. We recommend using the mapping type `CFN_STACK` if the application is backed by a CloudFormation stack. |

Response (`AddDraftAppVersionResourceMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `resourceMappings` | list<[ResourceMapping](shapes-1.md#resourcemapping)> | body |  | List of sources that are used to map a logical resource from the template to a physical resource. You can use sources such as CloudFormation, Terraform state files, AppRegistry applications, or Amazon EKS. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchUpdateRecommendationStatus`

- Enables you to include or exclude one or more operational recommendations.
- HTTP: `POST /batch-update-recommendation-status` (success 200)
- CLI: `aws resiliencehub batch-update-recommendation-status`
- boto3: `batch_update_recommendation_status` (client `resiliencehub`)
- IAM actions: `resiliencehub:BatchUpdateRecommendationStatus`

Request (`BatchUpdateRecommendationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `requestEntries` | list<[UpdateRecommendationStatusRequestEntry](shapes-1.md#updaterecommendationstatusrequestentry)> | body | yes | length 1..50 | Defines the list of operational recommendations that need to be included or excluded. |

Response (`BatchUpdateRecommendationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `successfulEntries` | list<[BatchUpdateRecommendationStatusSuccessfulEntry](shapes-1.md#batchupdaterecommendationstatussuccessfulentry)> | body |  | A list of items that were included or excluded. |
| `failedEntries` | list<[BatchUpdateRecommendationStatusFailedEntry](shapes-1.md#batchupdaterecommendationstatusfailedentry)> | body |  | A list of items with error details about each item, which could not be included or excluded. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApp`

- Creates an Resilience Hub application. An Resilience Hub application is a collection of Amazon Web Services resources structured to prevent and recover Amazon Web Services application disruptions. To describe a Resilience Hub application, you provide an application name, resources from one or more CloudFormation stacks, Resource Groups, Terraform state files, AppRegistry applications, and an appropriate resiliency policy. In addition, you can also add resources that are located on Amazon Elastic Kubernetes Service (Amazon EKS) clusters as optional resources. For more information about the number of resources supported per application, see [Service quotas](https://docs.aws.amazon.com/general/latest/gr/resiliencehub.html#limits_resiliencehub).<br>After you create an Resilience Hub application, you publish it so that you can run a resiliency assessment on it. You can then use recommendations from the assessment to improve resiliency by running another assessment, comparing results, and then iterating the process until you achieve your goals for recovery time objective (RTO) and recovery point objective (RPO).
- HTTP: `POST /create-app` (success 200)
- CLI: `aws resiliencehub create-app`
- boto3: `create_app` (client `resiliencehub`)
- IAM actions: `resiliencehub:CreateApp`, `resiliencehub:TagResource`, `iam:PassRole`

Request (`CreateAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the application. |
| `description` | string | body | no | length 0..500 | The optional description for an app. |
| `policyArn` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |
| `assessmentSchedule` | [AppAssessmentScheduleType](shapes-1.md#appassessmentscheduletype) | body | no |  | Assessment execution schedule with 'Daily' or 'Disabled' values. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | body | no |  | Defines the roles and credentials that Resilience Hub would use while creating the application, importing its resources, and running an assessment. |
| `eventSubscriptions` | list<[EventSubscription](shapes-1.md#eventsubscription)> | body | no | length 0..10 | The list of events you would like to subscribe and get notification for. Currently, Resilience Hub supports only Drift detected and Scheduled assessment failure events notification. |
| `awsApplicationArn` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of Resource Groups group that is integrated with an AppRegistry application. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`CreateAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  | The created application returned as an object with details including compliance status, creation time, description, resiliency score, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAppVersionAppComponent`

- Creates a new Application Component in the Resilience Hub application.<br>Note:<br>This API updates the Resilience Hub application draft version. To use this Application Component for running assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.
- HTTP: `POST /create-app-version-app-component` (success 200)
- CLI: `aws resiliencehub create-app-version-app-component`
- boto3: `create_app_version_app_component` (client `resiliencehub`)
- IAM actions: `resiliencehub:CreateAppVersionAppComponent`

Request (`CreateAppVersionAppComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `id` | string | body | no | length 1..255 | Identifier of the Application Component. |
| `name` | string | body | yes | length 1..255 | Name of the Application Component. |
| `type` | string | body | yes | length 1..255 | Type of Application Component. For more information about the types of Application Component, see [Grouping resources in an AppComponent](https://docs.aws.amazon.com/resilience-hub/latest/userguide/AppComponent.grouping.html). |
| `additionalInfo` | map<string, list<string>> | body | no |  | Currently, there is no supported additional information for Application Components. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`CreateAppVersionAppComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `appComponent` | [AppComponent](shapes-1.md#appcomponent) | body |  | List of Application Components that belong to this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAppVersionResource`

- Adds a resource to the Resilience Hub application and assigns it to the specified Application Components. If you specify a new Application Component, Resilience Hub will automatically create the Application Component.<br>Note:<br>- This action has no effect outside Resilience Hub.<br>- This API updates the Resilience Hub application draft version. To use this resource for running resiliency assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.<br>- To update application version with new `physicalResourceID`, you must call `ResolveAppVersionResources` API.
- HTTP: `POST /create-app-version-resource` (success 200)
- CLI: `aws resiliencehub create-app-version-resource`
- boto3: `create_app_version_resource` (client `resiliencehub`)
- IAM actions: `resiliencehub:CreateAppVersionResource`

Request (`CreateAppVersionResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `resourceName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | body | yes |  | Logical identifier of the resource. |
| `physicalResourceId` | string | body | yes | length 1..2048 | Physical identifier of the resource. |
| `awsRegion` | string | body | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Amazon Web Services region that owns the physical resource. |
| `awsAccountId` | string | body | no | pattern `^[0-9]{12}$` | Amazon Web Services account that owns the physical resource. |
| `resourceType` | string | body | yes | length 1..255 | Type of resource. |
| `appComponents` | list<string> | body | yes |  | List of Application Components that this resource belongs to. If an Application Component is not part of the Resilience Hub application, it will be added. |
| `additionalInfo` | map<string, list<string>> | body | no |  | Currently, there is no supported additional information for resources. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`CreateAppVersionResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `physicalResource` | [PhysicalResource](shapes-1.md#physicalresource) | body |  | Defines a physical resource. A physical resource is a resource that exists in your account. It can be identified using an Amazon Resource Name (ARN) or a Resilience Hub-native identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecommendationTemplate`

- Creates a new recommendation template for the Resilience Hub application.
- HTTP: `POST /create-recommendation-template` (success 200)
- CLI: `aws resiliencehub create-recommendation-template`
- boto3: `create_recommendation_template` (client `resiliencehub`)
- IAM actions: `resiliencehub:CreateRecommendationTemplate`, `resiliencehub:TagResource`

Request (`CreateRecommendationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationIds` | list<string> | body | no | length 1..200 | Identifiers for the recommendations used to create a recommendation template. |
| `format` | [TemplateFormat](shapes-1.md#templateformat) | body | no |  | The format for the recommendation template.<br>CfnJson<br>The template is CloudFormation JSON.<br>CfnYaml<br>The template is CloudFormation YAML. |
| `recommendationTypes` | list<[RenderRecommendationType](shapes-1.md#renderrecommendationtype)> | body | no | length 1..4 | An array of strings that specify the recommendation template type or types.<br>Alarm<br>The template is an AlarmRecommendation template.<br>Sop<br>The template is a SopRecommendation template.<br>Test<br>The template is a TestRecommendation template. |
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `name` | string | body | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name for the recommendation template. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |
| `bucketName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name of the Amazon S3 bucket that will contain the recommendation template. |

Response (`CreateRecommendationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationTemplate` | [RecommendationTemplate](shapes-1.md#recommendationtemplate) | body |  | The newly created recommendation template, returned as an object. This object includes the template's name, format, status, tags, Amazon S3 bucket location, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResiliencyPolicy`

- Creates a resiliency policy for an application.<br>Note:<br>Resilience Hub allows you to provide a value of zero for `rtoInSecs` and `rpoInSecs` of your resiliency policy. But, while assessing your application, the lowest possible assessment result is near zero. Hence, if you provide value zero for `rtoInSecs` and `rpoInSecs`, the estimated workload RTO and estimated workload RPO result will be near zero and the Compliance status for your application will be set to Policy breached.
- HTTP: `POST /create-resiliency-policy` (success 200)
- CLI: `aws resiliencehub create-resiliency-policy`
- boto3: `create_resiliency_policy` (client `resiliencehub`)
- IAM actions: `resiliencehub:CreateResiliencyPolicy`, `resiliencehub:TagResource`

Request (`CreateResiliencyPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyName` | string | body | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resiliency policy. |
| `policyDescription` | string | body | no | length 0..500 | Description of the resiliency policy. |
| `dataLocationConstraint` | [DataLocationConstraint](shapes-1.md#datalocationconstraint) | body | no |  | Specifies a high-level geographical location constraint for where your resilience policy data can be stored. |
| `tier` | [ResiliencyPolicyTier](shapes-1.md#resiliencypolicytier) | body | yes |  | The tier for this resiliency policy, ranging from the highest severity (`MissionCritical`) to lowest (`NonCritical`). |
| `policy` | map<[DisruptionType](shapes-1.md#disruptiontype), [FailurePolicy](shapes-1.md#failurepolicy)> | body | yes |  | The type of resiliency policy to be created, including the recovery time objective (RTO) and recovery point objective (RPO) in seconds. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |

Response (`CreateResiliencyPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResiliencyPolicy](shapes-1.md#resiliencypolicy) | body |  | The type of resiliency policy that was created, including the recovery time objective (RTO) and recovery point objective (RPO) in seconds. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApp`

- Deletes an Resilience Hub application. This is a destructive action that can't be undone.
- HTTP: `POST /delete-app` (success 200)
- CLI: `aws resiliencehub delete-app`
- boto3: `delete_app` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteApp`

Request (`DeleteAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `forceDelete` | boolean | body | no |  | A boolean option to force the deletion of an Resilience Hub application. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAppAssessment`

- Deletes an Resilience Hub application assessment. This is a destructive action that can't be undone.
- HTTP: `POST /delete-app-assessment` (success 200)
- CLI: `aws resiliencehub delete-app-assessment`
- boto3: `delete_app_assessment` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteAppAssessment`

Request (`DeleteAppAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteAppAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body |  | The current status of the assessment for the resiliency policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAppInputSource`

- Deletes the input source and all of its imported resources from the Resilience Hub application.
- HTTP: `POST /delete-app-input-source` (success 200)
- CLI: `aws resiliencehub delete-app-input-source`
- boto3: `delete_app_input_source` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteAppInputSource`

Request (`DeleteAppInputSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `sourceArn` | string | body | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) of the imported resource you want to remove from the Resilience Hub application. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `terraformSource` | [TerraformSource](shapes-1.md#terraformsource) | body | no |  | The imported Terraform s3 state ﬁle you want to remove from the Resilience Hub application. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |
| `eksSourceClusterNamespace` | [EksSourceClusterNamespace](shapes-1.md#ekssourceclusternamespace) | body | no |  | The namespace on your Amazon Elastic Kubernetes Service cluster that you want to delete from the Resilience Hub application. |

Response (`DeleteAppInputSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appInputSource` | [AppInputSource](shapes-1.md#appinputsource) | body |  | Name of the input source from where the application resource is imported from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAppVersionAppComponent`

- Deletes an Application Component from the Resilience Hub application.<br>Note:<br>- This API updates the Resilience Hub application draft version. To use this Application Component for running assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.<br>- You will not be able to delete an Application Component if it has resources associated with it.
- HTTP: `POST /delete-app-version-app-component` (success 200)
- CLI: `aws resiliencehub delete-app-version-app-component`
- boto3: `delete_app_version_app_component` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteAppVersionAppComponent`

Request (`DeleteAppVersionAppComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `id` | string | body | yes | length 1..255 | Identifier of the Application Component. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteAppVersionAppComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `appComponent` | [AppComponent](shapes-1.md#appcomponent) | body |  | List of Application Components that belong to this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAppVersionResource`

- Deletes a resource from the Resilience Hub application.<br>Note:<br>- You can only delete a manually added resource. To exclude non-manually added resources, use the `UpdateAppVersionResource` API.<br>- This action has no effect outside Resilience Hub.<br>- This API updates the Resilience Hub application draft version. To use this resource for running resiliency assessments, you must publish the Resilience Hub application using the `PublishAppVersion` API.
- HTTP: `POST /delete-app-version-resource` (success 200)
- CLI: `aws resiliencehub delete-app-version-resource`
- boto3: `delete_app_version_resource` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteAppVersionResource`

Request (`DeleteAppVersionResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `resourceName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | body | no |  | Logical identifier of the resource. |
| `physicalResourceId` | string | body | no | length 1..2048 | Physical identifier of the resource. |
| `awsRegion` | string | body | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Amazon Web Services region that owns the physical resource. |
| `awsAccountId` | string | body | no | pattern `^[0-9]{12}$` | Amazon Web Services account that owns the physical resource. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteAppVersionResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `physicalResource` | [PhysicalResource](shapes-1.md#physicalresource) | body |  | Defines a physical resource. A physical resource is a resource that exists in your account. It can be identified using an Amazon Resource Name (ARN) or a Resilience Hub-native identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRecommendationTemplate`

- Deletes a recommendation template. This is a destructive action that can't be undone.
- HTTP: `POST /delete-recommendation-template` (success 200)
- CLI: `aws resiliencehub delete-recommendation-template`
- boto3: `delete_recommendation_template` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteRecommendationTemplate`

Request (`DeleteRecommendationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recommendationTemplateArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) for a recommendation template. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteRecommendationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recommendationTemplateArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) for a recommendation template. |
| `status` | [RecommendationTemplateStatus](shapes-1.md#recommendationtemplatestatus) | body |  | Status of the action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResiliencyPolicy`

- Deletes a resiliency policy. This is a destructive action that can't be undone.
- HTTP: `POST /delete-resiliency-policy` (success 200)
- CLI: `aws resiliencehub delete-resiliency-policy`
- boto3: `delete_resiliency_policy` (client `resiliencehub`)
- IAM actions: `resiliencehub:DeleteResiliencyPolicy`

Request (`DeleteResiliencyPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |

Response (`DeleteResiliencyPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeApp`

- Describes an Resilience Hub application.
- HTTP: `POST /describe-app` (success 200)
- CLI: `aws resiliencehub describe-app`
- boto3: `describe_app` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeApp`

Request (`DescribeAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`DescribeAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [App](shapes-1.md#app) | body |  | The specified application, returned as an object with details including compliance status, creation time, description, resiliency score, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppAssessment`

- Describes an assessment for an Resilience Hub application.
- HTTP: `POST /describe-app-assessment` (success 200)
- CLI: `aws resiliencehub describe-app-assessment`
- boto3: `describe_app_assessment` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppAssessment`

Request (`DescribeAppAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`DescribeAppAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [AppAssessment](shapes-1.md#appassessment) | body |  | The assessment for an Resilience Hub application, returned as an object. This object includes Amazon Resource Names (ARNs), compliance information, compliance status, cost, messages, resiliency scores, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppVersion`

- Describes the Resilience Hub application version.
- HTTP: `POST /describe-app-version` (success 200)
- CLI: `aws resiliencehub describe-app-version`
- boto3: `describe_app_version` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppVersion`

Request (`DescribeAppVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | Resilience Hub application version. |

Response (`DescribeAppVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `additionalInfo` | map<string, list<string>> | body |  | Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter supports only failover region and account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppVersionAppComponent`

- Describes an Application Component in the Resilience Hub application.
- HTTP: `POST /describe-app-version-app-component` (success 200)
- CLI: `aws resiliencehub describe-app-version-app-component`
- boto3: `describe_app_version_app_component` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppVersionAppComponent`

Request (`DescribeAppVersionAppComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `id` | string | body | yes | length 1..255 | Identifier of the Application Component. |

Response (`DescribeAppVersionAppComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `appComponent` | [AppComponent](shapes-1.md#appcomponent) | body |  | List of Application Components that belong to this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppVersionResource`

- Describes a resource of the Resilience Hub application.<br>Note:<br>This API accepts only one of the following parameters to describe the resource:<br>- `resourceName`<br>- `logicalResourceId`<br>- `physicalResourceId` (Along with `physicalResourceId`, you can also provide `awsAccountId`, and `awsRegion`)
- HTTP: `POST /describe-app-version-resource` (success 200)
- CLI: `aws resiliencehub describe-app-version-resource`
- boto3: `describe_app_version_resource` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppVersionResource`

Request (`DescribeAppVersionResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `resourceName` | string | body | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resource. |
| `logicalResourceId` | [LogicalResourceId](shapes-1.md#logicalresourceid) | body | no |  | Logical identifier of the resource. |
| `physicalResourceId` | string | body | no | length 1..2048 | Physical identifier of the resource. |
| `awsRegion` | string | body | no | pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Amazon Web Services region that owns the physical resource. |
| `awsAccountId` | string | body | no | pattern `^[0-9]{12}$` | Amazon Web Services account that owns the physical resource. |

Response (`DescribeAppVersionResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `physicalResource` | [PhysicalResource](shapes-1.md#physicalresource) | body |  | Defines a physical resource. A physical resource is a resource that exists in your account. It can be identified using an Amazon Resource Name (ARN) or a Resilience Hub-native identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppVersionResourcesResolutionStatus`

- Returns the resolution status for the specified resolution identifier for an application version. If `resolutionId` is not specified, the current resolution status is returned.
- HTTP: `POST /describe-app-version-resources-resolution-status` (success 200)
- CLI: `aws resiliencehub describe-app-version-resources-resolution-status`
- boto3: `describe_app_version_resources_resolution_status` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppVersionResourcesResolutionStatus`

Request (`DescribeAppVersionResourcesResolutionStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |
| `resolutionId` | string | body | no | length 1..255 | The identifier for a specific resolution. |

Response (`DescribeAppVersionResourcesResolutionStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `resolutionId` | string | body | length 1..255 | The identifier for a specific resolution. |
| `status` | [ResourceResolutionStatusType](shapes-1.md#resourceresolutionstatustype) | body |  | Status of the action. |
| `errorMessage` | string | body | length 1..500 | The returned error message for the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAppVersionTemplate`

- Describes details about an Resilience Hub application.
- HTTP: `POST /describe-app-version-template` (success 200)
- CLI: `aws resiliencehub describe-app-version-template`
- boto3: `describe_app_version_template` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeAppVersionTemplate`

Request (`DescribeAppVersionTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |

Response (`DescribeAppVersionTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `appTemplateBody` | string | body | length 0..409600; pattern `^[\w\s:,-\.'\/{}\[\]:"\\]+$` | A JSON string that provides information about your application structure. To learn more about the `appTemplateBody` template, see the sample template provided in the Examples section.<br>The `appTemplateBody` JSON string has the following structure:<br>- `resources`<br>The list of logical resources that must be included in the Resilience Hub application.<br>Type: Array<br>Note:<br>Don't add the resources that you want to exclude.<br>Each `resources` array item includes the following fields:<br>- `logicalResourceId`<br>Logical identifier of the resource.<br>Type: Object<br>Each `logicalResourceId` object includes the following fields:<br>- `identifier`<br>Identifier of the resource.<br>Type: String<br>- `logicalStackName`<br>The name of the CloudFormation stack this resource belongs to.<br>Type: String<br>- `resourceGroupName`<br>The name of the resource group this resource belongs to.<br>Type: String<br>- `terraformSourceName`<br>The name of the Terraform S3 state file this resource belongs to.<br>Type: String<br>- `eksSourceName`<br>Name of the Amazon Elastic Kubernetes Service cluster and namespace this resource belongs to.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format.<br>Type: String<br>- `type`<br>The type of resource.<br>Type: string<br>- `name`<br>The name of the resource.<br>Type: String<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"`<br>- `appComponents`<br>List of Application Components that this resource belongs to. If an Application Component is not part of the Resilience Hub application, it will be added.<br>Type: Array<br>Each `appComponents` array item includes the following fields:<br>- `name`<br>Name of the Application Component.<br>Type: String<br>- `type`<br>Type of Application Component. For more information about the types of Application Component, see [Grouping resources in an AppComponent](https://docs.aws.amazon.com/resilience-hub/latest/userguide/AppComponent.grouping.html).<br>Type: String<br>- `resourceNames`<br>The list of included resources that are assigned to the Application Component.<br>Type: Array of strings<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"`<br>- `excludedResources`<br>The list of logical resource identifiers to be excluded from the application.<br>Type: Array<br>Note:<br>Don't add the resources that you want to include.<br>Each `excludedResources` array item includes the following fields:<br>- `logicalResourceIds`<br>Logical identifier of the resource.<br>Type: Object<br>Note:<br>You can configure only one of the following fields:<br>- `logicalStackName`<br>- `resourceGroupName`<br>- `terraformSourceName`<br>- `eksSourceName`<br>Each `logicalResourceIds` object includes the following fields:<br>- `identifier`<br>Identifier of the resource.<br>Type: String<br>- `logicalStackName`<br>The name of the CloudFormation stack this resource belongs to.<br>Type: String<br>- `resourceGroupName`<br>The name of the resource group this resource belongs to.<br>Type: String<br>- `terraformSourceName`<br>The name of the Terraform S3 state file this resource belongs to.<br>Type: String<br>- `eksSourceName`<br>Name of the Amazon Elastic Kubernetes Service cluster and namespace this resource belongs to.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format.<br>Type: String<br>- `version`<br>Resilience Hub application version.<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDraftAppVersionResourcesImportStatus`

- Describes the status of importing resources to an application version.<br>Note:<br>If you get a 404 error with `ResourceImportStatusNotFoundAppMetadataException`, you must call `importResourcesToDraftAppVersion` after creating the application and before calling `describeDraftAppVersionResourcesImportStatus` to obtain the status.
- HTTP: `POST /describe-draft-app-version-resources-import-status` (success 200)
- CLI: `aws resiliencehub describe-draft-app-version-resources-import-status`
- boto3: `describe_draft_app_version_resources_import_status` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeDraftAppVersionResourcesImportStatus`

Request (`DescribeDraftAppVersionResourcesImportStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`DescribeDraftAppVersionResourcesImportStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `status` | [ResourceImportStatusType](shapes-1.md#resourceimportstatustype) | body |  | Status of the action. |
| `statusChangeTime` | timestamp | body |  | The time when the status last changed. |
| `errorMessage` | string | body | length 1..500 | The error message returned for the resource request. |
| `errorDetails` | list<[ErrorDetail](shapes-1.md#errordetail)> | body |  | List of errors that were encountered while importing resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeMetricsExport`

- Describes the metrics of the application configuration being exported.
- HTTP: `POST /describe-metrics-export` (success 200)
- CLI: `aws resiliencehub describe-metrics-export`
- boto3: `describe_metrics_export` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeMetricsExport`

Request (`DescribeMetricsExportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `metricsExportId` | string | body | yes | length 1..255 | Identifier of the metrics export task. |

Response (`DescribeMetricsExportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `metricsExportId` | string | body | length 1..255 | Identifier for the metrics export task. |
| `status` | [MetricsExportStatusType](shapes-1.md#metricsexportstatustype) | body |  | Indicates the status of the metrics export task. |
| `exportLocation` | [S3Location](shapes-1.md#s3location) | body |  | Specifies the name of the Amazon S3 bucket where the exported metrics is stored. |
| `errorMessage` | string | body | length 1..500 | Explains the error that occurred while exporting the metrics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeResiliencyPolicy`

- Describes a specified resiliency policy for an Resilience Hub application. The returned policy object includes creation time, data location constraints, the Amazon Resource Name (ARN) for the policy, tags, tier, and more.
- HTTP: `POST /describe-resiliency-policy` (success 200)
- CLI: `aws resiliencehub describe-resiliency-policy`
- boto3: `describe_resiliency_policy` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeResiliencyPolicy`

Request (`DescribeResiliencyPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:resiliency-policy/`policy-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`DescribeResiliencyPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [ResiliencyPolicy](shapes-1.md#resiliencypolicy) | body |  | Information about the specific resiliency policy, returned as an object. This object includes creation time, data location constraints, its name, description, tags, the recovery time objective (RTO) and recovery point objective (RPO) in seconds, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeResourceGroupingRecommendationTask`

- Describes the resource grouping recommendation tasks run by Resilience Hub for your application.
- HTTP: `POST /describe-resource-grouping-recommendation-task` (success 200)
- CLI: `aws resiliencehub describe-resource-grouping-recommendation-task`
- boto3: `describe_resource_grouping_recommendation_task` (client `resiliencehub`)
- IAM actions: `resiliencehub:DescribeResourceGroupingRecommendationTask`

Request (`DescribeResourceGroupingRecommendationTaskRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `groupingId` | string | body | no | length 1..255 | Identifier of the grouping recommendation task. |

Response (`DescribeResourceGroupingRecommendationTaskResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `groupingId` | string | body | length 1..255 | Identifier of the grouping recommendation task. |
| `status` | [ResourcesGroupingRecGenStatusType](shapes-1.md#resourcesgroupingrecgenstatustype) | body |  | Status of the action. |
| `errorMessage` | string | body | length 1..500 | Error that occurred while generating a grouping recommendation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportResourcesToDraftAppVersion`

- Imports resources to Resilience Hub application draft version from different input sources. For more information about the input sources supported by Resilience Hub, see [Discover the structure and describe your Resilience Hub application](https://docs.aws.amazon.com/resilience-hub/latest/userguide/discover-structure.html).
- HTTP: `POST /import-resources-to-draft-app-version` (success 200)
- CLI: `aws resiliencehub import-resources-to-draft-app-version`
- boto3: `import_resources_to_draft_app_version` (client `resiliencehub`)
- IAM actions: `resiliencehub:ImportResourcesToDraftAppVersion`

Request (`ImportResourcesToDraftAppVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `sourceArns` | list<string> | body | no |  | The Amazon Resource Names (ARNs) for the resources. |
| `terraformSources` | list<[TerraformSource](shapes-1.md#terraformsource)> | body | no |  | A list of terraform file s3 URLs you need to import. |
| `importStrategy` | [ResourceImportStrategyType](shapes-1.md#resourceimportstrategytype) | body | no |  | The import strategy you would like to set to import resources into Resilience Hub application. |
| `eksSources` | list<[EksSource](shapes-1.md#ekssource)> | body | no |  | The input sources of the Amazon Elastic Kubernetes Service resources you need to import. |

Response (`ImportResourcesToDraftAppVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `sourceArns` | list<string> | body |  | The Amazon Resource Names (ARNs) for the resources you have imported. |
| `status` | [ResourceImportStatusType](shapes-1.md#resourceimportstatustype) | body |  | Status of the action. |
| `terraformSources` | list<[TerraformSource](shapes-1.md#terraformsource)> | body |  | A list of terraform file s3 URLs you have imported. |
| `eksSources` | list<[EksSource](shapes-1.md#ekssource)> | body |  | The input sources of the Amazon Elastic Kubernetes Service resources you have imported. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAlarmRecommendations`

- Lists the alarm recommendations for an Resilience Hub application.
- HTTP: `POST /list-alarm-recommendations` (success 200)
- CLI: `aws resiliencehub list-alarm-recommendations`
- boto3: `list_alarm_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAlarmRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAlarmRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAlarmRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `alarmRecommendations` | list<[AlarmRecommendation](shapes-1.md#alarmrecommendation)> | body |  | The alarm recommendations for an Resilience Hub application, returned as an object. This object includes Application Component names, descriptions, information about whether a recommendation has already been implemented or not, prerequisites, and more. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppAssessmentComplianceDrifts`

- List of compliance drifts that were detected while running an assessment.
- HTTP: `POST /list-app-assessment-compliance-drifts` (success 200)
- CLI: `aws resiliencehub list-app-assessment-compliance-drifts`
- boto3: `list_app_assessment_compliance_drifts` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppAssessmentComplianceDrifts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppAssessmentComplianceDriftsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of compliance drifts requested. |

Response (`ListAppAssessmentComplianceDriftsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `complianceDrifts` | list<[ComplianceDrift](shapes-1.md#compliancedrift)> | body |  | Indicates compliance drifts (recovery time objective (RTO) and recovery point objective (RPO)) detected for an assessed entity. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppAssessmentResourceDrifts`

- List of resource drifts that were detected while running an assessment.
- HTTP: `POST /list-app-assessment-resource-drifts` (success 200)
- CLI: `aws resiliencehub list-app-assessment-resource-drifts`
- boto3: `list_app_assessment_resource_drifts` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppAssessmentResourceDrifts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceDrifts`

Request (`ListAppAssessmentResourceDriftsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of drift results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAppAssessmentResourceDriftsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceDrifts` | list<[ResourceDrift](shapes-1.md#resourcedrift)> | body |  | Indicates all the resource drifts detected for an assessed entity. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppAssessments`

- Lists the assessments for an Resilience Hub application. You can use request parameters to refine the results for the response object.
- HTTP: `GET /list-app-assessments` (success 200)
- CLI: `aws resiliencehub list-app-assessments`
- boto3: `list_app_assessments` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppAssessments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAppAssessmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | query `appArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `assessmentName` | string | query `assessmentName` | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name for the assessment. |
| `assessmentStatus` | list<[AssessmentStatus](shapes-1.md#assessmentstatus)> | query `assessmentStatus` | no | length 1..10 | The current status of the assessment for the resiliency policy. |
| `complianceStatus` | [ComplianceStatus](shapes-1.md#compliancestatus) | query `complianceStatus` | no |  | The current status of compliance for the resiliency policy. |
| `invoker` | [AssessmentInvoker](shapes-1.md#assessmentinvoker) | query `invoker` | no |  | Specifies the entity that invoked a specific assessment, either a `User` or the `System`. |
| `reverseOrder` | boolean | query `reverseOrder` | no |  | The default is to sort by ascending startTime. To sort by descending startTime, set reverseOrder to `true`. |
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAppAssessmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |
| `assessmentSummaries` | list<[AppAssessmentSummary](shapes-1.md#appassessmentsummary)> | body |  | The summaries for the specified assessments, returned as an object. This object includes application versions, associated Amazon Resource Numbers (ARNs), cost, messages, resiliency scores, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppComponentCompliances`

- Lists the compliances for an Resilience Hub Application Component.
- HTTP: `POST /list-app-component-compliances` (success 200)
- CLI: `aws resiliencehub list-app-component-compliances`
- boto3: `list_app_component_compliances` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppComponentCompliances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppComponentCompliancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`ListAppComponentCompliancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `componentCompliances` | list<[AppComponentCompliance](shapes-1.md#appcomponentcompliance)> | body |  | The compliances for an Resilience Hub Application Component, returned as an object. This object contains the names of the Application Components, compliances, costs, resiliency scores, outage scores, and more. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppComponentRecommendations`

- Lists the recommendations for an Resilience Hub Application Component.
- HTTP: `POST /list-app-component-recommendations` (success 200)
- CLI: `aws resiliencehub list-app-component-recommendations`
- boto3: `list_app_component_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppComponentRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppComponentRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAppComponentRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `componentRecommendations` | list<[ComponentRecommendation](shapes-1.md#componentrecommendation)> | body |  | The recommendations for an Resilience Hub Application Component, returned as an object. This object contains the names of the Application Components, configuration recommendations, and recommendation statuses. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppInputSources`

- Lists all the input sources of the Resilience Hub application. For more information about the input sources supported by Resilience Hub, see [Discover the structure and describe your Resilience Hub application](https://docs.aws.amazon.com/resilience-hub/latest/userguide/discover-structure.html).
- HTTP: `POST /list-app-input-sources` (success 200)
- CLI: `aws resiliencehub list-app-input-sources`
- boto3: `list_app_input_sources` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppInputSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppInputSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of input sources to be displayed per Resilience Hub application. |

Response (`ListAppInputSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appInputSources` | list<[AppInputSource](shapes-1.md#appinputsource)> | body |  | The list of Resilience Hub application input sources. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppVersionAppComponents`

- Lists all the Application Components in the Resilience Hub application.
- HTTP: `POST /list-app-version-app-components` (success 200)
- CLI: `aws resiliencehub list-app-version-app-components`
- boto3: `list_app_version_app_components` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppVersionAppComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppVersionAppComponentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | Version of the Application Component. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of Application Components to be displayed per Resilience Hub application version. |

Response (`ListAppVersionAppComponentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | Resilience Hub application version. |
| `appComponents` | list<[AppComponent](shapes-1.md#appcomponent)> | body |  | Defines an Application Component. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppVersionResourceMappings`

- Lists how the resources in an application version are mapped/sourced from. Mappings can be physical resource identifiers, CloudFormation stacks, resource-groups, or an application registry app.
- HTTP: `POST /list-app-version-resource-mappings` (success 200)
- CLI: `aws resiliencehub list-app-version-resource-mappings`
- boto3: `list_app_version_resource_mappings` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppVersionResourceMappings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppVersionResourceMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAppVersionResourceMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceMappings` | list<[ResourceMapping](shapes-1.md#resourcemapping)> | body |  | Mappings used to map logical resources from the template to physical resources. You can use the mapping type `CFN_STACK` if the application template uses a logical stack name. Or you can map individual resources by using the mapping type `RESOURCE`. We recommend using the mapping type `CFN_STACK` if the application is backed by a CloudFormation stack. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppVersionResources`

- Lists all the resources in an Resilience Hub application.
- HTTP: `POST /list-app-version-resources` (success 200)
- CLI: `aws resiliencehub list-app-version-resources`
- boto3: `list_app_version_resources` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppVersionResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppVersionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |
| `resolutionId` | string | body | no | length 1..255 | The identifier for a specific resolution. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListAppVersionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `physicalResources` | list<[PhysicalResource](shapes-1.md#physicalresource)> | body |  | The physical resources in the application version. |
| `resolutionId` | string | body | length 1..255 | The ID for a specific resolution. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAppVersions`

- Lists the different versions for the Resilience Hub applications.
- HTTP: `POST /list-app-versions` (success 200)
- CLI: `aws resiliencehub list-app-versions`
- boto3: `list_app_versions` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListAppVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAppVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `startTime` | timestamp | body | no |  | Lower limit of the time range to filter the application versions. |
| `endTime` | timestamp | body | no |  | Upper limit of the time range to filter the application versions. |

Response (`ListAppVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appVersions` | list<[AppVersionSummary](shapes-1.md#appversionsummary)> | body |  | The version of the application. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApps`

- Lists your Resilience Hub applications.<br>Note:<br>You can filter applications using only one filter at a time or without using any filter. If you try to filter applications using multiple filters, you will get the following error:<br>`An error occurred (ValidationException) when calling the ListApps operation: Only one filter is supported for this operation.`
- HTTP: `GET /list-apps` (success 200)
- CLI: `aws resiliencehub list-apps`
- boto3: `list_apps` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListApps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAppsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `name` | string | query `name` | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name for the one of the listed applications. |
| `appArn` | string | query `appArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `fromLastAssessmentTime` | timestamp | query `fromLastAssessmentTime` | no |  | Lower limit of the range that is used to filter applications based on their last assessment times. |
| `toLastAssessmentTime` | timestamp | query `toLastAssessmentTime` | no |  | Upper limit of the range that is used to filter the applications based on their last assessment times. |
| `reverseOrder` | boolean | query `reverseOrder` | no |  | The application list is sorted based on the values of `lastAppComplianceEvaluationTime` field. By default, application list is sorted in ascending order. To sort the application list in descending order, set this field to `True`. |
| `awsApplicationArn` | string | query `awsApplicationArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of Resource Groups group that is integrated with an AppRegistry application. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`ListAppsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appSummaries` | list<[AppSummary](shapes-1.md#appsummary)> | body |  | Summaries for the Resilience Hub application. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMetrics`

- Lists the metrics that can be exported.
- HTTP: `POST /list-metrics` (success 200)
- CLI: `aws resiliencehub list-metrics`
- boto3: `list_metrics` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `rows`
- Read-only

Request (`ListMetricsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `fields` | list<[Field](shapes-1.md#field)> | body | no | length 0..50 | Indicates the list of fields in the data source. |
| `dataSource` | string | body | no | length 1..255 | Indicates the data source of the metrics. |
| `conditions` | list<[Condition](shapes-1.md#condition)> | body | no | length 0..50 | Indicates the list of all the conditions that were applied on the metrics. |
| `sorts` | list<[Sort](shapes-1.md#sort)> | body | no | length 0..50 | (Optional) Indicates the order in which you want to sort the fields in the metrics. By default, the fields are sorted in the ascending order. |

Response (`ListMetricsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `rows` | list<list<string>> | body |  | Specifies all the list of metric values for each row of metrics. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendationTemplates`

- Lists the recommendation templates for the Resilience Hub applications.
- HTTP: `GET /list-recommendation-templates` (success 200)
- CLI: `aws resiliencehub list-recommendation-templates`
- boto3: `list_recommendation_templates` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListRecommendationTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListRecommendationTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `assessmentArn` | string | query `assessmentArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `reverseOrder` | boolean | query `reverseOrder` | no |  | The default is to sort by ascending startTime. To sort by descending startTime, set reverseOrder to `true`. |
| `status` | list<[RecommendationTemplateStatus](shapes-1.md#recommendationtemplatestatus)> | query `status` | no | length 1..4 | Status of the action. |
| `recommendationTemplateArn` | string | query `recommendationTemplateArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) for a recommendation template. |
| `name` | string | query `name` | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name for one of the listed recommendation templates. |
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListRecommendationTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |
| `recommendationTemplates` | list<[RecommendationTemplate](shapes-1.md#recommendationtemplate)> | body |  | The recommendation templates for the Resilience Hub applications. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResiliencyPolicies`

- Lists the resiliency policies for the Resilience Hub applications.
- HTTP: `GET /list-resiliency-policies` (success 200)
- CLI: `aws resiliencehub list-resiliency-policies`
- boto3: `list_resiliency_policies` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListResiliencyPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListResiliencyPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyName` | string | query `policyName` | no | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | Name of the resiliency policy. |
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListResiliencyPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resiliencyPolicies` | list<[ResiliencyPolicy](shapes-1.md#resiliencypolicy)> | body |  | The resiliency policies for the Resilience Hub applications. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceGroupingRecommendations`

- Lists the resource grouping recommendations suggested by Resilience Hub for your application.
- HTTP: `GET /list-resource-grouping-recommendations` (success 200)
- CLI: `aws resiliencehub list-resource-grouping-recommendations`
- boto3: `list_resource_grouping_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListResourceGroupingRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `groupingRecommendations`
- Read-only

Request (`ListResourceGroupingRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | query `appArn` | no | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of grouping recommendations to be displayed per Resilience Hub application. |

Response (`ListResourceGroupingRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `groupingRecommendations` | list<[GroupingRecommendation](shapes-1.md#groupingrecommendation)> | body |  | List of resource grouping recommendations generated by Resilience Hub. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSopRecommendations`

- Lists the standard operating procedure (SOP) recommendations for the Resilience Hub applications.
- HTTP: `POST /list-sop-recommendations` (success 200)
- CLI: `aws resiliencehub list-sop-recommendations`
- boto3: `list_sop_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListSopRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSopRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`ListSopRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |
| `sopRecommendations` | list<[SopRecommendation](shapes-1.md#soprecommendation)> | body |  | The standard operating procedure (SOP) recommendations for the Resilience Hub applications. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSuggestedResiliencyPolicies`

- Lists the suggested resiliency policies for the Resilience Hub applications.
- HTTP: `GET /list-suggested-resiliency-policies` (success 200)
- CLI: `aws resiliencehub list-suggested-resiliency-policies`
- boto3: `list_suggested_resiliency_policies` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListSuggestedResiliencyPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListSuggestedResiliencyPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListSuggestedResiliencyPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resiliencyPolicies` | list<[ResiliencyPolicy](shapes-1.md#resiliencypolicy)> | body |  | The suggested resiliency policies for the Resilience Hub applications. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for your resources in your Resilience Hub applications.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehub list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `resiliencehub`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The Amazon Resource Name (ARN) for a specific resource in your Resilience Hub application. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTestRecommendations`

- Lists the test recommendations for the Resilience Hub application.
- HTTP: `POST /list-test-recommendations` (success 200)
- CLI: `aws resiliencehub list-test-recommendations`
- boto3: `list_test_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListTestRecommendations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTestRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |
| `assessmentArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the assessment. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app-assessment/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |

Response (`ListTestRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |
| `testRecommendations` | list<[TestRecommendation](shapes-1.md#testrecommendation)> | body |  | The test recommendations for the Resilience Hub application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListUnsupportedAppVersionResources`

- Lists the resources that are not currently supported in Resilience Hub. An unsupported resource is a resource that exists in the object that was used to create an app, but is not supported by Resilience Hub.
- HTTP: `POST /list-unsupported-app-version-resources` (success 200)
- CLI: `aws resiliencehub list-unsupported-app-version-resources`
- boto3: `list_unsupported_app_version_resources` (client `resiliencehub`)
- IAM actions: `resiliencehub:ListUnsupportedAppVersionResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListUnsupportedAppVersionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |
| `resolutionId` | string | body | no | length 1..255 | The identifier for a specific resolution. |
| `nextToken` | string | body | no | pattern `^\S{1,2000}$` | Null, or the token from a previous call to get the next set of results. |
| `maxResults` | integer | body | no | range 1..100 | Maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved. |

Response (`ListUnsupportedAppVersionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `unsupportedResources` | list<[UnsupportedResource](shapes-1.md#unsupportedresource)> | body |  | The unsupported resources for the application. |
| `resolutionId` | string | body | length 1..255 | The identifier for a specific resolution. |
| `nextToken` | string | body | pattern `^\S{1,2000}$` | Token for the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PublishAppVersion`

- Publishes a new version of a specific Resilience Hub application.
- HTTP: `POST /publish-app-version` (success 200)
- CLI: `aws resiliencehub publish-app-version`
- boto3: `publish_app_version` (client `resiliencehub`)
- IAM actions: `resiliencehub:PublishAppVersion`

Request (`PublishAppVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `versionName` | string | body | no | pattern `^\S{1,50}$` | Name of the application version. |

Response (`PublishAppVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `identifier` | long | body |  | Identifier of the application version. |
| `versionName` | string | body | pattern `^\S{1,50}$` | Name of the application version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutDraftAppVersionTemplate`

- Adds or updates the app template for an Resilience Hub application draft version.
- HTTP: `POST /put-draft-app-version-template` (success 200)
- CLI: `aws resiliencehub put-draft-app-version-template`
- boto3: `put_draft_app_version_template` (client `resiliencehub`)
- IAM actions: `resiliencehub:PutDraftAppVersionTemplate`

Request (`PutDraftAppVersionTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appTemplateBody` | string | body | yes | length 0..409600; pattern `^[\w\s:,-\.'\/{}\[\]:"\\]+$` | A JSON string that provides information about your application structure. To learn more about the `appTemplateBody` template, see the sample template provided in the Examples section.<br>The `appTemplateBody` JSON string has the following structure:<br>- `resources`<br>The list of logical resources that must be included in the Resilience Hub application.<br>Type: Array<br>Note:<br>Don't add the resources that you want to exclude.<br>Each `resources` array item includes the following fields:<br>- `logicalResourceId`<br>Logical identifier of the resource.<br>Type: Object<br>Each `logicalResourceId` object includes the following fields:<br>- `identifier`<br>Identifier of the resource.<br>Type: String<br>- `logicalStackName`<br>The name of the CloudFormation stack this resource belongs to.<br>Type: String<br>- `resourceGroupName`<br>The name of the resource group this resource belongs to.<br>Type: String<br>- `terraformSourceName`<br>The name of the Terraform S3 state file this resource belongs to.<br>Type: String<br>- `eksSourceName`<br>Name of the Amazon Elastic Kubernetes Service cluster and namespace this resource belongs to.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format.<br>Type: String<br>- `type`<br>The type of resource.<br>Type: string<br>- `name`<br>The name of the resource.<br>Type: String<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"`<br>- `appComponents`<br>List of Application Components that this resource belongs to. If an Application Component is not part of the Resilience Hub application, it will be added.<br>Type: Array<br>Each `appComponents` array item includes the following fields:<br>- `name`<br>Name of the Application Component.<br>Type: String<br>- `type`<br>Type of Application Component. For more information about the types of Application Component, see [Grouping resources in an AppComponent](https://docs.aws.amazon.com/resilience-hub/latest/userguide/AppComponent.grouping.html).<br>Type: String<br>- `resourceNames`<br>The list of included resources that are assigned to the Application Component.<br>Type: Array of strings<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"`<br>- `excludedResources`<br>The list of logical resource identifiers to be excluded from the application.<br>Type: Array<br>Note:<br>Don't add the resources that you want to include.<br>Each `excludedResources` array item includes the following fields:<br>- `logicalResourceIds`<br>Logical identifier of the resource.<br>Type: Object<br>Note:<br>You can configure only one of the following fields:<br>- `logicalStackName`<br>- `resourceGroupName`<br>- `terraformSourceName`<br>- `eksSourceName`<br>Each `logicalResourceIds` object includes the following fields:<br>- `identifier`<br>Identifier of the resource.<br>Type: String<br>- `logicalStackName`<br>The name of the CloudFormation stack this resource belongs to.<br>Type: String<br>- `resourceGroupName`<br>The name of the resource group this resource belongs to.<br>Type: String<br>- `terraformSourceName`<br>The name of the Terraform S3 state file this resource belongs to.<br>Type: String<br>- `eksSourceName`<br>Name of the Amazon Elastic Kubernetes Service cluster and namespace this resource belongs to.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format.<br>Type: String<br>- `version`<br>Resilience Hub application version.<br>- `additionalInfo`<br>Additional configuration parameters for an Resilience Hub application. If you want to implement `additionalInfo` through the Resilience Hub console rather than using an API call, see [Configure the application configuration parameters](https://docs.aws.amazon.com/resilience-hub/latest/userguide/app-config-param.html).<br>Note:<br>Currently, this parameter accepts a key-value mapping (in a string format) of only one failover region and one associated account.<br>Key: `"failover-regions"`<br>Value: `"[{"region":"<REGION>", "accounts":[{"id":"<ACCOUNT_ID>"}]}]"` |

Response (`PutDraftAppVersionTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectResourceGroupingRecommendations`

- Rejects resource grouping recommendations.
- HTTP: `POST /reject-resource-grouping-recommendations` (success 200)
- CLI: `aws resiliencehub reject-resource-grouping-recommendations`
- boto3: `reject_resource_grouping_recommendations` (client `resiliencehub`)
- IAM actions: `resiliencehub:RejectResourceGroupingRecommendations`

Request (`RejectResourceGroupingRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `entries` | list<[RejectGroupingRecommendationEntry](shapes-1.md#rejectgroupingrecommendationentry)> | body | yes | length 1..30 | List of resource grouping recommendations you have selected to exclude from your application. |

Response (`RejectResourceGroupingRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `failedEntries` | list<[FailedGroupingRecommendationEntry](shapes-1.md#failedgroupingrecommendationentry)> | body |  | List of resource grouping recommendations that failed to get excluded in your application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveDraftAppVersionResourceMappings`

- Removes resource mappings from a draft application version.
- HTTP: `POST /remove-draft-app-version-resource-mappings` (success 200)
- CLI: `aws resiliencehub remove-draft-app-version-resource-mappings`
- boto3: `remove_draft_app_version_resource_mappings` (client `resiliencehub`)
- IAM actions: `resiliencehub:RemoveDraftAppVersionResourceMappings`

Request (`RemoveDraftAppVersionResourceMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `resourceNames` | list<string> | body | no |  | The names of the resources you want to remove from the resource mappings. |
| `logicalStackNames` | list<string> | body | no |  | The names of the CloudFormation stacks you want to remove from the resource mappings. |
| `appRegistryAppNames` | list<string> | body | no |  | The names of the registered applications you want to remove from the resource mappings. |
| `resourceGroupNames` | list<string> | body | no |  | The names of the resource groups you want to remove from the resource mappings. |
| `terraformSourceNames` | list<string> | body | no |  | The names of the Terraform sources you want to remove from the resource mappings. |
| `eksSourceNames` | list<string> | body | no |  | The names of the Amazon Elastic Kubernetes Service clusters and namespaces you want to remove from the resource mappings.<br>Note:<br>This parameter accepts values in "eks-cluster/namespace" format. |

Response (`RemoveDraftAppVersionResourceMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResolveAppVersionResources`

- Resolves the resources for an application version.
- HTTP: `POST /resolve-app-version-resources` (success 200)
- CLI: `aws resiliencehub resolve-app-version-resources`
- boto3: `resolve_app_version_resources` (client `resiliencehub`)
- IAM actions: `resiliencehub:ResolveAppVersionResources`

Request (`ResolveAppVersionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |

Response (`ResolveAppVersionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appArn` | string | body | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | pattern `^\S{1,50}$` | The version of the application. |
| `resolutionId` | string | body | length 1..255 | The identifier for a specific resolution. |
| `status` | [ResourceResolutionStatusType](shapes-1.md#resourceresolutionstatustype) | body |  | Status of the action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartAppAssessment`

- Creates a new application assessment for an application.
- HTTP: `POST /start-app-assessment` (success 200)
- CLI: `aws resiliencehub start-app-assessment`
- boto3: `start_app_assessment` (client `resiliencehub`)
- IAM actions: `resiliencehub:StartAppAssessment`, `resiliencehub:TagResource`

Request (`StartAppAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appArn` | string | body | yes | pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Amazon Resource Name (ARN) of the Resilience Hub application. The format for this ARN is: arn:`partition`:resiliencehub:`region`:`account`:app/`app-id`. For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference guide. |
| `appVersion` | string | body | yes | pattern `^\S{1,50}$` | The version of the application. |
| `assessmentName` | string | body | yes | pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` | The name for the assessment. |
| `clientToken` | string | body | no | length 1..63; pattern `^[A-Za-z0-9_.-]{0,63}$` | Used for an idempotency token. A client token is a unique, case-sensitive string of up to 64 ASCII characters. You should not reuse the same client token for other API requests. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive | Tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key/value pair. |

Response (`StartAppAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessment` | [AppAssessment](shapes-1.md#appassessment) | body |  | The assessment created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTagsForResource`: the entry lists `resiliencehub:ListTagsForResource`; the actions table links `resiliencehub:ListTagsForResource` to https://docs.aws.amazon.com/resilience-hub/v2/APIReference/API_ListTagsForResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resiliencehub/2020-04-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehub/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
