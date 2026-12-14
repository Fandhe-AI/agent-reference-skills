---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json
---

# PcaConnectorAd operations (pca-connector-ad)

## Signature / Usage

Operations of `pca-connector-ad` (sdkId `Pca Connector Ad`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateConnector`, built from the `smithy.api#http` trait; no values or body.

```http
POST /connectors HTTP/1.1
```

## Options / Props

### `CreateConnector`

- Creates a connector between Amazon Web Services Private CA and an Active Directory. You must specify the private CA, directory ID, and security groups.
- HTTP: `POST /connectors` (success 202)
- CLI: `aws pca-connector-ad create-connector`
- boto3: `create_connector` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:CreateConnector`, `pca-connector-ad:TagResource`

Request (`CreateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | body | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `CertificateAuthorityArn` | string | body | yes | length 5..200; pattern `^arn:[\w-]+:acm-pca:[\w-]+:[0-9]+:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the certificate authority being used. |
| `VpcInformation` | [VpcInformation](shapes-1.md#vpcinformation) | body | yes |  | Information about your VPC and security groups used with the connector. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token. |
| `Tags` | map<string, string> | body | no |  | Metadata assigned to a connector consisting of a key-value pair. |

Response (`CreateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | If successful, the Amazon Resource Name (ARN) of the connector for Active Directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDirectoryRegistration`

- Creates a directory registration that authorizes communication between Amazon Web Services Private CA and an Active Directory
- HTTP: `POST /directoryRegistrations` (success 202)
- CLI: `aws pca-connector-ad create-directory-registration`
- boto3: `create_directory_registration` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:CreateDirectoryRegistration`, `pca-connector-ad:TagResource`

Request (`CreateDirectoryRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryId` | string | body | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the Active Directory. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token. |
| `Tags` | map<string, string> | body | no |  | Metadata assigned to a directory registration consisting of a key-value pair. |

Response (`CreateDirectoryRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | body | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServicePrincipalName`

- Creates a service principal name (SPN) for the service account in Active Directory. Kerberos authentication uses SPNs to associate a service instance with a service sign-in account.
- HTTP: `POST /directoryRegistrations/{DirectoryRegistrationArn}/servicePrincipalNames/{ConnectorArn}` (success 202)
- CLI: `aws pca-connector-ad create-service-principal-name`
- boto3: `create_service_principal_name` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:CreateServicePrincipalName`
- Idempotent

Request (`CreateServicePrincipalNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTemplate`

- Creates an Active Directory compatible certificate template. The connectors issues certificates using these templates based on the requester’s Active Directory group membership.
- HTTP: `POST /templates` (success 200)
- CLI: `aws pca-connector-ad create-template`
- boto3: `create_template` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:CreateTemplate`, `pca-connector-ad:TagResource`

Request (`CreateTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | body | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |
| `Name` | string | body | yes | length 1..64; pattern `^(?!^\s+$)((?![\x5c'\x2b,;<=>#\x22])([\x20-\x7E]))+$` | Name of the template. The template name must be unique. |
| `Definition` | [TemplateDefinition](shapes-1.md#templatedefinition) | body | yes |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token. |
| `Tags` | map<string, string> | body | no |  | Metadata assigned to a template consisting of a key-value pair. |

Response (`CreateTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | body | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | If successful, the Amazon Resource Name (ARN) of the template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTemplateGroupAccessControlEntry`

- Create a group access control entry. Allow or deny Active Directory groups from enrolling and/or autoenrolling with the template based on the group security identifiers (SIDs).
- HTTP: `POST /templates/{TemplateArn}/accessControlEntries` (success 200)
- CLI: `aws pca-connector-ad create-template-group-access-control-entry`
- boto3: `create_template_group_access_control_entry` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:CreateTemplateGroupAccessControlEntry`
- Idempotent

Request (`CreateTemplateGroupAccessControlEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `GroupSecurityIdentifier` | string | body | yes | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |
| `GroupDisplayName` | string | body | yes | length 0..256; pattern `^[\x20-\x7E]+$` | Name of the Active Directory group. This name does not need to match the group name in Active Directory. |
| `AccessRights` | [AccessRights](shapes-1.md#accessrights) | body | yes |  | Allow or deny permissions for an Active Directory group to enroll or autoenroll certificates for a template. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Idempotency token. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConnector`

- Deletes a connector for Active Directory. You must provide the Amazon Resource Name (ARN) of the connector that you want to delete. You can find the ARN by calling the [https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_ListConnectors](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_ListConnectors) action. Deleting a connector does not deregister your directory with Amazon Web Services Private CA. You can deregister your directory by calling the [https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_DeleteDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_DeleteDirectoryRegistration) action.
- HTTP: `DELETE /connectors/{ConnectorArn}` (success 202)
- CLI: `aws pca-connector-ad delete-connector`
- boto3: `delete_connector` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:DeleteConnector`
- Idempotent

Request (`DeleteConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDirectoryRegistration`

- Deletes a directory registration. Deleting a directory registration deauthorizes Amazon Web Services Private CA with the directory.
- HTTP: `DELETE /directoryRegistrations/{DirectoryRegistrationArn}` (success 202)
- CLI: `aws pca-connector-ad delete-directory-registration`
- boto3: `delete_directory_registration` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:DeleteDirectoryRegistration`
- Idempotent

Request (`DeleteDirectoryRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServicePrincipalName`

- Deletes the service principal name (SPN) used by a connector to authenticate with your Active Directory.
- HTTP: `DELETE /directoryRegistrations/{DirectoryRegistrationArn}/servicePrincipalNames/{ConnectorArn}` (success 202)
- CLI: `aws pca-connector-ad delete-service-principal-name`
- boto3: `delete_service_principal_name` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:DeleteServicePrincipalName`
- Idempotent

Request (`DeleteServicePrincipalNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTemplate`

- Deletes a template. Certificates issued using the template are still valid until they are revoked or expired.
- HTTP: `DELETE /templates/{TemplateArn}` (success 202)
- CLI: `aws pca-connector-ad delete-template`
- boto3: `delete_template` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:DeleteTemplate`
- Idempotent

Request (`DeleteTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTemplateGroupAccessControlEntry`

- Deletes a group access control entry.
- HTTP: `DELETE /templates/{TemplateArn}/accessControlEntries/{GroupSecurityIdentifier}` (success 200)
- CLI: `aws pca-connector-ad delete-template-group-access-control-entry`
- boto3: `delete_template_group_access_control_entry` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:DeleteTemplateGroupAccessControlEntry`
- Idempotent

Request (`DeleteTemplateGroupAccessControlEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `GroupSecurityIdentifier` | string | uri | yes | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnector`

- Lists information about your connector. You specify the connector on input by its ARN (Amazon Resource Name).
- HTTP: `GET /connectors/{ConnectorArn}` (success 200)
- CLI: `aws pca-connector-ad get-connector`
- boto3: `get_connector` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:GetConnector`
- Read-only

Request (`GetConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |

Response (`GetConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connector` | [Connector](shapes-1.md#connector) | body |  | A structure that contains information about your connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDirectoryRegistration`

- A structure that contains information about your directory registration.
- HTTP: `GET /directoryRegistrations/{DirectoryRegistrationArn}` (success 200)
- CLI: `aws pca-connector-ad get-directory-registration`
- boto3: `get_directory_registration` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:GetDirectoryRegistration`
- Read-only

Request (`GetDirectoryRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |

Response (`GetDirectoryRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryRegistration` | [DirectoryRegistration](shapes-1.md#directoryregistration) | body |  | The directory registration represents the authorization of the connector service with a directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServicePrincipalName`

- Lists the service principal name that the connector uses to authenticate with Active Directory.
- HTTP: `GET /directoryRegistrations/{DirectoryRegistrationArn}/servicePrincipalNames/{ConnectorArn}` (success 200)
- CLI: `aws pca-connector-ad get-service-principal-name`
- boto3: `get_service_principal_name` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:GetServicePrincipalName`
- Read-only

Request (`GetServicePrincipalNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |

Response (`GetServicePrincipalNameResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipalName` | [ServicePrincipalName](shapes-1.md#serviceprincipalname) | body |  | The service principal name that the connector uses to authenticate with Active Directory. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTemplate`

- Retrieves a certificate template that the connector uses to issue certificates from a private CA.
- HTTP: `GET /templates/{TemplateArn}` (success 200)
- CLI: `aws pca-connector-ad get-template`
- boto3: `get_template` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:GetTemplate`
- Read-only

Request (`GetTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |

Response (`GetTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Template` | [Template](shapes-1.md#template) | body |  | A certificate template that the connector uses to issue certificates from a private CA. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTemplateGroupAccessControlEntry`

- Retrieves the group access control entries for a template.
- HTTP: `GET /templates/{TemplateArn}/accessControlEntries/{GroupSecurityIdentifier}` (success 200)
- CLI: `aws pca-connector-ad get-template-group-access-control-entry`
- boto3: `get_template_group_access_control_entry` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:GetTemplateGroupAccessControlEntry`
- Read-only

Request (`GetTemplateGroupAccessControlEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `GroupSecurityIdentifier` | string | uri | yes | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |

Response (`GetTemplateGroupAccessControlEntryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessControlEntry` | [AccessControlEntry](shapes-1.md#accesscontrolentry) | body |  | An access control entry allows or denies an Active Directory group from enrolling and/or autoenrolling with a template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConnectors`

- Lists the connectors that you created by using the [https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector) action.
- HTTP: `GET /connectors` (success 200)
- CLI: `aws pca-connector-ad list-connectors`
- boto3: `list_connectors` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Connectors`
- Read-only

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connectors` | list<[ConnectorSummary](shapes-1.md#connectorsummary)> | body |  | Summary information about each connector you have created. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the NextToken parameter from the response you just received. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDirectoryRegistrations`

- Lists the directory registrations that you created by using the [https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration) action.
- HTTP: `GET /directoryRegistrations` (success 200)
- CLI: `aws pca-connector-ad list-directory-registrations`
- boto3: `list_directory_registrations` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListDirectoryRegistrations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `DirectoryRegistrations`
- Read-only

Request (`ListDirectoryRegistrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Response (`ListDirectoryRegistrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectoryRegistrations` | list<[DirectoryRegistrationSummary](shapes-1.md#directoryregistrationsummary)> | body |  | Summary information about each directory registration you have created. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServicePrincipalNames`

- Lists the service principal names that the connector uses to authenticate with Active Directory.
- HTTP: `GET /directoryRegistrations/{DirectoryRegistrationArn}/servicePrincipalNames` (success 200)
- CLI: `aws pca-connector-ad list-service-principal-names`
- boto3: `list_service_principal_names` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListServicePrincipalNames`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ServicePrincipalNames`
- Read-only

Request (`ListServicePrincipalNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `DirectoryRegistrationArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:directory-registration\/d-[0-9a-f]{10}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateDirectoryRegistration](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateDirectoryRegistration.html). |

Response (`ListServicePrincipalNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipalNames` | list<[ServicePrincipalNameSummary](shapes-1.md#serviceprincipalnamesummary)> | body |  | The service principal name, if any, that the connector uses to authenticate with Active Directory. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags, if any, that are associated with your resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws pca-connector-ad list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that was returned when you created the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The tags, if any, that are associated with your resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTemplateGroupAccessControlEntries`

- Lists group access control entries you created.
- HTTP: `GET /templates/{TemplateArn}/accessControlEntries` (success 200)
- CLI: `aws pca-connector-ad list-template-group-access-control-entries`
- boto3: `list_template_group_access_control_entries` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListTemplateGroupAccessControlEntries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AccessControlEntries`
- Read-only

Request (`ListTemplateGroupAccessControlEntriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |

Response (`ListTemplateGroupAccessControlEntriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessControlEntries` | list<[AccessControlEntrySummary](shapes-1.md#accesscontrolentrysummary)> | body |  | An access control entry grants or denies permission to an Active Directory group to enroll certificates for a template. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTemplates`

- Lists the templates, if any, that are associated with a connector.
- HTTP: `GET /templates` (success 200)
- CLI: `aws pca-connector-ad list-templates`
- boto3: `list_templates` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:ListTemplates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Templates`
- Read-only

Request (`ListTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | Use this parameter when paginating results to specify the maximum number of items to return in the response on each page. If additional items exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional items. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |
| `ConnectorArn` | string | query `ConnectorArn` | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateConnector](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateConnector.html). |

Response (`ListTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Templates` | list<[TemplateSummary](shapes-1.md#templatesummary)> | body |  | Custom configuration templates used when issuing a certificate. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tags to your resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws pca-connector-ad tag-resource`
- boto3: `tag_resource` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that was returned when you created the resource. |
| `Tags` | map<string, string> | body | yes |  | Metadata assigned to a directory registration consisting of a key-value pair. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from your resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws pca-connector-ad untag-resource`
- boto3: `untag_resource` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that was returned when you created the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | Specifies a list of tag keys that you want to remove from the specified resources. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTemplate`

- Update template configuration to define the information included in certificates.
- HTTP: `PATCH /templates/{TemplateArn}` (success 200)
- CLI: `aws pca-connector-ad update-template`
- boto3: `update_template` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:UpdateTemplate`

Request (`UpdateTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `Definition` | [TemplateDefinition](shapes-1.md#templatedefinition) | body | no |  | Template configuration to define the information included in certificates. Define certificate validity and renewal periods, certificate request handling and enrollment options, key usage extensions, application policies, and cryptography settings. |
| `ReenrollAllCertificateHolders` | boolean | body | no |  | This setting allows the major version of a template to be increased automatically. All members of Active Directory groups that are allowed to enroll with a template will receive a new certificate issued using that template. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTemplateGroupAccessControlEntry`

- Update a group access control entry you created using [CreateTemplateGroupAccessControlEntry](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplateGroupAccessControlEntry.html).
- HTTP: `PATCH /templates/{TemplateArn}/accessControlEntries/{GroupSecurityIdentifier}` (success 200)
- CLI: `aws pca-connector-ad update-template-group-access-control-entry`
- boto3: `update_template_group_access_control_entry` (client `pca-connector-ad`)
- IAM actions: `pca-connector-ad:UpdateTemplateGroupAccessControlEntry`

Request (`UpdateTemplateGroupAccessControlEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TemplateArn` | string | uri | yes | length 5..200; pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/template\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) that was returned when you called [CreateTemplate](https://docs.aws.amazon.com/pca-connector-ad/latest/APIReference/API_CreateTemplate.html). |
| `GroupSecurityIdentifier` | string | uri | yes | length 7..256; pattern `^S-[0-9]-([0-9]+-){1,14}[0-9]+$` | Security identifier (SID) of the group object from Active Directory. The SID starts with "S-". |
| `GroupDisplayName` | string | body | no | length 0..256; pattern `^[\x20-\x7E]+$` | Name of the Active Directory group. This name does not need to match the group name in Active Directory. |
| `AccessRights` | [AccessRights](shapes-1.md#accessrights) | body | no |  | Allow or deny permissions for an Active Directory group to enroll or autoenroll certificates for a template. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-ad/service/2018-05-10/pca-connector-ad-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-ad.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pca-connector-ad/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pca-connector-ad/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
