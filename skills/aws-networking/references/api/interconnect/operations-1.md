---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/interconnect/service/2022-07-26/interconnect-2022-07-26.json
---

# Interconnect operations (interconnect)

## Signature / Usage

Operations of `interconnect` (sdkId `Interconnect`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptConnectionProposal`

- Accepts a connection proposal which was generated at a supported partner's portal.<br>The proposal contains the Environment and bandwidth that were chosen on the partner's portal and cannot be modified.<br>Upon accepting the proposal a connection will be made between the Amazon Web Services network as accessed via the selected AttachPoint and the network previously selected network on the partner's portal.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.AcceptConnectionProposal`
- CLI: `aws interconnect accept-connection-proposal`
- boto3: `accept_connection_proposal` (client `interconnect`)
- IAM actions: `interconnect:AcceptConnectionProposal`, `interconnect:TagResource`
- Idempotent

Request (`AcceptConnectionProposalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachPoint` | [AttachPoint](shapes-1.md#attachpoint) | yes |  | The AttachPoint to which the connection should be associated. |
| `activationKey` | string | yes | length 1..2048; sensitive | An Activation Key that was generated on a supported partner's portal. This key captures the desired parameters from the initial creation request.<br>The details of this request can be described using with DescribeConnectionProposal. |
| `description` | string | no | length 1..255; pattern `^[-a-zA-Z0-9_ ]+$` | A description to distinguish this Connection. |
| `tags` | map<string, string> | no |  | The tags to associate with the resulting Connection. |
| `clientToken` | string | no |  | Idempotency token used for the request. |

Response (`AcceptConnectionProposalResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connection` | [Connection](shapes-1.md#connection) |  | The created Connection object. |

Example from the model (`smithy.api#examples` of `AcceptConnectionProposal`, lines 25-54 of the model file, verbatim): Accept Connection Proposal

```json
          {
            "title": "Accept Connection Proposal",
            "input": {
              "activationKey": "<Activation Key Data>",
              "attachPoint": {
                "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
              }
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "My MultiCloud Connection",
                "bandwidth": "1Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "pending",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          }
```

### `CreateConnection`

- Initiates the process to create a Connection across the specified Environment.<br>The Environment dictates the specified partner and location to which the other end of the connection should attach. You can see a list of the available Environments by calling ListEnvironments<br>The AttachPoint specifies where within the Amazon Web Services Network your connection will logically connect.<br>After a successful call to this method, the resulting Connection will return an Activation Key which will need to be brought to the specific partner's portal to confirm the Connection on both sides. (See Environment$activationPageUrl for a direct link to the partner portal).
- HTTP: `POST /` with `X-Amz-Target: Interconnect.CreateConnection`
- CLI: `aws interconnect create-connection`
- boto3: `create_connection` (client `interconnect`)
- IAM actions: `interconnect:CreateConnection`, `interconnect:TagResource`
- Idempotent

Request (`CreateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..255; pattern `^[-a-zA-Z0-9_ ]+$` | A description to distinguish this Connection. |
| `bandwidth` | string | yes | length 1..8; pattern `^\d+[MG]bps$` | The desired bandwidth of the requested Connection |
| `attachPoint` | [AttachPoint](shapes-1.md#attachpoint) | yes |  | The AttachPoint to which the connection should be associated. |
| `environmentId` | string | yes | length 1..64 | The identifier of the Environment across which this Connection should be created.<br>The available Environment objects can be determined using ListEnvironments. |
| `remoteAccount` | [RemoteAccountIdentifier](shapes-1.md#remoteaccountidentifier) | no |  | Account and/or principal identifying information that can be verified by the partner of this specific Environment. |
| `tags` | map<string, string> | no |  | The tag to associate with the resulting Connection. |
| `clientToken` | string | no |  | Idempotency token used for the request. |

Response (`CreateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connection` | [Connection](shapes-1.md#connection) |  | The resulting Connection. |

Example from the model (`smithy.api#examples` of `CreateConnection`, lines 699-732 of the model file, verbatim): Create Connection on specific environment

```json
          {
            "title": "Create Connection on specific environment",
            "input": {
              "bandwidth": "1Gbps",
              "environmentId": "mce-aws-acme-1",
              "remoteAccount": {
                "identifier": "PartnerAccountDetails"
              },
              "attachPoint": {
                "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
              }
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "My MultiCloud Connection",
                "bandwidth": "1Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "requested",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          }
```

### `DeleteConnection`

- Deletes an existing Connection with the supplied identifier.<br>This operation will also inform the remote partner of your intention to delete your connection. Note, the partner may still require you to delete to fully clean up resources, but the network connectivity provided by the Connection will cease to exist.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.DeleteConnection`
- CLI: `aws interconnect delete-connection`
- boto3: `delete_connection` (client `interconnect`)
- IAM actions: `interconnect:DeleteConnection`
- Idempotent

Request (`DeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..32; pattern `^(mcc\|lmcc)-[a-z0-9]{8}$` | The identifier of the Connection to be deleted. |
| `clientToken` | string | no |  | Idempotency token used for the request. |

Response (`DeleteConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connection` | [Connection](shapes-1.md#connection) |  | The Connection object that has been marked for deletion. |

Example from the model (`smithy.api#examples` of `DeleteConnection`, lines 824-850 of the model file, verbatim): Delete Connection

```json
          {
            "title": "Delete Connection",
            "input": {
              "identifier": "mcc-abc12345"
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "changed Description",
                "bandwidth": "2Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "deleting",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          }
```

### `DescribeConnectionProposal`

- Describes the details of a connection proposal generated at a partner's portal. This proposal is delivered in the form of an Activation Key.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.DescribeConnectionProposal`
- CLI: `aws interconnect describe-connection-proposal`
- boto3: `describe_connection_proposal` (client `interconnect`)
- IAM actions: `interconnect:DescribeConnectionProposal`
- Read-only

Request (`DescribeConnectionProposalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activationKey` | string | yes | length 1..2048; sensitive | An Activation Key that was generated on a supported partner's portal. This key captures the desired parameters from the initial creation request. |

Response (`DescribeConnectionProposalResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bandwidth` | string | length 1..8; pattern `^\d+[MG]bps$` | The bandwidth of the proposed Connection. |
| `environmentId` | string | length 1..64 | The identifier of the Environment upon which the Connection would be placed if this proposal were accepted. |
| `provider` | [Provider](shapes-1.md#provider) |  | The partner provider of the specific Environment of the proposal. |
| `location` | string | length ..255 | The partner specific location distinguisher of the specific Environment of the proposal. |

Example from the model (`smithy.api#examples` of `DescribeConnectionProposal`, lines 907-920 of the model file, verbatim): Describe Connection Proposal

```json
          {
            "title": "Describe Connection Proposal",
            "input": {
              "activationKey": "<Activation Key Data>"
            },
            "output": {
              "bandwidth": "1Gbps",
              "environmentId": "mce-aws-acme-1",
              "provider": {
                "cloudServiceProvider": "acme"
              },
              "location": "acme-east"
            }
          }
```

### `GetConnection`

- Describes the current state of a Connection resource as specified by the identifier.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.GetConnection`
- CLI: `aws interconnect get-connection`
- boto3: `get_connection` (client `interconnect`)
- IAM actions: `interconnect:GetConnection`
- Read-only

Request (`GetConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..32; pattern `^(mcc\|lmcc)-[a-z0-9]{8}$` | The identifier of the requested Connection |

Response (`GetConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connection` | [Connection](shapes-1.md#connection) |  | The existing Connection resource. |

Example from the model (`smithy.api#examples` of `GetConnection`, lines 1187-1213 of the model file, verbatim): Get connection

```json
          {
            "title": "Get connection",
            "input": {
              "identifier": "mcc-abc12345"
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "My MultiCloud Connection",
                "bandwidth": "1Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "available",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          }
```

### `GetEnvironment`

- Describes a specific Environment
- HTTP: `POST /` with `X-Amz-Target: Interconnect.GetEnvironment`
- CLI: `aws interconnect get-environment`
- boto3: `get_environment` (client `interconnect`)
- IAM actions: `interconnect:GetEnvironment`
- Read-only

Request (`GetEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64 | The identifier of the specific Environment to describe. |

Response (`GetEnvironmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The requested Environment structure. |

Example from the model (`smithy.api#examples` of `GetEnvironment`, lines 1316-1341 of the model file, verbatim): Get a specific environment

```json
          {
            "title": "Get a specific environment",
            "input": {
              "id": "mce-aws-acme-1"
            },
            "output": {
              "environment": {
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "state": "available",
                "type": "Multicloud",
                "bandwidths": {
                  "available": [
                    "1Gbps"
                  ],
                  "supported": [
                    "1Gbps",
                    "2Gbps"
                  ]
                }
              }
            }
          }
```

### `GetPartnerAvailabilitySearch`

- Retrieves the status and results of a partner availability search started with StartPartnerAvailabilitySearch.<br>Partners add results as they respond. While the search is still running, the response contains the results received so far.<br>The search and its results remain available for 24 hours after the search starts.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.GetPartnerAvailabilitySearch`
- CLI: `aws interconnect get-partner-availability-search`
- boto3: `get_partner_availability_search` (client `interconnect`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetPartnerAvailabilitySearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `searchIdentifier` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the search, as returned by StartPartnerAvailabilitySearch. |

Response (`GetPartnerAvailabilitySearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metadata` | [PartnerAvailabilitySearchMetadata](shapes-1.md#partneravailabilitysearchmetadata) |  | The PartnerAvailabilitySearchMetadata of the search, including its status. |
| `results` | list<[PartnerAvailabilitySearchResult](shapes-1.md#partneravailabilitysearchresult)> | length ..100 | The PartnerAvailabilitySearchResult objects received so far, one for each partner that has responded. |

### `ListAttachPoints`

- Lists all AttachPoint options the caller has access to that are valid for the specified Environment.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.ListAttachPoints`
- CLI: `aws interconnect list-attach-points`
- boto3: `list_attach_points` (client `interconnect`)
- IAM actions: `interconnect:ListAttachPoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `attachPoints`
- Read-only

Request (`ListAttachPointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | length 1..64 | The identifier of the Environment for which to list valid Attach Points. |
| `maxResults` | integer | no | range 1..100 | The max number of list results in a single paginated response. |
| `nextToken` | string | no | length 1..1024 | A pagination token from a previous paginated response indicating you wish to get the next page. |

Response (`ListAttachPointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attachPoints` | list<[AttachPointDescriptor](shapes-1.md#attachpointdescriptor)> |  | The valid AttachPoint |
| `nextToken` | string | length 1..1024 | A pagination token indicating that there are more results that can be fetched. |

Example from the model (`smithy.api#examples` of `ListAttachPoints`, lines 1974-1988 of the model file, verbatim): List Attach Points

```json
          {
            "title": "List Attach Points",
            "input": {
              "environmentId": "mce-aws-acme-1"
            },
            "output": {
              "attachPoints": [
                {
                  "type": "DirectConnectGateway",
                  "identifier": "90392BE3-219C-47FD-BBA5-03DF76D2542A",
                  "name": "My DirectConnectGateway"
                }
              ]
            }
          }
```

### `ListConnections`

- Lists all connection objects to which the caller has access.<br>Allows for optional filtering by the following properties:<br>- `state`<br>- `environmentId`<br>- `provider`<br>- `attach point`<br>Only Connection objects matching all filters will be returned.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.ListConnections`
- CLI: `aws interconnect list-connections`
- boto3: `list_connections` (client `interconnect`)
- IAM actions: `interconnect:ListConnections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `connections`
- Read-only

Request (`ListConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The max number of list results in a single paginated response. |
| `nextToken` | string | no | length 1..1024 | A pagination token from a previous paginated response indicating you wish to get the next page of results. |
| `state` | [ConnectionState](shapes-1.md#connectionstate) | no |  | Filter the results to only include Connection objects in the given Connection$state. |
| `environmentId` | string | no | length 1..64 | Filter the results to only include Connection objects on the given Environment. |
| `provider` | [Provider](shapes-1.md#provider) | no |  | Filter the results to only include Connection objects to the given Provider. |
| `attachPoint` | [AttachPoint](shapes-1.md#attachpoint) | no |  | Filter results to only include Connection objects attached to the given AttachPoint. |

Response (`ListConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connections` | list<[ConnectionSummary](shapes-1.md#connectionsummary)> |  | The resulting list of Connection objects. |
| `nextToken` | string | length 1..1024 | A pagination token for use in subsequent calls to fetch the next page of results. |

Example from the model (`smithy.api#examples` of `ListConnections`, lines 2061-2102 of the model file, verbatim): List All Connections

```json
          {
            "title": "List All Connections",
            "input": {},
            "output": {
              "connections": [
                {
                  "id": "mcc-abc12345",
                  "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                  "description": "My MultiCloud Connection",
                  "bandwidth": "1Gbps",
                  "attachPoint": {
                    "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                  },
                  "environmentId": "mce-aws-acme-1",
                  "provider": {
                    "cloudServiceProvider": "acme"
                  },
                  "location": "acme-east",
                  "type": "Multicloud",
                  "state": "available",
                  "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91"
                },
                {
                  "id": "lmcc-xyz98765",
                  "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/lmcc-xyz98765",
                  "description": "My LastMile  Connection",
                  "bandwidth": "1Gbps",
                  "attachPoint": {
                    "directConnectGateway": "244FB7E5-3C56-4F7D-AAB9-E35F70764154"
                  },
                  "environmentId": "mce-aws-lastmile-1",
                  "provider": {
                    "lastMileProvider": "lastmile"
                  },
                  "location": "lastmile-east",
                  "type": "LastMile",
                  "state": "pending",
                  "sharedId": "27C2CDD8-8FDF-402D-9DFF-92F66ED7C7FC"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListConnections`, lines 2103-2129 of the model file, verbatim): List Connections in available state

```json
          {
            "title": "List Connections in available state",
            "input": {
              "state": "available"
            },
            "output": {
              "connections": [
                {
                  "id": "mcc-abc12345",
                  "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                  "description": "My MultiCloud Connection",
                  "bandwidth": "1Gbps",
                  "attachPoint": {
                    "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                  },
                  "environmentId": "mce-aws-acme-1",
                  "provider": {
                    "cloudServiceProvider": "acme"
                  },
                  "location": "acme-east",
                  "type": "Multicloud",
                  "state": "available",
                  "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListConnections`, lines 2130-2156 of the model file, verbatim): List Connections on specific Environment

```json
          {
            "title": "List Connections on specific Environment",
            "input": {
              "environmentId": "mce-aws-acme-1"
            },
            "output": {
              "connections": [
                {
                  "id": "lmcc-xyz98765",
                  "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/lmcc-xyz98765",
                  "description": "My LastMile  Connection",
                  "bandwidth": "1Gbps",
                  "attachPoint": {
                    "directConnectGateway": "244FB7E5-3C56-4F7D-AAB9-E35F70764154"
                  },
                  "environmentId": "mce-aws-lastmile-1",
                  "provider": {
                    "lastMileProvider": "lastmile"
                  },
                  "location": "lastmile-east",
                  "type": "LastMile",
                  "state": "pending",
                  "sharedId": "27C2CDD8-8FDF-402D-9DFF-92F66ED7C7FC"
                }
              ]
            }
          }
```

### `ListEnvironments`

- Provides the list of all Environment objects known to the service.<br>When creating a Connection, the selected Environment is used to determine the partner and location the resulting connectivity provides access to.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.ListEnvironments`
- CLI: `aws interconnect list-environments`
- boto3: `list_environments` (client `interconnect`)
- IAM actions: `interconnect:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environments`
- Read-only

Request (`ListEnvironmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The max number of list results in a single paginated response. |
| `nextToken` | string | no | length 1..1024 | A pagination token from a previous paginated response indicating you wish to get the next page of results. |
| `provider` | [Provider](shapes-1.md#provider) | no |  | Filter results to only include Environment objects that connect to the Provider. |
| `location` | string | no | length ..255 | Filter results to only include Environment objects that connect to a given location distiguisher. |

Response (`ListEnvironmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environments` | list<[Environment](shapes-1.md#environment)> |  | The list of matching Environment objects. |
| `nextToken` | string |  | A pagination token for use in subsequent calls to fetch the next page of results. |

Example from the model (`smithy.api#examples` of `ListEnvironments`, lines 2245-2288 of the model file, verbatim): List All Environments

```json
          {
            "title": "List All Environments",
            "input": {},
            "output": {
              "environments": [
                {
                  "environmentId": "mce-aws-acme-1",
                  "provider": {
                    "cloudServiceProvider": "acme"
                  },
                  "location": "acme-east",
                  "state": "available",
                  "type": "Multicloud",
                  "bandwidths": {
                    "available": [
                      "1Gbps"
                    ],
                    "supported": [
                      "1Gbps",
                      "2Gbps"
                    ]
                  }
                },
                {
                  "environmentId": "mce-aws-lastmile-1",
                  "provider": {
                    "cloudServiceProvider": "acme"
                  },
                  "location": "lastmile-east",
                  "state": "available",
                  "type": "LastMile",
                  "bandwidths": {
                    "available": [
                      "1Gbps"
                    ],
                    "supported": [
                      "1Gbps",
                      "2Gbps"
                    ]
                  }
                }
              ]
            }
          }
```

### `ListPartnerAvailabilitySearches`

- Lists the partner availability searches that you started in the last 24 hours. Each item is a summary that doesn't include the searched address. For more information about the address and the partner results, see GetPartnerAvailabilitySearch.<br>We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.ListPartnerAvailabilitySearches`
- CLI: `aws interconnect list-partner-availability-searches`
- boto3: `list_partner_availability_searches` (client `interconnect`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPartnerAvailabilitySearchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The max number of list results in a single paginated response. The default is 100. |
| `nextToken` | string | no | length 1..1024 | A pagination token from a previous paginated response indicating you wish to get the next page of results. |

Response (`ListPartnerAvailabilitySearchesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[PartnerAvailabilitySearchSummary](shapes-1.md#partneravailabilitysearchsummary)> | length ..100 | The list of PartnerAvailabilitySearchSummary objects. |
| `nextToken` | string | length 1..1024 | A pagination token for use in subsequent calls to fetch the next page of results. |

### `ListTagsForResource`

- List all current tags on the specified resource.<br>Currently this only supports Connection resources.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.ListTagsForResource`
- CLI: `aws interconnect list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `interconnect`)
- IAM actions: `interconnect:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | The resource ARN for which to list tags.<br>Currently this must be an ARN for a Connection resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> |  | The tags on the specified ARN. |

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2442-2453 of the model file, verbatim): List Tags

```json
          {
            "title": "List Tags",
            "input": {
              "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345"
            },
            "output": {
              "tags": {
                "TagKey1": "TagValue1",
                "TagKey2": "TagValue2"
              }
            }
          }
```

### `StartPartnerAvailabilitySearch`

- Starts a search for Last Mile partners that can provide connectivity at the specified address.<br>The search runs in the background. Use GetPartnerAvailabilitySearch with the returned identifier to get the results.<br>Important:<br>By calling `StartPartnerAvailabilitySearch`, you authorize Amazon Web Services to share the address, Amazon Web Services Region, and bandwidth in your request with the partners that Amazon Web Services queries for availability. You certify that you have the authority to share this information. Providing the partner with your information might involve transferring it to another country or region.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.StartPartnerAvailabilitySearch`
- CLI: `aws interconnect start-partner-availability-search`
- boto3: `start_partner_availability_search` (client `interconnect`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartPartnerAvailabilitySearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `address` | [Address](shapes-1.md#address) | yes | sensitive | The Address to search for partner connectivity. |
| `bandwidth` | string | no | length 1..8; pattern `^\d+[MG]bps$` | Limit results to partners that offer this bandwidth, for example `1Gbps`. |
| `clientToken` | string | no | length 1..128 | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service returns the result of the original request and does not start a new search. |

Response (`StartPartnerAvailabilitySearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `id` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The identifier of the search. |
| `canonicalAddress` | [Address](shapes-1.md#address) | sensitive | The standardized form of the requested Address that the search uses. |

### `TagResource`

- Add new tags to the specified resource.<br>Currently this only supports Connection resources.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.TagResource`
- CLI: `aws interconnect tag-resource`
- boto3: `tag_resource` (client `interconnect`)
- IAM actions: `interconnect:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | The ARN of the resource that should receive the new tags.<br>Currently this must be an ARN for a Connection resource. |
| `tags` | map<string, string> | yes |  | A map of tags to apply to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Example from the model (`smithy.api#examples` of `TagResource`, lines 3002-3012 of the model file, verbatim): Apply Tags

```json
          {
            "title": "Apply Tags",
            "input": {
              "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
              "tags": {
                "TagKey1": "TagValue1",
                "TagKey2": "TagValue2"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Removes tags from the specified resource.<br>Currently this only supports Connection resources.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.UntagResource`
- CLI: `aws interconnect untag-resource`
- boto3: `untag_resource` (client `interconnect`)
- IAM actions: `interconnect:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 59..150; pattern `^arn:aws[a-z-]*:interconnect:[^:]+:[0-9]{12}:connection/(mcc\|lmcc)-[a-z0-9]{8}$` | The ARN of the resource from which the specified tags should be removed.<br>Currently this must be an ARN for a Connection resource. |
| `tagKeys` | list<string> | yes |  | The list of tag keys that should be removed from the resource. |

Response (`UntagResourceResponse`):

(no members)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 3092-3102 of the model file, verbatim): Remove Tags

```json
          {
            "title": "Remove Tags",
            "input": {
              "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
              "tagKeys": [
                "TagKey1",
                "TagKey2"
              ]
            },
            "output": {}
          }
```

### `UpdateConnection`

- Modifies an existing connection. Currently we support modifications to the connection's description and/or bandwidth.
- HTTP: `POST /` with `X-Amz-Target: Interconnect.UpdateConnection`
- CLI: `aws interconnect update-connection`
- boto3: `update_connection` (client `interconnect`)
- IAM actions: `interconnect:UpdateConnection`
- Idempotent

Request (`UpdateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..32; pattern `^(mcc\|lmcc)-[a-z0-9]{8}$` | The identifier of the Connection that should be updated. |
| `description` | string | no | length 1..255; pattern `^[-a-zA-Z0-9_ ]+$` | An updated description to apply to the Connection |
| `bandwidth` | string | no | length 1..8; pattern `^\d+[MG]bps$` | Request a new bandwidth size on the given Connection.<br>Note that changes to the size may be subject to additional policy, and does require the remote partner provider to acknowledge and permit this new bandwidth size. |
| `clientToken` | string | no |  | Idempotency token used for the request. |

Response (`UpdateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connection` | [Connection](shapes-1.md#connection) |  | The resulting updated Connection |

Example from the model (`smithy.api#examples` of `UpdateConnection`, lines 3162-3189 of the model file, verbatim): Update Connection Description

```json
          {
            "title": "Update Connection Description",
            "input": {
              "identifier": "mcc-abc12345",
              "description": "Changed Description"
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "changed Description",
                "bandwidth": "1Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "available",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateConnection`, lines 3190-3217 of the model file, verbatim): Update Connection Bandwidth

```json
          {
            "title": "Update Connection Bandwidth",
            "input": {
              "identifier": "mcc-abc12345",
              "bandwidth": "2Gbps"
            },
            "output": {
              "connection": {
                "id": "mcc-abc12345",
                "arn": "arn:aws:interconnect:us-east-1:000000000000:connection/mcc-abc12345",
                "description": "changed Description",
                "bandwidth": "2Gbps",
                "attachPoint": {
                  "directConnectGateway": "90392BE3-219C-47FD-BBA5-03DF76D2542A"
                },
                "environmentId": "mce-aws-acme-1",
                "provider": {
                  "cloudServiceProvider": "acme"
                },
                "location": "acme-east",
                "type": "Multicloud",
                "state": "updating",
                "sharedId": "B0615F4D-E588-47AD-9D04-1449EAA61C91",
                "ownerAccount": "000000000000",
                "activationKey": "<Activation Key Data>"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/interconnect/service/2022-07-26/interconnect-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_interconnect.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/interconnect/2022-07-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped. Operations shown as "not listed" are mapped by neither source.
- Source: https://docs.aws.amazon.com/cli/latest/reference/interconnect/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
