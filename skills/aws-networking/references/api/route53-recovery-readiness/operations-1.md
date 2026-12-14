---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-readiness/service/2019-12-02/route53-recovery-readiness-2019-12-02.json
---

# AWS Route53 Recovery Readiness operations (route53-recovery-readiness)

## Signature / Usage

Operations of `route53-recovery-readiness` (sdkId `Route53 Recovery Readiness`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCell`, built from the `smithy.api#http` trait; no values or body.

```http
POST /cells HTTP/1.1
```

## Options / Props

### `CreateCell`

- Creates a cell in an account.
- HTTP: `POST /cells` (success 200)
- CLI: `aws route53-recovery-readiness create-cell`
- boto3: `create_cell` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:CreateCell`, `route53-recovery-readiness:TagResource`

Request (`CreateCellRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CellName` | string | body | yes |  | The name of the cell to create. |
| `Cells` | list<string> | body | no |  | A list of cell Amazon Resource Names (ARNs) contained within this cell, for use in nested cells. For example, Availability Zones within specific Amazon Web Services Regions. |
| `Tags` | map<string, string> | body | no |  |  |

Response (`CreateCellResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CellArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the cell. |
| `CellName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the cell. |
| `Cells` | list<string> | body |  | A list of cell ARNs. |
| `ParentReadinessScopes` | list<string> | body |  | The readiness scope for the cell, which can be a cell Amazon Resource Name (ARN) or a recovery group ARN. This is a list but currently can have only one element. |
| `Tags` | map<string, string> | body |  | Tags on the resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCrossAccountAuthorization`

- Creates a cross-account readiness authorization. This lets you authorize another account to work with Route 53 Application Recovery Controller, for example, to check the readiness status of resources in a separate account.
- HTTP: `POST /crossaccountauthorizations` (success 200)
- CLI: `aws route53-recovery-readiness create-cross-account-authorization`
- boto3: `create_cross_account_authorization` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:CreateCrossAccountAuthorization`

Request (`CreateCrossAccountAuthorizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossAccountAuthorization` | string | body | yes |  | The cross-account authorization. |

Response (`CreateCrossAccountAuthorizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossAccountAuthorization` | string | body |  | The cross-account authorization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateReadinessCheck`

- Creates a readiness check in an account. A readiness check monitors a resource set in your application, such as a set of Amazon Aurora instances, that Application Recovery Controller is auditing recovery readiness for. The audits run once every minute on every resource that's associated with a readiness check.
- HTTP: `POST /readinesschecks` (success 200)
- CLI: `aws route53-recovery-readiness create-readiness-check`
- boto3: `create_readiness_check` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:CreateReadinessCheck`, `route53-recovery-readiness:TagResource`

Request (`CreateReadinessCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReadinessCheckName` | string | body | yes |  | The name of the readiness check to create. |
| `ResourceSetName` | string | body | yes |  | The name of the resource set to check. |
| `Tags` | map<string, string> | body | no |  |  |

Response (`CreateReadinessCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReadinessCheckArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) associated with a readiness check. |
| `ReadinessCheckName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of a readiness check. |
| `ResourceSet` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of the resource set to be checked. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecoveryGroup`

- Creates a recovery group in an account. A recovery group corresponds to an application and includes a list of the cells that make up the application.
- HTTP: `POST /recoverygroups` (success 200)
- CLI: `aws route53-recovery-readiness create-recovery-group`
- boto3: `create_recovery_group` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:CreateRecoveryGroup`, `route53-recovery-readiness:TagResource`

Request (`CreateRecoveryGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Cells` | list<string> | body | no |  | A list of the cell Amazon Resource Names (ARNs) in the recovery group. |
| `RecoveryGroupName` | string | body | yes |  | The name of the recovery group to create. |
| `Tags` | map<string, string> | body | no |  |  |

Response (`CreateRecoveryGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<string> | body |  | A list of a cell's Amazon Resource Names (ARNs). |
| `RecoveryGroupArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the recovery group. |
| `RecoveryGroupName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the recovery group. |
| `Tags` | map<string, string> | body |  | The tags associated with the recovery group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResourceSet`

- Creates a resource set. A resource set is a set of resources of one type that span multiple cells. You can associate a resource set with a readiness check to monitor the resources for failover readiness.
- HTTP: `POST /resourcesets` (success 200)
- CLI: `aws route53-recovery-readiness create-resource-set`
- boto3: `create_resource_set` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:CreateResourceSet`, `route53-recovery-readiness:TagResource`

