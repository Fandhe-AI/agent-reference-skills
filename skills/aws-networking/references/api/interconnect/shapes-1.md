---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/interconnect/service/2022-07-26/interconnect-2022-07-26.json
---

# Interconnect data types (interconnect)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `interconnect`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/interconnect/service/2022-07-26/interconnect-2022-07-26.json#L275-L285 (shape `AttachPointType`, lines 275-285 of the model file, verbatim):

```json
    "com.amazonaws.interconnect#AttachPointType": {
      "type": "enum",
      "members": {
        "DirectConnectGateway": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DirectConnectGateway"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The calling principal is not allowed to access the specified resource, or the resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Address

- Kind: structure
- A physical street address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `street` | string | yes | length 1..256 | The street name. |
| `addressNumber` | string | no | length ..64 | The building or street number. |
| `locality` | string | yes | length 1..128 | The city or locality. |
| `region` | string | yes | length 1..128 | The state, province or region. |
| `postalCode` | string | yes | length 1..32 | The postal code. |
| `country` | string | yes | length 2..3 | The ISO 3166 two-letter or three-letter country code. |

### AttachPoint

- Kind: union
- A generalization of an Amazon Web Services network location to which a Connection can be attached.<br>Currently, the only supported type of AttachPoint is a DirectConnect Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `directConnectGateway` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Identifies an DirectConnect Gateway attach point by DirectConnectGatewayID. |
| `arn` | string | no | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | Identifies an attach point by full ARN. |

### AttachPointDescriptor

- Kind: structure
- Describes a possible Attach Point for a Connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AttachPointType](shapes-1.md#attachpointtype) | yes |  | The type of identifier for the AttachPoint, which will dictate the syntax of the identifier.<br>Current types include:<br>- ARN<br>- DirectConnect Gateway |
| `identifier` | string | yes |  | The identifier for the specific type of the AttachPoint. |
| `name` | string | yes |  | The descriptive name of the identifier attach point. |

### AttachPointType

- Kind: enum

| Value | Description |
|---|---|
| `DirectConnectGateway` |  |

### Bandwidths

- Kind: structure
- Contains the details about the available and supported bandwidths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `available` | list<string> | no |  | The list of currently available bandwidths. |
| `supported` | list<string> | no |  | The list of all bandwidths that this environment plans to support |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request was denied due to a conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Connection

- Kind: structure
- The object describing the provided connectivity from the Amazon Web Services region to the partner location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..32; pattern `^(mcc\|lmcc)-[a-z0-9]{8}$` | The short identifier of the connection object. |
| `arn` | string | yes | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | An ARN of a Connection object. |
| `description` | string | yes | length 1..255; pattern `^[-a-zA-Z0-9_ ]+$` | A descriptive name for the Connection. |
| `bandwidth` | string | yes | length 1..8; pattern `^\d+[MG]bps$` | The specific selected bandwidth of this Connection. |
| `attachPoint` | [AttachPoint](shapes-1.md#attachpoint) | yes |  | The Attach Point to which the Connection should be associated. |
| `environmentId` | string | yes | length 1..64 | The specific Environment this Connection is placed upon. |
| `provider` | [Provider](shapes-1.md#provider) | yes |  | The provider on the remote side of this Connection. |
| `location` | string | yes | length ..255 | The provider specific location on the remote side of this Connection |
| `type` | string | yes | length 5..32 | The specific product type of this Connection. |
| `state` | [ConnectionState](shapes-1.md#connectionstate) | yes |  | - `requested`: The initial state of a connection. The state will remain here until the Connection is accepted on the Partner portal.<br>- `pending`: The connection has been accepted and is being provisioned between Amazon Web Services and the Partner.<br>- `available`: The connection has been fully provisioned between Amazon Web Services and the Partner.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `failed`: The connection has failed to be created.<br>- `updating`: The connection is being updated. |
| `sharedId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | An identifier used by both Amazon Web Services and the remote partner to identify the specific Connection. |
| `billingTier` | integer | no | range 0..8 | The billing tier this Connection is currently assigned. |
| `ownerAccount` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account that owns this Connection |
| `activationKey` | string | yes | length 1..2048; sensitive | The Activation Key associated to this Connection. |
| `tags` | map<string, string> | no |  | The tags on the Connection |

