---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json
---

# Amazon DataZone operations (datazone) (part 5/5)

## Signature / Usage

Operations of `datazone` (sdkId `DataZone`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateDomainUnit`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /v2/domains/{domainIdentifier}/domain-units/{identifier} HTTP/1.1
```

## Options / Props

### `UpdateDomainUnit`

- Updates the domain unit.
- HTTP: `PUT /v2/domains/{domainIdentifier}/domain-units/{identifier}` (success 200)
- CLI: `aws datazone update-domain-unit`
- boto3: `update_domain_unit` (client `datazone`)
- IAM actions: `datazone:UpdateDomainUnit`
- Idempotent

Request (`UpdateDomainUnitInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to update a domain unit. |
| `identifier` | string | uri | yes | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit that you want to update. |
| `description` | string | body | no | length ..2048; sensitive | The description of the domain unit that you want to update. |
| `name` | string | body | no | length 1..128; pattern `^[\w -]+$`; sensitive | The name of the domain unit that you want to update. |

Response (`UpdateDomainUnitOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit that you want to update. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where you want to update the domain unit. |
| `name` | string | body | length 1..128; pattern `^[\w -]+$`; sensitive | The name of the domain unit that you want to update. |
| `owners` | list<[DomainUnitOwnerProperties](shapes-1.md#domainunitownerproperties)> | body | length ..20 | The owners of the domain unit that you want to update. |
| `description` | string | body | length ..2048; sensitive | The description of the domain unit that you want to update. |
| `parentDomainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the parent domain unit. |
| `createdAt` | timestamp | body |  | The time stamp at which the domain unit that you want to update was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which the domain unit was last updated. |
| `createdBy` | string | body |  | The user who created the domain unit that you want to update. |
| `lastUpdatedBy` | string | body |  | The user who last updated the domain unit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateEnvironment`

- Updates the specified environment in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/environments/{identifier}` (success 200)
- CLI: `aws datazone update-environment`
- boto3: `update_environment` (client `datazone`)
- IAM actions: `datazone:UpdateEnvironment`

Request (`UpdateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which the environment is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment that is to be updated. |
| `name` | string | body | no |  | The name to be updated as part of the `UpdateEnvironment` action. |
| `description` | string | body | no |  | The description to be updated as part of the `UpdateEnvironment` action. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms to be updated as part of the `UpdateEnvironment` action. |
| `blueprintVersion` | string | body | no |  | The blueprint version to which the environment should be updated. You can only specify the following string for this parameter: `latest`. |
| `userParameters` | list<[EnvironmentParameter](shapes-1.md#environmentparameter)> | body | no |  | The user parameters of the environment. |
| `environmentConfigurationName` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name of the environment. |

Response (`UpdateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The project identifier of the environment. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment that is to be updated. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the domain in which the environment is to be updated. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the environment. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the environment was updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name to be updated as part of the `UpdateEnvironment` action. |
| `description` | string | body | length ..2048; sensitive | The description to be updated as part of the `UpdateEnvironment` action. |
| `environmentProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$`; model default `""` | The profile identifier of the environment. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The identifier of the Amazon Web Services account in which the environment is to be updated. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which the environment is updated. |
| `provider` | string | body |  | The provider identifier of the environment. |
| `provisionedResources` | list<[Resource](shapes-3.md#resource)> | body |  | The provisioned resources to be updated as part of the `UpdateEnvironment` action. |
| `status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | body |  | The status to be updated as part of the `UpdateEnvironment` action. |
| `environmentActions` | list<[ConfigurableEnvironmentAction](shapes-1.md#configurableenvironmentaction)> | body |  | The environment actions to be updated as part of the `UpdateEnvironment` action. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms to be updated as part of the `UpdateEnvironment` action. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters to be updated as part of the `UpdateEnvironment` action. |
| `lastDeployment` | [Deployment](shapes-1.md#deployment) | body |  | The last deployment of the environment. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties to be updated as part of the `UpdateEnvironment` action. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties to be updated as part of the `UpdateEnvironment` action. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The blueprint identifier of the environment. |
| `environmentConfigurationId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; sensitive | The configuration ID of the environment. |
| `environmentConfigurationName` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The configuration name of the environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateEnvironmentAction`

- Updates an environment action.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/actions/{identifier}` (success 200)
- CLI: `aws datazone update-environment-action`
- boto3: `update_environment_action` (client `datazone`)
- IAM actions: `datazone:UpdateEnvironmentAction`

Request (`UpdateEnvironmentActionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the environment action. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the environment action. |
| `identifier` | string | uri | yes |  | The ID of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | body | no |  | The parameters of the environment action. |
| `name` | string | body | no |  | The name of the environment action. |
| `description` | string | body | no |  | The description of the environment action. |

Response (`UpdateEnvironmentActionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The domain ID of the environment action. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The environment ID of the environment action. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment action. |
| `name` | string | body |  | The name of the environment action. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | body |  | The parameters of the environment action. |
| `description` | string | body |  | The description of the environment action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateEnvironmentBlueprint`

- Updates an environment blueprint in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/environment-blueprints/{identifier}` (success 200)
- CLI: `aws datazone update-environment-blueprint`
- boto3: `update_environment_blueprint` (client `datazone`)
- IAM actions: `datazone:UpdateEnvironmentBlueprint`
- Idempotent

Request (`UpdateEnvironmentBlueprintInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which an environment blueprint is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment blueprint to be updated. |
| `description` | string | body | no |  | The description to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body | no |  | The provisioning properties to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body | no |  | The user parameters to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | body | no |  | The category to update. The only valid value is `TOOLING`. |

Response (`UpdateEnvironmentBlueprintOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the blueprint to be updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$` | The name to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `description` | string | body | length ..2048; sensitive | The description to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `provider` | string | body |  | The provider of the blueprint to be udpated. |
| `provisioningProperties` | [ProvisioningProperties](shapes-3.md#provisioningproperties) | body |  | The provisioning properties to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `deploymentProperties` | [DeploymentProperties](shapes-1.md#deploymentproperties) | body |  | The deployment properties to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms to be updated as part of the `UpdateEnvironmentBlueprint` action. |
| `blueprintCategory` | [BlueprintCategory](shapes-1.md#blueprintcategory) | body |  | The category of the environment blueprint. The only valid value is `TOOLING`. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment blueprint was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the blueprint was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateEnvironmentProfile`

- Updates the specified environment profile in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/environment-profiles/{identifier}` (success 200)
- CLI: `aws datazone update-environment-profile`
- boto3: `update_environment_profile` (client `datazone`)
- IAM actions: `datazone:UpdateEnvironmentProfile`

Request (`UpdateEnvironmentProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which an environment profile is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{0,36}$` | The identifier of the environment profile that is to be updated. |
| `name` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name to be updated as part of the `UpdateEnvironmentProfile` action. |
| `description` | string | body | no |  | The description to be updated as part of the `UpdateEnvironmentProfile` action. |
| `userParameters` | list<[EnvironmentParameter](shapes-1.md#environmentparameter)> | body | no |  | The user parameters to be updated as part of the `UpdateEnvironmentProfile` action. |
| `awsAccountId` | string | body | no | pattern `^\d{12}$` | The Amazon Web Services account in which a specified environment profile is to be udpated. |
| `awsAccountRegion` | string | body | no | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which a specified environment profile is to be updated. |

Response (`UpdateEnvironmentProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{0,36}$` | The identifier of the environment profile that is to be udpated. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which the environment profile is to be updated. |
| `awsAccountId` | string | body | pattern `^\d{12}$` | The Amazon Web Services account in which a specified environment profile is to be udpated. |
| `awsAccountRegion` | string | body | pattern `^[a-z]{2}-[a-z]{4,10}-\d$` | The Amazon Web Services Region in which a specified environment profile is to be updated. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the environment profile. |
| `createdAt` | timestamp | body |  | The timestamp of when the environment profile was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the environment profile was updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name to be updated as part of the `UpdateEnvironmentProfile` action. |
| `description` | string | body | length ..2048; sensitive | The description to be updated as part of the `UpdateEnvironmentProfile` action. |
| `environmentBlueprintId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the blueprint of the environment profile that is to be updated. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project of the environment profile that is to be updated. |
| `userParameters` | list<[CustomParameter](shapes-1.md#customparameter)> | body |  | The user parameters to be updated as part of the `UpdateEnvironmentProfile` action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateGlossary`

- Updates the business glossary in Amazon DataZone.<br>Prerequisites:<br>- The glossary must exist in the given domain.<br>- The caller must have the `datazone:UpdateGlossary` permission to update it.<br>- When updating the name, the new name must be unique within the domain.<br>- The glossary must not be deleted or in a terminal state.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/glossaries/{identifier}` (success 200)
- CLI: `aws datazone update-glossary`
- boto3: `update_glossary` (client `datazone`)
- IAM actions: `datazone:UpdateGlossary`
- Idempotent

Request (`UpdateGlossaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a business glossary is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary to be updated. |
| `name` | string | body | no | length 1..256; sensitive | The name to be updated as part of the `UpdateGlossary` action. |
| `description` | string | body | no | length ..4096; sensitive | The description to be updated as part of the `UpdateGlossary` action. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | body | no |  | The status to be updated as part of the `UpdateGlossary` action. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request. |

Response (`UpdateGlossaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a business glossary is to be updated. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary that is to be updated. |
| `name` | string | body | length 1..256; sensitive | The name to be updated as part of the `UpdateGlossary` action. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project in which to update a business glossary. |
| `description` | string | body | length ..4096; sensitive | The description to be updated as part of the `UpdateGlossary` action. |
| `status` | [GlossaryStatus](shapes-2.md#glossarystatus) | body |  | The status to be updated as part of the `UpdateGlossary` action. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of the restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateGlossaryTerm`

- Updates a business glossary term in Amazon DataZone.<br>Prerequisites:<br>- Glossary term must exist in the specified domain.<br>- New name must not conflict with existing terms in the same glossary.<br>- User must have permissions on the term.<br>- The term must not be in DELETED status.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/glossary-terms/{identifier}` (success 200)
- CLI: `aws datazone update-glossary-term`
- boto3: `update_glossary_term` (client `datazone`)
- IAM actions: `datazone:UpdateGlossaryTerm`
- Idempotent

Request (`UpdateGlossaryTermInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a business glossary term is to be updated. |
| `glossaryIdentifier` | string | body | no | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary in which a term is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary term that is to be updated. |
| `name` | string | body | no | length 1..256; sensitive | The name to be updated as part of the `UpdateGlossaryTerm` action. |
| `shortDescription` | string | body | no | length ..1024; sensitive | The short description to be updated as part of the `UpdateGlossaryTerm` action. |
| `longDescription` | string | body | no | length ..4096; sensitive | The long description to be updated as part of the `UpdateGlossaryTerm` action. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | body | no |  | The term relations to be updated as part of the `UpdateGlossaryTerm` action. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | body | no |  | The status to be updated as part of the `UpdateGlossaryTerm` action. |

Response (`UpdateGlossaryTermOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary term that is to be updated. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a business glossary term is to be updated. |
| `glossaryId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the business glossary in which a term is to be updated. |
| `name` | string | body | length 1..256; sensitive | The name to be updated as part of the `UpdateGlossaryTerm` action. |
| `status` | [GlossaryTermStatus](shapes-2.md#glossarytermstatus) | body |  | The status to be updated as part of the `UpdateGlossaryTerm` action. |
| `shortDescription` | string | body | length ..1024; sensitive | The short description to be updated as part of the `UpdateGlossaryTerm` action. |
| `longDescription` | string | body | length ..4096; sensitive | The long description to be updated as part of the `UpdateGlossaryTerm` action. |
| `termRelations` | [TermRelations](shapes-4.md#termrelations) | body |  | The term relations to be updated as part of the `UpdateGlossaryTerm` action. |
| `usageRestrictions` | list<[GlossaryUsageRestriction](shapes-2.md#glossaryusagerestriction)> | body | length 1..1 | The usage restriction of a term within a restricted glossary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateGroupProfile`

- Updates the specified group profile in Amazon DataZone.
- HTTP: `PUT /v2/domains/{domainIdentifier}/group-profiles/{groupIdentifier}` (success 200)
- CLI: `aws datazone update-group-profile`
- boto3: `update_group_profile` (client `datazone`)
- IAM actions: `datazone:UpdateGroupProfile`

Request (`UpdateGroupProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a group profile is updated. |
| `groupIdentifier` | string | uri | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  ]+)` | The identifier of the group profile that is updated. |
| `status` | [GroupProfileStatus](shapes-2.md#groupprofilestatus) | body | yes |  | The status of the group profile that is updated. |

Response (`UpdateGroupProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a group profile is updated. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the group profile that is updated. |
| `status` | [GroupProfileStatus](shapes-2.md#groupprofilestatus) | body |  | The status of the group profile that is updated. |
| `groupName` | string | body | length 1..1024; pattern `^[a-zA-Z_0-9+=,.@-]+$`; sensitive | The name of the group profile that is updated. |
| `rolePrincipalArn` | string | body |  | The ARN of the IAM role principal. This role is associated with the updated group profile. |
| `rolePrincipalId` | string | body |  | The unique identifier of the IAM role principal. This principal is associated with the updated group profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateNotebook`

- Updates a [notebook](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/notebooks.html) in Amazon SageMaker Unified Studio.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/notebooks/{identifier}` (success 200)
- CLI: `aws datazone update-notebook`
- boto3: `update_notebook` (client `datazone`)
- IAM actions: `datazone:UpdateNotebook`
- Idempotent

Request (`UpdateNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook to update. |
| `description` | string | body | no | length ..2048; sensitive | The updated description of the notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body | no |  | The updated status of the notebook. |
| `name` | string | body | no | length 1..256; sensitive | The updated name of the notebook. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | no | length 0..200 | The updated ordered list of cells in the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body | no |  | The updated type of the notebook. |
| `metadata` | map<string, string> | body | no | length ..50 | The updated metadata for the notebook, specified as key-value pairs. |
| `parameters` | map<string, string> | body | no | length ..50; sensitive | The updated sensitive parameters for the notebook, specified as key-value pairs. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body | no |  | The updated environment configuration for the notebook. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`UpdateNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the notebook. |
| `name` | string | body | length 1..256; sensitive | The name of the notebook. |
| `owningProjectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that owns the notebook. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon SageMaker Unified Studio domain. |
| `cellOrder` | list<[CellInformation](shapes-1.md#cellinformation)> | body | length 0..200 | The ordered list of cells in the notebook. |
| `status` | [NotebookStatus](shapes-2.md#notebookstatus) | body |  | The status of the notebook. |
| `type` | [NotebookType](shapes-2.md#notebooktype) | body |  | The type of the notebook. |
| `description` | string | body | length ..2048; sensitive | The description of the notebook. |
| `createdAt` | timestamp | body |  | The timestamp of when the notebook was created. |
| `createdBy` | string | body |  | The identifier of the user who created the notebook. |
| `updatedAt` | timestamp | body |  | The timestamp of when the notebook was last updated. |
| `updatedBy` | string | body |  | The identifier of the user who last updated the notebook. |
| `lockedBy` | string | body |  | The identifier of the user who locked the notebook. |
| `lockedAt` | timestamp | body |  | The timestamp of when the notebook was locked. |
| `lockExpiresAt` | timestamp | body |  | The timestamp of when the notebook lock expires. |
| `computeId` | string | body | length ..64 | The identifier of the compute associated with the notebook. |
| `metadata` | map<string, string> | body | length ..50 | The metadata of the notebook. |
| `parameters` | map<string, string> | body | length ..50; sensitive | The sensitive parameters of the notebook. |
| `environmentConfiguration` | [EnvironmentConfig](shapes-3.md#environmentconfig) | body |  | The environment configuration of the notebook. |
| `error` | [NotebookError](shapes-2.md#notebookerror) | body |  | The error details if the notebook is in a failed state. |
| `gitMetadata` | [GitMetadata](shapes-1.md#gitmetadata) | body |  | The Git metadata associated with the notebook. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateProject`

- Updates the specified project in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/projects/{identifier}` (success 200)
- CLI: `aws datazone update-project`
- boto3: `update_project` (client `datazone`)
- IAM actions: `datazone:UpdateProject`
- Idempotent

Request (`UpdateProjectInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the Amazon DataZone domain where a project is being updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that is to be updated. |
| `name` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name to be updated as part of the `UpdateProject` action. |
| `description` | string | body | no | length ..2048; sensitive | The description to be updated as part of the `UpdateProject` action. |
| `resourceTags` | map<string, string> | body | no | length ..25 | The resource tags of the project. |
| `glossaryTerms` | list<string> | body | no | length 1..20 | The glossary terms to be updated as part of the `UpdateProject` action. |
| `domainUnitId` | string | body | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `environmentDeploymentDetails` | [EnvironmentDeploymentDetails](shapes-2.md#environmentdeploymentdetails) | body | no |  | The environment deployment details of the project. |
| `userParameters` | list<[EnvironmentConfigurationUserParameter](shapes-1.md#environmentconfigurationuserparameter)> | body | no |  | The user parameters of the project. |
| `projectProfileVersion` | string | body | no |  | The project profile version to which the project should be updated. You can only specify the following string for this parameter: `latest`. |
| `projectProfileAction` | [ProjectProfileAction](shapes-3.md#projectprofileaction) | body | no |  | The action to perform on the project profile of the project. Specify `DISASSOCIATE` to disassociate the project from its project profile. |

Response (`UpdateProjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a project is updated. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project that is to be updated. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project that is to be updated. |
| `description` | string | body | length ..2048; sensitive | The description of the project that is to be updated. |
| `projectStatus` | [ProjectStatus](shapes-3.md#projectstatus) | body |  | The status of the project. |
| `failureReasons` | list<[ProjectDeletionError](shapes-3.md#projectdeletionerror)> | body |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the project. |
| `createdAt` | timestamp | body |  | The timestamp of when the project was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of when the project was last updated. |
| `resourceTags` | list<[ResourceTag](shapes-3.md#resourcetag)> | body | length ..25 | The resource tags of the project. |
| `glossaryTerms` | list<string> | body | length 1..20 | The glossary terms of the project that are to be updated. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit. |
| `projectProfileId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |
| `userParameters` | list<[EnvironmentConfigurationUserParameter](shapes-1.md#environmentconfigurationuserparameter)> | body |  | The user parameters of the project. |
| `environmentDeploymentDetails` | [EnvironmentDeploymentDetails](shapes-2.md#environmentdeploymentdetails) | body |  | The environment deployment details of the project. |
| `projectCategory` | string | body |  | The category of the project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateProjectProfile`

- Updates a project profile.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/project-profiles/{identifier}` (success 200)
- CLI: `aws datazone update-project-profile`
- boto3: `update_project_profile` (client `datazone`)
- IAM actions: `datazone:UpdateProjectProfile`
- Idempotent

Request (`UpdateProjectProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where a project profile is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of a project profile that is to be updated. |
| `name` | string | body | no | length 1..64; pattern `^[\w -]+$`; sensitive | The name of a project profile. |
| `description` | string | body | no | length ..2048; sensitive | The description of a project profile. |
| `status` | [Status](shapes-3.md#status) | body | no |  | The status of a project profile. |
| `projectResourceTags` | list<[ResourceTagParameter](shapes-3.md#resourcetagparameter)> | body | no | length ..25 | The resource tags of the project profile. |
| `allowCustomProjectResourceTags` | boolean | body | no |  | Specifies whether custom project resource tags are supported. |
| `projectResourceTagsDescription` | string | body | no | length ..2048; sensitive | Field viewable through the UI that provides a project user with the allowed resource tag specifications. |
| `environmentConfigurations` | list<[EnvironmentConfiguration](shapes-3.md#environmentconfiguration)> | body | no |  | The environment configurations of a project profile. |
| `domainUnitIdentifier` | string | body | no | length 1..256; pattern `^[a-z0-9_\-]+$` | The ID of the domain unit where a project profile is to be updated. |

Response (`UpdateProjectProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where project profile is to be updated. |
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the project profile. |
| `name` | string | body | length 1..64; pattern `^[\w -]+$`; sensitive | The name of the project profile. |
| `description` | string | body | length ..2048; sensitive | The description of a project profile. |
| `status` | [Status](shapes-3.md#status) | body |  | The status of the project profile. |
| `projectResourceTags` | list<[ResourceTagParameter](shapes-3.md#resourcetagparameter)> | body | length ..25 | The resource tags of the project profile. |
| `allowCustomProjectResourceTags` | boolean | body |  | Specifies whether custom project resource tags are supported. |
| `projectResourceTagsDescription` | string | body | length ..2048; sensitive | Field viewable through the UI that provides a project user with the allowed resource tag specifications. |
| `environmentConfigurations` | list<[EnvironmentConfiguration](shapes-3.md#environmentconfiguration)> | body |  | The environment configurations of a project profile. |
| `createdBy` | string | body |  | The user who created a project profile. |
| `createdAt` | timestamp | body |  | The timestamp at which a project profile is created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp at which a project profile was last updated. |
| `domainUnitId` | string | body | length 1..256; pattern `^[a-z0-9_\-]+$` | The domain unit ID of the project profile to be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateRootDomainUnitOwner`

- Updates the owner of the root domain unit.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/root-domain-unit-owner` (success 204)
- CLI: `aws datazone update-root-domain-unit-owner`
- boto3: `update_root_domain_unit_owner` (client `datazone`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateRootDomainUnitOwnerInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain where the root domain unit owner is to be updated. |
| `currentOwner` | string | body | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The current owner of the root domain unit. |
| `newOwner` | string | body | yes |  | The new owner of the root domain unit. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided. |

Response (`UpdateRootDomainUnitOwnerOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateRule`

- Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/rules/{identifier}` (success 200)
- CLI: `aws datazone update-rule`
- boto3: `update_rule` (client `datazone`)
- IAM actions: `datazone:UpdateRule`
- Idempotent

Request (`UpdateRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The ID of the domain in which a rule is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule that is to be updated |
| `name` | string | body | no | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `description` | string | body | no | length ..2048; sensitive | The description of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | body | no |  | The scrope of the rule. |
| `detail` | [RuleDetail](shapes-3.md#ruledetail) | body | no |  | The detail of the rule. |
| `includeChildDomainUnits` | boolean | body | no |  | Specifies whether to update this rule in the child domain units. |

Response (`UpdateRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the rule. |
| `revision` | string | body | length 1..64 | The revision of the rule. |
| `name` | string | body | length 1..256; pattern `^[\w -]+$`; sensitive | The name of the rule. |
| `ruleType` | [RuleType](shapes-3.md#ruletype) | body |  | The type of the rule. |
| `target` | [RuleTarget](shapes-3.md#ruletarget) | body |  | The target of the rule. |
| `action` | [RuleAction](shapes-3.md#ruleaction) | body |  | The action of the rule. |
| `scope` | [RuleScope](shapes-3.md#rulescope) | body |  | The scope of the rule. |
| `detail` | [RuleDetail](shapes-3.md#ruledetail) | body |  | The detail of the rule. |
| `description` | string | body | length ..2048; sensitive | The description of the rule. |
| `createdAt` | timestamp | body |  | The timestamp at which the rule was created. |
| `updatedAt` | timestamp | body |  | The timestamp at which the rule was last updated. |
| `createdBy` | string | body |  | The user who created the rule. |
| `lastUpdatedBy` | string | body |  | The timestamp at which the rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateSubscriptionGrantStatus`

- Updates the status of the specified subscription grant status in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/subscription-grants/{identifier}/status/{assetIdentifier}` (success 200)
- CLI: `aws datazone update-subscription-grant-status`
- boto3: `update_subscription_grant_status` (client `datazone`)
- IAM actions: `datazone:UpdateSubscriptionGrantStatus`
- Idempotent

Request (`UpdateSubscriptionGrantStatusInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription grant status is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription grant the status of which is to be updated. |
| `assetIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the asset the subscription grant status of which is to be updated. |
| `status` | [SubscriptionGrantStatus](shapes-3.md#subscriptiongrantstatus) | body | yes |  | The status to be updated as part of the `UpdateSubscriptionGrantStatus` action. |
| `failureCause` | [FailureCause](shapes-1.md#failurecause) | body | no |  | Specifies the error message that is returned if the operation cannot be successfully completed. |
| `targetName` | string | body | no |  | The target name to be updated as part of the `UpdateSubscriptionGrantStatus` action. |

Response (`UpdateSubscriptionGrantStatusOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription grant. |
| `createdBy` | string | body |  | The Amazon DataZone domain user who created the subscription grant status. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription grant status. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription grant status is to be updated. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription grant status was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription grant status is to be updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the environment in which the subscription grant is updated. |
| `subscriptionTargetId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription target whose subscription grant status is to be updated. |
| `grantedEntity` | [GrantedEntity](shapes-2.md#grantedentity) | body |  | The granted entity to be updated as part of the `UpdateSubscriptionGrantStatus` action. |
| `status` | [SubscriptionGrantOverallStatus](shapes-3.md#subscriptiongrantoverallstatus) | body |  | The status to be updated as part of the `UpdateSubscriptionGrantStatus` action. |
| `assets` | list<[SubscribedAsset](shapes-3.md#subscribedasset)> | body |  | The details of the asset for which the subscription grant is created. |
| `subscribedPrincipal` | [SubscribedPrincipal](shapes-4.md#subscribedprincipal) | body |  | The principal that has the subscription grant. |
| `subscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The location in which the subscription grant is fulfilled. |
| `subscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$`; deprecated: Multiple subscriptions can exist for a single grant | The identifier of the subscription. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateSubscriptionRequest`

- Updates a specified subscription request in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/subscription-requests/{identifier}` (success 200)
- CLI: `aws datazone update-subscription-request`
- boto3: `update_subscription_request` (client `datazone`)
- IAM actions: `datazone:UpdateSubscriptionRequest`
- Idempotent

Request (`UpdateSubscriptionRequestInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription request is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request that is to be updated. |
| `requestReason` | string | body | yes | length 1..4096; sensitive | The reason for the `UpdateSubscriptionRequest` action. |

Response (`UpdateSubscriptionRequestOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the subscription request that is to be updated. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription request. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription request. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription request is to be updated. |
| `status` | [SubscriptionRequestStatus](shapes-4.md#subscriptionrequeststatus) | body |  | The status of the subscription request. |
| `createdAt` | timestamp | body |  | The timestamp of when the subscription request was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription request was updated. |
| `requestReason` | string | body | length 1..4096; sensitive | The reason for the `UpdateSubscriptionRequest` action. |
| `subscribedPrincipals` | list<[SubscribedPrincipal](shapes-4.md#subscribedprincipal)> | body | length 1..1 | The subscribed principals of the subscription request. |
| `subscribedListings` | list<[SubscribedListing](shapes-3.md#subscribedlisting)> | body | length 1..1 | The subscribed listings of the subscription request. |
| `reviewerId` | string | body |  | The identifier of the Amazon DataZone user who reviews the subscription request. |
| `decisionComment` | string | body | length 1..4096; sensitive | The decision comment of the `UpdateSubscriptionRequest` action. |
| `existingSubscriptionId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The ID of the existing subscription. |
| `metadataForms` | list<[FormOutput](shapes-1.md#formoutput)> | body |  | Metadata forms included in the subscription request. |
| `defaultSubscribedLocation` | [SubscribedLocation](shapes-4.md#subscribedlocation) | body |  | The default location in which subscription grants for this subscription request are fulfilled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateSubscriptionTarget`

- Updates the specified subscription target in Amazon DataZone.
- HTTP: `PATCH /v2/domains/{domainIdentifier}/environments/{environmentIdentifier}/subscription-targets/{identifier}` (success 200)
- CLI: `aws datazone update-subscription-target`
- boto3: `update_subscription_target` (client `datazone`)
- IAM actions: `datazone:UpdateSubscriptionTarget`, `iam:PassRole`
- Idempotent

Request (`UpdateSubscriptionTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription target is to be updated. |
| `environmentIdentifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment in which a subscription target is to be updated. |
| `identifier` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,36}$` | Identifier of the subscription target that is to be updated. |
| `name` | string | body | no | length 1..256; sensitive | The name to be updated as part of the `UpdateSubscriptionTarget` action. |
| `authorizedPrincipals` | list<string> | body | no | length 1..20 | The authorized principals to be updated as part of the `UpdateSubscriptionTarget` action. |
| `applicableAssetTypes` | list<string> | body | no |  | The applicable asset types to be updated as part of the `UpdateSubscriptionTarget` action. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | body | no |  | The configuration to be updated as part of the `UpdateSubscriptionTarget` action. |
| `manageAccessRole` | string | body | no | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role to be updated as part of the `UpdateSubscriptionTarget` action. |
| `provider` | string | body | no |  | The provider to be updated as part of the `UpdateSubscriptionTarget` action. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | body | no |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

Response (`UpdateSubscriptionTargetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | Identifier of the subscription target that is to be updated. |
| `authorizedPrincipals` | list<string> | body | length 1..20 | The authorized principals to be updated as part of the `UpdateSubscriptionTarget` action. Updates are supported in batches of 5 at a time. |
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a subscription target is to be updated. |
| `projectId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the project in which a subscription target is to be updated. |
| `environmentId` | string | body | pattern `^[a-zA-Z0-9_-]{1,36}$` | The identifier of the environment in which a subscription target is to be updated. |
| `name` | string | body | length 1..256; sensitive | The name to be updated as part of the `UpdateSubscriptionTarget` action. |
| `type` | string | body |  | The type to be updated as part of the `UpdateSubscriptionTarget` action. |
| `createdBy` | string | body |  | The Amazon DataZone user who created the subscription target. |
| `updatedBy` | string | body |  | The Amazon DataZone user who updated the subscription target. |
| `createdAt` | timestamp | body |  | The timestamp of when a subscription target was created. |
| `updatedAt` | timestamp | body |  | The timestamp of when the subscription target was updated. |
| `manageAccessRole` | string | body | pattern `^arn:aws(\|-cn\|-us-gov):iam::\d{12}:(role\|role/service-role)/[\w+=,.@-]*$` | The manage access role to be updated as part of the `UpdateSubscriptionTarget` action. |
| `applicableAssetTypes` | list<string> | body |  | The applicable asset types to be updated as part of the `UpdateSubscriptionTarget` action. |
| `subscriptionTargetConfig` | list<[SubscriptionTargetForm](shapes-4.md#subscriptiontargetform)> | body |  | The configuration to be updated as part of the `UpdateSubscriptionTarget` action. |
| `provider` | string | body |  | The provider to be updated as part of the `UpdateSubscriptionTarget` action. |
| `subscriptionGrantCreationMode` | [SubscriptionGrantCreationMode](shapes-3.md#subscriptiongrantcreationmode) | body |  | Determines the subscription grant creation mode for this target, defining if grants are auto-created upon subscription approval or managed manually. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `UpdateUserProfile`

- Updates the specified user profile in Amazon DataZone.
- HTTP: `PUT /v2/domains/{domainIdentifier}/user-profiles/{userIdentifier}` (success 200)
- CLI: `aws datazone update-user-profile`
- boto3: `update_user_profile` (client `datazone`)
- IAM actions: `datazone:UpdateUserProfile`

Request (`UpdateUserProfileInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainIdentifier` | string | uri | yes | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a user profile is updated. |
| `userIdentifier` | string | uri | yes | pattern `(^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$\|^[a-zA-Z_0-9+=,.@-]+$\|^arn:aws:iam::\d{12}:.+$)` | The identifier of the user whose user profile is to be updated. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | body | no |  | The type of the user profile that are to be updated. |
| `status` | [UserProfileStatus](shapes-4.md#userprofilestatus) | body | yes |  | The status of the user profile that are to be updated. |
| `sessionName` | string | body | no | length 2..64 | The session name for IAM role sessions. |

Response (`UpdateUserProfileOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | body | pattern `^dzd[-_][a-zA-Z0-9_-]{1,36}$` | The identifier of the Amazon DataZone domain in which a user profile is updated. |
| `id` | string | body | pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user profile. |
| `type` | [UserProfileType](shapes-4.md#userprofiletype) | body |  | The type of the user profile. |
| `status` | [UserProfileStatus](shapes-4.md#userprofilestatus) | body |  | The status of the user profile. |
| `details` | [UserProfileDetails](shapes-4.md#userprofiledetails) | body |  | The results of the UpdateUserProfile action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ValidationException`](shapes-4.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/datazone/service/2018-05-10/datazone-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `UpdateSubscriptionGrantStatus`: `subscriptionId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Multiple subscriptions can exist for a single grant").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/datazone/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datazone/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