Request (`CreateResourceSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceSetName` | string | body | yes |  | The name of the resource set to create. |
| `ResourceSetType` | string | body | yes | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | body | yes |  | A list of resource objects in the resource set. |
| `Tags` | map<string, string> | body | no |  | A tag to associate with the parameters for a resource set. |

Response (`CreateResourceSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the resource set. |
| `ResourceSetName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the resource set. |
| `ResourceSetType` | string | body | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | body |  | A list of resource objects. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCell`

- Delete a cell. When successful, the response code is 204, with no response body.
- HTTP: `DELETE /cells/{CellName}` (success 204)
- CLI: `aws route53-recovery-readiness delete-cell`
- boto3: `delete_cell` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:DeleteCell`

Request (`DeleteCellRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CellName` | string | uri | yes |  | The name of the cell. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCrossAccountAuthorization`

- Deletes cross account readiness authorization.
- HTTP: `DELETE /crossaccountauthorizations/{CrossAccountAuthorization}` (success 200)
- CLI: `aws route53-recovery-readiness delete-cross-account-authorization`
- boto3: `delete_cross_account_authorization` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:DeleteCrossAccountAuthorization`

Request (`DeleteCrossAccountAuthorizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossAccountAuthorization` | string | uri | yes |  | The cross-account authorization. |

Response (`DeleteCrossAccountAuthorizationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteReadinessCheck`

- Deletes a readiness check.
- HTTP: `DELETE /readinesschecks/{ReadinessCheckName}` (success 204)
- CLI: `aws route53-recovery-readiness delete-readiness-check`
- boto3: `delete_readiness_check` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:DeleteReadinessCheck`

Request (`DeleteReadinessCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReadinessCheckName` | string | uri | yes |  | Name of a readiness check. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRecoveryGroup`

- Deletes a recovery group.
- HTTP: `DELETE /recoverygroups/{RecoveryGroupName}` (success 204)
- CLI: `aws route53-recovery-readiness delete-recovery-group`
- boto3: `delete_recovery_group` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:DeleteRecoveryGroup`

Request (`DeleteRecoveryGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecoveryGroupName` | string | uri | yes |  | The name of a recovery group. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourceSet`

- Deletes a resource set.
- HTTP: `DELETE /resourcesets/{ResourceSetName}` (success 204)
- CLI: `aws route53-recovery-readiness delete-resource-set`
- boto3: `delete_resource_set` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:DeleteResourceSet`

Request (`DeleteResourceSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceSetName` | string | uri | yes |  | Name of a resource set. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetArchitectureRecommendations`

- Gets recommendations about architecture designs for improving resiliency for an application, based on a recovery group.
- HTTP: `GET /recoverygroups/{RecoveryGroupName}/architectureRecommendations` (success 200)
- CLI: `aws route53-recovery-readiness get-architecture-recommendations`
- boto3: `get_architecture_recommendations` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetArchitectureRecommendations`

Request (`GetArchitectureRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |
| `RecoveryGroupName` | string | uri | yes |  | The name of a recovery group. |

Response (`GetArchitectureRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LastAuditTimestamp` | timestamp | body |  | The time that a recovery group was last assessed for recommendations, in UTC ISO-8601 format. |
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Recommendations` | list<[Recommendation](shapes-1.md#recommendation)> | body |  | A list of the recommendations for the customer's application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCell`

- Gets information about a cell including cell name, cell Amazon Resource Name (ARN), ARNs of nested cells for this cell, and a list of those cell ARNs with their associated recovery group ARNs.
- HTTP: `GET /cells/{CellName}` (success 200)
- CLI: `aws route53-recovery-readiness get-cell`
- boto3: `get_cell` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetCell`

Request (`GetCellRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CellName` | string | uri | yes |  | The name of the cell. |

Response (`GetCellResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CellArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the cell. |
| `CellName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the cell. |
| `Cells` | list<string> | body |  | A list of cell ARNs. |
| `ParentReadinessScopes` | list<string> | body |  | The readiness scope for the cell, which can be a cell Amazon Resource Name (ARN) or a recovery group ARN. This is a list but currently can have only one element. |
| `Tags` | map<string, string> | body |  | Tags on the resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCellReadinessSummary`

- Gets readiness for a cell. Aggregates the readiness of all the resources that are associated with the cell into a single value.
- HTTP: `GET /cellreadiness/{CellName}` (success 200)
- CLI: `aws route53-recovery-readiness get-cell-readiness-summary`
- boto3: `get_cell_readiness_summary` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetCellReadinessSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReadinessChecks`, pageSize `MaxResults`

Request (`GetCellReadinessSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CellName` | string | uri | yes |  | The name of the cell. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`GetCellReadinessSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | body |  | The readiness at a cell level. |
| `ReadinessChecks` | list<[ReadinessCheckSummary](shapes-1.md#readinesschecksummary)> | body |  | Summaries for the readiness checks that make up the cell. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReadinessCheck`

- Gets details about a readiness check.
- HTTP: `GET /readinesschecks/{ReadinessCheckName}` (success 200)
- CLI: `aws route53-recovery-readiness get-readiness-check`
- boto3: `get_readiness_check` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetReadinessCheck`

Request (`GetReadinessCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReadinessCheckName` | string | uri | yes |  | Name of a readiness check. |

Response (`GetReadinessCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReadinessCheckArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) associated with a readiness check. |
| `ReadinessCheckName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of a readiness check. |
| `ResourceSet` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of the resource set to be checked. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReadinessCheckResourceStatus`

- Gets individual readiness status for a readiness check. To see the overall readiness status for a recovery group, that considers the readiness status for all the readiness checks in the recovery group, use GetRecoveryGroupReadinessSummary.
- HTTP: `GET /readinesschecks/{ReadinessCheckName}/resource/{ResourceIdentifier}/status` (success 200)
- CLI: `aws route53-recovery-readiness get-readiness-check-resource-status`
- boto3: `get_readiness_check_resource_status` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetReadinessCheckResourceStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rules`, pageSize `MaxResults`

Request (`GetReadinessCheckResourceStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |
| `ReadinessCheckName` | string | uri | yes |  | Name of a readiness check. |
| `ResourceIdentifier` | string | uri | yes |  | The resource identifier, which is the Amazon Resource Name (ARN) or the identifier generated for the resource by Application Recovery Controller (for example, for a DNS target resource). |

Response (`GetReadinessCheckResourceStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | body |  | The readiness at a rule level. |
| `Rules` | list<[RuleResult](shapes-1.md#ruleresult)> | body |  | Details of the rule's results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReadinessCheckStatus`

- Gets the readiness status for an individual readiness check. To see the overall readiness status for a recovery group, that considers the readiness status for all the readiness checks in a recovery group, use GetRecoveryGroupReadinessSummary.
- HTTP: `GET /readinesschecks/{ReadinessCheckName}/status` (success 200)
- CLI: `aws route53-recovery-readiness get-readiness-check-status`
- boto3: `get_readiness_check_status` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetReadinessCheckStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Resources`, pageSize `MaxResults`

Request (`GetReadinessCheckStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |
| `ReadinessCheckName` | string | uri | yes |  | Name of a readiness check. |

Response (`GetReadinessCheckStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Messages` | list<[Message](shapes-1.md#message)> | body |  | Top level messages for readiness check status |
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | body |  | The readiness at rule level. |
| `Resources` | list<[ResourceResult](shapes-1.md#resourceresult)> | body |  | Summary of the readiness of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryGroup`

- Gets details about a recovery group, including a list of the cells that are included in it.
- HTTP: `GET /recoverygroups/{RecoveryGroupName}` (success 200)
- CLI: `aws route53-recovery-readiness get-recovery-group`
- boto3: `get_recovery_group` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetRecoveryGroup`

Request (`GetRecoveryGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RecoveryGroupName` | string | uri | yes |  | The name of a recovery group. |

Response (`GetRecoveryGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<string> | body |  | A list of a cell's Amazon Resource Names (ARNs). |
| `RecoveryGroupArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the recovery group. |
| `RecoveryGroupName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the recovery group. |
| `Tags` | map<string, string> | body |  | The tags associated with the recovery group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryGroupReadinessSummary`

- Displays a summary of information about a recovery group's readiness status. Includes the readiness checks for resources in the recovery group and the readiness status of each one.
- HTTP: `GET /recoverygroupreadiness/{RecoveryGroupName}` (success 200)
- CLI: `aws route53-recovery-readiness get-recovery-group-readiness-summary`
- boto3: `get_recovery_group_readiness_summary` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetRecoveryGroupReadinessSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReadinessChecks`, pageSize `MaxResults`

Request (`GetRecoveryGroupReadinessSummaryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |
| `RecoveryGroupName` | string | uri | yes |  | The name of a recovery group. |

Response (`GetRecoveryGroupReadinessSummaryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Readiness` | [Readiness](shapes-1.md#readiness) | body |  | The readiness status at a recovery group level. |
| `ReadinessChecks` | list<[ReadinessCheckSummary](shapes-1.md#readinesschecksummary)> | body |  | Summaries of the readiness checks for the recovery group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourceSet`

- Displays the details about a resource set, including a list of the resources in the set.
- HTTP: `GET /resourcesets/{ResourceSetName}` (success 200)
- CLI: `aws route53-recovery-readiness get-resource-set`
- boto3: `get_resource_set` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:GetResourceSet`

Request (`GetResourceSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceSetName` | string | uri | yes |  | Name of a resource set. |

Response (`GetResourceSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the resource set. |
| `ResourceSetName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the resource set. |
| `ResourceSetType` | string | body | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | body |  | A list of resource objects. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCells`

- Lists the cells for an account.
- HTTP: `GET /cells` (success 200)
- CLI: `aws route53-recovery-readiness list-cells`
- boto3: `list_cells` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListCells`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Cells`, pageSize `MaxResults`

Request (`ListCellsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListCellsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<[CellOutput](shapes-1.md#celloutput)> | body |  | A list of cells. |
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCrossAccountAuthorizations`

- Lists the cross-account readiness authorizations that are in place for an account.
- HTTP: `GET /crossaccountauthorizations` (success 200)
- CLI: `aws route53-recovery-readiness list-cross-account-authorizations`
- boto3: `list_cross_account_authorizations` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListCrossAccountAuthorizations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CrossAccountAuthorizations`, pageSize `MaxResults`

Request (`ListCrossAccountAuthorizationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListCrossAccountAuthorizationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossAccountAuthorizations` | list<string> | body |  | A list of cross-account authorizations. |
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReadinessChecks`

- Lists the readiness checks for an account.
- HTTP: `GET /readinesschecks` (success 200)
- CLI: `aws route53-recovery-readiness list-readiness-checks`
- boto3: `list_readiness_checks` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListReadinessChecks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ReadinessChecks`, pageSize `MaxResults`

Request (`ListReadinessChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListReadinessChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `ReadinessChecks` | list<[ReadinessCheckOutput](shapes-1.md#readinesscheckoutput)> | body |  | A list of readiness checks associated with the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecoveryGroups`

- Lists the recovery groups in an account.
- HTTP: `GET /recoverygroups` (success 200)
- CLI: `aws route53-recovery-readiness list-recovery-groups`
- boto3: `list_recovery_groups` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListRecoveryGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecoveryGroups`, pageSize `MaxResults`

Request (`ListRecoveryGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListRecoveryGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `RecoveryGroups` | list<[RecoveryGroupOutput](shapes-1.md#recoverygroupoutput)> | body |  | A list of recovery groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceSets`

- Lists the resource sets in an account.
- HTTP: `GET /resourcesets` (success 200)
- CLI: `aws route53-recovery-readiness list-resource-sets`
- boto3: `list_resource_sets` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListResourceSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceSets`, pageSize `MaxResults`

Request (`ListResourceSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |

Response (`ListResourceSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `ResourceSets` | list<[ResourceSetOutput](shapes-1.md#resourcesetoutput)> | body |  | A list of resource sets associated with the account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRules`

- Lists all readiness rules, or lists the readiness rules for a specific resource type.
- HTTP: `GET /rules` (success 200)
- CLI: `aws route53-recovery-readiness list-rules`
- boto3: `list_rules` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rules`, pageSize `MaxResults`

Request (`ListRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The number of objects that you want to return with this call. |
| `NextToken` | string | query `nextToken` | no |  | The token that identifies which batch of results you want to see. |
| `ResourceType` | string | query `resourceType` | no |  | The resource type that a readiness rule applies to. |

Response (`ListRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token that identifies which batch of results you want to see. |
| `Rules` | list<[ListRulesOutput](shapes-1.md#listrulesoutput)> | body |  | A list of readiness rules for a specific resource type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResources`

- Lists the tags for a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-readiness list-tags-for-resources`
- boto3: `list_tags_for_resources` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:ListTagsForResources`

Request (`ListTagsForResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for a resource. |

Response (`ListTagsForResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds a tag to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws route53-recovery-readiness tag-resource`
- boto3: `tag_resource` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for a resource. |
| `Tags` | map<string, string> | body | yes |  |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws route53-recovery-readiness untag-resource`
- boto3: `untag_resource` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for a resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The keys for tags you add to resources. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCell`

- Updates a cell to replace the list of nested cells with a new list of nested cells.
- HTTP: `PUT /cells/{CellName}` (success 200)
- CLI: `aws route53-recovery-readiness update-cell`
- boto3: `update_cell` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:UpdateCell`

Request (`UpdateCellRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CellName` | string | uri | yes |  | The name of the cell. |
| `Cells` | list<string> | body | yes |  | A list of cell Amazon Resource Names (ARNs), which completely replaces the previous list. |

Response (`UpdateCellResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CellArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the cell. |
| `CellName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the cell. |
| `Cells` | list<string> | body |  | A list of cell ARNs. |
| `ParentReadinessScopes` | list<string> | body |  | The readiness scope for the cell, which can be a cell Amazon Resource Name (ARN) or a recovery group ARN. This is a list but currently can have only one element. |
| `Tags` | map<string, string> | body |  | Tags on the resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateReadinessCheck`

- Updates a readiness check.
- HTTP: `PUT /readinesschecks/{ReadinessCheckName}` (success 200)
- CLI: `aws route53-recovery-readiness update-readiness-check`
- boto3: `update_readiness_check` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:UpdateReadinessCheck`

Request (`UpdateReadinessCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReadinessCheckName` | string | uri | yes |  | Name of a readiness check. |
| `ResourceSetName` | string | body | yes |  | The name of the resource set to be checked. |

Response (`UpdateReadinessCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReadinessCheckArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) associated with a readiness check. |
| `ReadinessCheckName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of a readiness check. |
| `ResourceSet` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | Name of the resource set to be checked. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecoveryGroup`

- Updates a recovery group.
- HTTP: `PUT /recoverygroups/{RecoveryGroupName}` (success 200)
- CLI: `aws route53-recovery-readiness update-recovery-group`
- boto3: `update_recovery_group` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:UpdateRecoveryGroup`

Request (`UpdateRecoveryGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Cells` | list<string> | body | yes |  | A list of cell Amazon Resource Names (ARNs). This list completely replaces the previous list. |
| `RecoveryGroupName` | string | uri | yes |  | The name of a recovery group. |

Response (`UpdateRecoveryGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<string> | body |  | A list of a cell's Amazon Resource Names (ARNs). |
| `RecoveryGroupArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the recovery group. |
| `RecoveryGroupName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the recovery group. |
| `Tags` | map<string, string> | body |  | The tags associated with the recovery group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateResourceSet`

- Updates a resource set.
- HTTP: `PUT /resourcesets/{ResourceSetName}` (success 200)
- CLI: `aws route53-recovery-readiness update-resource-set`
- boto3: `update_resource_set` (client `route53-recovery-readiness`)
- IAM actions: `route53-recovery-readiness:UpdateResourceSet`

Request (`UpdateResourceSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceSetName` | string | uri | yes |  | Name of a resource set. |
| `ResourceSetType` | string | body | yes | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | body | yes |  | A list of resource objects. |

Response (`UpdateResourceSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceSetArn` | string | body | length 0..256 | The Amazon Resource Name (ARN) for the resource set. |
| `ResourceSetName` | string | body | length 0..64; pattern `^\A[a-zA-Z0-9_]+\z$` | The name of the resource set. |
| `ResourceSetType` | string | body | pattern `^AWS::[A-Za-z0-9]+::[A-Za-z0-9]+$` | The resource type of the resources in the resource set. Enter one of the following values for resource type:<br>AWS::ApiGateway::Stage, AWS::ApiGatewayV2::Stage, AWS::AutoScaling::AutoScalingGroup, AWS::CloudWatch::Alarm, AWS::EC2::CustomerGateway, AWS::DynamoDB::Table, AWS::EC2::Volume, AWS::ElasticLoadBalancing::LoadBalancer, AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::Lambda::Function, AWS::MSK::Cluster, AWS::RDS::DBCluster, AWS::Route53::HealthCheck, AWS::SQS::Queue, AWS::SNS::Topic, AWS::SNS::Subscription, AWS::EC2::VPC, AWS::EC2::VPNConnection, AWS::EC2::VPNGateway, AWS::Route53RecoveryReadiness::DNSTargetResource |
| `Resources` | list<[Resource](shapes-1.md#resource)> | body |  | A list of resource objects. |
| `Tags` | map<string, string> | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-readiness/service/2019-12-02/route53-recovery-readiness-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-readiness.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53-recovery-readiness/2019-12-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-readiness/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
