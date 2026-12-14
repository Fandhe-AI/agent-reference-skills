---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-scep/service/2018-05-10/pca-connector-scep-2018-05-10.json
---

# Private CA Connector for SCEP data types (pca-connector-scep)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pca-connector-scep`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-scep/service/2018-05-10/pca-connector-scep-2018-05-10.json#L1289-L1302 (shape `MobileDeviceManagement`, lines 1289-1302 of the model file, verbatim):

```json
    "com.amazonaws.pcaconnectorscep#MobileDeviceManagement": {
      "type": "union",
      "members": {
        "Intune": {
          "target": "com.amazonaws.pcaconnectorscep#IntuneConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>Configuration settings for use with Microsoft Intune. For information about using Connector for SCEP for Microsoft Intune, see <a href=\"https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html\">Using Connector for SCEP for Microsoft Intune</a>.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>If you don't supply a value, by default Connector for SCEP creates a connector for general-purpose use. A general-purpose connector is designed to work with clients or endpoints that support the SCEP protocol, except Connector for SCEP for Microsoft Intune. For information about considerations and limitations with using Connector for SCEP, see <a href=\"https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlc4scep-considerations-limitations.html\">Considerations and Limitations</a>.</p> <p>If you provide an <code>IntuneConfiguration</code>, Connector for SCEP creates a connector for use with Microsoft Intune, and you manage the challenge passwords using Microsoft Intune. For more information, see <a href=\"https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html\">Using Connector for SCEP for Microsoft Intune</a>.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You can receive this error if you attempt to perform an operation and you don't have the required permissions. This can be caused by insufficient permissions in policies attached to your Amazon Web Services Identity and Access Management (IAM) principal. It can also happen because of restrictions in place from an Amazon Web Services Organizations service control policy (SCP) that affects your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is malformed or contains an error such as an invalid parameter value or a missing required parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### Challenge

- Kind: structure
- For Connector for SCEP for general-purpose. An object containing information about the specified connector's SCEP challenge passwords.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge. |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |
| `CreatedAt` | timestamp | no |  | The date and time that the challenge was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the challenge was updated. |
| `Password` | string | no | sensitive | The SCEP challenge password, in UUID format. |

### ChallengeMetadata

- Kind: structure
- Contains details about the connector's challenge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge. |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |
| `CreatedAt` | timestamp | no |  | The date and time that the connector was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the connector was updated. |

### ChallengeMetadataSummary

- Kind: structure
- Details about the specified challenge, returned by the [GetChallengeMetadata](https://docs.aws.amazon.com/pca-connector-scep/latest/APIReference/API_GetChallengeMetadata.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\/challenge\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the challenge. |
| `ConnectorArn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |
| `CreatedAt` | timestamp | no |  | The date and time that the challenge was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the challenge was updated. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This request can't be completed for one of the following reasons because the requested resource was being concurrently modified by another request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The identifier of the Amazon Web Services resource. |
| `ResourceType` | string | yes |  | The resource type, which can be either `Connector` or `Challenge`. |

### Connector

