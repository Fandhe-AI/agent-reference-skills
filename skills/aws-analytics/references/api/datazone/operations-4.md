---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone operations (datazone) (part 4/5)

## Signature / Usage

Operations of `datazone` (sdkId `DataZone`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListNotifications`, built from the `smithy.api#http` trait; no values or body.

```http
GET /v2/domains/{domainIdentifier}/notifications HTTP/1.1
```

## Options / Props

### `ListNotifications`

- Lists all Amazon DataZone notifications.
- HTTP: `GET /v2/domains/{domainIdentifier}/notifications` (success 200)
- CLI: `aws datazone list-notifications`
- boto3: `list_notifications` (client `datazone`)
- IAM actions: `datazone:ListNotifications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `notifications`
- Read-only

Request (`ListNotificationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `type` | [NotificationType](shapes-2.md#notificationtype) | query `type` | yes |  | The type of notifications. |
| `afterTimestamp` | timestamp | query `afterTimestamp` | no |  | The time after which you want to list notifications. |
| `beforeTimestamp` | timestamp | query `beforeTimestamp` | no |  | The time before which you want to list notifications. |
| `subjects` | list<string> | query `subjects` | no |  | The subjects of notifications. |
| `taskStatus` | [TaskStatus](shapes-4.md#taskstatus) | query `taskStatus` | no |  | The task status of notifications. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of notifications to return in a single call to `ListNotifications`. When the number of notifications to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListNotifications` to list the next set of notifications. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of notifications is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notifications, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotifications` to list the next set of notifications. |

Response (`ListNotificationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notifications` | list<[NotificationOutput](shapes-4.md#notificationoutput)> | body |  | The results of the `ListNotifications` action. |
| `nextToken` | string | body | length 1..8192 | When the number of notifications is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of notifications, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListNotifications` to list the next set of notifications. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListPolicyGrants`

- Lists policy grants.
- HTTP: `GET /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/grants` (success 200)
- CLI: `aws datazone list-policy-grants`
- boto3: `list_policy_grants` (client `datazone`)
- IAM actions: `datazone:ListPolicyGrants`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `grantList`
- Read-only

Request (`ListPolicyGrantsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list policy grants. |
| `entityType` | [TargetEntityType](shapes-4.md#targetentitytype) | uri | yes |  | The type of entity for which you want to list policy grants. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity for which you want to list policy grants. |
| `policyType` | [ManagedPolicyType](shapes-2.md#managedpolicytype) | query `policyType` | yes |  | The type of policy that you want to list. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of grants to return in a single call to `ListPolicyGrants`. When the number of grants to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListPolicyGrants` to list the next set of grants. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of grants is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of grants, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListPolicyGrants` to list the next set of grants. |

Response (`ListPolicyGrantsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `grantList` | list<[PolicyGrantMember](shapes-4.md#policygrantmember)> | body |  | The results of this action - the listed grants. |
| `nextToken` | string | body | length 1..8192 | When the number of grants is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of grants, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListPolicyGrants` to list the next set of grants. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListProjectMemberships`

- Lists all members of the specified project.
- HTTP: `GET /v2/domains/{domainIdentifier}/projects/{projectIdentifier}/memberships` (success 200)
- CLI: `aws datazone list-project-memberships`
- boto3: `list_project_memberships` (client `datazone`)
- IAM actions: `datazone:ListProjectMemberships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `members`
- Read-only

Request (`ListProjectMembershipsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which you want to list project memberships. |
| `projectIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project whose memberships you want to list. |
| `sortBy` | [SortFieldProject](shapes-3.md#sortfieldproject) | query `sortBy` | no |  | The method by which you want to sort the project memberships. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order of the project memberships. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of memberships is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of memberships, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListProjectMemberships` to list the next set of memberships. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of memberships to return in a single call to `ListProjectMemberships`. When the number of memberships to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListProjectMemberships` to list the next set of memberships. |

Response (`ListProjectMembershipsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `members` | list<[ProjectMember](shapes-4.md#projectmember)> | body |  | The members of the project. |
| `nextToken` | string | body | length 1..8192 | When the number of memberships is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of memberships, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListProjectMemberships` to list the next set of memberships. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListProjectProfiles`

- Lists project profiles.
- HTTP: `GET /v2/domains/{domainIdentifier}/project-profiles` (success 200)
- CLI: `aws datazone list-project-profiles`
- boto3: `list_project_profiles` (client `datazone`)
- IAM actions: `datazone:ListProjectProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProjectProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to list project profiles. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of a project profile. |
| `sortBy` | [SortFieldProject](shapes-3.md#sortfieldproject) | query `sortBy` | no |  | Specifies by what to sort project profiles. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order of the project profiles. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of project profiles is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of project profiles, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjectProfiles to list the next set of project profiles. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of project profiles to return in a single call to ListProjectProfiles. When the number of project profiles to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next set of project profiles. |

Response (`ListProjectProfilesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ProjectProfileSummary](shapes-3.md#projectprofilesummary)> | body |  | The results of the ListProjectProfiles action. |
| `nextToken` | string | body | length 1..8192 | When the number of project profiles is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of project profiles, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjectProfiles to list the next set of project profiles. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListProjects`

- Lists Amazon DataZone projects.
- HTTP: `GET /v2/domains/{domainIdentifier}/projects` (success 200)
- CLI: `aws datazone list-projects`
- boto3: `list_projects` (client `datazone`)
- IAM actions: `datazone:ListProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProjectsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `userIdentifier` | string | query `userIdentifier` | no |  | The identifier of the Amazon DataZone user. |
| `groupIdentifier` | string | query `groupIdentifier` | no |  | The identifier of a group. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project. |
| `projectCategory` | string | query `projectCategory` | no |  | A parameter to filter projects by their category. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of projects is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of projects, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListProjects` to list the next set of projects. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of projects to return in a single call to `ListProjects`. When the number of projects to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListProjects` to list the next set of projects. |

Response (`ListProjectsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ProjectSummary](shapes-3.md#projectsummary)> | body |  | The results of the `ListProjects` action. |
| `nextToken` | string | body | length 1..8192 | When the number of projects is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of projects, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListProjects` to list the next set of projects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListRules`

- Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.
- HTTP: `GET /v2/domains/{domainIdentifier}/list-rules/{targetType}/{targetIdentifier}` (success 200)
- CLI: `aws datazone list-rules`
- boto3: `list_rules` (client `datazone`)
- IAM actions: `datazone:ListRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which the rules are to be listed. |
| `targetType` | [RuleTargetType](shapes-3.md#ruletargettype) | uri | yes |  | The target type of the rule. |
| `targetIdentifier` | string | uri | yes |  | The target ID of the rule. |
| `ruleType` | [RuleType](shapes-3.md#ruletype) | query `ruleType` | no |  | The type of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | query `ruleAction` | no |  | The action of the rule. |
| `projectIds` | list<string> | query `projectIds` | no |  | The IDs of projects in which rules are to be listed. |
| `assetTypes` | list<string> | query `assetTypes` | no |  | The asset types of the rule. |
| `dataProduct` | boolean | query `dataProduct` | no |  | The data product of the rule. |
| `includeCascaded` | boolean | query `includeCascaded` | no |  | Specifies whether to include cascading rules in the results. |
| `maxResults` | integer | query `maxResults` | no | range 25..50 | The maximum number of rules to return in a single call to `ListRules`. When the number of rules to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListRules` to list the next set of rules. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of rules is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of rules, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListRules` to list the next set of rules. |

Response (`ListRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[RuleSummary](shapes-3.md#rulesummary)> | body |  | The results of the `ListRules` action. |
| `nextToken` | string | body | length 1..8192 | When the number of rules is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of rules, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListRules` to list the next set of rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListSubscriptionGrants`

- Lists subscription grants.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscription-grants` (success 200)
- CLI: `aws datazone list-subscription-grants`
- boto3: `list_subscription_grants` (client `datazone`)
- IAM actions: `datazone:ListSubscriptionGrants`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSubscriptionGrantsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `environmentId` | string | query `environmentId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone environment. |
| `subscriptionTargetId` | string | query `subscriptionTargetId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription target. |
| `subscribedListingId` | string | query `subscribedListingId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscribed listing. |
| `subscriptionId` | string | query `subscriptionId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription. |
| `owningProjectId` | string | query `owningProjectId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the owning project of the subscription grants. |
| `owningIamPrincipalArn` | string | query `owningIamPrincipalArn` | no | length 1..255; pattern `^arn:aws[^:]*:iam::\d{12}:(role\|user)(/[\w+=,.@-]*)*/[\w+=,.@-]+$` | The ARN of the owning IAM principal. |
| `owningUserId` | string | query `owningUserId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning user. |
| `owningGroupId` | string | query `owningGroupId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning group. |
| `requesterId` | string | query `requesterId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user who submitted the originating subscription request. Use this parameter to list subscription grants that the caller submitted, either for themselves or on behalf of a group. |
| `sortBy` | [SortKey](shapes-3.md#sortkey) | query `sortBy` | no | deprecated: Results are always sorted by updatedAt | Specifies the way of sorting the results of this action. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order of this action. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of subscription grants to return in a single call to `ListSubscriptionGrants`. When the number of subscription grants to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListSubscriptionGrants` to list the next set of subscription grants. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of subscription grants is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription grants, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionGrants` to list the next set of subscription grants. |

Response (`ListSubscriptionGrantsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SubscriptionGrantSummary](shapes-4.md#subscriptiongrantsummary)> | body |  | The results of the `ListSubscriptionGrants` action. |
| `nextToken` | string | body | length 1..8192 | When the number of subscription grants is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription grants, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionGrants` to list the next set of subscription grants. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListSubscriptionRequests`

- Lists Amazon DataZone subscription requests.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscription-requests` (success 200)
- CLI: `aws datazone list-subscription-requests`
- boto3: `list_subscription_requests` (client `datazone`)
- IAM actions: `datazone:ListSubscriptionRequests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSubscriptionRequestsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | query `status` | no |  | Specifies the status of the subscription requests.<br>Note:<br>This is not a required parameter, but if not specified, by default, Amazon DataZone returns only `PENDING` subscription requests. |
| `subscribedListingId` | string | query `subscribedListingId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscribed listing. |
| `owningProjectId` | string | query `owningProjectId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project for the subscription requests. |
| `owningIamPrincipalArn` | string | query `owningIamPrincipalArn` | no | length 1..255; pattern `^arn:aws[^:]*:iam::\d{12}:(role\|user)(/[\w+=,.@-]*)*/[\w+=,.@-]+$` | The ARN of the owning IAM principal. |
| `approverProjectId` | string | query `approverProjectId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request approver's project. |
| `owningUserId` | string | query `owningUserId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning user. |
| `owningGroupId` | string | query `owningGroupId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning group. |
| `requesterId` | string | query `requesterId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user who submitted the originating subscription request. Use this parameter to list subscription requests that the caller submitted, either for themselves or on behalf of a group. |
| `sortBy` | [SortKey](shapes-3.md#sortkey) | query `sortBy` | no | deprecated: Results are always sorted by updatedAt | Specifies the way to sort the results of this action. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order for the results of this action. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of subscription requests to return in a single call to `ListSubscriptionRequests`. When the number of subscription requests to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListSubscriptionRequests` to list the next set of subscription requests. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of subscription requests is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription requests, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionRequests` to list the next set of subscription requests. |

Response (`ListSubscriptionRequestsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SubscriptionRequestSummary](shapes-4.md#subscriptionrequestsummary)> | body |  | The results of the `ListSubscriptionRequests` action. |
| `nextToken` | string | body | length 1..8192 | When the number of subscription requests is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription requests, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionRequests` to list the next set of subscription requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListSubscriptionTargets`

- Lists subscription targets in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets` (success 200)
- CLI: `aws datazone list-subscription-targets`
- boto3: `list_subscription_targets` (client `datazone`)
- IAM actions: `datazone:ListSubscriptionTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSubscriptionTargetsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain where you want to list subscription targets. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment where you want to list subscription targets. |
| `sortBy` | [SortKey](shapes-3.md#sortkey) | query `sortBy` | no |  | Specifies the way in which the results of this action are to be sorted. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order for the results of this action. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of subscription targets to return in a single call to `ListSubscriptionTargets`. When the number of subscription targets to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListSubscriptionTargets` to list the next set of subscription targets. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of subscription targets is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription targets, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionTargets` to list the next set of subscription targets. |

Response (`ListSubscriptionTargetsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SubscriptionTargetSummary](shapes-4.md#subscriptiontargetsummary)> | body |  | The results of the `ListSubscriptionTargets` action. |
| `nextToken` | string | body | length 1..8192 | When the number of subscription targets is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscription targets, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptionTargets` to list the next set of subscription targets. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListSubscriptions`

- Lists subscriptions in Amazon DataZone.
- HTTP: `GET /v2/domains/{domainIdentifier}/subscriptions` (success 200)
- CLI: `aws datazone list-subscriptions`
- boto3: `list_subscriptions` (client `datazone`)
- IAM actions: `datazone:ListSubscriptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSubscriptionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `subscriptionRequestIdentifier` | string | query `subscriptionRequestIdentifier` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request for the subscriptions that you want to list. |
| `status` | [SubscriptionStatus](shapes-4.md#subscriptionstatus) | query `status` | no |  | The status of the subscriptions that you want to list.<br>Note:<br>This is not a required parameter, but if not provided, by default, Amazon DataZone returns only `APPROVED` subscriptions. |
| `subscribedListingId` | string | query `subscribedListingId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscribed listing for the subscriptions that you want to list. |
| `owningProjectId` | string | query `owningProjectId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the owning project. |
| `owningIamPrincipalArn` | string | query `owningIamPrincipalArn` | no | length 1..255; pattern `^arn:aws[^:]*:iam::\d{12}:(role\|user)(/[\w+=,.@-]*)*/[\w+=,.@-]+$` | The ARN of the owning IAM principal. |
| `owningUserId` | string | query `owningUserId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning user. |
| `owningGroupId` | string | query `owningGroupId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The ID of the owning group. |
| `approverProjectId` | string | query `approverProjectId` | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project for the subscription's approver. |
| `requesterId` | string | query `requesterId` | no | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user who submitted the originating subscription request. Use this parameter to list subscriptions that the caller submitted, either for themselves or on behalf of a group. |
| `sortBy` | [SortKey](shapes-3.md#sortkey) | query `sortBy` | no | deprecated: Results are always sorted by updatedAt | Specifies the way in which the results of this action are to be sorted. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies the sort order for the results of this action. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of subscriptions to return in a single call to `ListSubscriptions`. When the number of subscriptions to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `ListSubscriptions` to list the next set of Subscriptions. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of subscriptions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscriptions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptions` to list the next set of subscriptions. |

Response (`ListSubscriptionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SubscriptionSummary](shapes-4.md#subscriptionsummary)> | body |  | The results of the `ListSubscriptions` action. |
| `nextToken` | string | body | length 1..8192 | When the number of subscriptions is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of subscriptions, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `ListSubscriptions` to list the next set of subscriptions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListTagsForResource`

- Lists tags for the specified resource in Amazon DataZone.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws datazone list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `datazone`)
- IAM actions: `datazone:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource whose tags you want to list. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The tags of the specified resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `ListTimeSeriesDataPoints`

- Lists time series data points.
- HTTP: `GET /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points` (success 200)
- CLI: `aws datazone list-time-series-data-points`
- boto3: `list_time_series_data_points` (client `datazone`)
- IAM actions: `datazone:ListTimeSeriesDataPoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListTimeSeriesDataPointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain that houses the assets for which you want to list time series data points. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to list data points. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | uri | yes |  | The type of the asset for which you want to list data points. |
| `formName` | string | query `formName` | yes | length 1..128 | The name of the time series data points form. |
| `startedAt` | timestamp | query `startedAt` | no |  | The timestamp at which the data points that you want to list started. |
| `endedAt` | timestamp | query `endedAt` | no |  | The timestamp at which the data points that you wanted to list ended. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of data points is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data points, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When the number of data points to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points. |

Response (`ListTimeSeriesDataPointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[TimeSeriesDataPointSummaryFormOutput](shapes-4.md#timeseriesdatapointsummaryformoutput)> | body |  | The results of the ListTimeSeriesDataPoints action. |
| `nextToken` | string | body | length 1..8192 | When the number of data points is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data points, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `PostLineageEvent`

- Posts a data lineage event.
- HTTP: `POST /v2/domains/{domainIdentifier}/lineage/events` (success 200)
- CLI: `aws datazone post-lineage-event`
- boto3: `post_lineage_event` (client `datazone`)
- IAM actions: `datazone:PostLineageEvent`
- Idempotent

Request (`PostLineageEventInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to post a data lineage event. |
| `event` | blob | payload | yes | length ..300000; sensitive | The data lineage event that you want to post. Only open-lineage run event are supported as events. |
| `clientToken` | string | header `Client-Token` | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`PostLineageEventOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{14}$` | The ID of the lineage event. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `PostTimeSeriesDataPoints`

- Posts time series data points to Amazon DataZone for the specified asset.
- HTTP: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/time-series-data-points` (success 201)
- CLI: `aws datazone post-time-series-data-points`
- boto3: `post_time_series_data_points` (client `datazone`)
- IAM actions: `datazone:PostTimeSeriesDataPoints`
- Idempotent

Request (`PostTimeSeriesDataPointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which you want to post time series data points. |
| `entityIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to post time series data points. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | uri | yes |  | The type of the asset for which you want to post data points. |
| `forms` | list<[TimeSeriesDataPointFormInput](shapes-4.md#timeseriesdatapointforminput)> | body | yes |  | The forms that contain the data points that you want to post. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`PostTimeSeriesDataPointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which you want to post time series data points. |
| `entityId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset for which you want to post time series data points. |
| `entityType` | [TimeSeriesEntityType](shapes-4.md#timeseriesentitytype) | body |  | The type of the asset for which you want to post data points. |
| `forms` | list<[TimeSeriesDataPointFormOutput](shapes-4.md#timeseriesdatapointformoutput)> | body |  | The forms that contain the data points that you have posted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `PutDataExportConfiguration`

- Creates data export configuration details.<br>If you want to temporarily disable export and later re-enable it for the same domain, use the `--no-enable-export` flag to disable and the `--enable-export` flag to re-enable. This preserves the configuration and allows you to re-enable export without deleting S3 table.<br>Note:<br>You can enable asset metadata export for only one domain per account per Region. To enable export for a different domain, complete the following steps:<br>- Delete the export configuration for the currently enabled domain using the DeleteDataExportConfiguration operation.<br>- Delete the asset S3 table under the aws-sagemaker-catalog S3 table bucket. We recommend backing up the S3 table before deletion.<br>- Call the PutDataExportConfiguration API to enable export for the new domain.
- HTTP: `PUT /v2/domains/{domainIdentifier}/data-export-configuration`
- CLI: `aws datazone put-data-export-configuration`
- boto3: `put_data_export_configuration` (client `datazone`)
- IAM actions: `datazone:PutDataExportConfiguration`
- Idempotent

Request (`PutDataExportConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID for which you want to create data export configuration details. |
| `enableExport` | boolean | body | yes |  | Specifies that the export is to be enabled as part of creating data export configuration details. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration as part of creating data export configuration details.<br>The KMS key provided here as part of encryptionConfiguration must have the required permissions as described in [KMS permissions for exporting asset metadata in Amazon SageMaker Unified Studio](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/adminguide/sagemaker-unified-studio-export-asset-metadata-kms-permissions.html). |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`PutDataExportConfigurationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `PutEnvironmentBlueprintConfiguration`

- Writes the configuration for the specified environment blueprint in Amazon DataZone.
- HTTP: `PUT /v2/domains/{domainIdentifier}/environment-blueprint-configurations/{environmentBlueprintIdentifier}` (success 200)
- CLI: `aws datazone put-environment-blueprint-configuration`
- boto3: `put_environment_blueprint_configuration` (client `datazone`)
- IAM actions: `datazone:PutEnvironmentBlueprintConfiguration`, `iam:PassRole`
- Idempotent

Request (`PutEnvironmentBlueprintConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `environmentBlueprintIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment blueprint. |
| `provisioningRoleArn` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the provisioning role. |
| `manageAccessRoleArn` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the manage access role. |
| `environmentRolePermissionBoundary` | string | body | no | pattern `^arn:aws[^:]*:iam::(aws\|\d{12}):policy/[\w+=,.@-]*$` | The environment role permissions boundary. |
| `enabledRegions` | list<string> | body | yes | length 0.. | Specifies the enabled Amazon Web Services Regions. |
| `regionalParameters` | map<string, map<string, string>> | body | no |  | The regional parameters in the environment blueprint. |
| `resourceConfigurations` | list<[PutResourceConfiguration](shapes-3.md#putresourceconfiguration)> | body | no | length 0..10 | The resource configurations of the environment blueprint. |
| `allowUserProvidedConfigurations` | boolean | body | no |  | Specifies whether user-provided resource configurations are allowed for the environment blueprint. |
| `globalParameters` | map<string, string> | body | no |  | Region-agnostic environment blueprint parameters. |
| `provisioningConfigurations` | list<[ProvisioningConfiguration](shapes-3.md#provisioningconfiguration)> | body | no |  | The provisioning configuration of a blueprint. |

Response (`PutEnvironmentBlueprintConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment blueprint. |
| `provisioningRoleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the provisioning role. |
| `environmentRolePermissionBoundary` | string | body | pattern `^arn:aws[^:]*:iam::(aws\|\d{12}):policy/[\w+=,.@-]*$` | The environment role permissions boundary. |
| `manageAccessRoleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The ARN of the manage access role. |
| `enabledRegions` | list<string> | body | length 0.. | Specifies the enabled Amazon Web Services Regions. |
| `regionalParameters` | map<string, map<string, string>> | body |  | The regional parameters in the environment blueprint. |
| `allowUserProvidedConfigurations` | boolean | body |  | Specifies whether user-provided resource configurations are allowed for the environment blueprint. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment blueprint was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the environment blueprint was updated. |
| `resourceConfigurations` | list<[ResourceConfiguration](shapes-3.md#resourceconfiguration)> | body | length 0..10 | The resource configurations of the environment blueprint. |
| `provisioningConfigurations` | list<[ProvisioningConfiguration](shapes-3.md#provisioningconfiguration)> | body |  | The provisioning configuration of a blueprint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `QueryGraph`

- Queries entities in the graph store.
- HTTP: `POST /v2/domains/{domainIdentifier}/graph/query` (success 200)
- CLI: `aws datazone query-graph`
- boto3: `query_graph` (client `datazone`)
- IAM actions: `datazone:QueryGraph`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`QueryGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `match` | list<[MatchClause](shapes-3.md#matchclause)> | body | yes | length 2..2 | List of query match clauses. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of entities to return in a single call to `QueryGraph`. When the number of entities to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `QueryGraph` to list the next set of entities. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | When the number of entities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of entities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `QueryGraph` to list the next set of entities. |
| `additionalAttributes` | [AdditionalAttributes](shapes-1.md#additionalattributes) | body | no |  | Additional details on the queried entity that can be requested in the response. |

Response (`QueryGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ResultItem](shapes-3.md#resultitem)> | body |  | The results of the `QueryGraph` action. |
| `nextToken` | string | body | length 1..8192 | When the number of entities is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of entities, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `QueryGraph` to list the next set of entities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RejectPredictions`

- Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.
- HTTP: `PUT /v2/domains/{domainIdentifier}/assets/{identifier}/reject-predictions` (success 200)
- CLI: `aws datazone reject-predictions`
- boto3: `reject_predictions` (client `datazone`)
- IAM actions: `datazone:RejectPredictions`
- Idempotent

Request (`RejectPredictionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the prediction. |
| `revision` | string | query `revision` | no | length 1..64 | The revision that is to be made to the asset. |
| `rejectRule` | [RejectRule](shapes-3.md#rejectrule) | body | no |  | Specifies the rule (or the conditions) under which a prediction can be rejected. |
| `rejectChoices` | list<[RejectChoice](shapes-3.md#rejectchoice)> | body | no |  | Specifies the prediction (aka, the automatically generated piece of metadata) and the target (for example, a column name) that can be rejected. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`RejectPredictionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain. |
| `assetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `assetRevision` | string | body | length 1..64 | The revision that is to be made to the asset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RejectSubscriptionRequest`

- Rejects the specified subscription request.
- HTTP: `PUT /v2/domains/{domainIdentifier}/subscription-requests/{identifier}/reject` (success 200)
- CLI: `aws datazone reject-subscription-request`
- boto3: `reject_subscription_request` (client `datazone`)
- IAM actions: `datazone:RejectSubscriptionRequest`
- Idempotent

Request (`RejectSubscriptionRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the subscription request was rejected. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request that was rejected. |
| `decisionComment` | string | body | no | length 1..4096; sensitive | The decision comment of the rejected subscription request. |

Response (`RejectSubscriptionRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request that was rejected. |
| `createdBy` | string | body |  | The timestamp of when the subscription request was rejected. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription request. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the subscription request was rejected. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | body |  | The status of the subscription request. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription request was rejected. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription request was updated. |
| `requestReason` | string | body | length 1..4096; sensitive | The reason for the subscription request. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | body | length 1..1 | The subscribed principals of the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | body | length 1..1 | The subscribed listings of the subscription request. |
| `reviewerId` | string | body |  | The identifier of the subscription request reviewer. |
| `decisionComment` | string | body | length 1..4096; sensitive | The decision comment of the rejected subscription request. |
| `existingSubscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataForms` | list<[FormOutput](shapes-1.md#formoutput)> | body |  | Metadata forms included in the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which subscription grants for this subscription request are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RemoveEntityOwner`

- Removes an owner from an entity.
- HTTP: `POST /v2/domains/{domainIdentifier}/entities/{entityType}/{entityIdentifier}/removeOwner` (success 204)
- CLI: `aws datazone remove-entity-owner`
- boto3: `remove_entity_owner` (client `datazone`)
- IAM actions: `datazone:RemoveEntityOwner`
- Idempotent

Request (`RemoveEntityOwnerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to remove an owner from an entity. |
| `entityType` | [DataZoneEntityType](shapes-1.md#datazoneentitytype) | uri | yes |  | The type of the entity from which you want to remove an owner. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity from which you want to remove an owner. |
| `owner` | [OwnerProperties](shapes-2.md#ownerproperties) | body | yes |  | The owner that you want to remove from an entity. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`RemoveEntityOwnerOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RemovePolicyGrant`

- Removes a policy grant.
- HTTP: `POST /v2/domains/{domainIdentifier}/policies/managed/{entityType}/{entityIdentifier}/removeGrant` (success 204)
- CLI: `aws datazone remove-policy-grant`
- boto3: `remove_policy_grant` (client `datazone`)
- IAM actions: `datazone:RemovePolicyGrant`
- Idempotent

Request (`RemovePolicyGrantInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to remove a policy grant. |
| `entityType` | [TargetEntityType](shapes-4.md#targetentitytype) | uri | yes |  | The type of the entity from which you want to remove a policy grant. |
| `entityIdentifier` | string | uri | yes |  | The ID of the entity from which you want to remove a policy grant. |
| `policyType` | [ManagedPolicyType](shapes-2.md#managedpolicytype) | body | yes |  | The type of the policy that you want to remove. |
| `principal` | [PolicyGrantPrincipal](shapes-4.md#policygrantprincipal) | body | yes |  | The principal from which you want to remove a policy grant. |
| `grantIdentifier` | string | body | no | pattern `^[A-Za-z0-9+/]{10}$` | The ID of the policy grant that is to be removed from a specified entity. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`RemovePolicyGrantOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `RevokeSubscription`

- Revokes a specified subscription in Amazon DataZone.
- HTTP: `PUT /v2/domains/{domainIdentifier}/subscriptions/{identifier}/revoke` (success 200)
- CLI: `aws datazone revoke-subscription`
- boto3: `revoke_subscription` (client `datazone`)
- IAM actions: `datazone:RevokeSubscription`
- Idempotent

Request (`RevokeSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain where you want to revoke a subscription. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the revoked subscription. |
| `retainPermissions` | boolean | body | no |  | Specifies whether permissions are retained when the subscription is revoked. |

Response (`RevokeSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the revoked subscription. |
| `createdBy` | string | body |  | The identifier of the user who revoked the subscription. |
| `updatedBy` | string | body |  | The Amazon DataZone user who revoked the subscription. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain where you want to revoke a subscription. |
| `status` | [SubscriptionStatus](shapes-4.md#subscriptionstatus) | body |  | The status of the revoked subscription. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription was revoked. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription was revoked. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The subscribed principal of the revoked subscription. |
| `subscribedListing` | [SubscribedListing](shapes-3.md#subscribedlisting) | body |  | The subscribed listing of the revoked subscription. |
| `subscriptionRequestId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request for the revoked subscription. |
| `retainPermissions` | boolean | body |  | Specifies whether permissions are retained when the subscription is revoked. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which grants for this subscription are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `Search`

- Searches for assets in Amazon DataZone.<br>Search in Amazon DataZone is a powerful capability that enables users to discover and explore data assets, glossary terms, and data products across their organization. It provides both basic and advanced search functionality, allowing users to find resources based on names, descriptions, metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The search functionality is essential for making the wealth of data resources in an organization discoverable and usable, helping users find the right data for their needs quickly and efficiently.<br>Many search commands in Amazon DataZone are paginated, including `search` and `search-types`. When the result set is large, Amazon DataZone returns a `nextToken` in the response. This token can be used to retrieve the next page of results.<br>Prerequisites:<br>- The --domain-identifier must refer to an existing Amazon DataZone domain.<br>- --search-scope must be one of: ASSET, GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY.<br>- The user must have search permissions in the specified domain.<br>- If using --filters, ensure that the JSON is well-formed and that each filter includes valid attribute and value keys.<br>- For paginated results, be prepared to use --next-token to fetch additional pages.<br>To run a standard free-text search, the `searchText` parameter must be supplied. By default, all searchable fields are indexed for semantic search and will return semantic matches for SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the [CreateFormType API documentation](https://docs.aws.amazon.com/datazone/latest/APIReference/API_CreateFormType.html). To run a lexical search query, enclose the query with double quotes (""). This will disable semantic search even for fields that have semantic search enabled and will only return results that contain the keywords wrapped by double quotes (order of tokens in the query is not enforced). Free-text search is supported for all attributes annotated with @amazon.datazone#searchable.<br>To run a filtered search, provide filter clause using the `filters` parameter. To filter on glossary terms, use the special attribute `__DataZoneGlossaryTerms`. To filter on an indexed numeric attribute (i.e., a numeric attribute annotated with `@amazon.datazone#sortable`), provide a filter using the `intValue` parameter. The filters parameter can also be used to run more advanced free-text searches that target specific attributes (attributes must be annotated with `@amazon.datazone#searchable` for free-text search). Create/update timestamp filtering is supported using the special `creationTime`/`lastUpdatedTime` attributes. Filter types can be mixed and matched to power complex queries.<br>To find out whether an attribute has been annotated and indexed for a given search type, use the GetFormType API to retrieve the form containing the attribute.
- HTTP: `POST /v2/domains/{domainIdentifier}/search` (success 200)
- CLI: `aws datazone search`
- boto3: `search` (client `datazone`)
- IAM actions: `datazone:Search`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`SearchInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `owningProjectIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the owning project specified for the search. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call to `Search`. When the number of results to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `Search` to list the next set of results. |
| `nextToken` | string | body | no | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `Search` to list the next set of results. |
| `searchScope` | [InventorySearchScope](shapes-2.md#inventorysearchscope) | body | yes |  | The scope of the search. |
| `searchText` | string | body | no | length 1..512 | Specifies the text for which to search. |
| `searchIn` | list<[SearchInItem](shapes-3.md#searchinitem)> | body | no | length 1..10 | The details of the search. |
| `filters` | [FilterClause](shapes-1.md#filterclause) | body | no |  | Specifies the search filters. |
| `sort` | [SearchSort](shapes-3.md#searchsort) | body | no |  | Specifies the way in which the search results are to be sorted. |
| `additionalAttributes` | list<[SearchOutputAdditionalAttribute](shapes-3.md#searchoutputadditionalattribute)> | body | no |  | Specifies additional attributes for the `Search` action. |

Response (`SearchOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SearchInventoryResultItem](shapes-4.md#searchinventoryresultitem)> | body |  | The results of the `Search` action. |
| `nextToken` | string | body | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `Search` to list the next set of results. |
| `totalMatchCount` | integer | body |  | Total number of search results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `SearchGroupProfiles`

- Searches group profiles in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/search-group-profiles` (success 200)
- CLI: `aws datazone search-group-profiles`
- boto3: `search_group_profiles` (client `datazone`)
- IAM actions: `datazone:SearchGroupProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`SearchGroupProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which you want to search group profiles. |
| `groupType` | [GroupSearchType](shapes-2.md#groupsearchtype) | body | yes |  | The group type for which to search. |
| `searchText` | string | body | no | length 0..1024; sensitive | Specifies the text for which to search. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call to `SearchGroupProfiles`. When the number of results to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `SearchGroupProfiles` to list the next set of results. |
| `nextToken` | string | body | no | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchGroupProfiles` to list the next set of results. |

Response (`SearchGroupProfilesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[GroupProfileSummary](shapes-2.md#groupprofilesummary)> | body |  | The results of the `SearchGroupProfiles` action. |
| `nextToken` | string | body | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchGroupProfiles` to list the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `SearchListings`

- Searches listings in Amazon DataZone.<br>SearchListings is a powerful capability that enables users to discover and explore published assets and data products across their organization. It provides both basic and advanced search functionality, allowing users to find resources based on names, descriptions, metadata, and other attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or status. This API is essential for making the wealth of data resources in an organization discoverable and usable, helping users find the right data for their needs quickly and efficiently.<br>SearchListings returns results in a paginated format. When the result set is large, the response will include a nextToken, which can be used to retrieve the next page of results.<br>The SearchListings API gives users flexibility in specifying what kind of search is run.<br>To run a standard free-text search, the `searchText` parameter must be supplied. By default, all searchable fields are indexed for semantic search and will return semantic matches for SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the [CreateFormType API documentation](https://docs.aws.amazon.com/datazone/latest/APIReference/API_CreateFormType.html). To run a lexical search query, enclose the query with double quotes (""). This will disable semantic search even for fields that have semantic search enabled and will only return results that contain the keywords wrapped by double quotes (order of tokens in the query is not enforced). Free-text search is supported for all attributes annotated with @amazon.datazone#searchable.<br>To run a filtered search, provide filter clause using the `filters` parameter. To filter on glossary terms, use the special attribute `__DataZoneGlossaryTerms`. To filter on an indexed numeric attribute (i.e., a numeric attribute annotated with `@amazon.datazone#sortable`), provide a filter using the `intValue` parameter. The filters parameter can also be used to run more advanced free-text searches that target specific attributes (attributes must be annotated with `@amazon.datazone#searchable` for free-text search). Create/update timestamp filtering is supported using the special `creationTime`/`lastUpdatedTime` attributes. Filter types can be mixed and matched to power complex queries.<br>To find out whether an attribute has been annotated and indexed for a given search type, use the GetFormType API to retrieve the form containing the attribute.
- HTTP: `POST /v2/domains/{domainIdentifier}/listings/search` (success 200)
- CLI: `aws datazone search-listings`
- boto3: `search_listings` (client `datazone`)
- IAM actions: `datazone:SearchListings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`SearchListingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which to search listings. |
| `searchText` | string | body | no | length ..512 | Specifies the text for which to search. |
| `searchIn` | list<[SearchInItem](shapes-3.md#searchinitem)> | body | no | length 1..10 | The details of the search. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call to `SearchListings`. When the number of results to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `SearchListings` to list the next set of results. |
| `nextToken` | string | body | no | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchListings` to list the next set of results. |
| `filters` | [FilterClause](shapes-1.md#filterclause) | body | no |  | Specifies the filters for the search of listings. |
| `aggregations` | list<[AggregationListItem](shapes-1.md#aggregationlistitem)> | body | no | length 1..10 | Enables you to specify one or more attributes to compute and return counts grouped by field values. |
| `sort` | [SearchSort](shapes-3.md#searchsort) | body | no |  | Specifies the way for sorting the search results. |
| `additionalAttributes` | list<[SearchOutputAdditionalAttribute](shapes-3.md#searchoutputadditionalattribute)> | body | no |  | Specifies additional attributes for the search. |

Response (`SearchListingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SearchResultItem](shapes-4.md#searchresultitem)> | body |  | The results of the `SearchListings` action. |
| `nextToken` | string | body | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchListings` to list the next set of results. |
| `totalMatchCount` | integer | body |  | Total number of search results. |
| `aggregates` | list<[AggregationOutput](shapes-1.md#aggregationoutput)> | body |  | Contains computed counts grouped by field values based on the requested aggregation attributes for the matching listings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `SearchTypes`

- Searches for types in Amazon DataZone.<br>Prerequisites:<br>- The --domain-identifier must refer to an existing Amazon DataZone domain.<br>- --search-scope must be one of the valid values including: ASSET_TYPE, GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE.<br>- The --managed flag must be present without a value.<br>- The user must have permissions for form or asset types in the domain.<br>- If using --filters, ensure that the JSON is valid.<br>- Filters contain correct structure (attribute, value, operator).
- HTTP: `POST /v2/domains/{domainIdentifier}/types-search` (success 200)
- CLI: `aws datazone search-types`
- boto3: `search_types` (client `datazone`)
- IAM actions: `datazone:SearchTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`SearchTypesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to invoke the `SearchTypes` action. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call to `SearchTypes`. When the number of results to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `SearchTypes` to list the next set of results. |
| `nextToken` | string | body | no | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchTypes` to list the next set of results. |
| `searchScope` | [TypesSearchScope](shapes-4.md#typessearchscope) | body | yes |  | Specifies the scope of the search for types. |
| `searchText` | string | body | no | length 1..512 | Specifies the text for which to search. |
| `searchIn` | list<[SearchInItem](shapes-3.md#searchinitem)> | body | no | length 1..10 | The details of the search. |
| `filters` | [FilterClause](shapes-1.md#filterclause) | body | no |  | The filters for the `SearchTypes` action. |
| `sort` | [SearchSort](shapes-3.md#searchsort) | body | no |  | The specifies the way to sort the `SearchTypes` results. |
| `managed` | boolean | body | yes |  | Specifies whether the search is managed. |

Response (`SearchTypesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SearchTypesResultItem](shapes-3.md#searchtypesresultitem)> | body |  | The results of the `SearchTypes` action. |
| `nextToken` | string | body | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchTypes` to list the next set of results. |
| `totalMatchCount` | integer | body |  | Total number of search results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `SearchUserProfiles`

- Searches user profiles in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/search-user-profiles` (success 200)
- CLI: `aws datazone search-user-profiles`
- boto3: `search_user_profiles` (client `datazone`)
- IAM actions: `datazone:SearchUserProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`

Request (`SearchUserProfilesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which you want to search user profiles. |
| `userType` | [UserSearchType](shapes-4.md#usersearchtype) | body | yes |  | Specifies the user type for the `SearchUserProfiles` action. |
| `searchText` | string | body | no | length 0..1024; sensitive | Specifies the text for which to search. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call to `SearchUserProfiles`. When the number of results to be listed is greater than the value of `MaxResults`, the response contains a `NextToken` value that you can use in a subsequent call to `SearchUserProfiles` to list the next set of results. |
| `nextToken` | string | body | no | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchUserProfiles` to list the next set of results. |

Response (`SearchUserProfilesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[UserProfileSummary](shapes-4.md#userprofilesummary)> | body |  | The results of the `SearchUserProfiles` action. |
| `nextToken` | string | body | length 1..8192 | When the number of results is greater than the default value for the `MaxResults` parameter, or if you explicitly specify a value for `MaxResults` that is less than the number of results, the response includes a pagination token named `NextToken`. You can specify this `NextToken` value in a subsequent call to `SearchUserProfiles` to list the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartDataSourceRun`

- Start the run of the specified data source in Amazon DataZone.
- HTTP: `POST /v2/domains/{domainIdentifier}/data-sources/{dataSourceIdentifier}/runs` (success 200)
- CLI: `aws datazone start-data-source-run`
- boto3: `start_data_source_run` (client `datazone`)
- IAM actions: `datazone:StartDataSourceRun`
- Idempotent

Request (`StartDataSourceRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to start a data source run. |
| `dataSourceIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`StartDataSourceRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which to start a data source run. |
| `dataSourceId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source run. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project. |
| `status` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The status of the data source run. |
| `type` | [DataSourceRunType](shapes-1.md#datasourceruntype) | body |  | The type of the data source run. |
| `dataSourceConfigurationSnapshot` | string | body |  | The configuration snapshot of the data source that is being run. |
| `runStatisticsForAssets` | [RunStatisticsForAssets](shapes-3.md#runstatisticsforassets) | body |  | Specifies run statistics for assets. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when data source run was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the data source run was updated. |
| `startedAt` | timestamp | body |  | The timestamp of when the data source run was started. |
| `stoppedAt` | timestamp | body |  | The timestamp of when the data source run was stopped. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartMetadataGenerationRun`

- Starts the metadata generation run.<br>Prerequisites:<br>- Asset must be created and belong to the specified domain and project.<br>- Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table).<br>- Asset must have a structured schema with valid rows and columns.<br>- Valid values for --type: BUSINESS_DESCRIPTIONS, BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS.<br>- The user must have permission to run metadata generation in the domain/project.
- HTTP: `POST /v2/domains/{domainIdentifier}/metadata-generation-runs` (success 200)
- CLI: `aws datazone start-metadata-generation-run`
- boto3: `start_metadata_generation_run` (client `datazone`)
- IAM actions: `datazone:StartMetadataGenerationRun`
- Idempotent

Request (`StartMetadataGenerationRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where you want to start a metadata generation run. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | body | no | deprecated: This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types | The type of the metadata generation run. |
| `types` | list<[MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype)> | body | no | length 1..2 | The types of the metadata generation run. |
| `target` | [MetadataGenerationRunTarget](shapes-2.md#metadatagenerationruntarget) | body | yes |  | The asset for which you want to start a metadata generation run. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns the asset for which you want to start a metadata generation run. |

Response (`StartMetadataGenerationRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain in which the metadata generation run was started. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the metadata generation run. |
| `status` | [MetadataGenerationRunStatus](shapes-2.md#metadatagenerationrunstatus) | body |  | The status of the metadata generation run. |
| `type` | [MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype) | body | deprecated: This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types | The type of the metadata generation run. |
| `types` | list<[MetadataGenerationRunType](shapes-2.md#metadatagenerationruntype)> | body | length 1..2 | The types of the metadata generation run. |
| `createdAt` | timestamp | body |  | The timestamp at which the metadata generation run was started. |
| `createdBy` | string | body |  | The ID of the user who started the metadata generation run. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that owns the asset for which the metadata generation run was started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartNotebookExport`

- Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified file format and stores the output in Amazon Simple Storage Service.
- HTTP: `POST /v2/domains/{domainIdentifier}/notebook-exports` (success 201)
- CLI: `aws datazone start-notebook-export`
- boto3: `start_notebook_export` (client `datazone`)
- IAM actions: `datazone:StartNotebookExport`

Request (`StartNotebookExportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to export the notebook. |
| `notebookIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook to export. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | body | yes |  | The file format for the notebook export. Valid values are `PDF` and `IPYNB`. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`StartNotebookExportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook export. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `fileFormat` | [FileFormat](shapes-1.md#fileformat) | body |  | The file format of the notebook export. |
| `status` | [NotebookExportStatus](shapes-2.md#notebookexportstatus) | body |  | The status of the notebook export. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook export was started. |
| `createdBy` | string | body |  | The identifier of the user who started the notebook export. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartNotebookImport`

- Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon Simple Storage Service location into a project.
- HTTP: `POST /v2/domains/{domainIdentifier}/notebook-imports` (success 201)
- CLI: `aws datazone start-notebook-import`
- boto3: `start_notebook_import` (client `datazone`)
- IAM actions: `datazone:StartNotebookImport`
- Idempotent

Request (`StartNotebookImportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to import the notebook. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that will own the imported notebook. |
| `sourceLocation` | [SourceLocation](shapes-3.md#sourcelocation) | body | yes |  | The source location of the notebook to import. Specify either a single Amazon Simple Storage Service URI, or a list of objects to import as the notebook's cells. |
| `name` | string | body | yes | length 1..256; sensitive | The name of the imported notebook. The name must be between 1 and 256 characters. |
| `description` | string | body | no | length ..2048; sensitive | The description of the imported notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body | no |  | The type of the notebook to import. If not specified, defaults to `DATA`. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`StartNotebookImportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the imported notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body |  | The status of the notebook import. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the imported notebook. |
| `name` | string | body | length 1..256; sensitive | The name of the imported notebook. |
| `description` | string | body | length ..2048; sensitive | The description of the imported notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body |  | The type of the imported notebook. |
| `sourceLocation` | [SourceLocation](shapes-3.md#sourcelocation) | body |  | The source location from which the notebook was imported. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook import was started. |
| `createdBy` | string | body |  | The identifier of the user who started the notebook import. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartNotebookRun`

- Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an [Amazon SageMaker notebook](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) within a project. You can configure compute, network, timeout, and environment settings for the run.
- HTTP: `POST /v2/domains/{domainIdentifier}/notebook-runs` (success 201)
- CLI: `aws datazone start-notebook-run`
- boto3: `start_notebook_run` (client `datazone`)
- IAM actions: `datazone:StartNotebookRun`
- Idempotent

Request (`StartNotebookRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is started. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook run. |
| `notebookIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook to run. |
| `scheduleIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the schedule associated with the notebook run. |
| `computeConfiguration` | [ComputeConfig](shapes-1.md#computeconfig) | body | no |  | The compute configuration for the notebook run, including instance type and environment version. |
| `networkConfiguration` | [NetworkConfig](shapes-2.md#networkconfig) | body | no |  | The network configuration for the notebook run, including network access type and optional VPC settings. |
| `timeoutConfiguration` | [TimeoutConfig](shapes-4.md#timeoutconfig) | body | no |  | The timeout configuration for the notebook run. The default timeout is 720 minutes (12 hours) and the maximum is 1440 minutes (24 hours). |
| `notificationConfiguration` | [NotificationConfig](shapes-2.md#notificationconfig) | body | no |  | The notification configuration for the notebook run. Use this to specify the notebook run states that trigger notifications. |
| `triggerSource` | [TriggerSource](shapes-4.md#triggersource) | body | no |  | The source that triggered the notebook run. |
| `metadata` | map<string, string> | body | no | length ..50 | The metadata for the notebook run, specified as key-value pairs. You can specify up to 50 entries, with keys up to 128 characters and values up to 1024 characters. |
| `parameters` | map<string, string> | body | no | length ..50; sensitive | The sensitive parameters for the notebook run, specified as key-value pairs. You can specify up to 50 entries, with keys up to 128 characters and values up to 1024 characters. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`StartNotebookRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook run. |
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `scheduleId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the schedule associated with the notebook run. |
| `status` | [NotebookRunStatus](shapes-2.md#notebookrunstatus) | body |  | The status of the notebook run. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | length 0..200 | The ordered list of cells in the notebook run. |
| `metadata` | map<string, string> | body | length ..50 | The metadata of the notebook run. |
| `parameters` | map<string, string> | body | length ..50; sensitive | The sensitive parameters of the notebook run. |
| `computeConfiguration` | [ComputeConfig](shapes-1.md#computeconfig) | body |  | The compute configuration of the notebook run. |
| `networkConfiguration` | [NetworkConfig](shapes-2.md#networkconfig) | body |  | The network configuration of the notebook run. |
| `timeoutConfiguration` | [TimeoutConfig](shapes-4.md#timeoutconfig) | body |  | The timeout configuration of the notebook run. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body |  | The environment configuration of the notebook run, including image version and package settings. |
| `storageConfiguration` | [StorageConfig](shapes-3.md#storageconfig) | body |  | The storage configuration of the notebook run, including the Amazon Simple Storage Service path and KMS key ARN. |
| `notificationConfiguration` | [NotificationConfig](shapes-2.md#notificationconfig) | body |  | The notification configuration of the notebook run, including the notebook run states that trigger notifications. |
| `triggerSource` | [TriggerSource](shapes-4.md#triggersource) | body |  | The source that triggered the notebook run. |
| `error` | [NotebookRunError](shapes-2.md#notebookrunerror) | body |  | The error details if the notebook run failed. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook run was created. |
| `createdBy` | string | body |  | The identifier of the user who created the notebook run. |
| `updatedAt` | timestamp | body |  | The timestamp of when the notebook run was last updated. |
| `updatedBy` | string | body |  | The identifier of the user who last updated the notebook run. |
| `startedAt` | timestamp | body |  | The timestamp of when the notebook run started executing. |
| `completedAt` | timestamp | body |  | The timestamp of when the notebook run completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartNotebookSync`

- Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git repository into a project.
- HTTP: `POST /v2/domains/{domainIdentifier}/notebook-syncs` (success 201)
- CLI: `aws datazone start-notebook-sync`
- boto3: `start_notebook_sync` (client `datazone`)
- IAM actions: `datazone:StartNotebookSync`
- Idempotent

Request (`StartNotebookSyncInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which to sync the notebook. |
| `owningProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that will own the synced notebook. |
| `sourceLocation` | [SourceLocation](shapes-3.md#sourcelocation) | body | yes |  | The source location of the notebook to sync. This specifies the Amazon Simple Storage Service URI of the notebook file. |
| `gitMetadata` | [GitMetadata](shapes-1.md#gitmetadata) | body | no |  | The Git metadata for the notebook sync, including repository, branch, and commit information. |
| `notebookId` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of an existing notebook to sync. If not specified, a new notebook is created. |
| `name` | string | body | no | length 1..256; sensitive | The name of the notebook. The name must be between 1 and 256 characters. |
| `description` | string | body | no | length ..2048; sensitive | The description of the notebook. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`StartNotebookSyncOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `notebookId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the synced notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body |  | The status of the notebook sync. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the synced notebook. |
| `sourceLocation` | [SourceLocation](shapes-3.md#sourcelocation) | body |  | The source location from which the notebook was synced. |
| `gitMetadata` | [GitMetadata](shapes-1.md#gitmetadata) | body |  | The Git metadata associated with the synced notebook. |
| `name` | string | body | length 1..256; sensitive | The name of the synced notebook. |
| `description` | string | body | length ..2048; sensitive | The description of the synced notebook. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook sync was started. |
| `createdBy` | string | body |  | The identifier of the user who started the notebook sync. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StopNotebookRun`

- Stops a running [notebook run](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `PUT /v2/domains/{domainIdentifier}/notebook-runs/{identifier}/stop` (success 200)
- CLI: `aws datazone stop-notebook-run`
- boto3: `stop_notebook_run` (client `datazone`)
- IAM actions: `datazone:StopNotebookRun`
- Idempotent

Request (`StopNotebookRunInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is stopped. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run to stop. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`StopNotebookRunOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook run. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook run. |
| `status` | [NotebookRunStatus](shapes-2.md#notebookrunstatus) | body |  | The status of the notebook run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `TagResource`

- Tags a resource in Amazon DataZone.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws datazone tag-resource`
- boto3: `tag_resource` (client `datazone`)
- IAM actions: `datazone:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to be tagged in Amazon DataZone. |
| `tags` | map<string, string> | body | yes |  | Specifies the tags for the `TagResource` action. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `UntagResource`

- Untags a resource in Amazon DataZone.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws datazone untag-resource`
- boto3: `untag_resource` (client `datazone`)
- IAM actions: `datazone:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to be untagged in Amazon DataZone. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | Specifies the tag keys for the `UntagResource` action. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `UpdateAccountPool`

- Updates the account pool.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/account-pools/{identifier}` (success 200)
- CLI: `aws datazone update-account-pool`
- boto3: `update_account_pool` (client `datazone`)
- IAM actions: `datazone:UpdateAccountPool`, `iam:PassRole`
- Idempotent

Request (`UpdateAccountPoolInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID where the account pool that is to be updated lives. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool that is to be updated. |
| `name` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool that is to be updated. |
| `description` | string | body | no | length ..2048; sensitive | The description of the account pool that is to be udpated. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | body | no |  | The mechanism used to resolve the account selection from the account pool. |
| `accountSource` | [AccountSource](shapes-1.md#accountsource) | body | no |  | The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler. |

Response (`UpdateAccountPoolOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID where the account pool that is to be updated lives. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the account pool that is to be updated. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the account pool that is to be updated. |
| `description` | string | body | length ..2048; sensitive | The description of the account pool that is to be udpated. |
| `resolutionStrategy` | [ResolutionStrategy](shapes-3.md#resolutionstrategy) | body |  | The mechanism used to resolve the account selection from the account pool. |
| `accountSource` | [AccountSource](shapes-1.md#accountsource) | body |  | The source of accounts for the account pool. In the current release, it's either a static list of accounts provided by the customer or a custom Amazon Web Services Lambda handler. |
| `createdBy` | string | body |  | The user who created the account pool. |
| `createdAt` | timestamp | body |  | The timestamp at which the account pool was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which the account pool was last updated. |
| `updatedBy` | string | body |  | The user who last updated the account pool. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain ID in which the account pool that is to be updated lives. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateAssetFilter`

- Updates an asset filter.<br>Prerequisites:<br>- The domain, asset, and asset filter identifier must all exist.<br>- The asset must contain the columns being referenced in the update.<br>- If applying a row filter, ensure the column referenced in the expression exists in the asset schema.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/assets/{assetIdentifier}/filters/{identifier}` (success 200)
- CLI: `aws datazone update-asset-filter`
- boto3: `update_asset_filter` (client `datazone`)
- IAM actions: `datazone:UpdateAssetFilter`
- Idempotent

Request (`UpdateAssetFilterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to update an asset filter. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |
| `name` | string | body | no |  | The name of the asset filter. |
| `description` | string | body | no | length ..2048; sensitive | The description of the asset filter. |
| `configuration` | [AssetFilterConfiguration](shapes-3.md#assetfilterconfiguration) | body | no |  | The configuration of the asset filter. |

Response (`UpdateAssetFilterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset filter. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the asset filter was created. |
| `assetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the data asset. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the asset filter. |
| `description` | string | body | length ..2048; sensitive | The description of the asset filter. |
| `status` | [FilterStatus](shapes-1.md#filterstatus) | body |  | The status of the asset filter. |
| `configuration` | [AssetFilterConfiguration](shapes-3.md#assetfilterconfiguration) | body |  | The configuration of the asset filter. |
| `createdAt` | timestamp | body |  | The timestamp at which the asset filter was created. |
| `errorMessage` | string | body |  | The error message that is displayed if the action is not completed successfully. |
| `effectiveColumnNames` | list<string> | body |  | The column names of the asset filter. |
| `effectiveRowFilter` | string | body |  | The row filter of the asset filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateAssetOwner`

- Transfers the ownership of an asset to another project in the same Amazon DataZone domain. The transfer changes the asset's owning project and moves its published listing, subscriptions, and subscription grants to the target project.<br>The transfer runs asynchronously, and the operation returns HTTP status code 202. To follow the transfer, call `GetAsset` and check `ownershipTransfer.status` until it is `SUCCEEDED` or `FAILED`.<br>You need to be an owner of the project that currently owns the asset. You can transfer an asset from the domain's administration project to any project. You can also transfer an asset from any project to the administration project.<br>An asset can have only one ownership transfer in progress at a time. While a transfer is in progress, requests that change the asset or its listing fail with a `ConflictException`.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/assets/{identifier}` (success 202)
- CLI: `aws datazone update-asset-owner`
- boto3: `update_asset_owner` (client `datazone`)
- IAM actions: `datazone:UpdateAssetOwner`
- Idempotent

Request (`UpdateAssetOwnerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain that contains the asset. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset whose ownership is transferred. |
| `targetProjectIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project that the asset is transferred to. The project must be in the same domain and must be different from the project that currently owns the asset.<br>If the domain's administration project owns the asset, the target can be any project. Otherwise, the target must be the administration project. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request while its transfer is in progress, the service returns that transfer and doesn't start a new one. This field is automatically populated if not provided. |

Response (`UpdateAssetOwnerOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the asset. |
| `revision` | string | body | length 1..64 | The revision of the asset that was created when the transfer started. |
| `ownershipTransfer` | [AssetOwnershipTransfer](shapes-1.md#assetownershiptransfer) | body |  | The state of the ownership transfer that the request started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateConnection`

- Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/connections/{identifier}` (success 200)
- CLI: `aws datazone update-connection`
- boto3: `update_connection` (client `datazone`)
- IAM actions: `datazone:UpdateConnection`, `iam:PassRole`
- Idempotent

Request (`UpdateConnectionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | body | no |  | The configurations of the connection. |
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where a connection is to be updated. |
| `identifier` | string | uri | yes | length ..128 | The ID of the connection to be updated. |
| `description` | string | body | no | length 1..128; sensitive | The description of a connection. |
| `awsLocation` | [AwsLocation](shapes-1.md#awslocation) | body | no |  | The location where a connection is to be updated. |
| `props` | [ConnectionPropertiesPatch](shapes-4.md#connectionpropertiespatch) | body | no |  | The connection props. |

Response (`UpdateConnectionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | body |  | The configurations of the connection. |
| `connectionId` | string | body | length ..128 | The ID of the connection. |
| `description` | string | body | length ..2048; sensitive | The connection description. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where a connection is to be updated. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit where a connection is to be updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment where a connection is to be updated. |
| `name` | string | body | length ..64 | The name of the connection. |
| `physicalEndpoints` | list<[PhysicalEndpoint](shapes-3.md#physicalendpoint)> | body |  | The physical endpoints of the connection. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project ID of the connection. |
| `props` | [ConnectionPropertiesOutput](shapes-4.md#connectionpropertiesoutput) | body |  | The connection props. |
| `type` | [ConnectionType](shapes-1.md#connectiontype) | body |  | The connection type. |
| `scope` | [ConnectionScope](shapes-1.md#connectionscope) | body |  | The scope of the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateDataSource`

- Updates the specified data source in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/data-sources/{identifier}` (success 200)
- CLI: `aws datazone update-data-source`
- boto3: `update_data_source` (client `datazone`)
- IAM actions: `datazone:UpdateDataSource`, `iam:PassRole`
- Idempotent

Request (`UpdateDataSourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which to update a data source. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source to be updated. |
| `name` | string | body | no | length 1..256; sensitive | The name to be updated as part of the `UpdateDataSource` action. |
| `description` | string | body | no | length ..2048; sensitive | The description to be updated as part of the `UpdateDataSource` action. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body | no |  | The enable setting to be updated as part of the `UpdateDataSource` action. |
| `publishOnImport` | boolean | body | no |  | The publish on import setting to be updated as part of the `UpdateDataSource` action. |
| `assetFormsInput` | list<[FormInput](shapes-1.md#forminput)> | body | no | length 0..10; sensitive | The asset forms to be updated as part of the `UpdateDataSource` action. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | no | sensitive | The schedule to be updated as part of the `UpdateDataSource` action. |
| `configuration` | [DataSourceConfigurationInput](shapes-3.md#datasourceconfigurationinput) | body | no |  | The configuration to be updated as part of the `UpdateDataSource` action. |
| `recommendation` | [RecommendationConfiguration](shapes-3.md#recommendationconfiguration) | body | no |  | The recommendation to be updated as part of the `UpdateDataSource` action. |
| `retainPermissionsOnRevokeFailure` | boolean | body | no |  | Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source. |

Response (`UpdateDataSourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the data source to be updated. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status to be updated as part of the `UpdateDataSource` action. |
| `type` | string | body | length 1..256 | The type to be updated as part of the `UpdateDataSource` action. |
| `name` | string | body | length 1..256; sensitive | The name to be updated as part of the `UpdateDataSource` action. |
| `description` | string | body | length ..2048; sensitive | The description to be updated as part of the `UpdateDataSource` action. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a data source is to be updated. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project where data source is to be updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment in which a data source is to be updated. |
| `connectionId` | string | body |  | The connection ID. |
| `configuration` | [DataSourceConfigurationOutput](shapes-3.md#datasourceconfigurationoutput) | body |  | The configuration to be updated as part of the `UpdateDataSource` action. |
| `recommendation` | [RecommendationConfiguration](shapes-3.md#recommendationconfiguration) | body |  | The recommendation to be updated as part of the `UpdateDataSource` action. |
| `enableSetting` | [EnableSetting](shapes-1.md#enablesetting) | body |  | The enable setting to be updated as part of the `UpdateDataSource` action. |
| `publishOnImport` | boolean | body |  | The publish on import setting to be updated as part of the `UpdateDataSource` action. |
| `assetFormsOutput` | list<[FormOutput](shapes-1.md#formoutput)> | body | length 0..10 | The asset forms to be updated as part of the `UpdateDataSource` action. |
| `schedule` | [ScheduleConfiguration](shapes-4.md#scheduleconfiguration) | body | sensitive | The schedule to be updated as part of the `UpdateDataSource` action. |
| `lastRunStatus` | [DataSourceRunStatus](shapes-1.md#datasourcerunstatus) | body |  | The last run status of the data source. |
| `lastRunAt` | timestamp | body |  | The timestamp of when the data source was last run. |
| `lastRunErrorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | The last run error message of the data source. |
| `errorMessage` | [DataSourceErrorMessage](shapes-1.md#datasourceerrormessage) | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdAt` | timestamp | body |  | The timestamp of when the data source was updated. |
| `updatedAt` | timestamp | body |  | The timestamp of when the data source was updated. |
| `selfGrantStatus` | [SelfGrantStatusOutput](shapes-3.md#selfgrantstatusoutput) | body |  | Specifies the status of the self-granting functionality. |
| `retainPermissionsOnRevokeFailure` | boolean | body |  | Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateDesignation`

- Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave its current value unchanged.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/designations/{identifier}` (success 200)
- CLI: `aws datazone update-designation`
- boto3: `update_designation` (client `datazone`)
- IAM actions: `datazone:UpdateDesignation`

Request (`UpdateDesignationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation to update. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation to update. |
| `name` | string | body | no | length 1..64; pattern `^[\w -]+$` | The updated name of the designation. The name must be unique within the domain. |
| `description` | string | body | no | length ..2048; sensitive | The updated human-readable description of the designation and its intended use. |
| `policy` | string | body | no | length 1..10000 | The updated Cedar permit policy. Omit to keep the existing policy. |
| `deletionProtection` | boolean | body | no |  | Specifies whether deletion protection is enabled for this designation. Omit to keep the existing value. |

Response (`UpdateDesignationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain that contains the designation. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The unique ID of the designation. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name of the designation. The name is unique within the domain. |
| `description` | string | body | length ..2048; sensitive | A human-readable description of the designation and its intended use. |
| `designationType` | [DesignationType](shapes-1.md#designationtype) | body |  | The classification of this designation. Valid values:<br>- `MANAGED` — System-defined designations that cannot be modified or deleted.<br>- `USER_CREATED` — Designations created through `CreateDesignation`. |
| `policy` | string | body | length 1..10000 | The Cedar permit policy that governs the actions holders of this designation are allowed to perform. |
| `deletionProtection` | boolean | body |  | Specifies whether deletion protection is enabled for this designation. When `true`, `DeleteDesignation` is rejected until protection is disabled through `UpdateDesignation`. |
| `createdBy` | string | body |  | The identifier of the Amazon DataZone user who created the designation. |
| `createdAt` | timestamp | body |  | The date and time when the designation was created. |
| `lastUpdatedAt` | timestamp | body |  | The date and time when the designation was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateDomain`

- Updates a Amazon DataZone domain.
- HTTP: `PUT /v2/domains/{identifier}` (success 200)
- CLI: `aws datazone update-domain`
- boto3: `update_domain` (client `datazone`)
- IAM actions: `datazone:UpdateDomain`, `iam:PassRole`
- Idempotent

Request (`UpdateDomainInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon Web Services domain that is to be updated. |
| `description` | string | body | no |  | The description to be updated as part of the `UpdateDomain` action. |
| `singleSignOn` | [SingleSignOn](shapes-4.md#singlesignon) | body | no |  | The single sign-on option to be updated as part of the `UpdateDomain` action. |
| `domainExecutionRole` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The domain execution role to be updated as part of the `UpdateDomain` action. |
| `serviceRole` | string | body | no | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The service role of the domain. |
| `name` | string | body | no |  | The name to be updated as part of the `UpdateDomain` action. |
| `clientToken` | string | query `clientToken` | no |  | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`UpdateDomainOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain. |
| `rootDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the root domain unit. |
| `description` | string | body |  | The description to be updated as part of the `UpdateDomain` action. |
| `singleSignOn` | [SingleSignOn](shapes-4.md#singlesignon) | body |  | The single sign-on option of the Amazon DataZone domain. |
| `domainExecutionRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The domain execution role to be updated as part of the `UpdateDomain` action. |
| `serviceRole` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:role(/[a-zA-Z0-9+=,.@_-]+)*/[a-zA-Z0-9+=,.@_-]+$` | The service role of the domain. |
| `name` | string | body |  | The name to be updated as part of the `UpdateDomain` action. |
| `lastUpdatedAt` | timestamp | body |  | Specifies the timestamp of when the domain was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `ListSubscriptionGrants`: `sortBy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Results are always sorted by updatedAt", since "Jan 31 2026").
- Deprecated: input members of the operation `ListSubscriptionRequests`: `sortBy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Results are always sorted by updatedAt", since "Jan 31 2026").
- Deprecated: input members of the operation `ListSubscriptions`: `sortBy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Results are always sorted by updatedAt", since "Jan 31 2026").
- Deprecated: input members of the operation `StartMetadataGenerationRun`: `type` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types", since "2025-11-21").
- Deprecated: output members of the operation `StartMetadataGenerationRun`: `type` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is going to be deprecated, please use the 'types' field to provide the MetadataGenerationRun types", since "2025-11-21").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/datazone/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datazone/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
