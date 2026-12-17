---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json
---

# AWS Clean Rooms Service operations (cleanrooms) (part 2/2)

## Signature / Usage

Operations of `cleanrooms` (sdkId `CleanRooms`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListCollaborationConfiguredAudienceModelAssociations`, built from the `smithy.api#http` trait; no values or body.

```http
GET /collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations HTTP/1.1
```

## Options / Props

### `ListCollaborationConfiguredAudienceModelAssociations`

- Lists configured audience model associations within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations` (success 200)
- CLI: `aws cleanrooms list-collaboration-configured-audience-model-associations`
- boto3: `list_collaboration_configured_audience_model_associations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationConfiguredAudienceModelAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationConfiguredAudienceModelAssociationSummaries`
- Read-only

Request (`ListCollaborationConfiguredAudienceModelAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the configured audience model association belongs to. Accepts a collaboration ID. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListCollaborationConfiguredAudienceModelAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationConfiguredAudienceModelAssociationSummaries` | list<[CollaborationConfiguredAudienceModelAssociationSummary](shapes-1.md#collaborationconfiguredaudiencemodelassociationsummary)> | body |  | The metadata of the configured audience model association within a collaboration. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborationIdNamespaceAssociations`

- Returns a list of the ID namespace associations in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/idnamespaceassociations` (success 200)
- CLI: `aws cleanrooms list-collaboration-id-namespace-associations`
- boto3: `list_collaboration_id_namespace_associations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationIdNamespaceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationIdNamespaceAssociationSummaries`
- Read-only

Request (`ListCollaborationIdNamespaceAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the ID namespace associations that you want to retrieve. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met.> |

Response (`ListCollaborationIdNamespaceAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The token value provided to access the next page of results. |
| `collaborationIdNamespaceAssociationSummaries` | list<[CollaborationIdNamespaceAssociationSummary](shapes-1.md#collaborationidnamespaceassociationsummary)> | body |  | The summary information of the collaboration ID namespace associations that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborationPrivacyBudgetTemplates`

- Returns an array that summarizes each privacy budget template in a specified collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/privacybudgettemplates` (success 200)
- CLI: `aws cleanrooms list-collaboration-privacy-budget-templates`
- boto3: `list_collaboration_privacy_budget_templates` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationPrivacyBudgetTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationPrivacyBudgetTemplateSummaries`
- Read-only

Request (`ListCollaborationPrivacyBudgetTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your collaborations. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListCollaborationPrivacyBudgetTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `collaborationPrivacyBudgetTemplateSummaries` | list<[CollaborationPrivacyBudgetTemplateSummary](shapes-2.md#collaborationprivacybudgettemplatesummary)> | body |  | An array that summarizes the collaboration privacy budget templates. The summary includes collaboration information, creation information, the privacy budget type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborationPrivacyBudgets`

- Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the collaboration ARN, creation time, creating account, and privacy budget details.
- HTTP: `GET /collaborations/{collaborationIdentifier}/privacybudgets` (success 200)
- CLI: `aws cleanrooms list-collaboration-privacy-budgets`
- boto3: `list_collaboration_privacy_budgets` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborationPrivacyBudgets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationPrivacyBudgetSummaries`
- Read-only

Request (`ListCollaborationPrivacyBudgetsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your collaborations. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | query `privacyBudgetType` | yes |  | Specifies the type of the privacy budget. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `accessBudgetResourceArn` | string | query `accessBudgetResourceArn` | no | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/(configuredtableassociation\|intermediatetable)/[\d\w-]+$` | The Amazon Resource Name (ARN) of the Configured Table Association (ConfiguredTableAssociation) used to filter privacy budgets. |

Response (`ListCollaborationPrivacyBudgetsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationPrivacyBudgetSummaries` | list<[CollaborationPrivacyBudgetSummary](shapes-2.md#collaborationprivacybudgetsummary)> | body |  | Summaries of the collaboration privacy budgets. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCollaborations`

- Lists collaborations the caller owns, is active in, or has been invited to.
- HTTP: `GET /collaborations` (success 200)
- CLI: `aws cleanrooms list-collaborations`
- boto3: `list_collaborations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListCollaborations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationList`
- Read-only

Request (`ListCollaborationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |
| `memberStatus` | string | query `memberStatus` | no |  | The caller's status in a collaboration. |

Response (`ListCollaborationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `collaborationList` | list<[CollaborationSummary](shapes-1.md#collaborationsummary)> | body |  | The list of collaborations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListConfiguredAudienceModelAssociations`

- Lists information about requested configured audience model associations.
- HTTP: `GET /memberships/{membershipIdentifier}/configuredaudiencemodelassociations` (success 200)
- CLI: `aws cleanrooms list-configured-audience-model-associations`
- boto3: `list_configured_audience_model_associations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListConfiguredAudienceModelAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredAudienceModelAssociationSummaries`
- Read-only

Request (`ListConfiguredAudienceModelAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for a membership that contains the configured audience model associations that you want to retrieve. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListConfiguredAudienceModelAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelAssociationSummaries` | list<[ConfiguredAudienceModelAssociationSummary](shapes-1.md#configuredaudiencemodelassociationsummary)> | body |  | Summaries of the configured audience model associations that you requested. |
| `nextToken` | string | body | length ..10240 | The token value provided to access the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListConfiguredTableAssociations`

- Lists configured table associations for a membership.
- HTTP: `GET /memberships/{membershipIdentifier}/configuredTableAssociations` (success 200)
- CLI: `aws cleanrooms list-configured-table-associations`
- boto3: `list_configured_table_associations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListConfiguredTableAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredTableAssociationSummaries`
- Read-only

Request (`ListConfiguredTableAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership to list configured table associations for. Currently accepts the membership ID. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListConfiguredTableAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTableAssociationSummaries` | list<[ConfiguredTableAssociationSummary](shapes-1.md#configuredtableassociationsummary)> | body |  | The retrieved list of configured table associations. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListConfiguredTables`

- Lists configured tables.
- HTTP: `GET /configuredTables` (success 200)
- CLI: `aws cleanrooms list-configured-tables`
- boto3: `list_configured_tables` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListConfiguredTables`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredTableSummaries`
- Read-only

Request (`ListConfiguredTablesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListConfiguredTablesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTableSummaries` | list<[ConfiguredTableSummary](shapes-3.md#configuredtablesummary)> | body |  | The configured tables listed by the request. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIdMappingTables`

- Returns a list of ID mapping tables.
- HTTP: `GET /memberships/{membershipIdentifier}/idmappingtables` (success 200)
- CLI: `aws cleanrooms list-id-mapping-tables`
- boto3: `list_id_mapping_tables` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListIdMappingTables`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `idMappingTableSummaries`
- Read-only

Request (`ListIdMappingTablesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping tables that you want to view. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met. |

Response (`ListIdMappingTablesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idMappingTableSummaries` | list<[IdMappingTableSummary](shapes-1.md#idmappingtablesummary)> | body |  | The summary information of the ID mapping tables that you requested. |
| `nextToken` | string | body | length ..10240 | The token value provided to access the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIdNamespaceAssociations`

- Returns a list of ID namespace associations.
- HTTP: `GET /memberships/{membershipIdentifier}/idnamespaceassociations` (success 200)
- CLI: `aws cleanrooms list-id-namespace-associations`
- boto3: `list_id_namespace_associations` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListIdNamespaceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `idNamespaceAssociationSummaries`
- Read-only

Request (`ListIdNamespaceAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID namespace association that you want to view. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met. |

Response (`ListIdNamespaceAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The token value provided to access the next page of results. |
| `idNamespaceAssociationSummaries` | list<[IdNamespaceAssociationSummary](shapes-1.md#idnamespaceassociationsummary)> | body |  | The summary information of the ID namespace associations that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntermediateTableVersions`

- Lists the version history of an intermediate table. Each call to `PopulateIntermediateTable` creates a new version. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/versions` (success 200)
- CLI: `aws cleanrooms list-intermediate-table-versions`
- boto3: `list_intermediate_table_versions` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListIntermediateTableVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `intermediateTableVersionSummaries`
- Read-only

Request (`ListIntermediateTableVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table for which to list versions. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListIntermediateTableVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intermediateTableVersionSummaries` | list<[IntermediateTableVersionSummary](shapes-2.md#intermediatetableversionsummary)> | body |  | The list of intermediate table version summaries. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListIntermediateTables`

- Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /memberships/{membershipIdentifier}/intermediateTables` (success 200)
- CLI: `aws cleanrooms list-intermediate-tables`
- boto3: `list_intermediate_tables` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListIntermediateTables`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `intermediateTableSummaries`
- Read-only

Request (`ListIntermediateTablesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership for which to list intermediate tables. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListIntermediateTablesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intermediateTableSummaries` | list<[IntermediateTableSummary](shapes-2.md#intermediatetablesummary)> | body |  | The list of intermediate table summaries. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListMembers`

- Lists all members within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/members` (success 200)
- CLI: `aws cleanrooms list-members`
- boto3: `list_members` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListMembers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `memberSummaries`
- Read-only

Request (`ListMembersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration in which the members are listed. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListMembersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `memberSummaries` | list<[MemberSummary](shapes-3.md#membersummary)> | body |  | The list of members returned by the ListMembers operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListMemberships`

- Lists all memberships resources within the caller's account.
- HTTP: `GET /memberships` (success 200)
- CLI: `aws cleanrooms list-memberships`
- boto3: `list_memberships` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListMemberships`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `membershipSummaries`
- Read-only

Request (`ListMembershipsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |
| `status` | string | query `status` | no |  | A filter which will return only memberships in the specified status. |

Response (`ListMembershipsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `membershipSummaries` | list<[MembershipSummary](shapes-2.md#membershipsummary)> | body |  | The list of memberships returned from the ListMemberships operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListPrivacyBudgetTemplates`

- Returns detailed information about the privacy budget templates in a specified membership.
- HTTP: `GET /memberships/{membershipIdentifier}/privacybudgettemplates` (success 200)
- CLI: `aws cleanrooms list-privacy-budget-templates`
- boto3: `list_privacy_budget_templates` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListPrivacyBudgetTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `privacyBudgetTemplateSummaries`
- Read-only

Request (`ListPrivacyBudgetTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget templates are retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListPrivacyBudgetTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `privacyBudgetTemplateSummaries` | list<[PrivacyBudgetTemplateSummary](shapes-2.md#privacybudgettemplatesummary)> | body |  | An array that summarizes the privacy budget templates. The summary includes collaboration information, creation information, and privacy budget type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListPrivacyBudgets`

- Returns detailed information about the privacy budgets in a specified membership.
- HTTP: `GET /memberships/{membershipIdentifier}/privacybudgets` (success 200)
- CLI: `aws cleanrooms list-privacy-budgets`
- boto3: `list_privacy_budgets` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListPrivacyBudgets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `privacyBudgetSummaries`
- Read-only

Request (`ListPrivacyBudgetsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | query `privacyBudgetType` | yes |  | The privacy budget type. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |
| `accessBudgetResourceArn` | string | query `accessBudgetResourceArn` | no | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/(configuredtableassociation\|intermediatetable)/[\d\w-]+$` | The Amazon Resource Name (ARN) of the access budget resource to filter privacy budgets by. |

Response (`ListPrivacyBudgetsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privacyBudgetSummaries` | list<[PrivacyBudgetSummary](shapes-2.md#privacybudgetsummary)> | body |  | An array that summarizes the privacy budgets. The summary includes collaboration information, membership information, privacy budget template information, and privacy budget details. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListProtectedJobs`

- Lists protected jobs, sorted by most recent job.
- HTTP: `GET /memberships/{membershipIdentifier}/protectedJobs` (success 200)
- CLI: `aws cleanrooms list-protected-jobs`
- boto3: `list_protected_jobs` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListProtectedJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `protectedJobs`
- Read-only

Request (`ListProtectedJobsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the membership in the collaboration. |
| `status` | [ProtectedJobStatus](shapes-2.md#protectedjobstatus) | query `status` | no |  | A filter on the status of the protected job. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListProtectedJobsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `protectedJobs` | list<[ProtectedJobSummary](shapes-2.md#protectedjobsummary)> | body |  | A list of protected job summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListProtectedQueries`

- Lists protected queries, sorted by the most recent query.
- HTTP: `GET /memberships/{membershipIdentifier}/protectedQueries` (success 200)
- CLI: `aws cleanrooms list-protected-queries`
- boto3: `list_protected_queries` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListProtectedQueries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `protectedQueries`
- Read-only

Request (`ListProtectedQueriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the membership in the collaboration. |
| `status` | string | query `status` | no |  | A filter on the status of the protected query. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListProtectedQueriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `protectedQueries` | list<[ProtectedQuerySummary](shapes-2.md#protectedquerysummary)> | body |  | A list of protected queries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListSchemas`

- Lists the schemas for relations within a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/schemas` (success 200)
- CLI: `aws cleanrooms list-schemas`
- boto3: `list_schemas` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListSchemas`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `schemaSummaries`
- Read-only

Request (`ListSchemasInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| `schemaType` | [SchemaType](shapes-3.md#schematype) | query `schemaType` | no |  | If present, filter schemas by schema type. |
| `nextToken` | string | query `nextToken` | no | length ..10240 | The pagination token that's used to fetch the next set of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met. |

Response (`ListSchemasOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `schemaSummaries` | list<[SchemaSummary](shapes-3.md#schemasummary)> | body |  | The retrieved list of schemas. |
| `nextToken` | string | body | length ..10240 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- Lists all of the tags that have been added to a resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws cleanrooms list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cleanrooms`)
- IAM actions: `cleanrooms:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..100; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:[\d\w/-]+$` | The Amazon Resource Name (ARN) associated with the resource you want to list tags on. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | A map of objects specifying each key name and value. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `PopulateIdMappingTable`

- Defines the information that's necessary to populate an ID mapping table.
- HTTP: `POST /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}/populate` (success 200)
- CLI: `aws cleanrooms populate-id-mapping-table`
- boto3: `populate_id_mapping_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:PopulateIdMappingTable`

Request (`PopulateIdMappingTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idMappingTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table that you want to populate. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping table that you want to populate. |
| `jobType` | [JobType](shapes-2.md#jobtype) | body | no |  | The job type of the rule-based ID mapping job. Valid values include:<br>`INCREMENTAL`: Processes only new or changed data since the last job run. This is the default job type if the ID mapping workflow was created in Entity Resolution with `incrementalRunConfig` specified.<br>`BATCH`: Processes all data from the input source, regardless of previous job runs. This is the default job type if the ID mapping workflow was created in Entity Resolution but `incrementalRunConfig` wasn't specified.<br>`DELETE_ONLY`: Processes only deletion requests from `BatchDeleteUniqueId`, which is set in Entity Resolution.<br>For more information about `incrementalRunConfig` and `BatchDeleteUniqueId`, see the [Entity Resolution API Reference](https://docs.aws.amazon.com/entityresolution/latest/apireference/Welcome.html). |

Response (`PopulateIdMappingTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idMappingJobId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the mapping job that will populate the ID mapping table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PopulateIntermediateTable`

- Runs the stored query of an intermediate table and makes the results available for querying. Each call creates a new version. Use `GetProtectedQuery` with the returned analysis ID to track progress. Only the intermediate table owner can call this operation.
- HTTP: `POST /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/populate` (success 200)
- CLI: `aws cleanrooms populate-intermediate-table`
- boto3: `populate_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:PopulateIntermediateTable`

Request (`PopulateIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table to populate. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `parameters` | map<string, string> | body | no | sensitive | The runtime parameter values that override the defaults in the stored query. |
| `computeConfiguration` | [IntermediateTableComputeConfiguration](shapes-3.md#intermediatetablecomputeconfiguration) | body | no |  | The compute configuration for the population query execution. |
| `analysisPayerAccountId` | string | body | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the analysis compute costs. |

Response (`PopulateIntermediateTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the protected query execution that populated the intermediate table. |
| `analysisType` | [PopulateIntermediateTableAnalysisType](shapes-2.md#populateintermediatetableanalysistype) | body |  | The type of analysis performed to populate the intermediate table. |
| `versionId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the version created by this population operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `PreviewPrivacyImpact`

- An estimate of the number of aggregation functions that the member who can query can run given epsilon and noise parameters.
- HTTP: `POST /memberships/{membershipIdentifier}/previewprivacyimpact` (success 200)
- CLI: `aws cleanrooms preview-privacy-impact`
- boto3: `preview_privacy_impact` (client `cleanrooms`)
- IAM actions: `cleanrooms:PreviewPrivacyImpact`

Request (`PreviewPrivacyImpactInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. Accepts a membership ID. |
| `parameters` | [PreviewPrivacyImpactParametersInput](shapes-2.md#previewprivacyimpactparametersinput) | body | yes |  | Specifies the desired epsilon and noise parameters to preview. |

Response (`PreviewPrivacyImpactOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privacyImpact` | [PrivacyImpact](shapes-2.md#privacyimpact) | body |  | An estimate of the number of aggregation functions that the member who can query can run given the epsilon and noise parameters. This does not change the privacy budget. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartAnalysisLogExport`

- Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the exported logs to diagnose a query that failed or that ran more slowly than you expected.<br>Clean Rooms exports a redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your choice, such as Spark History Server. For details about what the exported logs contain, see [https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html](https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html).<br>The export runs asynchronously and returns with a `status` of `IN_PROGRESS`. Call `GetAnalysisLogExport` to poll for the final status.<br>Important:<br>To use this operation, you must have the `CAN_EXPORT_QUERY_ANALYSIS_LOG` ability for your membership. You must also be the query runner or the query payer. Having the ability alone is not sufficient.<br>The query must have reached a terminal state, and it must have reached the execution stage. A query that failed validation or that was canceled before it started produces no Spark logs.<br>Log export isn't supported for queries that use differential privacy, and isn't supported for PySpark jobs.<br>The destination bucket must be in the same Amazon Web Services Region as the collaboration. Cross-Region export isn't supported.<br>For more information, see [https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs.html](https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs.html).
- HTTP: `POST /memberships/{membershipIdentifier}/analysislogexports` (success 200)
- CLI: `aws cleanrooms start-analysis-log-export`
- boto3: `start_analysis_log_export` (client `cleanrooms`)
- IAM actions: `cleanrooms:StartAnalysisLogExport`

Request (`StartAnalysisLogExportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership to export the analysis logs for. Currently accepts a membership ID. |
| `analysisId` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the protected query that you want to export the analysis logs for. |
| `analysisType` | [LogExportAnalysisType](shapes-2.md#logexportanalysistype) | body | yes |  | The type of analysis that the logs are exported for. Currently, only `PROTECTED_QUERY` is supported. |
| `resultConfiguration` | [AnalysisLogExportResultConfiguration](shapes-1.md#analysislogexportresultconfiguration) | body | yes |  | The details needed to write the exported analysis logs.<br>You don't need to create an IAM role for log export. Clean Rooms writes the exported logs using your own identity, so Clean Rooms writes the exported logs only where your existing permissions allow. |

Response (`StartAnalysisLogExportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisLogExport` | [AnalysisLogExport](shapes-2.md#analysislogexport) | body |  | The analysis log export that was started. The `status` is `IN_PROGRESS`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartProtectedJob`

- Creates a protected job that is started by Clean Rooms.
- HTTP: `POST /memberships/{membershipIdentifier}/protectedJobs` (success 200)
- CLI: `aws cleanrooms start-protected-job`
- boto3: `start_protected_job` (client `cleanrooms`)
- IAM actions: `cleanrooms:StartProtectedJob`

Request (`StartProtectedJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `type` | [ProtectedJobType](shapes-2.md#protectedjobtype) | body | yes |  | The type of protected job to start. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership to run this job against. Currently accepts a membership ID. |
| `jobParameters` | [ProtectedJobParameters](shapes-2.md#protectedjobparameters) | body | yes |  | The job parameters. |
| `resultConfiguration` | [ProtectedJobResultConfigurationInput](shapes-2.md#protectedjobresultconfigurationinput) | body | no |  | The details needed to write the job results. |
| `computeConfiguration` | [ProtectedJobComputeConfiguration](shapes-3.md#protectedjobcomputeconfiguration) | body | no |  | The compute configuration for the protected job. |
| `jobComputePayerAccountId` | string | body | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the job compute costs. |

Response (`StartProtectedJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedJob` | [ProtectedJob](shapes-3.md#protectedjob) | body |  | The protected job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartProtectedQuery`

- Creates a protected query that is started by Clean Rooms.
- HTTP: `POST /memberships/{membershipIdentifier}/protectedQueries` (success 200)
- CLI: `aws cleanrooms start-protected-query`
- boto3: `start_protected_query` (client `cleanrooms`)
- IAM actions: `cleanrooms:StartProtectedQuery`

Request (`StartProtectedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `type` | string | body | yes |  | The type of the protected query to be started. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership to run this query against. Currently accepts a membership ID. |
| `sqlParameters` | [ProtectedQuerySQLParameters](shapes-2.md#protectedquerysqlparameters) | body | yes | sensitive | The protected SQL query parameters. |
| `resultConfiguration` | [ProtectedQueryResultConfiguration](shapes-2.md#protectedqueryresultconfiguration) | body | no |  | The details needed to write the query results. |
| `computeConfiguration` | [ComputeConfiguration](shapes-3.md#computeconfiguration) | body | no |  | The compute configuration for the protected query. |
| `queryComputePayerAccountId` | string | body | no | length 12..12; pattern `^\d+$` | The account ID of the member that pays for the query compute costs. |

Response (`StartProtectedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedQuery` | [ProtectedQuery](shapes-3.md#protectedquery) | body |  | The protected query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Tags a resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws cleanrooms tag-resource`
- boto3: `tag_resource` (client `cleanrooms`)
- IAM actions: `cleanrooms:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..100; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:[\d\w/-]+$` | The Amazon Resource Name (ARN) associated with the resource you want to tag. |
| `tags` | map<string, string> | body | yes | length 0..200 | A map of objects specifying each key name and value. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Removes a tag or list of tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws cleanrooms untag-resource`
- boto3: `untag_resource` (client `cleanrooms`)
- IAM actions: `cleanrooms:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length ..100; pattern `^arn:aws:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:[\d\w/-]+$` | The Amazon Resource Name (ARN) associated with the resource you want to remove the tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | A list of key names of tags to be removed. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateAnalysisTemplate`

- Updates the analysis template metadata.
- HTTP: `PATCH /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}` (success 200)
- CLI: `aws cleanrooms update-analysis-template`
- boto3: `update_analysis_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateAnalysisTemplate`

Request (`UpdateAnalysisTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a membership resource. |
| `analysisTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the analysis template resource. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the analysis template. |

Response (`UpdateAnalysisTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisTemplate` | [AnalysisTemplate](shapes-3.md#analysistemplate) | body |  | The analysis template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateCollaboration`

- Updates collaboration metadata and can only be called by the collaboration owner.
- HTTP: `PATCH /collaborations/{collaborationIdentifier}` (success 200)
- CLI: `aws cleanrooms update-collaboration`
- boto3: `update_collaboration` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateCollaboration`

Request (`UpdateCollaborationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the collaboration. |
| `name` | string | body | no | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A human-readable identifier provided by the collaboration owner. Display names are not unique. |
| `description` | string | body | no | length 0..255; pattern `^(?!\s+$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A description of the collaboration. |
| `analyticsEngine` | [AnalyticsEngine](shapes-1.md#analyticsengine) | body | no |  | The analytics engine.<br>Note:<br>After July 16, 2025, the `CLEAN_ROOMS_SQL` parameter will no longer be available. |

Response (`UpdateCollaborationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaboration` | [Collaboration](shapes-3.md#collaboration) | body |  | The entire collaboration that has been updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateCollaborationChangeRequest`

- Updates an existing collaboration change request. This operation allows approval actions for pending change requests in collaborations (APPROVE, DENY, CANCEL, COMMIT).<br>For change requests without automatic approval, a member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually CANCEL or COMMIT a change request.
- HTTP: `PATCH /collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}` (success 200)
- CLI: `aws cleanrooms update-collaboration-change-request`
- boto3: `update_collaboration_change_request` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateCollaborationChangeRequest`

Request (`UpdateCollaborationChangeRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the collaboration that contains the change request to be updated. |
| `changeRequestIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the specific change request to be updated within the collaboration. |
| `action` | [ChangeRequestAction](shapes-1.md#changerequestaction) | body | yes |  | The action to perform on the change request. Valid values include APPROVE (approve the change), DENY (reject the change), CANCEL (cancel the request), and COMMIT (commit after the request is approved).<br>For change requests without automatic approval, a member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually CANCEL or COMMIT a change request. |

Response (`UpdateCollaborationChangeRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `collaborationChangeRequest` | [CollaborationChangeRequest](shapes-3.md#collaborationchangerequest) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguredAudienceModelAssociation`

- Provides the details necessary to update a configured audience model association.
- HTTP: `PATCH /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms update-configured-audience-model-association`
- boto3: `update_configured_audience_model_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateConfiguredAudienceModelAssociation`

Request (`UpdateConfiguredAudienceModelAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the configured audience model association that you want to update. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier of the membership that contains the configured audience model association that you want to update. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the configured audience model association. |
| `name` | string | body | no | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A new name for the configured audience model association. |

Response (`UpdateConfiguredAudienceModelAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelAssociation` | [ConfiguredAudienceModelAssociation](shapes-1.md#configuredaudiencemodelassociation) | body |  | Details about the configured audience model association that you updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguredTable`

- Updates a configured table.
- HTTP: `PATCH /configuredTables/{configuredTableIdentifier}` (success 200)
- CLI: `aws cleanrooms update-configured-table`
- boto3: `update_configured_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateConfiguredTable`, `cleanrooms:UpdateConfiguredTableAllowedColumns`, `cleanrooms:UpdateConfiguredTableReference`

Request (`UpdateConfiguredTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the configured table to update. Currently accepts the configured table ID. |
| `name` | string | body | no | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A new name for the configured table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the configured table. |
| `tableReference` | [TableReference](shapes-3.md#tablereference) | body | no |  |  |
| `allowedColumns` | list<string> | body | no | length 1.. | The columns of the underlying table that can be used by collaborations or analysis rules. |
| `analysisMethod` | [AnalysisMethod](shapes-1.md#analysismethod) | body | no |  | The analysis method for the configured table.<br>`DIRECT_QUERY` allows SQL queries to be run directly on this table.<br>`DIRECT_JOB` allows PySpark jobs to be run directly on this table.<br>`MULTIPLE` allows both SQL queries and PySpark jobs to be run directly on this table. |
| `selectedAnalysisMethods` | list<[SelectedAnalysisMethod](shapes-3.md#selectedanalysismethod)> | body | no |  | The selected analysis methods for the table configuration update. |

Response (`UpdateConfiguredTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTable` | [ConfiguredTable](shapes-3.md#configuredtable) | body |  | The updated configured table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguredTableAnalysisRule`

- Updates a configured table analysis rule.
- HTTP: `PATCH /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms update-configured-table-analysis-rule`
- boto3: `update_configured_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateConfiguredTableAnalysisRule`

Request (`UpdateConfiguredTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the configured table that the analysis rule applies to. Currently accepts the configured table ID. |
| `analysisRuleType` | [ConfiguredTableAnalysisRuleType](shapes-1.md#configuredtableanalysisruletype) | uri | yes |  | The analysis rule type to be updated. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |
| `analysisRulePolicy` | [ConfiguredTableAnalysisRulePolicy](shapes-2.md#configuredtableanalysisrulepolicy) | body | yes |  | The new analysis rule policy for the configured table analysis rule. |

Response (`UpdateConfiguredTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAnalysisRule](shapes-2.md#configuredtableanalysisrule) | body |  | The entire updated analysis rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguredTableAssociation`

- Updates a configured table association.
- HTTP: `PATCH /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms update-configured-table-association`
- boto3: `update_configured_table_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateConfiguredTableAssociation`, `iam:PassRole`

Request (`UpdateConfiguredTableAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the configured table association to update. Currently accepts the configured table association ID. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for the membership that the configured table association belongs to. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the configured table association. |
| `roleArn` | string | body | no | length 32..512; pattern `^arn:aws:iam::[\w]+:role/[\w+=./@-]+$` | The service will assume this role to access catalog metadata and query the table. |

Response (`UpdateConfiguredTableAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredTableAssociation` | [ConfiguredTableAssociation](shapes-2.md#configuredtableassociation) | body |  | The entire updated configured table association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguredTableAssociationAnalysisRule`

- Updates the analysis rule for a configured table association.
- HTTP: `PATCH /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms update-configured-table-association-analysis-rule`
- boto3: `update_configured_table_association_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateConfiguredTableAssociationAnalysisRule`

Request (`UpdateConfiguredTableAssociationAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| `configuredTableAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for the configured table association to update. |
| `analysisRuleType` | [ConfiguredTableAssociationAnalysisRuleType](shapes-1.md#configuredtableassociationanalysisruletype) | uri | yes |  | The analysis rule type that you want to update. |
| `analysisRulePolicy` | [ConfiguredTableAssociationAnalysisRulePolicy](shapes-1.md#configuredtableassociationanalysisrulepolicy) | body | yes |  | The updated analysis rule policy for the conﬁgured table association. |

Response (`UpdateConfiguredTableAssociationAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [ConfiguredTableAssociationAnalysisRule](shapes-1.md#configuredtableassociationanalysisrule) | body |  | The updated analysis rule for the conﬁgured table association. In the console, the `ConfiguredTableAssociationAnalysisRule` is referred to as the collaboration analysis rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIdMappingTable`

- Provides the details that are necessary to update an ID mapping table.
- HTTP: `PATCH /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}` (success 200)
- CLI: `aws cleanrooms update-id-mapping-table`
- boto3: `update_id_mapping_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateIdMappingTable`

Request (`UpdateIdMappingTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idMappingTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID mapping table that you want to update. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID mapping table that you want to update. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the ID mapping table. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services KMS key. |

Response (`UpdateIdMappingTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idMappingTable` | [IdMappingTable](shapes-2.md#idmappingtable) | body |  | The updated ID mapping table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIdNamespaceAssociation`

- Provides the details that are necessary to update an ID namespace association.
- HTTP: `PATCH /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}` (success 200)
- CLI: `aws cleanrooms update-id-namespace-association`
- boto3: `update_id_namespace_association` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateIdNamespaceAssociation`

Request (`UpdateIdNamespaceAssociationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `idNamespaceAssociationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the ID namespace association that you want to update. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the ID namespace association that you want to update. |
| `name` | string | body | no | length 1..100; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | A new name for the ID namespace association. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the ID namespace association. |
| `idMappingConfig` | [IdMappingConfig](shapes-1.md#idmappingconfig) | body | no |  | The configuration settings for the ID mapping table. |

Response (`UpdateIdNamespaceAssociationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `idNamespaceAssociation` | [IdNamespaceAssociation](shapes-1.md#idnamespaceassociation) | body |  | The updated ID namespace association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIntermediateTable`

- Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing columns. Only the intermediate table owner can call this operation.
- HTTP: `PATCH /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}` (success 200)
- CLI: `aws cleanrooms update-intermediate-table`
- boto3: `update_intermediate_table` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateIntermediateTable`

Request (`UpdateIntermediateTableInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table to update. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | A new description for the intermediate table. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws:kms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the customer-managed KMS key to use for encrypting future population data. |
| `columns` | list<[IntermediateTableColumn](shapes-1.md#intermediatetablecolumn)> | body | no |  | The list of columns with updated type definitions. Only the type of existing columns can be updated. |

Response (`UpdateIntermediateTableOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `intermediateTable` | [IntermediateTable](shapes-2.md#intermediatetable) | body |  | The updated intermediate table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateIntermediateTableAnalysisRule`

- Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this operation.
- HTTP: `PATCH /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}` (success 200)
- CLI: `aws cleanrooms update-intermediate-table-analysis-rule`
- boto3: `update_intermediate_table_analysis_rule` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateIntermediateTableAnalysisRule`

Request (`UpdateIntermediateTableAnalysisRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership that contains the intermediate table. |
| `intermediateTableIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the intermediate table for which to update the analysis rule. |
| `analysisRuleType` | [IntermediateTableAnalysisRuleType](shapes-1.md#intermediatetableanalysisruletype) | uri | yes |  | The type of analysis rule to update. Currently, only `CUSTOM` is supported. |
| `analysisRulePolicy` | [IntermediateTableAnalysisRulePolicy](shapes-2.md#intermediatetableanalysisrulepolicy) | body | yes |  | The updated analysis rule policy for the intermediate table. |

Response (`UpdateIntermediateTableAnalysisRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `analysisRule` | [IntermediateTableAnalysisRule](shapes-2.md#intermediatetableanalysisrule) | body |  | The updated analysis rule for the intermediate table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateMembership`

- Updates a membership.
- HTTP: `PATCH /memberships/{membershipIdentifier}` (success 200)
- CLI: `aws cleanrooms update-membership`
- boto3: `update_membership` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateMembership`, `iam:PassRole`

Request (`UpdateMembershipInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the membership. |
| `queryLogStatus` | [MembershipQueryLogStatus](shapes-2.md#membershipquerylogstatus) | body | no |  | An indicator as to whether query logging has been enabled or disabled for the membership.<br>When `ENABLED`, Clean Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `jobLogStatus` | [MembershipJobLogStatus](shapes-2.md#membershipjoblogstatus) | body | no |  | An indicator as to whether job logging has been enabled or disabled for the collaboration.<br>When `ENABLED`, Clean Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs. The default value is `DISABLED`. |
| `defaultResultConfiguration` | [MembershipProtectedQueryResultConfiguration](shapes-2.md#membershipprotectedqueryresultconfiguration) | body | no |  | The default protected query result configuration as specified by the member who can receive results. |
| `defaultJobResultConfiguration` | [MembershipProtectedJobResultConfiguration](shapes-2.md#membershipprotectedjobresultconfiguration) | body | no |  | The default job result configuration. |
| `membershipPaymentConfiguration` | [UpdateMembershipPaymentConfiguration](shapes-3.md#updatemembershippaymentconfiguration) | body | no |  | The payment configuration to update for the membership. |

Response (`UpdateMembershipOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membership` | [Membership](shapes-2.md#membership) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdatePrivacyBudgetTemplate`

- Updates the privacy budget template for the specified collaboration.
- HTTP: `PATCH /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}` (success 200)
- CLI: `aws cleanrooms update-privacy-budget-template`
- boto3: `update_privacy_budget_template` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdatePrivacyBudgetTemplate`

Request (`UpdatePrivacyBudgetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for one of your memberships for a collaboration. The privacy budget template is updated in the collaboration that this membership belongs to. Accepts a membership ID. |
| `privacyBudgetTemplateIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for your privacy budget template that you want to update. |
| `privacyBudgetType` | [PrivacyBudgetType](shapes-2.md#privacybudgettype) | body | yes |  | Specifies the type of the privacy budget template. |
| `parameters` | [PrivacyBudgetTemplateUpdateParameters](shapes-2.md#privacybudgettemplateupdateparameters) | body | no |  | Specifies the epsilon and noise parameters for the privacy budget template. |

Response (`UpdatePrivacyBudgetTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privacyBudgetTemplate` | [PrivacyBudgetTemplate](shapes-2.md#privacybudgettemplate) | body |  | Summary of the privacy budget template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateProtectedJob`

- Updates the processing of a currently running job.
- HTTP: `PATCH /memberships/{membershipIdentifier}/protectedJobs/{protectedJobIdentifier}` (success 200)
- CLI: `aws cleanrooms update-protected-job`
- boto3: `update_protected_job` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateProtectedJob`
- Idempotent

Request (`UpdateProtectedJobInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a member of a protected job instance. |
| `protectedJobIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the protected job to update. |
| `targetStatus` | [TargetProtectedJobStatus](shapes-3.md#targetprotectedjobstatus) | body | yes |  | The target status of a protected job. Used to update the execution status of a currently running job. |

Response (`UpdateProtectedJobOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedJob` | [ProtectedJob](shapes-3.md#protectedjob) | body |  | The protected job output. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateProtectedQuery`

- Updates the processing of a currently running query.
- HTTP: `PATCH /memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}` (success 200)
- CLI: `aws cleanrooms update-protected-query`
- boto3: `update_protected_query` (client `cleanrooms`)
- IAM actions: `cleanrooms:UpdateProtectedQuery`
- Idempotent

Request (`UpdateProtectedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a member of a protected query instance. |
| `protectedQueryIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier for a protected query instance. |
| `targetStatus` | string | body | yes |  | The target status of a query. Used to update the execution status of a currently running query. |

Response (`UpdateProtectedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `protectedQuery` | [ProtectedQuery](shapes-3.md#protectedquery) | body |  | The protected query output. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanrooms/service/2022-02-17/cleanrooms-2022-02-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cleanrooms/2022-02-17/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cleanrooms/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