- Kind: structure
- Connector for SCEP is a service that links Amazon Web Services Private Certificate Authority to your SCEP-enabled devices. The connector brokers the exchange of certificates from Amazon Web Services Private CA to your SCEP-enabled devices and mobile device management systems. The connector is a complex type that contains the connector's configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:acm-pca:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the certificate authority associated with the connector. |
| `Type` | [ConnectorType](shapes-1.md#connectortype) | no |  | The connector type. |
| `MobileDeviceManagement` | [MobileDeviceManagement](shapes-1.md#mobiledevicemanagement) | no |  | Contains settings relevant to the mobile device management system that you chose for the connector. If you didn't configure `MobileDeviceManagement`, then the connector is for general-purpose use and this object is empty. |
| `OpenIdConfiguration` | [OpenIdConfiguration](shapes-1.md#openidconfiguration) | no |  | Contains OpenID Connect (OIDC) parameters for use with Connector for SCEP for Microsoft Intune. For more information about using Connector for SCEP for Microsoft Intune, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html). |
| `Status` | [ConnectorStatus](shapes-1.md#connectorstatus) | no |  | The connector's status. |
| `StatusReason` | [ConnectorStatusReason](shapes-1.md#connectorstatusreason) | no |  | Information about why connector creation failed, if status is `FAILED`. |
| `Endpoint` | string | no |  | The connector's HTTPS public SCEP URL. |
| `CreatedAt` | timestamp | no |  | The date and time that the connector was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the connector was updated. |

### ConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### ConnectorStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |
| `PRIVATECA_ACCESS_DENIED` |  |
| `PRIVATECA_INVALID_STATE` |  |
| `PRIVATECA_RESOURCE_NOT_FOUND` |  |
| `VPC_ENDPOINT_RESOURCE_NOT_FOUND` |  |
| `VPC_ENDPOINT_DNS_ENTRIES_NOT_FOUND` |  |

### ConnectorSummary

- Kind: structure
- Lists the Amazon Web Services Private CA SCEP connectors belonging to your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:pca-connector-scep:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector. |
| `CertificateAuthorityArn` | string | no | length 5..200; pattern `^arn:aws(-[a-z]+)*:acm-pca:[a-z]+(-[a-z]+)+-[1-9]\d*:\d{12}:certificate-authority\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the connector's associated certificate authority. |
| `Type` | [ConnectorType](shapes-1.md#connectortype) | no |  | The connector type. |
| `MobileDeviceManagement` | [MobileDeviceManagement](shapes-1.md#mobiledevicemanagement) | no |  | Contains settings relevant to the mobile device management system that you chose for the connector. If you didn't configure `MobileDeviceManagement`, then the connector is for general-purpose use and this object is empty. |
| `OpenIdConfiguration` | [OpenIdConfiguration](shapes-1.md#openidconfiguration) | no |  | Contains OpenID Connect (OIDC) parameters for use with Microsoft Intune. |
| `Status` | [ConnectorStatus](shapes-1.md#connectorstatus) | no |  | The connector's status. Status can be creating, active, deleting, or failed. |
| `StatusReason` | [ConnectorStatusReason](shapes-1.md#connectorstatusreason) | no |  | Information about why connector creation failed, if status is `FAILED`. |
| `Endpoint` | string | no |  | The connector's HTTPS public SCEP URL. |
| `CreatedAt` | timestamp | no |  | The date and time that the challenge was created. |
| `UpdatedAt` | timestamp | no |  | The date and time that the challenge was updated. |

### ConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `GENERAL_PURPOSE` |  |
| `INTUNE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure with an internal server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### IntuneConfiguration

- Kind: structure
- Contains configuration details for use with Microsoft Intune. For information about using Connector for SCEP for Microsoft Intune, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html).<br>When you use Connector for SCEP for Microsoft Intune, certain functionalities are enabled by accessing Microsoft Intune through the Microsoft API. Your use of the Connector for SCEP and accompanying Amazon Web Services services doesn't remove your need to have a valid license for your use of the Microsoft Intune service. You should also review the [Microsoft Intune® App Protection Policies](https://learn.microsoft.com/en-us/mem/intune/apps/app-protection-policy).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AzureApplicationId` | string | yes | length 15..100; pattern `^[a-zA-Z0-9]{2,15}-[a-zA-Z0-9]{2,15}-[a-zA-Z0-9]{2,15}-[a-zA-Z0-9]{2,15}-[a-zA-Z0-9]{2,15}$` | The directory (tenant) ID from your Microsoft Entra ID app registration. |
| `Domain` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The primary domain from your Microsoft Entra ID app registration. |

### MobileDeviceManagement

- Kind: union
- If you don't supply a value, by default Connector for SCEP creates a connector for general-purpose use. A general-purpose connector is designed to work with clients or endpoints that support the SCEP protocol, except Connector for SCEP for Microsoft Intune. For information about considerations and limitations with using Connector for SCEP, see [Considerations and Limitations](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlc4scep-considerations-limitations.html).<br>If you provide an `IntuneConfiguration`, Connector for SCEP creates a connector for use with Microsoft Intune, and you manage the challenge passwords using Microsoft Intune. For more information, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Intune` | [IntuneConfiguration](shapes-1.md#intuneconfiguration) | no |  | Configuration settings for use with Microsoft Intune. For information about using Connector for SCEP for Microsoft Intune, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html). |

### OpenIdConfiguration

- Kind: structure
- Contains OpenID Connect (OIDC) parameters for use with Microsoft Intune. For more information about using Connector for SCEP for Microsoft Intune, see [Using Connector for SCEP for Microsoft Intune](https://docs.aws.amazon.com/privateca/latest/userguide/scep-connector.htmlconnector-for-scep-intune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | no |  | The issuer value to copy into your Microsoft Entra app registration's OIDC. |
| `Subject` | string | no |  | The subject value to copy into your Microsoft Entra app registration's OIDC. |
| `Audience` | string | no |  | The audience value to copy into your Microsoft Entra app registration's OIDC. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access a nonexistent resource. The resource might be incorrectly specified, or it might have a status other than `ACTIVE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The identifier of the Amazon Web Services resource. |
| `ResourceType` | string | yes |  | The resource type, which can be either `Connector` or `Challenge`. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceType` | string | yes |  | The resource type, which can be either `Connector` or `Challenge`. |
| `ServiceCode` | string | yes |  | Identifies the originating service. |
| `QuotaCode` | string | yes |  | The quota identifier. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An input validation error occurred. For example, invalid characters in a name tag, or an invalid pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation error, if available. The service doesn't return a reason for every validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CA_CERT_VALIDITY_TOO_SHORT` |  |
| `INVALID_CA_USAGE_MODE` |  |
| `INVALID_CONNECTOR_TYPE` |  |
| `INVALID_STATE` |  |
| `NO_CLIENT_TOKEN` |  |
| `UNKNOWN_OPERATION` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pca-connector-scep/service/2018-05-10/pca-connector-scep-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
