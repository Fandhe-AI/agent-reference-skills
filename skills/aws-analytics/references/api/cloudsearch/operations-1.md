---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json
---

# Amazon CloudSearch operations (cloudsearch)

## Signature / Usage

Operations of `cloudsearch` (sdkId `CloudSearch`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BuildSuggesters`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=BuildSuggesters&Version=2013-01-01
```

## Options / Props

### `BuildSuggesters`

- Indexes the search suggestions. For more information, see [Configuring Suggesters](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-suggestions.html#configuring-suggesters) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=BuildSuggesters`
- CLI: `aws cloudsearch build-suggesters`
- boto3: `build_suggesters` (client `cloudsearch`)
- IAM actions: `cloudsearch:BuildSuggesters`

Request (`BuildSuggestersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`BuildSuggestersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FieldNames` | list<string> |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDomain`

- Creates a new search domain. For more information, see [Creating a Search Domain](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/creating-domains.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=CreateDomain`
- CLI: `aws cloudsearch create-domain`
- boto3: `create_domain` (client `cloudsearch`)
- IAM actions: `cloudsearch:CreateDomain`

Request (`CreateDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | A name for the domain you are creating. Allowed characters are a-z (lower-case letters), 0-9, and hyphen (-). Domain names must start with a letter or number and be at least 3 and no more than 28 characters long. |

Response (`CreateDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainStatus` | [DomainStatus](shapes-1.md#domainstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DefineAnalysisScheme`

- Configures an analysis scheme that can be applied to a `text` or `text-array` field to define language-specific text processing options. For more information, see [Configuring Analysis Schemes](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-analysis-schemes.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DefineAnalysisScheme`
- CLI: `aws cloudsearch define-analysis-scheme`
- boto3: `define_analysis_scheme` (client `cloudsearch`)
- IAM actions: `cloudsearch:DefineAnalysisScheme`

Request (`DefineAnalysisSchemeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `AnalysisScheme` | [AnalysisScheme](shapes-1.md#analysisscheme) | yes |  |  |

Response (`DefineAnalysisSchemeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisScheme` | [AnalysisSchemeStatus](shapes-1.md#analysisschemestatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DefineExpression`

- Configures an `Expression` for the search domain. Used to create new expressions and modify existing ones. If the expression exists, the new configuration replaces the old one. For more information, see [Configuring Expressions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-expressions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DefineExpression`
- CLI: `aws cloudsearch define-expression`
- boto3: `define_expression` (client `cloudsearch`)
- IAM actions: `cloudsearch:DefineExpression`

Request (`DefineExpressionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `Expression` | [Expression](shapes-1.md#expression) | yes |  |  |

Response (`DefineExpressionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Expression` | [ExpressionStatus](shapes-1.md#expressionstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DefineIndexField`

- Configures an `IndexField` for the search domain. Used to create new fields and modify existing ones. You must specify the name of the domain you are configuring and an index field configuration. The index field configuration specifies a unique name, the index field type, and the options you want to configure for the field. The options you can specify depend on the `IndexFieldType`. If the field exists, the new configuration replaces the old one. For more information, see [Configuring Index Fields](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-index-fields.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DefineIndexField`
- CLI: `aws cloudsearch define-index-field`
- boto3: `define_index_field` (client `cloudsearch`)
- IAM actions: `cloudsearch:DefineIndexField`

Request (`DefineIndexFieldRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexField` | [IndexField](shapes-1.md#indexfield) | yes |  | The index field and field options you want to configure. |

Response (`DefineIndexFieldResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexField` | [IndexFieldStatus](shapes-1.md#indexfieldstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DefineSuggester`

- Configures a suggester for a domain. A suggester enables you to display possible matches before users finish typing their queries. When you configure a suggester, you must specify the name of the text field you want to search for possible matches and a unique name for the suggester. For more information, see [Getting Search Suggestions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-suggestions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DefineSuggester`
- CLI: `aws cloudsearch define-suggester`
- boto3: `define_suggester` (client `cloudsearch`)
- IAM actions: `cloudsearch:DefineSuggester`

Request (`DefineSuggesterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `Suggester` | [Suggester](shapes-1.md#suggester) | yes |  |  |

Response (`DefineSuggesterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Suggester` | [SuggesterStatus](shapes-1.md#suggesterstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAnalysisScheme`

- Deletes an analysis scheme. For more information, see [Configuring Analysis Schemes](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-analysis-schemes.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DeleteAnalysisScheme`
- CLI: `aws cloudsearch delete-analysis-scheme`
- boto3: `delete_analysis_scheme` (client `cloudsearch`)
- IAM actions: `cloudsearch:DeleteAnalysisScheme`

Request (`DeleteAnalysisSchemeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `AnalysisSchemeName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` | The name of the analysis scheme you want to delete. |

Response (`DeleteAnalysisSchemeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisScheme` | [AnalysisSchemeStatus](shapes-1.md#analysisschemestatus) |  | The status of the analysis scheme being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDomain`

- Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be recovered. For more information, see [Deleting a Search Domain](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/deleting-domains.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DeleteDomain`
- CLI: `aws cloudsearch delete-domain`
- boto3: `delete_domain` (client `cloudsearch`)
- IAM actions: `cloudsearch:DeleteDomain`

Request (`DeleteDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to permanently delete. |

Response (`DeleteDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainStatus` | [DomainStatus](shapes-1.md#domainstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception)

### `DeleteExpression`

- Removes an `Expression` from the search domain. For more information, see [Configuring Expressions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-expressions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DeleteExpression`
- CLI: `aws cloudsearch delete-expression`
- boto3: `delete_expression` (client `cloudsearch`)
- IAM actions: `cloudsearch:DeleteExpression`

Request (`DeleteExpressionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `ExpressionName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` | The name of the `Expression` to delete. |

Response (`DeleteExpressionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Expression` | [ExpressionStatus](shapes-1.md#expressionstatus) |  | The status of the expression being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIndexField`

- Removes an `IndexField` from the search domain. For more information, see [Configuring Index Fields](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-index-fields.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DeleteIndexField`
- CLI: `aws cloudsearch delete-index-field`
- boto3: `delete_index_field` (client `cloudsearch`)
- IAM actions: `cloudsearch:DeleteIndexField`

Request (`DeleteIndexFieldRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexFieldName` | string | yes | length 1..64; pattern `^([a-z][a-z0-9_]*\*?\|\*[a-z0-9_]*)$` | The name of the index field your want to remove from the domain's indexing options. |

Response (`DeleteIndexFieldResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexField` | [IndexFieldStatus](shapes-1.md#indexfieldstatus) |  | The status of the index field being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSuggester`

- Deletes a suggester. For more information, see [Getting Search Suggestions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-suggestions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DeleteSuggester`
- CLI: `aws cloudsearch delete-suggester`
- boto3: `delete_suggester` (client `cloudsearch`)
- IAM actions: `cloudsearch:DeleteSuggester`

Request (`DeleteSuggesterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `SuggesterName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` | Specifies the name of the suggester you want to delete. |

Response (`DeleteSuggesterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Suggester` | [SuggesterStatus](shapes-1.md#suggesterstatus) |  | The status of the suggester being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAnalysisSchemes`

- Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text processing options for a `text` field. Can be limited to specific analysis schemes by name. By default, shows all analysis schemes and includes any pending changes to the configuration. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Configuring Analysis Schemes](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-analysis-schemes.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeAnalysisSchemes`
- CLI: `aws cloudsearch describe-analysis-schemes`
- boto3: `describe_analysis_schemes` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeAnalysisSchemes`

Request (`DescribeAnalysisSchemesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `AnalysisSchemeNames` | list<string> | no |  | The analysis schemes you want to describe. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeAnalysisSchemesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AnalysisSchemes` | list<[AnalysisSchemeStatus](shapes-1.md#analysisschemestatus)> |  | The analysis scheme descriptions. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAvailabilityOptions`

- Gets the availability options configured for a domain. By default, shows the configuration with any pending changes. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Configuring Availability Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-availability-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeAvailabilityOptions`
- CLI: `aws cloudsearch describe-availability-options`
- boto3: `describe_availability_options` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeAvailabilityOptions`

Request (`DescribeAvailabilityOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeAvailabilityOptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityOptions` | [AvailabilityOptionsStatus](shapes-1.md#availabilityoptionsstatus) |  | The availability options configured for the domain. Indicates whether Multi-AZ is enabled for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDomainEndpointOptions`

- Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over HTTPS. For more information, see [Configuring Domain Endpoint Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-domain-endpoint-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeDomainEndpointOptions`
- CLI: `aws cloudsearch describe-domain-endpoint-options`
- boto3: `describe_domain_endpoint_options` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeDomainEndpointOptions`

Request (`DescribeDomainEndpointOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | A string that represents the name of a domain. |
| `Deployed` | boolean | no |  | Whether to retrieve the latest configuration (which might be in a Processing state) or the current, active configuration. Defaults to `false`. |

Response (`DescribeDomainEndpointOptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainEndpointOptions` | [DomainEndpointOptionsStatus](shapes-1.md#domainendpointoptionsstatus) |  | The status and configuration of a search domain's endpoint options. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDomains`

- Gets information about the search domains owned by this account. Can be limited to specific domains. Shows all domains by default. To get the number of searchable documents in a domain, use the console or submit a `matchall` request to your domain's search endpoint: `q=matchall&q.parser=structured&size=0`. For more information, see [Getting Information about a Search Domain](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-domain-info.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeDomains`
- CLI: `aws cloudsearch describe-domains`
- boto3: `describe_domains` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeDomains`

Request (`DescribeDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainNames` | list<string> | no |  | The names of the domains you want to include in the response. |

Response (`DescribeDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainStatusList` | list<[DomainStatus](shapes-1.md#domainstatus)> |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception)

### `DescribeExpressions`

- Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By default, shows all expressions and includes any pending changes to the configuration. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Configuring Expressions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-expressions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeExpressions`
- CLI: `aws cloudsearch describe-expressions`
- boto3: `describe_expressions` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeExpressions`

Request (`DescribeExpressionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `ExpressionNames` | list<string> | no |  | Limits the `DescribeExpressions` response to the specified expressions. If not specified, all expressions are shown. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeExpressionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Expressions` | list<[ExpressionStatus](shapes-1.md#expressionstatus)> |  | The expressions configured for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeIndexFields`

- Gets information about the index fields configured for the search domain. Can be limited to specific fields by name. By default, shows all fields and includes any pending changes to the configuration. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Getting Domain Information](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-domain-info.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeIndexFields`
- CLI: `aws cloudsearch describe-index-fields`
- boto3: `describe_index_fields` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeIndexFields`

Request (`DescribeIndexFieldsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `FieldNames` | list<string> | no |  | A list of the index fields you want to describe. If not specified, information is returned for all configured index fields. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeIndexFieldsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IndexFields` | list<[IndexFieldStatus](shapes-1.md#indexfieldstatus)> |  | The index fields configured for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeScalingParameters`

- Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search instance type and replication count. For more information, see [Configuring Scaling Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-scaling-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeScalingParameters`
- CLI: `aws cloudsearch describe-scaling-parameters`
- boto3: `describe_scaling_parameters` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeScalingParameters`

Request (`DescribeScalingParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`DescribeScalingParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingParameters` | [ScalingParametersStatus](shapes-1.md#scalingparametersstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeServiceAccessPolicies`

- Gets information about the access policies that control access to the domain's document and search endpoints. By default, shows the configuration with any pending changes. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Configuring Access for a Search Domain](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeServiceAccessPolicies`
- CLI: `aws cloudsearch describe-service-access-policies`
- boto3: `describe_service_access_policies` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeServiceAccessPolicies`

Request (`DescribeServiceAccessPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeServiceAccessPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessPolicies` | [AccessPoliciesStatus](shapes-1.md#accesspoliciesstatus) |  | The access rules configured for the domain specified in the request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSuggesters`

- Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and includes any pending changes to the configuration. Set the `Deployed` option to `true` to show the active configuration and exclude pending changes. For more information, see [Getting Search Suggestions](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/getting-suggestions.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=DescribeSuggesters`
- CLI: `aws cloudsearch describe-suggesters`
- boto3: `describe_suggesters` (client `cloudsearch`)
- IAM actions: `cloudsearch:DescribeSuggesters`

Request (`DescribeSuggestersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to describe. |
| `SuggesterNames` | list<string> | no |  | The suggesters you want to describe. |
| `Deployed` | boolean | no |  | Whether to display the deployed configuration (`true`) or include any pending changes (`false`). Defaults to `false`. |

Response (`DescribeSuggestersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Suggesters` | list<[SuggesterStatus](shapes-1.md#suggesterstatus)> |  | The suggesters configured for the domain specified in the request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `IndexDocuments`

- Tells the search domain to start indexing its documents using the latest indexing options. This operation must be invoked to activate options whose OptionStatus is `RequiresIndexDocuments`.
- HTTP: `POST /` with `Action=IndexDocuments`
- CLI: `aws cloudsearch index-documents`
- boto3: `index_documents` (client `cloudsearch`)
- IAM actions: `cloudsearch:IndexDocuments`

Request (`IndexDocumentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`IndexDocumentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FieldNames` | list<string> |  | The names of the fields that are currently being indexed. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDomainNames`

- Lists all search domains owned by an account.
- HTTP: `POST /` with `Action=ListDomainNames`
- CLI: `aws cloudsearch list-domain-names`
- boto3: `list_domain_names` (client `cloudsearch`)
- IAM actions: `cloudsearch:ListDomainNames`

Request: none

Response (`ListDomainNamesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainNames` | map<string, string> |  | The names of the search domains owned by an account. |

Errors: [`BaseException`](shapes-1.md#baseexception)

### `UpdateAvailabilityOptions`

- Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more information, see [Configuring Availability Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-availability-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=UpdateAvailabilityOptions`
- CLI: `aws cloudsearch update-availability-options`
- boto3: `update_availability_options` (client `cloudsearch`)
- IAM actions: `cloudsearch:UpdateAvailabilityOptions`

Request (`UpdateAvailabilityOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `MultiAZ` | boolean | yes |  | You expand an existing search domain to a second Availability Zone by setting the Multi-AZ option to true. Similarly, you can turn off the Multi-AZ option to downgrade the domain to a single Availability Zone by setting the Multi-AZ option to `false`. |

Response (`UpdateAvailabilityOptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityOptions` | [AvailabilityOptionsStatus](shapes-1.md#availabilityoptionsstatus) |  | The newly-configured availability options. Indicates whether Multi-AZ is enabled for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDomainEndpointOptions`

- Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over HTTPS. For more information, see [Configuring Domain Endpoint Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-domain-endpoint-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=UpdateDomainEndpointOptions`
- CLI: `aws cloudsearch update-domain-endpoint-options`
- boto3: `update_domain_endpoint_options` (client `cloudsearch`)
- IAM actions: `cloudsearch:UpdateDomainEndpointOptions`

Request (`UpdateDomainEndpointOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | A string that represents the name of a domain. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | yes |  | Whether to require that all requests to the domain arrive over HTTPS. We recommend Policy-Min-TLS-1-2-2019-07 for TLSSecurityPolicy. For compatibility with older clients, the default is Policy-Min-TLS-1-0-2019-07. |

Response (`UpdateDomainEndpointOptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainEndpointOptions` | [DomainEndpointOptionsStatus](shapes-1.md#domainendpointoptionsstatus) |  | The newly-configured domain endpoint options. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScalingParameters`

- Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is enabled, these values control the resources used per Availability Zone. For more information, see [Configuring Scaling Options](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-scaling-options.html) in the Amazon CloudSearch Developer Guide.
- HTTP: `POST /` with `Action=UpdateScalingParameters`
- CLI: `aws cloudsearch update-scaling-parameters`
- boto3: `update_scaling_parameters` (client `cloudsearch`)
- IAM actions: `cloudsearch:UpdateScalingParameters`

Request (`UpdateScalingParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `ScalingParameters` | [ScalingParameters](shapes-1.md#scalingparameters) | yes |  |  |

Response (`UpdateScalingParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingParameters` | [ScalingParametersStatus](shapes-1.md#scalingparametersstatus) |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceAccessPolicies`

- Configures the access rules that control access to the domain's document and search endpoints. For more information, see [Configuring Access for an Amazon CloudSearch Domain](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.html).
- HTTP: `POST /` with `Action=UpdateServiceAccessPolicies`
- CLI: `aws cloudsearch update-service-access-policies`
- boto3: `update_service_access_policies` (client `cloudsearch`)
- IAM actions: `cloudsearch:UpdateServiceAccessPolicies`

Request (`UpdateServiceAccessPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `AccessPolicies` | string | yes |  | The access rules you want to configure. These rules replace any existing rules. |

Response (`UpdateServiceAccessPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessPolicies` | [AccessPoliciesStatus](shapes-1.md#accesspoliciesstatus) |  | The access rules configured for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudsearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudsearch/2013-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudsearch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
