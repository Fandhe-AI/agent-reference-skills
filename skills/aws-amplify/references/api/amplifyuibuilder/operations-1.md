---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json
---

# AWS Amplify UI Builder operations (amplifyuibuilder)

## Signature / Usage

Operations of `amplifyuibuilder` (sdkId `AmplifyUIBuilder`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateComponent`, built from the `smithy.api#http` trait; no values or body.

```http
POST /app/{appId}/environment/{environmentName}/components HTTP/1.1
```

## Options / Props

### `CreateComponent`

- Creates a new component for an Amplify app.
- HTTP: `POST /app/{appId}/environment/{environmentName}/components`
- CLI: `aws amplifyuibuilder create-component`
- boto3: `create_component` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:CreateComponent`, `amplifyuibuilder:TagResource`
- Idempotent

Request (`CreateComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app to associate with the component. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `componentToCreate` | [CreateComponentData](shapes-1.md#createcomponentdata) | payload | yes |  | Represents the configuration of the component to create. |

Response (`CreateComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Component](shapes-1.md#component) | payload |  | Describes the configuration of the new component. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateForm`

- Creates a new form for an Amplify app.
- HTTP: `POST /app/{appId}/environment/{environmentName}/forms`
- CLI: `aws amplifyuibuilder create-form`
- boto3: `create_form` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:CreateForm`, `amplifyuibuilder:TagResource`
- Idempotent

Request (`CreateFormRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app to associate with the form. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `formToCreate` | [CreateFormData](shapes-1.md#createformdata) | payload | yes |  | Represents the configuration of the form to create. |

Response (`CreateFormResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Form](shapes-1.md#form) | payload |  | Describes the configuration of the new form. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateTheme`

- Creates a theme to apply to the components in an Amplify app.
- HTTP: `POST /app/{appId}/environment/{environmentName}/themes`
- CLI: `aws amplifyuibuilder create-theme`
- boto3: `create_theme` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:CreateTheme`, `amplifyuibuilder:TagResource`
- Idempotent

Request (`CreateThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app associated with the theme. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `themeToCreate` | [CreateThemeData](shapes-1.md#createthemedata) | payload | yes |  | Represents the configuration of the theme to create. |

Response (`CreateThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Theme](shapes-1.md#theme) | payload |  | Describes the configuration of the new theme. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `DeleteComponent`

- Deletes a component from an Amplify app.
- HTTP: `DELETE /app/{appId}/environment/{environmentName}/components/{id}`
- CLI: `aws amplifyuibuilder delete-component`
- boto3: `delete_component` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:DeleteComponent`
- Idempotent

Request (`DeleteComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app associated with the component to delete. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID of the component to delete. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteForm`

- Deletes a form from an Amplify app.
- HTTP: `DELETE /app/{appId}/environment/{environmentName}/forms/{id}`
- CLI: `aws amplifyuibuilder delete-form`
- boto3: `delete_form` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:DeleteForm`
- Idempotent

Request (`DeleteFormRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app associated with the form to delete. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID of the form to delete. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteTheme`

- Deletes a theme from an Amplify app.
- HTTP: `DELETE /app/{appId}/environment/{environmentName}/themes/{id}`
- CLI: `aws amplifyuibuilder delete-theme`
- boto3: `delete_theme` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:DeleteTheme`
- Idempotent

Request (`DeleteThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app associated with the theme to delete. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID of the theme to delete. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ExchangeCodeForToken`

- Note:<br>This is for internal use.<br>Amplify uses this action to exchange an access code for a token.
- HTTP: `POST /tokens/{provider}`
- CLI: `aws amplifyuibuilder exchange-code-for-token`
- boto3: `exchange_code_for_token` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ExchangeCodeForToken`

Request (`ExchangeCodeForTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provider` | string | uri | yes |  | The third-party provider for the token. The only valid value is `figma`. |
| `request` | [ExchangeCodeForTokenRequestBody](shapes-1.md#exchangecodefortokenrequestbody) | payload | yes |  | Describes the configuration of the request. |

Response (`ExchangeCodeForTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | sensitive | The access token. |
| `expiresIn` | integer | body |  | The date and time when the new access token expires. |
| `refreshToken` | string | body | sensitive | The token to use to refresh a previously issued access token that might have expired. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ExportComponents`

- Exports component configurations to code that is ready to integrate into an Amplify app.
- HTTP: `GET /export/app/{appId}/environment/{environmentName}/components`
- CLI: `aws amplifyuibuilder export-components`
- boto3: `export_components` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ExportComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entities`
- Read-only

Request (`ExportComponentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app to export components to. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |

Response (`ExportComponentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[Component](shapes-1.md#component)> | body |  | Represents the configuration of the exported components. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ExportForms`

- Exports form configurations to code that is ready to integrate into an Amplify app.
- HTTP: `GET /export/app/{appId}/environment/{environmentName}/forms`
- CLI: `aws amplifyuibuilder export-forms`
- boto3: `export_forms` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ExportForms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entities`
- Read-only

Request (`ExportFormsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app to export forms to. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |

Response (`ExportFormsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[Form](shapes-1.md#form)> | body |  | Represents the configuration of the exported forms. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ExportThemes`

- Exports theme configurations to code that is ready to integrate into an Amplify app.
- HTTP: `GET /export/app/{appId}/environment/{environmentName}/themes`
- CLI: `aws amplifyuibuilder export-themes`
- boto3: `export_themes` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ExportThemes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `entities`
- Read-only

Request (`ExportThemesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app to export the themes to. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |

Response (`ExportThemesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[Theme](shapes-1.md#theme)> | body |  | Represents the configuration of the exported themes. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `GetCodegenJob`

- Returns an existing code generation job.
- HTTP: `GET /app/{appId}/environment/{environmentName}/codegen-jobs/{id}`
- CLI: `aws amplifyuibuilder get-codegen-job`
- boto3: `get_codegen_job` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:GetCodegenJob`
- Read-only

Request (`GetCodegenJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID of the Amplify app associated with the code generation job. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app associated with the code generation job. |
| `id` | string | uri | yes |  | The unique ID of the code generation job. |

Response (`GetCodegenJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [CodegenJob](shapes-1.md#codegenjob) | payload |  | The configuration settings for the code generation job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetComponent`

- Returns an existing component for an Amplify app.
- HTTP: `GET /app/{appId}/environment/{environmentName}/components/{id}`
- CLI: `aws amplifyuibuilder get-component`
- boto3: `get_component` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:GetComponent`
- Read-only

Request (`GetComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID of the component. |

Response (`GetComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `component` | [Component](shapes-1.md#component) | payload |  | Represents the configuration settings for the component. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetForm`

- Returns an existing form for an Amplify app.
- HTTP: `GET /app/{appId}/environment/{environmentName}/forms/{id}`
- CLI: `aws amplifyuibuilder get-form`
- boto3: `get_form` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:GetForm`
- Read-only

Request (`GetFormRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID of the form. |

Response (`GetFormResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `form` | [Form](shapes-1.md#form) | payload |  | Represents the configuration settings for the form. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetMetadata`

- Returns existing metadata for an Amplify app.
- HTTP: `GET /app/{appId}/environment/{environmentName}/metadata`
- CLI: `aws amplifyuibuilder get-metadata`
- boto3: `get_metadata` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:GetMetadata`
- Read-only

Request (`GetMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |

Response (`GetMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `features` | map<string, string> | body |  | Represents the configuration settings for the features metadata. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `GetTheme`

- Returns an existing theme for an Amplify app.
- HTTP: `GET /app/{appId}/environment/{environmentName}/themes/{id}`
- CLI: `aws amplifyuibuilder get-theme`
- boto3: `get_theme` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:GetTheme`
- Read-only

Request (`GetThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID of the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID for the theme. |

Response (`GetThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `theme` | [Theme](shapes-1.md#theme) | payload |  | Represents the configuration settings for the theme. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCodegenJobs`

- Retrieves a list of code generation jobs for a specified Amplify app and backend environment.
- HTTP: `GET /app/{appId}/environment/{environmentName}/codegen-jobs`
- CLI: `aws amplifyuibuilder list-codegen-jobs`
- boto3: `list_codegen_jobs` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ListCodegenJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entities`
- Read-only

Request (`ListCodegenJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` | The maximum number of jobs to retrieve. |

Response (`ListCodegenJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[CodegenJobSummary](shapes-1.md#codegenjobsummary)> | body |  | The list of code generation jobs for the Amplify app. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListComponents`

- Retrieves a list of components for a specified Amplify app and backend environment.
- HTTP: `GET /app/{appId}/environment/{environmentName}/components`
- CLI: `aws amplifyuibuilder list-components`
- boto3: `list_components` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ListComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entities`
- Read-only

Request (`ListComponentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of components to retrieve. |

Response (`ListComponentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[ComponentSummary](shapes-1.md#componentsummary)> | body |  | The list of components for the Amplify app. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ListForms`

- Retrieves a list of forms for a specified Amplify app and backend environment.
- HTTP: `GET /app/{appId}/environment/{environmentName}/forms`
- CLI: `aws amplifyuibuilder list-forms`
- boto3: `list_forms` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ListForms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entities`
- Read-only

Request (`ListFormsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of forms to retrieve. |

Response (`ListFormsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[FormSummary](shapes-1.md#formsummary)> | body |  | The list of forms for the Amplify app. |
| `nextToken` | string | body |  | The pagination token that's included if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `ListTagsForResource`

- Returns a list of tags for a specified Amazon Resource Name (ARN).
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws amplifyuibuilder list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) to use to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | A list of tag key value pairs for a specified Amazon Resource Name (ARN). |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `ListThemes`

- Retrieves a list of themes for a specified Amplify app and backend environment.
- HTTP: `GET /app/{appId}/environment/{environmentName}/themes`
- CLI: `aws amplifyuibuilder list-themes`
- boto3: `list_themes` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:ListThemes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entities`
- Read-only

Request (`ListThemesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `nextToken` | string | query `nextToken` | no |  | The token to request the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of theme results to return in the response. |

Response (`ListThemesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[ThemeSummary](shapes-1.md#themesummary)> | body |  | The list of themes for the Amplify app. |
| `nextToken` | string | body |  | The pagination token that's returned if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `PutMetadataFlag`

- Stores the metadata information about a feature on a form.
- HTTP: `PUT /app/{appId}/environment/{environmentName}/metadata/features/{featureName}`
- CLI: `aws amplifyuibuilder put-metadata-flag`
- boto3: `put_metadata_flag` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:PutMetadataFlag`
- Idempotent

Request (`PutMetadataFlagRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `featureName` | string | uri | yes |  | The name of the feature associated with the metadata. |
| `body` | [PutMetadataFlagBody](shapes-1.md#putmetadataflagbody) | payload | yes |  | The metadata information to store. |

Response: none

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `RefreshToken`

- Note:<br>This is for internal use.<br>Amplify uses this action to refresh a previously issued access token that might have expired.
- HTTP: `POST /tokens/{provider}/refresh`
- CLI: `aws amplifyuibuilder refresh-token`
- boto3: `refresh_token` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:RefreshToken`

Request (`RefreshTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provider` | string | uri | yes |  | The third-party provider for the token. The only valid value is `figma`. |
| `refreshTokenBody` | [RefreshTokenRequestBody](shapes-1.md#refreshtokenrequestbody) | payload | yes |  | Information about the refresh token request. |

Response (`RefreshTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessToken` | string | body | sensitive | The access token. |
| `expiresIn` | integer | body |  | The date and time when the new access token expires. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception)

### `StartCodegenJob`

- Starts a code generation job for a specified Amplify app and backend environment.
- HTTP: `POST /app/{appId}/environment/{environmentName}/codegen-jobs`
- CLI: `aws amplifyuibuilder start-codegen-job`
- boto3: `start_codegen_job` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:StartCodegenJob`

Request (`StartCodegenJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `clientToken` | string | query `clientToken` | no |  | The idempotency token used to ensure that the code generation job request completes only once. |
| `codegenJobToCreate` | [StartCodegenJobData](shapes-1.md#startcodegenjobdata) | payload | yes |  | The code generation job resource configuration. |

Response (`StartCodegenJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [CodegenJob](shapes-1.md#codegenjob) | payload |  | The code generation job for a UI component that is associated with an Amplify app. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Tags the resource with a tag key and value.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws amplifyuibuilder tag-resource`
- boto3: `tag_resource` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) to use to tag a resource. |
| `tags` | map<string, string> | body | yes |  | A list of tag key value pairs for a specified Amazon Resource Name (ARN). |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UntagResource`

- Untags a resource with a specified Amazon Resource Name (ARN).
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws amplifyuibuilder untag-resource`
- boto3: `untag_resource` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) to use to untag a resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The tag keys to use to untag a resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception)

### `UpdateComponent`

- Updates an existing component.
- HTTP: `PATCH /app/{appId}/environment/{environmentName}/components/{id}`
- CLI: `aws amplifyuibuilder update-component`
- boto3: `update_component` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:UpdateComponent`
- Idempotent

Request (`UpdateComponentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID for the component. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `updatedComponent` | [UpdateComponentData](shapes-1.md#updatecomponentdata) | payload | yes |  | The configuration of the updated component. |

Response (`UpdateComponentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Component](shapes-1.md#component) | payload |  | Describes the configuration of the updated component. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception)

### `UpdateForm`

- Updates an existing form.
- HTTP: `PATCH /app/{appId}/environment/{environmentName}/forms/{id}`
- CLI: `aws amplifyuibuilder update-form`
- boto3: `update_form` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:UpdateForm`
- Idempotent

Request (`UpdateFormRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID for the form. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `updatedForm` | [UpdateFormData](shapes-1.md#updateformdata) | payload | yes |  | The request accepts the following data in JSON format. |

Response (`UpdateFormResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Form](shapes-1.md#form) | payload |  | Describes the configuration of the updated form. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception)

### `UpdateTheme`

- Updates an existing theme.
- HTTP: `PATCH /app/{appId}/environment/{environmentName}/themes/{id}`
- CLI: `aws amplifyuibuilder update-theme`
- boto3: `update_theme` (client `amplifyuibuilder`)
- IAM actions: `amplifyuibuilder:UpdateTheme`
- Idempotent

Request (`UpdateThemeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `appId` | string | uri | yes |  | The unique ID for the Amplify app. |
| `environmentName` | string | uri | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | uri | yes |  | The unique ID for the theme. |
| `clientToken` | string | query `clientToken` | no |  | The unique client token. |
| `updatedTheme` | [UpdateThemeData](shapes-1.md#updatethemedata) | payload | yes |  | The configuration of the updated theme. |

Response (`UpdateThemeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `entity` | [Theme](shapes-1.md#theme) | payload |  | Describes the configuration of the updated theme. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifyuibuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/amplifyuibuilder/2021-08-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifyuibuilder/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