### ConnectionState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `requested` |  |
| `pending` |  |
| `down` |  |
| `deleting` |  |
| `deleted` |  |
| `failed` |  |
| `updating` |  |

### ConnectionSummary

- Kind: structure
- Summarized view of a Connection object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..32; pattern `^(mcc\|lmcc)-[a-z0-9]{8}$` | The identifier of the requested Connection |
| `arn` | string | yes | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | The ARN of the Connection |
| `description` | string | yes | length 1..255; pattern `^[-a-zA-Z0-9_ ]+$` | A descriptive name of the Connection |
| `bandwidth` | string | yes | length 1..8; pattern `^\d+[MG]bps$` | The bandwidth of the Connection |
| `attachPoint` | [AttachPoint](shapes-1.md#attachpoint) | yes |  | The Attach Point to which the Connection should be associated. |
| `environmentId` | string | yes | length 1..64 | The Environment that this Connection is created on. |
| `provider` | [Provider](shapes-1.md#provider) | yes |  | The provider on the remote end of this Connection |
| `location` | string | yes | length ..255 | The provider specific location at the remote end of this Connection |
| `type` | string | yes | length 5..32 | The product variant supplied by this resource. |
| `state` | [ConnectionState](shapes-1.md#connectionstate) | yes |  | - `requested`: The initial state of a connection. The state will remain here until the Connection is accepted on the Partner portal.<br>- `pending`: The connection has been accepted and is being provisioned between Amazon Web Services and the Partner.<br>- `available`: The connection has been fully provisioned between Amazon Web Services and the Partner.<br>- `deleting`: The connection is being deleted.<br>- `deleted`: The connection has been deleted.<br>- `failed`: The connection has failed to be created.<br>- `updating`: The connection is being updated. |
| `sharedId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | An identifier used by both Amazon Web Services and the remote partner to identify the specific Connection. |
| `billingTier` | integer | no | range 0..8 | The billing tier this Connection is currently assigned. |

### Environment

- Kind: structure
- Defines the logical topology that an Amazon Web Services Interconnect Connection is created upon.<br>Specifically, an Environment defines the partner The remote Cloud Service Provider of this resource. or The remote Last Mile Provider of this resource. and the region or location specification to which an Amazon Web Services Interconnect Connection can be made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | [Provider](shapes-1.md#provider) | yes |  | The provider on the remote side of this Connection. |
| `location` | string | yes | length ..255 | The provider specific location on the remote side of this Connection. |
| `environmentId` | string | yes | length 1..64 | The identifier of this Environment |
| `state` | [EnvironmentState](shapes-1.md#environmentstate) | yes |  | The state of the Environment. Possible values:<br>- `available`: The environment is available and new Connection objects can be requested.<br>- `limited`: The environment is available, but overall capacity is limited. The set of available bandwidths<br>- `unavailable`: The environment is currently unavailable. |
| `bandwidths` | [Bandwidths](shapes-1.md#bandwidths) | yes |  | The sets of bandwidths that are available and supported on this environment. |
| `type` | string | yes | length 5..32 | The specific product type of Connection objects provided by this Environment. |
| `activationPageUrl` | string | no |  | An HTTPS URL on the remote partner portal where the Activation Key should be brought to complete the creation process. |
| `remoteIdentifierType` | [RemoteAccountIdentifierType](shapes-1.md#remoteaccountidentifiertype) | no |  | The type of identifying information that should be supplied to the `remoteAccount` parameter of a CreateConnection call for this specific Environment. |

### EnvironmentState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `limited` |  |
| `unavailable` |  |

### EstimatedInstallationTime

- Kind: structure
- Contains the estimated range of time for a partner to install connectivity at the searched address, expressed as a low and high value with a unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | yes | range 1.. | The low end of the estimated range. |
| `max` | integer | yes | range 1.. | The high end of the estimated range. |
| `unit` | [EstimatedInstallationTimeUnit](shapes-1.md#estimatedinstallationtimeunit) | yes |  | The unit of the range. Possible values:<br>- `CALENDAR_DAYS` – Calendar days.<br>- `BUSINESS_DAYS` – Business days.<br>- `WEEKS` – Weeks. |

### EstimatedInstallationTimeUnit

- Kind: enum

| Value | Description |
|---|---|
| `CALENDAR_DAYS` |  |
| `BUSINESS_DAYS` |  |
| `WEEKS` |  |

### InterconnectClientException

- Kind: structure (error, client, HTTP 400)
- The request was denied due to incorrect client supplied parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InterconnectServerException

- Kind: structure (error, server, HTTP 500)
- The request resulted in an exception internal to the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InterconnectValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PartnerAvailabilitySearchMetadata

- Kind: structure
- Contains metadata about a partner availability search, including its identifier, status, searched address, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the search. |
| `status` | [SearchStatus](shapes-1.md#searchstatus) | yes |  | The status of the search. Possible values:<br>- `PENDING` – The search is running and is waiting for partners to respond.<br>- `COMPLETE` – All partners responded.<br>- `PARTIAL` – Some partners responded and some did not.<br>- `FAILED` – No partner responded. |
| `createdAt` | timestamp | yes |  | The time the search started. |
| `updatedAt` | timestamp | yes |  | The time the search was last updated. |
| `address` | [Address](shapes-1.md#address) | yes | sensitive | The standardized Address that was searched. |

### PartnerAvailabilitySearchResult

- Kind: structure
- The connectivity that one partner offers at the searched address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `partnerId` | string | yes |  | The identifier of the partner. |
| `partnerName` | string | yes |  | The name of the partner. |
| `canonicalAddress` | [Address](shapes-1.md#address) | yes | sensitive | The Address as standardized by the partner. |
| `availableBandwidths` | list<string> | yes |  | The bandwidths the partner offers at the address. |
| `status` | string | yes |  | The partner's coverage at the address. Possible values:<br>- `ON_NET` – The address is on the partner's network.<br>- `NEAR_BY_FACILITY` – The partner has a facility near the address.<br>- `AVAILABLE` – The partner can provide connectivity at the address.<br>- `NOT_AVAILABLE` – The partner cannot provide connectivity at the address. |
| `estimatedInstallationTime` | [EstimatedInstallationTime](shapes-1.md#estimatedinstallationtime) | no |  | The EstimatedInstallationTime for the partner to install connectivity at the address. |
| `portTypes` | list<string> | no | length ..10 | The port types the partner offers at the address. |
| `sla` | double | no | range 0..100 | The partner's service level agreement (SLA), as an availability percentage. For example, `99.95`. |
| `partnerPortal` | string | no | length 1..2048 | A link to the partner's portal, where you can order connectivity at the address. |
| `moreInformationUri` | string | no | length 1..2048 | A link to more information from the partner about connectivity at the address. |

### PartnerAvailabilitySearchSummary

- Kind: structure
- Contains summary information about a partner availability search: its identifier, status, and timestamps. For more information about the searched address, see GetPartnerAvailabilitySearch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the search. |
| `status` | [SearchStatus](shapes-1.md#searchstatus) | yes |  | The status of the search. Possible values:<br>- `PENDING` – The search is running and is waiting for partners to respond.<br>- `COMPLETE` – All partners responded.<br>- `PARTIAL` – Some partners responded and some did not.<br>- `FAILED` – No partner responded. |
| `createdAt` | timestamp | yes |  | The time the search started. |
| `updatedAt` | timestamp | yes |  | The time the search was last updated. |

### Provider

- Kind: union
- Describes the respective Amazon Web Services Interconnect Partner organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudServiceProvider` | string | no | length ..32 | The provider's name. Specifically, connections to/from this Cloud Service Provider will be considered Multicloud connections. |
| `lastMileProvider` | string | no | length ..32 | The provider's name. Specifically, connections to/from this Last Mile Provider will be considered LastMile connections. |

### RemoteAccountIdentifier

- Kind: union
- The types of identifiers that may be needed for remote account specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | length 1..255; pattern `^[-a-zA-Z0-9_@\.]+$` | A generic bit of identifying information. Can be used in place of any of the more specific types. |

### RemoteAccountIdentifierType

- Kind: enum

| Value | Description |
|---|---|
| `account` |  |
| `email` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request specifies a resource that does not exist on the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SearchStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `PARTIAL` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The requested operation would result in the calling principal exceeding their allotted quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/interconnect/service/2022-07-26/interconnect-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
