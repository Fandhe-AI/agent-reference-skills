---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json
---

# AWS Network Manager operations (networkmanager) (part 3/3)

## Signature / Usage

Operations of `networkmanager` (sdkId `NetworkManager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateNetworkScopePrincipal`

- Associates an AWS account with a network scope as a principal. The network scope must be in the `AVAILABLE` state, and the account can't already be a principal of the network scope in any state. To associate a principal again, disassociate it and wait until `ListNetworkScopePrincipals` no longer returns it. The principal is returned in a transitional state. To track it, call `ListNetworkScopePrincipals`. An association becomes `ASSOCIATED` or `FAILED`. A disassociated principal is removed and is no longer returned.
- HTTP: `POST /network-scopes/{NetworkScopeId}/principals` (success 200)
- CLI: `aws networkmanager associate-network-scope-principal`
- boto3: `associate_network_scope_principal` (client `networkmanager`)
- IAM actions: `networkmanager:AssociateNetworkScopePrincipal`

Request (`AssociateNetworkScopePrincipalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope to associate the principal with. |
| `Principal` | string | body | yes | length 1..68; pattern `^[\s\S]*$` | The 12-digit ID of the AWS account to associate with the network scope. |

Response (`AssociateNetworkScopePrincipalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopeId` | string | body | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `Principal` | string | body | length 1..68; pattern `^[\s\S]*$` | The principal. |
| `PrincipalRegions` | list<string> | body | length 1..50 | The AWS Regions of the network scope. A principal always has all of the Regions of the network scope. To see whether the account is covered in each Region, call `ListNetworkScopePrincipals`. |
| `State` | [NetworkScopePrincipalState](shapes-2.md#networkscopeprincipalstate) | body |  | The state of the principal, which is `ASSOCIATING` while the association is being applied. |
| `StateReason` | [NetworkScopePrincipalStateReason](shapes-2.md#networkscopeprincipalstatereason) | body |  | The reason for the current state of the principal, if a reason applies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateNetworkScopePrincipal`, lines 566-581 of the model file, verbatim): Example – Associating an account with a network scope

```json
          {
            "title": "Example \u2013 Associating an account with a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "Principal": "444455556666"
            },
            "output": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "Principal": "444455556666",
              "PrincipalRegions": [
                "us-east-1",
                "us-west-2"
              ],
              "State": "ASSOCIATING"
            }
          }
```

### `CreateNetworkScope`

- Creates a network scope for AWS Ops Agent for networking. A network scope defines the AWS accounts and Regions that AWS Ops Agent for networking analyzes.<br>The network scope starts in the `PENDING` state and moves to `AVAILABLE` when it's ready, or to `FAILED` if a prerequisite is missing. To associate accounts with it, call `AssociateNetworkScopePrincipal`.
- HTTP: `POST /network-scopes` (success 200)
- CLI: `aws networkmanager create-network-scope`
- boto3: `create_network_scope` (client `networkmanager`)
- IAM actions: `networkmanager:CreateNetworkScope`, `networkmanager:TagResource`

Request (`CreateNetworkScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..128; pattern `^[\s\S]*$` | The name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . \_ : / + = @ - |
| `AccessMode` | [NetworkScopeAccessMode](shapes-2.md#networkscopeaccessmode) | body | yes |  | How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With `ACCOUNTS`, the account can be any AWS account. With `ORGANIZATIONS`, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it. |
| `NetworkScopeRegions` | list<string> | body | yes | length 1..50 | The AWS Regions that the network scope covers. Each Region must be one where AWS Ops Agent for networking is available and can appear only once. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to apply to the resource during creation. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry within 8 hours with the same client token and the same parameters, the operation returns the network scope that the first request created. If that network scope no longer exists, the operation returns `ConflictException`, and you need a new client token. If you reuse a client token with different parameters, the operation returns `ValidationException`. If you don't specify a client token, the AWS SDK generates one. |

Response (`CreateNetworkScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScope` | [NetworkScope](shapes-2.md#networkscope) | body |  | Information about the network scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateNetworkScope`, lines 4369-4394 of the model file, verbatim): Example – Creating a network scope

```json
          {
            "title": "Example \u2013 Creating a network scope",
            "input": {
              "Name": "production-network",
              "AccessMode": "ACCOUNTS",
              "NetworkScopeRegions": [
                "us-east-1",
                "us-west-2"
              ],
              "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "NetworkScope": {
                "NetworkScopeId": "network-scope-0123456789abcdef0",
                "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0123456789abcdef0",
                "Name": "production-network",
                "AccessMode": "ACCOUNTS",
                "NetworkScopeRegions": [
                  "us-east-1",
                  "us-west-2"
                ],
                "State": "PENDING",
                "CreatedAt": "2026-12-02T17:00:00Z"
              }
            }
          }
```

### `DeleteNetworkScope`

- Deletes a network scope. You can delete a network scope that is in the `AVAILABLE`, `UPDATING`, or `FAILED` state. The response returns the network scope in the `DELETING` state. `GetNetworkScope` and `ListNetworkScopes` return the network scope while it's being deleted and for 2 hours after it's deleted. This operation is idempotent: if the network scope is already `DELETING`, or it became `DELETED` less than 2 hours ago, the operation returns it unchanged. After that, the operation returns `ResourceNotFoundException`.
- HTTP: `DELETE /network-scopes/{NetworkScopeId}` (success 200)
- CLI: `aws networkmanager delete-network-scope`
- boto3: `delete_network_scope` (client `networkmanager`)
- IAM actions: `networkmanager:DeleteNetworkScope`
- Idempotent

Request (`DeleteNetworkScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope to delete. |

Response (`DeleteNetworkScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScope` | [NetworkScope](shapes-2.md#networkscope) | body |  | Information about the network scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteNetworkScope`, lines 6179-6198 of the model file, verbatim): Example – Deleting a network scope

```json
          {
            "title": "Example \u2013 Deleting a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0"
            },
            "output": {
              "NetworkScope": {
                "NetworkScopeId": "network-scope-0123456789abcdef0",
                "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0123456789abcdef0",
                "Name": "production-network",
                "AccessMode": "ACCOUNTS",
                "NetworkScopeRegions": [
                  "us-east-1",
                  "us-west-2"
                ],
                "State": "DELETING",
                "CreatedAt": "2026-12-02T17:00:00Z"
              }
            }
          }
```

### `DisassociateNetworkScopePrincipal`

- Disassociates a principal from a network scope. The network scope must be in the `AVAILABLE` state. This operation is idempotent: if the principal is already `DISASSOCIATING`, the operation returns it unchanged. When the removal is complete, the principal is deleted, and later requests return `ResourceNotFoundException`. The principal is returned in a transitional state. To track it, call `ListNetworkScopePrincipals`. An association becomes `ASSOCIATED` or `FAILED`. A disassociated principal is removed and is no longer returned.
- HTTP: `DELETE /network-scopes/{NetworkScopeId}/principals/{Principal}` (success 200)
- CLI: `aws networkmanager disassociate-network-scope-principal`
- boto3: `disassociate_network_scope_principal` (client `networkmanager`)
- IAM actions: `networkmanager:DisassociateNetworkScopePrincipal`
- Idempotent

Request (`DisassociateNetworkScopePrincipalRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope to disassociate the principal from. |
| `Principal` | string | uri | yes | length 1..68; pattern `^[\s\S]*$` | The principal to disassociate. |

Response (`DisassociateNetworkScopePrincipalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopeId` | string | body | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `Principal` | string | body | length 1..68; pattern `^[\s\S]*$` | The principal. |
| `State` | [NetworkScopePrincipalState](shapes-2.md#networkscopeprincipalstate) | body |  | The state of the principal, which is `DISASSOCIATING` while the principal is being removed. |
| `StateReason` | [NetworkScopePrincipalStateReason](shapes-2.md#networkscopeprincipalstatereason) | body |  | The reason for the current state of the principal, if a reason applies. A reason is included only when the removal has already started and is blocked by a prerequisite that you must complete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateNetworkScopePrincipal`, lines 7320-7331 of the model file, verbatim): Example – Disassociating an account from a network scope

```json
          {
            "title": "Example \u2013 Disassociating an account from a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "Principal": "444455556666"
            },
            "output": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "Principal": "444455556666",
              "State": "DISASSOCIATING"
            }
          }
```

### `GetNetworkScope`

- Returns information about a network scope.
- HTTP: `GET /network-scopes/{NetworkScopeId}` (success 200)
- CLI: `aws networkmanager get-network-scope`
- boto3: `get_network_scope` (client `networkmanager`)
- IAM actions: `networkmanager:GetNetworkScope`
- Read-only

Request (`GetNetworkScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope to describe. |

Response (`GetNetworkScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScope` | [NetworkScope](shapes-2.md#networkscope) | body |  | Information about the network scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetNetworkScope`, lines 9767-9786 of the model file, verbatim): Example – Getting a network scope

```json
          {
            "title": "Example \u2013 Getting a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0"
            },
            "output": {
              "NetworkScope": {
                "NetworkScopeId": "network-scope-0123456789abcdef0",
                "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0123456789abcdef0",
                "Name": "production-network",
                "AccessMode": "ACCOUNTS",
                "NetworkScopeRegions": [
                  "us-east-1",
                  "us-west-2"
                ],
                "State": "AVAILABLE",
                "CreatedAt": "2026-12-02T17:00:00Z"
              }
            }
          }
```

### `ListCoreNetworkDryRunRoutes`

- Returns the routes that a core network policy version produces in a segment or network function group at an edge location. Each route shows how it changes compared to the current routes of the core network.<br>Before you call this operation, use `StartCoreNetworkPolicyDryRun` to start a dry run of the policy version, and wait for the dry run to reach the `AVAILABLE` state.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-dry-run-routes` (success 200)
- CLI: `aws networkmanager list-core-network-dry-run-routes`
- boto3: `list_core_network_dry_run_routes` (client `networkmanager`)
- IAM actions: `networkmanager:ListCoreNetworkDryRunRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkRoutes`, pageSize `MaxResults`
- Read-only

Request (`ListCoreNetworkDryRunRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network. |
| `EdgeLocation` | string | body | yes | length 1..63; pattern `^[\s\S]*$` | The edge location to return routes for. |
| `SegmentName` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The name of the segment to return routes for. You must specify either `SegmentName` or `NetworkFunctionGroupName`, but not both. |
| `NetworkFunctionGroupName` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The name of the network function group to return routes for. You must specify either `SegmentName` or `NetworkFunctionGroupName`, but not both. |
| `PolicyVersionId` | integer | body | yes |  | The ID of the policy version that the dry run was started for. |
| `ExactCidrMatches` | list<string> | body | no | length 0..10 | The Classless Inter-Domain Routing (CIDR) blocks that the routes must exactly match. You can specify up to 10 values. |
| `LongestPrefixMatches` | list<string> | body | no | length 0..10 | The CIDR blocks for which to return the most specific route (longest prefix match). You can specify up to 10 values. |
| `SubnetOfMatches` | list<string> | body | no | length 0..10 | The CIDR blocks that the CIDR blocks of the routes must be subnets of. You can specify up to 10 values. |
| `SupernetOfMatches` | list<string> | body | no | length 0..10 | The CIDR blocks that the CIDR blocks of the routes must encompass. For example, if you specify 10.24.34.0/23, the results include 10.24.34.0/22. You can specify up to 10 values. |
| `PrefixListIds` | list<string> | body | no | length 0..10 | The IDs of the prefix lists that the routes must belong to. You can specify up to 10 values. |
| `States` | list<[RouteState](shapes-1.md#routestate)> | body | no | length 0..10 | The states of the routes to return. You can specify up to 10 values. |
| `Types` | list<[RouteType](shapes-1.md#routetype)> | body | no | length 0..10 | The types of the routes to return. You can specify up to 10 values. |
| `DestinationFilters` | map<string, list<string>> | body | no | length 0..20 | Filters the routes by destination. Possible values: `TRANSIT_GATEWAY_ATTACHMENT_ID`, `RESOURCE_ID`, or `RESOURCE_TYPE`. You can specify up to 20 filters, with up to 20 values for each filter. |
| `DryRunChangeStates` | list<[DryRunChangeState](shapes-2.md#dryrunchangestate)> | body | no | length 0..4 | The change states that the routes must have. For a description of each change state, see `NetworkRoute$DryRunChangeState`. |
| `IsOverlappingRoute` | boolean | body | no | model default `false` | Specifies whether to return only overlapping routes. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListCoreNetworkDryRunRoutesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkRoutes` | list<[NetworkRoute](shapes-1.md#networkroute)> | body |  | The routes that the policy version produces. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCoreNetworkDryRunRoutes`, lines 12211-12243 of the model file, verbatim): Example – Listing the routes that a dry run adds to a segment

```json
          {
            "title": "Example \u2013 Listing the routes that a dry run adds to a segment",
            "input": {
              "CoreNetworkId": "core-network-0123456789abcdef0",
              "EdgeLocation": "aa-example-1",
              "SegmentName": "prod",
              "PolicyVersionId": 2,
              "DryRunChangeStates": [
                "ADDED"
              ],
              "MaxResults": 10
            },
            "output": {
              "NetworkRoutes": [
                {
                  "DestinationCidrBlock": "10.24.34.0/24",
                  "Destinations": [
                    {
                      "CoreNetworkAttachmentId": "attachment-0123456789abcdef0",
                      "SegmentName": "prod",
                      "EdgeLocation": "aa-example-1",
                      "ResourceType": "vpc",
                      "ResourceId": "vpc-0123456789abcdef0"
                    }
                  ],
                  "State": "ACTIVE",
                  "Type": "PROPAGATED",
                  "IsOverlappingRoute": false,
                  "DryRunChangeState": "ADDED"
                }
              ]
            }
          }
```

### `ListNetworkScopePrincipals`

- Lists the principals associated with a network scope. Results are paginated. To get the next page of results, use `NextToken`.
- HTTP: `GET /network-scopes/{NetworkScopeId}/principals` (success 200)
- CLI: `aws networkmanager list-network-scope-principals`
- boto3: `list_network_scope_principals` (client `networkmanager`)
- IAM actions: `networkmanager:ListNetworkScopePrincipals`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkScopePrincipals`, pageSize `MaxResults`
- Read-only

Request (`ListNetworkScopePrincipalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope. |
| `Principals` | list<string> | query `principals` | no | length 1..100 | The principals to return. Only principals that are associated with the network scope are returned, so a page can contain fewer than `MaxResults` principals and still include a `NextToken`. You can specify from 1 to 100 principals. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. Valid values are from 1 to 500. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListNetworkScopePrincipalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopePrincipals` | list<[NetworkScopePrincipal](shapes-2.md#networkscopeprincipal)> | body |  | Information about the principals. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListNetworkScopePrincipals`, lines 12848-12876 of the model file, verbatim): Example – Listing the principals of a network scope

```json
          {
            "title": "Example \u2013 Listing the principals of a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "MaxResults": 10
            },
            "output": {
              "NetworkScopePrincipals": [
                {
                  "NetworkScopeId": "network-scope-0123456789abcdef0",
                  "Principal": "444455556666",
                  "PrincipalRegions": [
                    "us-east-1",
                    "us-west-2"
                  ],
                  "State": "ASSOCIATED"
                },
                {
                  "NetworkScopeId": "network-scope-0123456789abcdef0",
                  "Principal": "777788889999",
                  "PrincipalRegions": [
                    "us-east-1",
                    "us-west-2"
                  ],
                  "State": "ASSOCIATING"
                }
              ]
            }
          }
```

### `ListNetworkScopes`

- Lists the network scopes owned by your AWS account in the current Region. Results are paginated. To get the next page of results, use `NextToken`.
- HTTP: `GET /network-scopes` (success 200)
- CLI: `aws networkmanager list-network-scopes`
- boto3: `list_network_scopes` (client `networkmanager`)
- IAM actions: `networkmanager:ListNetworkScopes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NetworkScopes`, pageSize `MaxResults`
- Read-only

Request (`ListNetworkScopesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | The maximum number of results to return. Valid values are from 1 to 500. |
| `NextToken` | string | query `nextToken` | no | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Response (`ListNetworkScopesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScopes` | list<[NetworkScopeSummary](shapes-2.md#networkscopesummary)> | body |  | Information about the network scopes. |
| `NextToken` | string | body | length 0..2048; pattern `^[\s\S]*$` | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListNetworkScopes`, lines 12980-13005 of the model file, verbatim): Example – Listing network scopes

```json
          {
            "title": "Example \u2013 Listing network scopes",
            "input": {
              "MaxResults": 10
            },
            "output": {
              "NetworkScopes": [
                {
                  "NetworkScopeId": "network-scope-0123456789abcdef0",
                  "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0123456789abcdef0",
                  "Name": "production-network",
                  "AccessMode": "ACCOUNTS",
                  "State": "AVAILABLE",
                  "CreatedAt": "2026-12-02T17:00:00Z"
                },
                {
                  "NetworkScopeId": "network-scope-0abcdef1234567890",
                  "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0abcdef1234567890",
                  "Name": "organization-network",
                  "AccessMode": "ORGANIZATIONS",
                  "State": "AVAILABLE",
                  "CreatedAt": "2026-11-30T09:15:00Z"
                }
              ]
            }
          }
```

### `PutResourcePolicy`

- Creates or updates a resource policy.
- HTTP: `POST /resource-policy/{ResourceArn}` (success 200)
- CLI: `aws networkmanager put-resource-policy`
- boto3: `put_resource_policy` (client `networkmanager`)
- IAM actions: `networkmanager:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PolicyDocument` | string | body | yes | length 0..10000000; pattern `^[\s\S]*$` | The JSON resource policy document. |
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource policy. |

Response (`PutResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RegisterTransitGateway`

- Registers a transit gateway in your global network. Not all Regions support transit gateways for global networks. For a list of the supported Regions, see [Region Availability](https://docs.aws.amazon.com/network-manager/latest/tgwnm/what-are-global-networks.html#nm-available-regions) in the Amazon Web Services Transit Gateways for Global Networks User Guide. The transit gateway can be in any of the supported Amazon Web Services Regions, but it must be owned by the same Amazon Web Services account that owns the global network. You cannot register a transit gateway in more than one global network.
- HTTP: `POST /global-networks/{GlobalNetworkId}/transit-gateway-registrations` (success 200)
- CLI: `aws networkmanager register-transit-gateway`
- boto3: `register_transit_gateway` (client `networkmanager`)
- IAM actions: `networkmanager:RegisterTransitGateway`

Request (`RegisterTransitGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `TransitGatewayArn` | string | body | yes | length 0..500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the transit gateway. |

Response (`RegisterTransitGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRegistration` | [TransitGatewayRegistration](shapes-2.md#transitgatewayregistration) | body |  | Information about the transit gateway registration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RejectAttachment`

- Rejects a core network attachment request.
- HTTP: `POST /attachments/{AttachmentId}/reject` (success 200)
- CLI: `aws networkmanager reject-attachment`
- boto3: `reject_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:RejectAttachment`

Request (`RejectAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |

Response (`RejectAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-2.md#attachment) | body |  | Describes the rejected attachment request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RemoveAttachmentRoutingPolicyLabel`

- Removes a routing policy label from an attachment.
- HTTP: `DELETE /routing-policy-label/core-network/{CoreNetworkId}/attachment/{AttachmentId}` (success 200)
- CLI: `aws networkmanager remove-attachment-routing-policy-label`
- boto3: `remove_attachment_routing_policy_label` (client `networkmanager`)
- IAM actions: `networkmanager:RemoveAttachmentRoutingPolicyLabel`

Request (`RemoveAttachmentRoutingPolicyLabelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to remove the routing policy label from. |

Response (`RemoveAttachmentRoutingPolicyLabelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network containing the attachment. |
| `AttachmentId` | string | body | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment from which the routing policy label was removed. |
| `RoutingPolicyLabel` | string | body | length 0..256; pattern `^[\s\S]*$` | The routing policy label that was removed from the attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RestoreCoreNetworkPolicyVersion`

- Restores a previous policy version as a new, immutable version of a core network policy. A subsequent change set is created showing the differences between the LIVE policy and restored policy.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/restore` (success 200)
- CLI: `aws networkmanager restore-core-network-policy-version`
- boto3: `restore_core_network_policy_version` (client `networkmanager`)
- IAM actions: `networkmanager:RestoreCoreNetworkPolicyVersion`

Request (`RestoreCoreNetworkPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version to restore. |

Response (`RestoreCoreNetworkPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkPolicy` | [CoreNetworkPolicy](shapes-1.md#corenetworkpolicy) | body |  | Describes the restored core network policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartCoreNetworkPolicyDryRun`

- Starts a dry run of a core network policy version. A dry run calculates the routes that the policy version produces, without applying the policy version to your core network. Use `ListCoreNetworkDryRunRoutes` to compare these routes to the current routes of your core network.<br>The dry run is in the `PENDING` state when it starts, and changes to `AVAILABLE` when its results are ready. To check the state of a dry run, call `GetCoreNetworkPolicy` and check the `DryRunState` of the policy version.
- HTTP: `POST /core-networks/{CoreNetworkId}/core-network-policy-versions/{PolicyVersionId}/dry-run` (success 200)
- CLI: `aws networkmanager start-core-network-policy-dry-run`
- boto3: `start_core_network_policy_dry_run` (client `networkmanager`)
- IAM actions: `networkmanager:StartCoreNetworkPolicyDryRun`

Request (`StartCoreNetworkPolicyDryRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network. |
| `PolicyVersionId` | integer | uri | yes |  | The ID of the policy version for which to start the dry run. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If a dry run is already in the `PENDING` state for the policy version, the service returns the current `DryRunState` of that dry run and doesn't start another dry run. |

Response (`StartCoreNetworkPolicyDryRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetworkId` | string | body | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of the core network. |
| `PolicyVersionId` | integer | body |  | The ID of the policy version. |
| `DryRunState` | [DryRunState](shapes-2.md#dryrunstate) | body |  | The state of the dry run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StartCoreNetworkPolicyDryRun`, lines 20828-20840 of the model file, verbatim): Example – Starting a dry run of a core network policy version

```json
          {
            "title": "Example \u2013 Starting a dry run of a core network policy version",
            "input": {
              "CoreNetworkId": "core-network-0123456789abcdef0",
              "PolicyVersionId": 2,
              "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "CoreNetworkId": "core-network-0123456789abcdef0",
              "PolicyVersionId": 2,
              "DryRunState": "PENDING"
            }
          }
```

### `StartOrganizationServiceAccessUpdate`

- Enables the Network Manager service for an Amazon Web Services Organization. This can only be called by a management account within the organization.
- HTTP: `POST /organizations/service-access` (success 200)
- CLI: `aws networkmanager start-organization-service-access-update`
- boto3: `start_organization_service_access_update` (client `networkmanager`)
- IAM actions: `networkmanager:StartOrganizationServiceAccessUpdate`

Request (`StartOrganizationServiceAccessUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Action` | string | body | yes | length 0..50 | The action to take for the update request. This can be either `ENABLE` or `DISABLE`. |

Response (`StartOrganizationServiceAccessUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrganizationStatus` | [OrganizationStatus](shapes-1.md#organizationstatus) | body |  | The status of the service access update request for an Amazon Web Services Organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartRouteAnalysis`

- Starts analyzing the routing path between the specified source and destination. For more information, see [Route Analyzer](https://docs.aws.amazon.com/vpc/latest/tgw/route-analyzer.html).
- HTTP: `POST /global-networks/{GlobalNetworkId}/route-analyses` (success 200)
- CLI: `aws networkmanager start-route-analysis`
- boto3: `start_route_analysis` (client `networkmanager`)
- IAM actions: `networkmanager:StartRouteAnalysis`

Request (`StartRouteAnalysisRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `Source` | [RouteAnalysisEndpointOptionsSpecification](shapes-1.md#routeanalysisendpointoptionsspecification) | body | yes |  | The source from which traffic originates. |
| `Destination` | [RouteAnalysisEndpointOptionsSpecification](shapes-1.md#routeanalysisendpointoptionsspecification) | body | yes |  | The destination. |
| `IncludeReturnPath` | boolean | body | no | model default `false` | Indicates whether to analyze the return path. The default is `false`. |
| `UseMiddleboxes` | boolean | body | no | model default `false` | Indicates whether to include the location of middlebox appliances in the route analysis. The default is `false`. |

Response (`StartRouteAnalysisResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RouteAnalysis` | [RouteAnalysis](shapes-1.md#routeanalysis) | body |  | The route analysis. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Tags a specified resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws networkmanager tag-resource`
- boto3: `tag_resource` (client `networkmanager`)
- IAM actions: `networkmanager:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | The tags to apply to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes tags from a specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws networkmanager untag-resource`
- boto3: `untag_resource` (client `networkmanager`)
- IAM actions: `networkmanager:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The tag keys to remove from the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAttachmentNatConfiguration`

- Updates the NAT configuration of a core network attachment. You can enable or disable NAT gateway support, specify whether the core network installs system routes for the NAT CIDR blocks, and replace the NAT rules of the attachment. Specify at least one of `NatGatewaySupport`, `NatSystemRouteSupport`, or `NatGatewayRules`.<br>Only the core network owner can update the NAT configuration of an attachment. The attachment must be in the `AVAILABLE`, `PENDING_ATTACHMENT_ACCEPTANCE`, or `PENDING_TAG_ACCEPTANCE` state. Changes are applied asynchronously, and the attachment is in the `UPDATING` state while they are applied. If the attachment is pending acceptance, the NAT configuration is stored and is applied after the attachment is accepted.
- HTTP: `PATCH /attachments/{AttachmentId}/nat-configuration` (success 200)
- CLI: `aws networkmanager update-attachment-nat-configuration`
- boto3: `update_attachment_nat_configuration` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateAttachmentNatConfiguration`

Request (`UpdateAttachmentNatConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment to update the NAT configuration for. |
| `NatGatewaySupport` | [NatGatewaySupportValue](shapes-1.md#natgatewaysupportvalue) | body | no |  | Specifies whether to enable or disable NAT gateway support on the attachment. When you disable NAT gateway support, the attachment keeps its NAT rules but doesn't apply them. To enable NAT gateway support, the attachment must have at least one NAT rule, either specified in this request or already configured on the attachment. If you omit this parameter, NAT gateway support is unchanged. |
| `NatSystemRouteSupport` | boolean | body | no |  | Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of `SYSTEM`. NAT is applied to traffic whether or not this option is enabled. If you omit this parameter, the current value is unchanged. |
| `NatGatewayRules` | list<[NatRuleRequest](shapes-1.md#natrulerequest)> | body | no | length 0..50 | The complete set of NAT rules for the attachment, up to 50 rules. The rules that you specify replace the existing rules of the attachment, matched by rule number. Existing rules that aren't included in the request are deleted. To delete all NAT rules, specify an empty list. You can delete all NAT rules only when NAT gateway support is disabled, or when you disable it in the same request. If you omit this parameter, the existing rules are unchanged. |
| `ClientToken` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The client token associated with the request. |

Response (`UpdateAttachmentNatConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | body | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `NatGatewaySupport` | [NatGatewaySupportState](shapes-1.md#natgatewaysupportstate) | body |  | The state of NAT gateway support on the attachment. The transitional states `ENABLING` and `DISABLING` change to `ENABLED` or `DISABLED` after the update is applied. The state is `PENDING_ATTACHMENT_ACCEPTANCE` when NAT gateway support is enabled on an attachment that is pending acceptance. |
| `NatSystemRouteSupport` | boolean | body |  | Indicates whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. |
| `NatGatewayRules` | list<[NatRule](shapes-1.md#natrule)> | body | length 0..50 | The NAT rules of the attachment, including rules that are being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateConnection`

- Updates the information for an existing connection. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/connections/{ConnectionId}` (success 200)
- CLI: `aws networkmanager update-connection`
- boto3: `update_connection` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateConnection`

Request (`UpdateConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ConnectionId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the connection. |
| `LinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the first device in the connection. |
| `ConnectedLinkId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the link for the second device in the connection. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the connection.<br>Length Constraints: Maximum length of 256 characters. |

Response (`UpdateConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) | body |  | Information about the connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateContextStore`

- Updates the description of a context store. The context store must be in the `AVAILABLE` state.
- HTTP: `PATCH /context-stores/{ContextStoreId}` (success 200)
- CLI: `aws networkmanager update-context-store`
- boto3: `update_context_store` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateContextStore`

Request (`UpdateContextStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContextStoreId` | string | uri | yes | length 0..50; pattern `^context-store-([0-9a-f]{8,17})$` | The ID of the context store. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The new description of the context store.<br>Constraints: Maximum length of 256 characters. Only printable ASCII characters are allowed. |

Response (`UpdateContextStoreResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContextStore` | [ContextStore](shapes-1.md#contextstore) | body |  | Information about the context store. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCoreNetwork`

- Updates the description of a core network.
- HTTP: `PATCH /core-networks/{CoreNetworkId}` (success 200)
- CLI: `aws networkmanager update-core-network`
- boto3: `update_core_network` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateCoreNetwork`

Request (`UpdateCoreNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CoreNetworkId` | string | uri | yes | length 0..50; pattern `^core-network-([0-9a-f]{8,17})$` | The ID of a core network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The description of the update. |

Response (`UpdateCoreNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CoreNetwork` | [CoreNetwork](shapes-1.md#corenetwork) | body |  | Returns information about a core network update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDevice`

- Updates the details for an existing device. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/devices/{DeviceId}` (success 200)
- CLI: `aws networkmanager update-device`
- boto3: `update_device` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateDevice`

Request (`UpdateDeviceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `DeviceId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the device. |
| `AWSLocation` | [AWSLocation](shapes-1.md#awslocation) | body | no |  | The Amazon Web Services location of the device, if applicable. For an on-premises device, you can omit this parameter. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the device.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the device. |
| `Vendor` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The vendor of the device.<br>Constraints: Maximum length of 128 characters. |
| `Model` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The model of the device.<br>Constraints: Maximum length of 128 characters. |
| `SerialNumber` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The serial number of the device.<br>Constraints: Maximum length of 128 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive |  |
| `SiteId` | string | body | no | length 0..50; pattern `^[\s\S]*$` | The ID of the site. |

Response (`UpdateDeviceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Device` | [Device](shapes-2.md#device) | body |  | Information about the device. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDirectConnectGatewayAttachment`

- Updates the edge locations associated with an Amazon Web Services Direct Connect gateway attachment.
- HTTP: `PATCH /direct-connect-gateway-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager update-direct-connect-gateway-attachment`
- boto3: `update_direct_connect_gateway_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateDirectConnectGatewayAttachment`

Request (`UpdateDirectConnectGatewayAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the Direct Connect gateway attachment for the updated edge locations. |
| `EdgeLocations` | list<string> | body | no |  | One or more edge locations to update for the Direct Connect gateway attachment. The updated array of edge locations overwrites the previous array of locations. `EdgeLocations` is only used for Direct Connect gateway attachments. |

Response (`UpdateDirectConnectGatewayAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DirectConnectGatewayAttachment` | [DirectConnectGatewayAttachment](shapes-2.md#directconnectgatewayattachment) | body |  | Returns details of the Direct Connect gateway attachment with the updated edge locations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateGlobalNetwork`

- Updates an existing global network. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}` (success 200)
- CLI: `aws networkmanager update-global-network`
- boto3: `update_global_network` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateGlobalNetwork`

Request (`UpdateGlobalNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of your global network. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the global network.<br>Constraints: Maximum length of 256 characters. |

Response (`UpdateGlobalNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GlobalNetwork` | [GlobalNetwork](shapes-2.md#globalnetwork) | body |  | Information about the global network object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateLink`

- Updates the details for an existing link. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/links/{LinkId}` (success 200)
- CLI: `aws networkmanager update-link`
- boto3: `update_link` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateLink`

Request (`UpdateLinkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `LinkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the link. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of the link.<br>Constraints: Maximum length of 256 characters. |
| `Type` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The type of the link.<br>Constraints: Maximum length of 128 characters. |
| `Bandwidth` | [Bandwidth](shapes-1.md#bandwidth) | body | no |  | The upload and download speed in Mbps. |
| `Provider` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The provider of the link.<br>Constraints: Maximum length of 128 characters. |

Response (`UpdateLinkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Link` | [Link](shapes-2.md#link) | body |  | Information about the link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateNetworkResourceMetadata`

- Updates the resource metadata for the specified global network.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/network-resources/{ResourceArn}/metadata` (success 200)
- CLI: `aws networkmanager update-network-resource-metadata`
- boto3: `update_network_resource_metadata` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateNetworkResourceMetadata`

Request (`UpdateNetworkResourceMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `ResourceArn` | string | uri | yes | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Metadata` | map<string, string> | body | yes |  | The resource metadata. |

Response (`UpdateNetworkResourceMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | length 0..1500; pattern `^[\s\S]*$` | The ARN of the resource. |
| `Metadata` | map<string, string> | body |  | The updated resource metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateNetworkScope`

- Updates the name or the Regions of a network scope. You must specify at least one of `Name` or `NetworkScopeRegions`. The network scope must be in the `AVAILABLE` state. You can't change the access mode of a network scope.<br>A change to the Regions takes effect asynchronously, and the network scope is in the `UPDATING` state until the change is complete. A change to the name only takes effect immediately.
- HTTP: `PATCH /network-scopes/{NetworkScopeId}` (success 200)
- CLI: `aws networkmanager update-network-scope`
- boto3: `update_network_scope` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateNetworkScope`

Request (`UpdateNetworkScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NetworkScopeId` | string | uri | yes | length 1..50; pattern `^[\s\S]*$` | The ID of the network scope to update. |
| `Name` | string | body | no | length 1..128; pattern `^[\s\S]*$` | The new name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . \_ : / + = @ -. If you omit this parameter, the name is unchanged. |
| `NetworkScopeRegions` | list<string> | body | no | length 1..50 | The complete set of AWS Regions for the network scope. The Regions that you specify replace the existing Regions of the network scope. Each Region must be one where AWS Ops Agent for networking is available. If you omit this parameter, the Regions are unchanged. |

Response (`UpdateNetworkScopeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NetworkScope` | [NetworkScope](shapes-2.md#networkscope) | body |  | Information about the network scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateNetworkScope`, lines 22471-22496 of the model file, verbatim): Example – Adding a Region to a network scope

```json
          {
            "title": "Example \u2013 Adding a Region to a network scope",
            "input": {
              "NetworkScopeId": "network-scope-0123456789abcdef0",
              "NetworkScopeRegions": [
                "us-east-1",
                "us-west-2",
                "eu-west-1"
              ]
            },
            "output": {
              "NetworkScope": {
                "NetworkScopeId": "network-scope-0123456789abcdef0",
                "NetworkScopeArn": "arn:aws:networkmanager:us-east-1:111122223333:network-scope/network-scope-0123456789abcdef0",
                "Name": "production-network",
                "AccessMode": "ACCOUNTS",
                "NetworkScopeRegions": [
                  "us-east-1",
                  "us-west-2",
                  "eu-west-1"
                ],
                "State": "UPDATING",
                "CreatedAt": "2026-12-02T17:00:00Z"
              }
            }
          }
```

### `UpdateSite`

- Updates the information for an existing site. To remove information for any of the parameters, specify an empty string.
- HTTP: `PATCH /global-networks/{GlobalNetworkId}/sites/{SiteId}` (success 200)
- CLI: `aws networkmanager update-site`
- boto3: `update_site` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateSite`

Request (`UpdateSiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GlobalNetworkId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of the global network. |
| `SiteId` | string | uri | yes | length 0..50; pattern `^[\s\S]*$` | The ID of your site. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | A description of your site.<br>Constraints: Maximum length of 256 characters. |
| `Location` | [Location](shapes-1.md#location) | body | no | sensitive | The site location:<br>- `Address`: The physical address of the site.<br>- `Latitude`: The latitude of the site.<br>- `Longitude`: The longitude of the site. |

Response (`UpdateSiteResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Site` | [Site](shapes-2.md#site) | body |  | Information about the site. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateSseConnect`

- Updates the description or the Regions of an SSE connect. Specify at least one of `Description` or `SseRegions`. You can't change the SSE provider. The SSE connect must be in the `AVAILABLE` state.<br>You can't remove a Region while a core network is attached to the SSE connect in that Region. Update the core network attachment first.
- HTTP: `PATCH /sse-connects/{SseConnectId}` (success 200)
- CLI: `aws networkmanager update-sse-connect`
- boto3: `update_sse_connect` (client `networkmanager`)
- IAM actions: `networkmanager:ListTagsForResource`, `networkmanager:UpdateSseConnect`

Request (`UpdateSseConnectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SseConnectId` | string | uri | yes | length 1..50; pattern `^sse-connect-[0-9a-f]{8,17}$` | The ID of the SSE connect to update. |
| `SseRegions` | list<string> | body | no | length 2..30 | The complete list of Regions where the SSE connect peers with the SSE provider. This list replaces the current Regions. You must specify at least two Regions, and the SSE provider must be available in each Region. If you omit this parameter, the Regions are unchanged. |
| `Description` | string | body | no | length 0..256; pattern `^[\s\S]*$` | The new description of the SSE connect. If you omit this parameter, the description is unchanged. |
| `DryRun` | boolean | body | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `AccessDeniedException`. |

Response (`UpdateSseConnectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SseConnect` | [SseConnect](shapes-2.md#sseconnect) | body |  | Information about the SSE connect. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DryRunOperation`](shapes-1.md#dryrunoperation), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateSseConnect`, lines 22674-22706 of the model file, verbatim): To update the Regions of an SSE connect

```json
          {
            "title": "To update the Regions of an SSE connect",
            "documentation": "The following example replaces the Regions of an SSE connect with aa-example-1, aa-example-2, and aa-example-3.",
            "input": {
              "SseConnectId": "sse-connect-1234567890abcdef0",
              "SseRegions": [
                "aa-example-1",
                "aa-example-2",
                "aa-example-3"
              ]
            },
            "output": {
              "SseConnect": {
                "SseConnectId": "sse-connect-1234567890abcdef0",
                "SseConnectArn": "arn:aws:networkmanager::111122223333:sse-connect/sse-connect-1234567890abcdef0",
                "Description": "Branch internet egress",
                "SseRegions": [
                  {
                    "RegionName": "aa-example-1"
                  },
                  {
                    "RegionName": "aa-example-2"
                  },
                  {
                    "RegionName": "aa-example-3"
                  }
                ],
                "SseVendor": "PALO_ALTO",
                "State": "UPDATING",
                "PartnerLinkStatus": "LINKED"
              }
            }
          }
```

### `UpdateVpcAttachment`

- Updates a VPC attachment.
- HTTP: `PATCH /vpc-attachments/{AttachmentId}` (success 200)
- CLI: `aws networkmanager update-vpc-attachment`
- boto3: `update_vpc_attachment` (client `networkmanager`)
- IAM actions: `networkmanager:UpdateVpcAttachment`

Request (`UpdateVpcAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AttachmentId` | string | uri | yes | length 0..50; pattern `^attachment-([0-9a-f]{8,17})$` | The ID of the attachment. |
| `AddSubnetArns` | list<string> | body | no |  | Adds a subnet ARN to the VPC attachment. |
| `RemoveSubnetArns` | list<string> | body | no |  | Removes a subnet ARN from the attachment. |
| `Options` | [VpcOptions](shapes-2.md#vpcoptions) | body | no |  | Additional options for updating the VPC attachment. |

Response (`UpdateVpcAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcAttachment` | [VpcAttachment](shapes-2.md#vpcattachment) | body |  | Describes the updated VPC attachment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/networkmanager/service/2019-07-05/networkmanager-2019-07-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/networkmanager/2019-07-05/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/networkmanager/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
