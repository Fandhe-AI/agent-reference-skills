---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-scep/service/2018-05-10/pca-connector-scep-2018-05-10.json
---

# Private CA Connector for SCEP operations (pca-connector-scep)

## Signature / Usage

Operations of `pca-connector-scep` (sdkId `Pca Connector Scep`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateChallenge`, built from the `smithy.api#http` trait; no values or body.

```http
POST /challenges HTTP/1.1
```

## Options / Props

### `CreateChallenge`

- For general-purpose connectors. Creates a challenge password for the specified connector. The SCEP protocol uses a challenge password to authenticate a request before issuing a certificate from a certificate authority (CA). Your SCEP clients include the challenge password as part of their certificate request to Connector for SCEP. To retrieve the connector Amazon Resource Names (ARNs) for the connectors in your account, call [ListConnectors](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_ListConnectors.html).<br>To create additional challenge passwords for the connector, call `CreateChallenge` again. We recommend frequently rotating your challenge passwords.
- HTTP: `POST /challenges` (success 202)
- CLI: `aws pca-connector-scep create-challenge`
- boto3: `create_challenge` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:CreateChallenge`, `pca-connector-scep:TagResource`

Request (`CreateChallengeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | body | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector that you want to create a challenge for. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Custom string that can be used to distinguish between calls to the [CreateChallenge](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_CreateChallenge.html) action. Client tokens for `CreateChallenge` time out after five minutes. Therefore, if you call `CreateChallenge` multiple times with the same client token within five minutes, Connector for SCEP recognizes that you are requesting only one challenge and will only respond with one. If you change the client token for each call, Connector for SCEP recognizes that you are requesting multiple challenge passwords. |
| `Tags` | map<string, string> | body | no |  | The key-value pairs to associate with the resource. |

Response (`CreateChallengeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Challenge` | [Challenge](shapes-1.md#challenge) | body |  | Returns the challenge details for the specified connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateConnector`

- Creates a SCEP connector. A SCEP connector links Amazon Web Services Private Certificate Authority to your SCEP-compatible devices and mobile device management (MDM) systems. Before you create a connector, you must complete a set of prerequisites, including creation of a private certificate authority (CA) to use with this connector. For more information, see [Connector for SCEP prerequisites](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-prerequisites.html).
- HTTP: `POST /connectors` (success 202)
- CLI: `aws pca-connector-scep create-connector`
- boto3: `create_connector` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:CreateConnector`, `pca-connector-scep:TagResource`

Request (`CreateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CertificateAuthorityArn` | string | body | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:acm-pca:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Private Certificate Authority certificate authority to use with this connector. Due to security vulnerabilities present in the SCEP protocol, we recommend using a private CA that's dedicated for use with the connector.<br>To retrieve the private CAs associated with your account, you can call [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html) using the Amazon Web Services Private CA API. |
| `MobileDeviceManagement` | [MobileDeviceManagement](shapes-1.md#mobiledevicemanagement) | body | no |  | If you don't supply a value, by default Connector for SCEP creates a connector for general-purpose use. A general-purpose connector is designed to work with clients or endpoints that support the SCEP protocol, except Connector for SCEP for Microsoft Intune. With connectors for general-purpose use, you manage SCEP challenge passwords using Connector for SCEP. For information about considerations and limitations with using Connector for SCEP, see [Considerations and Limitations](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlc4scep-considerations-limitations.html).<br>If you provide an `IntuneConfiguration`, Connector for SCEP creates a connector for use with Microsoft Intune, and you manage the challenge passwords using Microsoft Intune. For more information, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html). |
| `VpcEndpointId` | string | body | no | length 13..22; pattern `^vpce-[0-9a-f]{8}([0-9a-f]{9})?$` | If you don't supply a value, by default Connector for SCEP creates a connector accessible over the public internet. If you provide a VPC endpoint ID, creates a connector accessible only through that specific VPC endpoint. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | Custom string that can be used to distinguish between calls to the [CreateChallenge](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_CreateChallenge.html) action. Client tokens for `CreateChallenge` time out after five minutes. Therefore, if you call `CreateChallenge` multiple times with the same client token within five minutes, Connector for SCEP recognizes that you are requesting only one challenge and will only respond with one. If you change the client token for each call, Connector for SCEP recognizes that you are requesting multiple challenge passwords. |
| `Tags` | map<string, string> | body | no |  | The key-value pairs to associate with the resource. |

Response (`CreateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | Returns the Amazon Resource Name (ARN) of the connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteChallenge`

- Deletes the specified [Challenge](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_Challenge.html).
- HTTP: `DELETE /challenges/{ChallengeArn}` (success 202)
- CLI: `aws pca-connector-scep delete-challenge`
- boto3: `delete_challenge` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:DeleteChallenge`
- Idempotent

Request (`DeleteChallengeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChallengeArn` | string | uri | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge password to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConnector`

- Deletes the specified [Connector](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_Connector.html). This operation also deletes any challenges associated with the connector.
- HTTP: `DELETE /connectors/{ConnectorArn}` (success 202)
- CLI: `aws pca-connector-scep delete-connector`
- boto3: `delete_connector` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:DeleteConnector`
- Idempotent

Request (`DeleteConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetChallengeMetadata`

- Retrieves the metadata for the specified [Challenge](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_Challenge.html).
- HTTP: `GET /challengeMetadata/{ChallengeArn}` (success 200)
- CLI: `aws pca-connector-scep get-challenge-metadata`
- boto3: `get_challenge_metadata` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:GetChallengeMetadata`
- Read-only

Request (`GetChallengeMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChallengeArn` | string | uri | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge. |

Response (`GetChallengeMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChallengeMetadata` | [ChallengeMetadata](shapes-1.md#challengemetadata) | body |  | The metadata for the challenge. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetChallengePassword`

- Retrieves the challenge password for the specified [Challenge](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_Challenge.html).
- HTTP: `GET /challengePasswords/{ChallengeArn}` (success 200)
- CLI: `aws pca-connector-scep get-challenge-password`
- boto3: `get_challenge_password` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:GetChallengePassword`
- Read-only

Request (`GetChallengePasswordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChallengeArn` | string | uri | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge. |

Response (`GetChallengePasswordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Password` | string | body | sensitive | The SCEP challenge password. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConnector`

- Retrieves details about the specified [Connector](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_Connector.html). Calling this action returns important details about the connector, such as the public SCEP URL where your clients can request certificates.
- HTTP: `GET /connectors/{ConnectorArn}` (success 200)
- CLI: `aws pca-connector-scep get-connector`
- boto3: `get_connector` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:GetConnector`
- Read-only

Request (`GetConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorArn` | string | uri | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |

Response (`GetConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connector` | [Connector](shapes-1.md#connector) | body |  | The properties of the connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListChallengeMetadata`

- Retrieves the challenge metadata for the specified ARN.
- HTTP: `GET /challengeMetadata` (success 200)
- CLI: `aws pca-connector-scep list-challenge-metadata`
- boto3: `list_challenge_metadata` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:ListChallengeMetadata`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Challenges`
- Read-only

Request (`ListChallengeMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of objects that you want Connector for SCEP to return for this request. If more objects are available, in the response, Connector for SCEP provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Connector for SCEP returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |
| `ConnectorArn` | string | query `ConnectorArn` | yes | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |

Response (`ListChallengeMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Challenges` | list<[ChallengeMetadataSummary](shapes-1.md#challengemetadatasummary)> | body |  | The challenge metadata for the challenges belonging to your Amazon Web Services account. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Connector for SCEP returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConnectors`

- Lists the connectors belonging to your Amazon Web Services account.
- HTTP: `GET /connectors` (success 200)
- CLI: `aws pca-connector-scep list-connectors`
- boto3: `list_connectors` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:ListConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Connectors`
- Read-only

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of objects that you want Connector for SCEP to return for this request. If more objects are available, in the response, Connector for SCEP provides a `NextToken` value that you can use in a subsequent call to get the next batch of objects. |
| `NextToken` | string | query `NextToken` | no | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Connector for SCEP returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connectors` | list<[ConnectorSummary](shapes-1.md#connectorsummary)> | body |  | The connectors belonging to your Amazon Web Services account. |
| `NextToken` | string | body | length 1..1000; pattern `^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2}==\|[A-Za-z0-9_-]{3}=)?$` | When you request a list of objects with a `MaxResults` setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Connector for SCEP returns a `NextToken` value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Retrieves the tags associated with the specified resource. Tags are key-value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws pca-connector-scep list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The key-value pairs to associate with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tags to your resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws pca-connector-scep tag-resource`
- boto3: `tag_resource` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | map<string, string> | body | yes |  | The key-value pairs to associate with the resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from your resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws pca-connector-scep untag-resource`
- boto3: `untag_resource` (client `pca-connector-scep`)
- IAM actions: `pca-connector-scep:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | Specifies a list of tag keys that you want to remove from the specified resources. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-scep/service/2018-05-10/pca-connector-scep-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-scep.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pca-connector-scep/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pca-connector-scep/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
