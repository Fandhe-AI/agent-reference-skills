---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json
---

# Amazon Verified Permissions operations (verifiedpermissions) (part 1/2)

## Signature / Usage

Operations of `verifiedpermissions` (sdkId `VerifiedPermissions`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetPolicy`

- Retrieves information about a group (batch) of policies.<br>Note:<br>The `BatchGetPolicy` operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission `verifiedpermissions:GetPolicy` in their IAM policies.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.BatchGetPolicy`
- CLI: `aws verifiedpermissions batch-get-policy`
- boto3: `batch_get_policy` (client `verifiedpermissions`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `verifiedpermissions:GetPolicy`
- Read-only

Request (`BatchGetPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requests` | list<[BatchGetPolicyInputItem](shapes-1.md#batchgetpolicyinputitem)> | yes | length 1..100 | An array of up to 100 policies you want information about. |

Response (`BatchGetPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `results` | list<[BatchGetPolicyOutputItem](shapes-1.md#batchgetpolicyoutputitem)> |  | Information about the policies listed in the request that were successfully returned. These results are returned in the order they were requested. |
| `errors` | list<[BatchGetPolicyErrorItem](shapes-1.md#batchgetpolicyerroritem)> |  | Information about the policies from the request that resulted in an error. These results are returned in the order they were requested. |

Example from the model (`smithy.api#examples` of `BatchGetPolicy`, lines 217-282 of the model file, verbatim): To retrieve details about a policy

```json
          {
            "title": "To retrieve details about a policy",
            "documentation": "The following example retrieves information about the specified policy contained in the specified policy store. In this example, the requested policy is a template-linked policy, so it returns the ID of the policy template, and the specific principal and resource used by this policy.",
            "input": {
              "requests": [
                {
                  "policyId": "PWv5M6d5HePx3gVVLKY1nK",
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC"
                },
                {
                  "policyId": "LzFn6KgLWvv4Mbegus35jn",
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC"
                },
                {
                  "policyId": "77gLjer8H5o3mvrnMGrSL5",
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC"
                }
              ]
            },
            "output": {
              "results": [
                {
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC",
                  "policyId": "PWv5M6d5HePx3gVVLKY1nK",
                  "policyType": "STATIC",
                  "name": "name/example-policy",
                  "definition": {
                    "static": {
                      "description": "Users can manage account resources in any account they own",
                      "statement": "permit (principal, action in PhotoFlash::Action::\"ManageAccount\",resource) when { resource in principal.Account };"
                    }
                  },
                  "createdDate": "2024-10-18T18:53:39.258153Z",
                  "lastUpdatedDate": "2024-10-18T18:53:39.258153Z"
                },
                {
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC",
                  "policyId": "LzFn6KgLWvv4Mbegus35jn",
                  "policyType": "STATIC",
                  "name": "name/example-policy-2",
                  "definition": {
                    "static": {
                      "description": "User alice can't delete any photos.",
                      "statement": "forbid (principal == PhotoFlash::User::\"alice\", action in [PhotoFlash::Action::\"DeletePhoto\"], resource);"
                    }
                  },
                  "createdDate": "2024-10-18T18:57:03.305027Z",
                  "lastUpdatedDate": "2024-10-18T18:57:03.305027Z"
                },
                {
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC",
                  "policyId": "77gLjer8H5o3mvrnMGrSL5",
                  "policyType": "STATIC",
                  "definition": {
                    "static": {
                      "description": "User alice can view and delete photos.",
                      "statement": "permit (principal == PhotoFlash::User::\"alice\", action in [PhotoFlash::Action::\"DeletePhoto\", PhotoFlash::Action::\"ViewPhoto\"], resource);"
                    }
                  },
                  "createdDate": "2024-10-18T18:57:48.005343Z",
                  "lastUpdatedDate": "2024-10-18T18:57:48.005343Z"
                }
              ],
              "errors": []
            }
          },
```

Example from the model (`smithy.api#examples` of `BatchGetPolicy`, lines 283-331 of the model file, verbatim): To retrieve policies by name

```json
          {
            "title": "To retrieve policies by name",
            "documentation": "The following example retrieves information about policies using their names instead of their IDs.",
            "input": {
              "requests": [
                {
                  "policyId": "name/example-policy",
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC"
                },
                {
                  "policyId": "name/example-policy-2",
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC"
                }
              ]
            },
            "output": {
              "results": [
                {
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC",
                  "policyId": "PWv5M6d5HePx3gVVLKY1nK",
                  "policyType": "STATIC",
                  "name": "name/example-policy",
                  "definition": {
                    "static": {
                      "description": "Users can manage account resources in any account they own",
                      "statement": "permit (principal, action in PhotoFlash::Action::\"ManageAccount\",resource) when { resource in principal.Account };"
                    }
                  },
                  "createdDate": "2024-10-18T18:53:39.258153Z",
                  "lastUpdatedDate": "2024-10-18T18:53:39.258153Z"
                },
                {
                  "policyStoreId": "ERZeDpRc34dkYZeb6FZRVC",
                  "policyId": "LzFn6KgLWvv4Mbegus35jn",
                  "policyType": "STATIC",
                  "name": "name/example-policy-2",
                  "definition": {
                    "static": {
                      "description": "User alice can't delete any photos.",
                      "statement": "forbid (principal == PhotoFlash::User::\"alice\", action in [PhotoFlash::Action::\"DeletePhoto\"], resource);"
                    }
                  },
                  "createdDate": "2024-10-18T18:57:03.305027Z",
                  "lastUpdatedDate": "2024-10-18T18:57:03.305027Z"
                }
              ],
              "errors": []
            }
          }
```

### `BatchIsAuthorized`

- Makes a series of decisions about multiple authorization requests for one principal or resource. Each request contains the equivalent content of an `IsAuthorized` request: principal, action, resource, and context. Either the `principal` or the `resource` parameter must be identical across all requests. For example, Verified Permissions won't evaluate a pair of requests where `bob` views `photo1` and `alice` views `photo2`. Authorization of `bob` to view `photo1` and `photo2`, or `bob` and `alice` to view `photo1`, are valid batches.<br>The request is evaluated against all policies in the specified policy store that match the entities that you declare. The result of the decisions is a series of `Allow` or `Deny` responses, along with the IDs of the policies that produced each decision.<br>The `entities` of a `BatchIsAuthorized` API request can contain up to 100 principals and up to 100 resources. The `requests` of a `BatchIsAuthorized` API request can contain up to 30 requests.<br>Note:<br>The `BatchIsAuthorized` operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission `verifiedpermissions:IsAuthorized` in their IAM policies.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.BatchIsAuthorized`
- CLI: `aws verifiedpermissions batch-is-authorized`
- boto3: `batch_is_authorized` (client `verifiedpermissions`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `verifiedpermissions:IsAuthorized`
- Read-only

Request (`BatchIsAuthorizedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store. Policies in this policy store will be used to make the authorization decisions for the input.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `entities` | [EntitiesDefinition](shapes-1.md#entitiesdefinition) | no |  | (Optional) Specifies the list of resources and principals and their associated attributes that Verified Permissions can examine when evaluating the policies. These additional entities and their attributes can be referenced and checked by conditional elements in the policies in the specified policy store.<br>Note:<br>You can include only principal and resource entities in this parameter; you can't include actions. You must specify actions in the schema. |
| `requests` | list<[BatchIsAuthorizedInputItem](shapes-1.md#batchisauthorizedinputitem)> | yes | length 1.. | An array of up to 30 requests that you want Verified Permissions to evaluate. |

Response (`BatchIsAuthorizedOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `results` | list<[BatchIsAuthorizedOutputItem](shapes-1.md#batchisauthorizedoutputitem)> |  | A series of `Allow` or `Deny` decisions for each request, and the policies that produced them. These results are returned in the order they were requested. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchIsAuthorized`, lines 571-725 of the model file, verbatim): Batch - Example 1

```json
          {
            "title": "Batch - Example 1",
            "documentation": "The following example requests two authorization decisions for two principals                     of type Usernamed Alice and Annalisa.",
            "input": {
              "requests": [
                {
                  "principal": {
                    "entityType": "PhotoFlash::User",
                    "entityId": "Alice"
                  },
                  "action": {
                    "actionType": "PhotoFlash::Action",
                    "actionId": "ViewPhoto"
                  },
                  "resource": {
                    "entityType": "PhotoFlash::Photo",
                    "entityId": "VacationPhoto94.jpg"
                  }
                },
                {
                  "principal": {
                    "entityType": "PhotoFlash::User",
                    "entityId": "Annalisa"
                  },
                  "action": {
                    "actionType": "PhotoFlash::Action",
                    "actionId": "DeletePhoto"
                  },
                  "resource": {
                    "entityType": "PhotoFlash::Photo",
                    "entityId": "VacationPhoto94.jpg"
                  }
                }
              ],
              "entities": {
                "entityList": [
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::User",
                      "entityId": "Alice"
                    },
                    "attributes": {
                      "Account": {
                        "entityIdentifier": {
                          "entityType": "PhotoFlash::Account",
                          "entityId": "1234"
                        }
                      },
                      "Email": {
                        "string": ""
                      }
                    },
                    "parents": []
                  },
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::User",
                      "entityId": "Annalisa"
                    },
                    "attributes": {
                      "Account": {
                        "entityIdentifier": {
                          "entityType": "PhotoFlash::Account",
                          "entityId": "5678"
                        }
                      },
                      "Email": {
                        "string": ""
                      }
                    },
                    "parents": []
                  },
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    },
                    "attributes": {
                      "IsPrivate": {
                        "boolean": false
                      },
                      "Name": {
                        "string": ""
                      }
                    },
                    "parents": [
                      {
                        "entityType": "PhotoFlash::Account",
                        "entityId": "1234"
                      }
                    ]
                  },
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::Account",
                      "entityId": "1234"
                    },
                    "attributes": {
                      "Name": {
                        "string": ""
                      }
                    },
                    "parents": []
                  }
                ]
              },
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "results": [
                {
                  "request": {
                    "principal": {
                      "entityType": "PhotoFlash::User",
                      "entityId": "alice"
                    },
                    "action": {
                      "actionType": "PhotoFlash::Action",
                      "actionId": "ViewPhoto"
                    },
                    "resource": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    }
                  },
                  "decision": "ALLOW",
                  "determiningPolicies": [
                    {
                      "policyId": "9wYxMpljbbZQb5fcZHyJhY"
                    }
                  ],
                  "errors": []
                },
                {
                  "request": {
                    "principal": {
                      "entityType": "PhotoFlash::User",
                      "entityId": "annalisa"
                    },
                    "action": {
                      "actionType": "PhotoFlash::Action",
                      "actionId": "DeletePhoto"
                    },
                    "resource": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    }
                  },
                  "decision": "DENY",
                  "determiningPolicies": [],
                  "errors": []
                }
              ]
            }
          }
```

### `BatchIsAuthorizedWithToken`

- Makes a series of decisions about multiple authorization requests for one token. The principal in this request comes from an external identity source in the form of an identity or access token, formatted as a [JSON web token (JWT)](https://wikipedia.org/wiki/JSON_Web_Token). The information in the parameters can also define additional context that Verified Permissions can include in the evaluations.<br>The request is evaluated against all policies in the specified policy store that match the entities that you provide in the entities declaration and in the token. The result of the decisions is a series of `Allow` or `Deny` responses, along with the IDs of the policies that produced each decision.<br>The `entities` of a `BatchIsAuthorizedWithToken` API request can contain up to 100 resources and up to 99 user groups. The `requests` of a `BatchIsAuthorizedWithToken` API request can contain up to 30 requests.<br>Note:<br>The `BatchIsAuthorizedWithToken` operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission `verifiedpermissions:IsAuthorizedWithToken` in their IAM policies.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.BatchIsAuthorizedWithToken`
- CLI: `aws verifiedpermissions batch-is-authorized-with-token`
- boto3: `batch_is_authorized_with_token` (client `verifiedpermissions`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `verifiedpermissions:IsAuthorizedWithToken`
- Read-only

Request (`BatchIsAuthorizedWithTokenInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store. Policies in this policy store will be used to make an authorization decision for the input.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `identityToken` | string | no | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | Specifies an identity (ID) token for the principal that you want to authorize in each request. This token is provided to you by the identity provider (IdP) associated with the specified identity source. You must specify either an `accessToken`, an `identityToken`, or both.<br>Must be an ID token. Verified Permissions returns an error if the `token_use` claim in the submitted token isn't `id`. |
| `accessToken` | string | no | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | Specifies an access token for the principal that you want to authorize in each request. This token is provided to you by the identity provider (IdP) associated with the specified identity source. You must specify either an `accessToken`, an `identityToken`, or both.<br>Must be an access token. Verified Permissions returns an error if the `token_use` claim in the submitted token isn't `access`. |
| `entities` | [EntitiesDefinition](shapes-1.md#entitiesdefinition) | no |  | (Optional) Specifies the list of resources and their associated attributes that Verified Permissions can examine when evaluating the policies. These additional entities and their attributes can be referenced and checked by conditional elements in the policies in the specified policy store.<br>Important:<br>You can't include principals in this parameter, only resource and action entities. This parameter can't include any entities of a type that matches the user or group entity types that you defined in your identity source.<br>- The `BatchIsAuthorizedWithToken` operation takes principal attributes from only the `identityToken` or `accessToken` passed to the operation.<br>- For action entities, you can include only their `Identifier` and `EntityType`. |
| `requests` | list<[BatchIsAuthorizedWithTokenInputItem](shapes-1.md#batchisauthorizedwithtokeninputitem)> | yes | length 1.. | An array of up to 30 requests that you want Verified Permissions to evaluate. |

Response (`BatchIsAuthorizedWithTokenOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The identifier of the principal in the ID or access token. |
| `results` | list<[BatchIsAuthorizedWithTokenOutputItem](shapes-1.md#batchisauthorizedwithtokenoutputitem)> |  | A series of `Allow` or `Deny` decisions for each request, and the policies that produced them. These results are returned in the order they were requested. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchIsAuthorizedWithToken`, lines 884-1012 of the model file, verbatim): Batch - Example 1

```json
          {
            "title": "Batch - Example 1",
            "documentation": "The following example requests three authorization decisions for two resources                     and two actions in different photo albums.",
            "input": {
              "identityToken": "eyJra12345EXAMPLE",
              "requests": [
                {
                  "action": {
                    "actionType": "PhotoFlash::Action",
                    "actionId": "ViewPhoto"
                  },
                  "resource": {
                    "entityType": "PhotoFlash::Photo",
                    "entityId": "VacationPhoto94.jpg"
                  }
                },
                {
                  "action": {
                    "actionType": "PhotoFlash::Action",
                    "actionId": "SharePhoto"
                  },
                  "resource": {
                    "entityType": "PhotoFlash::Photo",
                    "entityId": "VacationPhoto94.jpg"
                  }
                },
                {
                  "action": {
                    "actionType": "PhotoFlash::Action",
                    "actionId": "ViewPhoto"
                  },
                  "resource": {
                    "entityType": "PhotoFlash::Photo",
                    "entityId": "OfficePhoto94.jpg"
                  }
                }
              ],
              "entities": {
                "entityList": [
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    },
                    "parents": [
                      {
                        "entityType": "PhotoFlash::Album",
                        "entityId": "MyExampleAlbum1"
                      }
                    ]
                  },
                  {
                    "identifier": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "OfficePhoto94.jpg"
                    },
                    "parents": [
                      {
                        "entityType": "PhotoFlash::Album",
                        "entityId": "MyExampleAlbum2"
                      }
                    ]
                  }
                ]
              },
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "principal": {
                "entityType": "PhotoFlash::User",
                "entityId": "us-east-1_EXAMPLE|a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
              },
              "results": [
                {
                  "request": {
                    "action": {
                      "actionType": "PhotoFlash::Action",
                      "actionId": "ViewPhoto"
                    },
                    "resource": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    }
                  },
                  "decision": "ALLOW",
                  "determiningPolicies": [
                    {
                      "policyId": "9wYixMplbbZQb5fcZHyJhY"
                    }
                  ],
                  "errors": []
                },
                {
                  "request": {
                    "action": {
                      "actionType": "PhotoFlash::Action",
                      "actionId": "SharePhoto"
                    },
                    "resource": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "VacationPhoto94.jpg"
                    }
                  },
                  "decision": "ALLOW",
                  "determiningPolicies": [
                    {
                      "policyId": "9wYixMplbbZQb5fcZHyJhY"
                    }
                  ],
                  "errors": []
                },
                {
                  "request": {
                    "action": {
                      "actionType": "PhotoFlash::Action",
                      "actionId": "ViewPhoto"
                    },
                    "resource": {
                      "entityType": "PhotoFlash::Photo",
                      "entityId": "OfficePhoto94.jpg"
                    }
                  },
                  "decision": "DENY",
                  "determiningPolicies": [],
                  "errors": []
                }
              ]
            }
          }
```

### `CreateIdentitySource`

- Adds an identity source to a policy store–an Amazon Cognito user pool or OpenID Connect (OIDC) identity provider (IdP).<br>After you create an identity source, you can use the identities provided by the IdP as proxies for the principal in authorization queries that use the [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) or [BatchIsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorizedWithToken.html) API operations. These identities take the form of tokens that contain claims about the user, such as IDs, attributes and group memberships. Identity sources provide identity (ID) tokens and access tokens. Verified Permissions derives information about your user and session from token claims. Access tokens provide action `context` to your policies, and ID tokens provide principal `Attributes`.<br>Important:<br>Tokens from an identity source user continue to be usable until they expire. Token revocation and resource deletion have no effect on the validity of a token in your policy store<br>Note:<br>To reference a user from this identity source in your Cedar policies, refer to the following syntax examples.<br>- Amazon Cognito user pool: `Namespace::[Entity type]::[User pool ID]|[user principal attribute]`, for example `MyCorp::User::us-east-1_EXAMPLE|a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`.<br>- OpenID Connect (OIDC) provider: `Namespace::[Entity type]::[entityIdPrefix]|[user principal attribute]`, for example `MyCorp::User::MyOIDCProvider|a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.CreateIdentitySource`
- CLI: `aws verifiedpermissions create-identity-source`
- boto3: `create_identity_source` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:CreateIdentitySource`
- Idempotent

Request (`CreateIdentitySourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]*$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `ConflictException` error.<br>Verified Permissions recognizes a `ClientToken` for eight hours. After eight hours, the next request with the same parameters performs the operation again regardless of the value of `ClientToken`. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store in which you want to store this identity source. Only policies and requests made using this policy store can reference identities from the identity provider configured in the new identity source.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `configuration` | [Configuration](shapes-1.md#configuration) | yes |  | Specifies the details required to communicate with the identity provider (IdP) associated with this identity source. |
| `principalEntityType` | string | no | length 1..200; pattern `^.*$`; sensitive | Specifies the namespace and data type of the principals generated for identities authenticated by the new identity source. |

Response (`CreateIdentitySourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createdDate` | timestamp |  | The date and time the identity source was originally created. |
| `identitySourceId` | string | length 1..200; pattern `^[a-zA-Z0-9-]*$` | The unique ID of the new identity source. |
| `lastUpdatedDate` | timestamp |  | The date and time the identity source was most recently updated. |
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the identity source. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreatePolicy`

- Creates a Cedar policy and saves it in the specified policy store. You can create either a static policy or a policy linked to a policy template.<br>- To create a static policy, provide the Cedar policy text in the `StaticPolicy` section of the `PolicyDefinition`.<br>- To create a policy that is dynamically linked to a policy template, specify the policy template ID and the principal and resource to associate with this policy in the `templateLinked` section of the `PolicyDefinition`. If the policy template is ever updated, any policies linked to the policy template automatically use the updated template.<br>Note:<br>Creating a policy causes it to be validated against the schema in the policy store. If the policy doesn't pass validation, the operation fails and the policy isn't stored.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.CreatePolicy`
- CLI: `aws verifiedpermissions create-policy`
- boto3: `create_policy` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:CreatePolicy`
- Idempotent

Request (`CreatePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]*$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `ConflictException` error.<br>Verified Permissions recognizes a `ClientToken` for eight hours. After eight hours, the next request with the same parameters performs the operation again regardless of the value of `ClientToken`. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the `PolicyStoreId` of the policy store you want to store the policy in.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `definition` | [PolicyDefinition](shapes-1.md#policydefinition) | yes |  | A structure that specifies the policy type and content to use for the new policy. You must include either a static or a templateLinked element. The policy content must be written in the Cedar policy language. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies a name for the policy that is unique among all policies within the policy store. You can use the name in place of the policy ID in API operations that reference the policy. The name must be prefixed with `name/`.<br>If you specify a name that is already associated with another policy in the policy store, you receive a `ConflictException` error. |

Response (`CreatePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the new policy. |
| `policyId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique ID of the new policy. |
| `policyType` | [PolicyType](shapes-1.md#policytype) |  | The policy type of the new policy. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The principal specified in the new policy's scope. This response element isn't present when `principal` isn't specified in the policy content. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The resource specified in the new policy's scope. This response element isn't present when the `resource` isn't specified in the policy content. |
| `actions` | list<[ActionIdentifier](shapes-1.md#actionidentifier)> |  | The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`. |
| `createdDate` | timestamp |  | The date and time the policy was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time the policy was last updated. |
| `effect` | [PolicyEffect](shapes-1.md#policyeffect) |  | The effect of the decision that a policy returns to an authorization request. For example, `"effect": "Permit"`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreatePolicyStore`

- Creates a policy store. A policy store is a container for policy resources.<br>Note:<br>As of May 2026, Verified Permissions has aligned with Cedar and now supports multiple namespaces.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.CreatePolicyStore`
- CLI: `aws verifiedpermissions create-policy-store`
- boto3: `create_policy_store` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:CreatePolicyStore`
- Idempotent

Request (`CreatePolicyStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]*$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `ConflictException` error.<br>Verified Permissions recognizes a `ClientToken` for eight hours. After eight hours, the next request with the same parameters performs the operation again regardless of the value of `ClientToken`. |
| `validationSettings` | [ValidationSettings](shapes-1.md#validationsettings) | yes |  | Specifies the validation setting for this policy store.<br>Currently, the only valid and required value is `Mode`.<br>Important:<br>We recommend that you turn on `STRICT` mode only after you define a schema. If a schema doesn't exist, then `STRICT` mode causes any policy to fail validation, and Verified Permissions rejects the policy. You can turn off validation by using the [UpdatePolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyStore). Then, when you have a schema defined, use [UpdatePolicyStore](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyStore) again to turn validation back on. |
| `description` | string | no | length 0..150; sensitive | Descriptive text that you can provide to help with identification of the current policy store. |
| `deletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | Specifies whether the policy store can be deleted. If enabled, the policy store can't be deleted.<br>The default state is `DISABLED`. |
| `encryptionSettings` | [EncryptionSettings](shapes-1.md#encryptionsettings) | no |  | Specifies the encryption settings used to encrypt the policy store and their child resources. Allows for the ability to use a customer owned KMS key for encryption of data.<br>This is an optional field to be used when providing a customer-managed KMS key for encryption. |
| `tags` | map<string, string> | no | length ..200 | The list of key-value pairs to associate with the policy store. |

Response (`CreatePolicyStoreOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique ID of the new policy store. |
| `arn` | string | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the new policy store. |
| `createdDate` | timestamp |  | The date and time the policy store was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time the policy store was last updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreatePolicyStoreAlias`

- Creates a policy store alias for the specified policy store. A policy store alias is an alternative identifier that you can use to reference a policy store in API operations.<br>This operation is idempotent. If multiple CreatePolicyStoreAlias requests are made where the `aliasName` and `policyStoreId` fields are the same between the requests, subsequent requests will be ignored. For each duplicate CreatePolicyStoreAlias request, a Success response will be returned and a new policy store alias will not be created.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.CreatePolicyStoreAlias`
- CLI: `aws verifiedpermissions create-policy-store-alias`
- boto3: `create_policy_store_alias` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:CreatePolicyStoreAlias`
- Idempotent

Request (`CreatePolicyStoreAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasName` | string | yes | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the name of the policy store alias to create. The name must be unique within your Amazon Web Services account and Amazon Web Services Region.<br>Note:<br>The alias name must always be prefixed with `policy-store-alias/`. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store to associate with the alias.<br>Note:<br>The associated policy store must be specified using its ID. The alias name cannot be used. |

Response (`CreatePolicyStoreAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `aliasName` | string | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy store alias. |
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store associated with the alias. |
| `aliasArn` | string | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the policy store alias. |
| `createdAt` | timestamp |  | The date and time the policy store alias was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreatePolicyStoreAlias`, lines 1973-1986 of the model file, verbatim): CreatePolicyStoreAlias

```json
          {
            "title": "CreatePolicyStoreAlias",
            "documentation": "The following example creates a new policy store alias.",
            "input": {
              "aliasName": "policy-store-alias/example-policy-store",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "aliasName": "policy-store-alias/example-policy-store",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store",
              "createdAt": "2024-01-15T12:30:00.52Z"
            }
          }
```

### `CreatePolicyTemplate`

- Creates a policy template. A template can use placeholders for the principal and resource. A template must be instantiated into a policy by associating it with specific principals and resources to use for the placeholders. That instantiated policy can then be considered in authorization decisions. The instantiated policy works identically to any other policy, except that it is dynamically linked to the template. If the template changes, then any policies that are linked to that template are immediately updated as well.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.CreatePolicyTemplate`
- CLI: `aws verifiedpermissions create-policy-template`
- boto3: `create_policy_template` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:CreatePolicyTemplate`
- Idempotent

Request (`CreatePolicyTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]*$` | Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a [UUID type of value.](https://wikipedia.org/wiki/Universally_unique_identifier).<br>If you don't provide this value, then Amazon Web Services generates a random one for you.<br>If you retry the operation with the same `ClientToken`, but with different parameters, the retry fails with an `ConflictException` error.<br>Verified Permissions recognizes a `ClientToken` for eight hours. After eight hours, the next request with the same parameters performs the operation again regardless of the value of `ClientToken`. |
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store in which to create the policy template.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `description` | string | no | length 0..150; sensitive | Specifies a description for the policy template. |
| `statement` | string | yes | length 1..; sensitive | Specifies the content that you want to use for the new policy template, written in the Cedar policy language. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies a name for the policy template that is unique among all policy templates within the policy store. You can use the name in place of the policy template ID in API operations that reference the policy template. The name must be prefixed with `name/`.<br>If you specify a name that is already associated with another policy template in the policy store, you receive a `ConflictException` error. |

Response (`CreatePolicyTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the policy template. |
| `policyTemplateId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique ID of the new policy template. |
| `createdDate` | timestamp |  | The date and time the policy template was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time the policy template was most recently updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `DeleteIdentitySource`

- Deletes an identity source that references an identity provider (IdP) such as Amazon Cognito. After you delete the identity source, you can no longer use tokens for identities from that identity source to represent principals in authorization queries made using [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html). operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.DeleteIdentitySource`
- CLI: `aws verifiedpermissions delete-identity-source`
- boto3: `delete_identity_source` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:DeleteIdentitySource`
- Idempotent

Request (`DeleteIdentitySourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the identity source that you want to delete.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `identitySourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-]*$` | Specifies the ID of the identity source that you want to delete. |

Response (`DeleteIdentitySourceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteIdentitySource`, lines 2326-2334 of the model file, verbatim): To delete an identity source

```json
          {
            "title": "To delete an identity source",
            "documentation": "The following example request deletes the specified identity source.",
            "input": {
              "identitySourceId": "ISEXAMPLEabcdefg111111",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {}
          }
```

### `DeletePolicy`

- Deletes the specified policy from the policy store.<br>This operation is idempotent; if you specify a policy that doesn't exist, the request response returns a successful `HTTP 200` status code.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.DeletePolicy`
- CLI: `aws verifiedpermissions delete-policy`
- boto3: `delete_policy` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:DeletePolicy`
- Idempotent

Request (`DeletePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy that you want to delete.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy that you want to delete.<br>You can use the policy name in place of the policy ID. When using a name, prefix it with `name/`. For example:<br>- ID: `SPEXAMPLEabcdefg111111`<br>- Name: `name/example-policy` |

Response (`DeletePolicyOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeletePolicy`, lines 2390-2398 of the model file, verbatim): To delete a policy

```json
          {
            "title": "To delete a policy",
            "documentation": "The following example deletes the specified policy from its policy store.",
            "input": {
              "policyId": "9wYxMpljbbZQb5fcZHyJhY",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {}
          }
```

### `DeletePolicyStore`

- Deletes the specified policy store.<br>This operation is idempotent. If you specify a policy store that does not exist, the request response will still return a successful HTTP 200 status code.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.DeletePolicyStore`
- CLI: `aws verifiedpermissions delete-policy-store`
- boto3: `delete_policy_store` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:DeletePolicyStore`
- Idempotent

Request (`DeletePolicyStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that you want to delete.<br>Note:<br>To specify a policy store, the alias name cannot be used. Only the ID can be used. |

Response (`DeletePolicyStoreOutput`):

(no members)

Errors: [`InvalidStateException`](shapes-1.md#invalidstateexception)

Example from the model (`smithy.api#examples` of `DeletePolicyStore`, lines 2451-2458 of the model file, verbatim): To delete a policy store

```json
          {
            "title": "To delete a policy store",
            "documentation": "The following example deletes the specified policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {}
          }
```

### `DeletePolicyStoreAlias`

- Deletes the specified policy store alias.<br>This operation is idempotent. If you specify a policy store alias that does not exist, the request response will still return a successful HTTP 200 status code.<br>By default, when a policy store alias is deleted, it enters the `PendingDeletion` state. When a policy store alias is in the `PendingDeletion` state, new policy store aliases cannot be created with the same name. If the policy store alias is used in an API that has a `policyStoreId` field, the operation will fail with a `ResourceNotFound` exception.<br>To immediately delete a policy store alias and bypass the `PendingDeletion` state, set the `deletionMode` parameter to `HardDelete`.<br>Important:<br>Verified Permissions is eventually consistent. If you hard delete a policy store alias and then immediately recreate it to be associated with a different policy store, requests that reference this alias may continue to be evaluated against the previously associated policy store for a short period of time.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.DeletePolicyStoreAlias`
- CLI: `aws verifiedpermissions delete-policy-store-alias`
- boto3: `delete_policy_store_alias` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:DeletePolicyStoreAlias`
- Idempotent

Request (`DeletePolicyStoreAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasName` | string | yes | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the name of the policy store alias that you want to delete.<br>Note:<br>The alias name must always be prefixed with `policy-store-alias/`. |
| `deletionMode` | [DeletionMode](shapes-1.md#deletionmode) | no |  | Specifies the deletion mode for the policy store alias. The valid values are:<br>- SoftDelete – The policy store alias enters the `PendingDeletion` state. This is the default behavior when no `deletionMode` is specified.<br>- HardDelete – The policy store alias is immediately deleted, bypassing the `PendingDeletion` state. |

Response (`DeletePolicyStoreAliasOutput`):

(no members)

Errors: [`InvalidStateException`](shapes-1.md#invalidstateexception)

Example from the model (`smithy.api#examples` of `DeletePolicyStoreAlias`, lines 2482-2489 of the model file, verbatim): Soft delete a policy store alias

```json
          {
            "title": "Soft delete a policy store alias",
            "documentation": "The following example soft deletes the policy store alias with name example-policy-store. The alias enters the PendingDeletion state.",
            "input": {
              "aliasName": "policy-store-alias/example-policy-store"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeletePolicyStoreAlias`, lines 2490-2498 of the model file, verbatim): Hard delete a policy store alias

```json
          {
            "title": "Hard delete a policy store alias",
            "documentation": "The following example hard deletes the policy store alias with name example-policy-store. The alias is immediately deleted, bypassing the PendingDeletion state.",
            "input": {
              "aliasName": "policy-store-alias/example-policy-store",
              "deletionMode": "HardDelete"
            },
            "output": {}
          }
```

### `DeletePolicyTemplate`

- Deletes the specified policy template from the policy store.<br>Important:<br>This operation also deletes any policies that were created from the specified policy template. Those policies are immediately removed from all future API responses, and are asynchronously deleted from the policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.DeletePolicyTemplate`
- CLI: `aws verifiedpermissions delete-policy-template`
- boto3: `delete_policy_template` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:DeletePolicyTemplate`
- Idempotent

Request (`DeletePolicyTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy template that you want to delete.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy template that you want to delete.<br>You can use the policy template name in place of the policy template ID. When using a name, prefix it with `name/`. For example:<br>- ID: `PTEXAMPLEabcdefg111111`<br>- Name: `name/example-policy-template` |

Response (`DeletePolicyTemplateOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeletePolicyTemplate`, lines 2578-2586 of the model file, verbatim): To delete a policy template

```json
          {
            "title": "To delete a policy template",
            "documentation": "The following example deletes a policy template. Before you can perform this operation, you must first delete any template-linked policies that were instantiated from this policy template. To delete them, use DeletePolicy.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111"
            },
            "output": {}
          }
```

### `GetIdentitySource`

- Retrieves the details about the specified identity source.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetIdentitySource`
- CLI: `aws verifiedpermissions get-identity-source`
- boto3: `get_identity_source` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetIdentitySource`
- Read-only

Request (`GetIdentitySourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the identity source you want information about.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `identitySourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-]*$` | Specifies the ID of the identity source you want information about. |

Response (`GetIdentitySourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createdDate` | timestamp |  | The date and time that the identity source was originally created. |
| `details` | [IdentitySourceDetails](shapes-1.md#identitysourcedetails) | deprecated: This attribute has been replaced by configuration.cognitoUserPoolConfiguration | A structure that describes the configuration of the identity source. |
| `identitySourceId` | string | length 1..200; pattern `^[a-zA-Z0-9-]*$` | The ID of the identity source. |
| `lastUpdatedDate` | timestamp |  | The date and time that the identity source was most recently updated. |
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the identity source. |
| `principalEntityType` | string | length 1..200; pattern `^.*$`; sensitive | The data type of principals generated for identities authenticated by this identity source. |
| `configuration` | [ConfigurationDetail](shapes-1.md#configurationdetail) |  | Contains configuration information about an identity source. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetIdentitySource`, lines 2968-2990 of the model file, verbatim): To retrieve details about an identity source

```json
          {
            "title": "To retrieve details about an identity source",
            "documentation": "The following example retrieves the details for the specified identity source.",
            "input": {
              "identitySourceId": "ISEXAMPLEabcdefg111111",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "createdDate": "2024-08-12T18:20:50.99Z",
              "details": {
                "clientIds": [
                  "a1b2c3d4e5f6g7h8i9j0kalbmc"
                ],
                "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5",
                "discoveryUrl": "https://cognito-idp.us-east-1.amazonaws.com/us-east-1_1a2b3c4d5",
                "openIdIssuer": "COGNITO"
              },
              "identitySourceId": "ISEXAMPLEabcdefg111111",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "principalEntityType": "AWS::Cognito"
            }
          }
```

### `GetPolicy`

- Retrieves information about the specified policy.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetPolicy`
- CLI: `aws verifiedpermissions get-policy`
- boto3: `get_policy` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetPolicy`
- Read-only

Request (`GetPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy that you want information about.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy you want information about.<br>You can use the policy name in place of the policy ID. When using a name, prefix it with `name/`. For example:<br>- ID: `SPEXAMPLEabcdefg111111`<br>- Name: `name/example-policy` |

Response (`GetPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the policy that you want information about. |
| `policyId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique ID of the policy that you want information about. |
| `policyType` | [PolicyType](shapes-1.md#policytype) |  | The type of the policy. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The principal specified in the policy's scope. This element isn't included in the response when `Principal` isn't present in the policy content. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The resource specified in the policy's scope. This element isn't included in the response when `Resource` isn't present in the policy content. |
| `actions` | list<[ActionIdentifier](shapes-1.md#actionidentifier)> |  | The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`. |
| `definition` | [PolicyDefinitionDetail](shapes-1.md#policydefinitiondetail) |  | The definition of the requested policy. |
| `createdDate` | timestamp |  | The date and time that the policy was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy was last updated. |
| `effect` | [PolicyEffect](shapes-1.md#policyeffect) |  | The effect of the decision that a policy returns to an authorization request. For example, `"effect": "Permit"`. |
| `name` | string | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy, if one was assigned when the policy was created or last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetPolicy`, lines 3104-3128 of the model file, verbatim): To retrieve details about a policy

```json
          {
            "title": "To retrieve details about a policy",
            "documentation": "The following example retrieves information about the specified policy contained in the specified policy store. In this example, the requested policy is a template-linked policy, so it returns the ID of the policy template, and the specific principal and resource used by this policy.",
            "input": {
              "policyId": "9wYixMplbbZQb5fcZHyJhY",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyId": "9wYxMpljbbZQb5fcZHyJhY",
              "policyType": "STATIC",
              "resource": {
                "entityId": "publicFolder",
                "entityType": "Album"
              },
              "definition": {
                "static": {
                  "description": "Grant everyone of janeFriends UserGroup access to the vacationFolder Album",
                  "statement": "permit(principal, action, resource in Album::\"publicFolder\");"
                }
              },
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetPolicy`, lines 3129-3154 of the model file, verbatim): To retrieve a policy by name

```json
          {
            "title": "To retrieve a policy by name",
            "documentation": "The following example retrieves information about a policy using its name instead of its ID.",
            "input": {
              "policyId": "name/example-policy",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyId": "9wYxMpljbbZQb5fcZHyJhY",
              "policyType": "STATIC",
              "name": "name/example-policy",
              "resource": {
                "entityId": "publicFolder",
                "entityType": "Album"
              },
              "definition": {
                "static": {
                  "description": "Grant everyone of janeFriends UserGroup access to the vacationFolder Album",
                  "statement": "permit(principal, action, resource in Album::\"publicFolder\");"
                }
              },
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z"
            }
          }
```

### `GetPolicyStore`

- Retrieves details about a policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetPolicyStore`
- CLI: `aws verifiedpermissions get-policy-store`
- boto3: `get_policy_store` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetPolicyStore`
- Read-only

Request (`GetPolicyStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the policy store that you want information about.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `tags` | boolean | no | model default `false` | Specifies whether to return the tags that are attached to the policy store. If this parameter is included in the API call, the tags are returned, otherwise they are not returned.<br>Note:<br>If this parameter is included in the API call but there are no tags attached to the policy store, the `tags` response parameter is omitted from the response. |

Response (`GetPolicyStoreOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store; |
| `arn` | string | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the policy store. |
| `validationSettings` | [ValidationSettings](shapes-1.md#validationsettings) |  | The current validation settings for the policy store. |
| `createdDate` | timestamp |  | The date and time that the policy store was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy store was last updated. |
| `description` | string | length 0..150; sensitive | Descriptive text that you can provide to help with identification of the current policy store. |
| `deletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) |  | Specifies whether the policy store can be deleted. If enabled, the policy store can't be deleted.<br>The default state is `DISABLED`. |
| `encryptionState` | [EncryptionState](shapes-1.md#encryptionstate) |  | A structure that contains the encryption configuration for the policy store. |
| `cedarVersion` | [CedarVersion](shapes-1.md#cedarversion) |  | The version of the Cedar language used with policies, policy templates, and schemas in this policy store. For more information, see [Amazon Verified Permissions upgrade to Cedar v4 FAQ](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/cedar4-faq.html). |
| `tags` | map<string, string> | length ..200 | The list of tags associated with the policy store. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetPolicyStore`, lines 3290-3308 of the model file, verbatim): GetPolicyStore

```json
          {
            "title": "GetPolicyStore",
            "documentation": "The following example retrieves details about the specified policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
              "validationSettings": {
                "mode": "STRICT"
              },
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
              "encryptionState": {
                "default": {}
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetPolicyStore`, lines 3309-3332 of the model file, verbatim): GetPolicyStore that is encrypted

```json
          {
            "title": "GetPolicyStore that is encrypted",
            "documentation": "The following example retrieves details about the specified encrypted policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
              "validationSettings": {
                "mode": "STRICT"
              },
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
              "encryptionState": {
                "kmsEncryptionState": {
                  "key": "arn:aws:kms:us-east-1:123456789012:key/abcdefgh-ijkl-mnop-qrst-uvwxyz123456",
                  "encryptionContext": {
                    "policy_store_owner": "Tim"
                  }
                }
              }
            }
          }
```

### `GetPolicyStoreAlias`

- Retrieves details about the specified policy store alias.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetPolicyStoreAlias`
- CLI: `aws verifiedpermissions get-policy-store-alias`
- boto3: `get_policy_store_alias` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetPolicyStoreAlias`
- Read-only

Request (`GetPolicyStoreAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aliasName` | string | yes | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the name of the policy store alias that you want information about.<br>Note:<br>The alias name must always be prefixed with `policy-store-alias/`. |

Response (`GetPolicyStoreAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `aliasName` | string | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy store alias. |
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store associated with the alias. |
| `aliasArn` | string | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The Amazon Resource Name (ARN) of the policy store alias. |
| `createdAt` | timestamp |  | The date and time the policy store alias was created. |
| `state` | [AliasState](shapes-1.md#aliasstate) |  | The state of the policy store alias. Policy Store Aliases in the Active state can be used normally. When a policy store alias is deleted, it enters the PendingDeletion state. Policy Store Aliases in the PendingDeletion cannot be used, and creating a policy store alias with the same alias name will fail. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetPolicyStoreAlias`, lines 3356-3369 of the model file, verbatim): GetPolicyStoreAlias

```json
          {
            "title": "GetPolicyStoreAlias",
            "documentation": "The following example retrieves details about the policy store alias with name example-policy-store.",
            "input": {
              "aliasName": "policy-store-alias/example-policy-store"
            },
            "output": {
              "aliasName": "policy-store-alias/example-policy-store",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store",
              "createdAt": "2024-01-15T12:30:00.52Z",
              "state": "Active"
            }
          }
```

### `GetPolicyTemplate`

- Retrieve the details for the specified policy template in the specified policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetPolicyTemplate`
- CLI: `aws verifiedpermissions get-policy-template`
- boto3: `get_policy_template` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetPolicyTemplate`
- Read-only

Request (`GetPolicyTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy template that you want information about.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy template that you want information about.<br>You can use the policy template name in place of the policy template ID. When using a name, prefix it with `name/`. For example:<br>- ID: `PTEXAMPLEabcdefg111111`<br>- Name: `name/example-policy-template` |

Response (`GetPolicyTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the policy template. |
| `policyTemplateId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy template. |
| `description` | string | length 0..150; sensitive | The description of the policy template. |
| `statement` | string | length 1..; sensitive | The content of the body of the policy template written in the Cedar policy language. |
| `createdDate` | timestamp |  | The date and time that the policy template was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy template was most recently updated. |
| `name` | string | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | The name of the policy template, if one was assigned when the policy template was created or last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetPolicyTemplate`, lines 3551-3566 of the model file): GetPolicyTemplate

Adapted (not in the official docs): in the `GetPolicyTemplate` example "GetPolicyTemplate", the output `statement` has no operator between `principal` and the `?principal` slot (`principal ?principal`), which is not valid Cedar; it is changed to `principal == ?principal` (see Notes).

```json
          {
            "title": "GetPolicyTemplate",
            "documentation": "The following example displays the details of the specified policy template.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111",
              "description": "Template for research dept",
              "statement": "permit(\n  principal == ?principal,\n  action == Action::\"view\",\n  resource in ?resource\n) when {\n  principal has department && principal.department == \"research\" \n};",
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetPolicyTemplate`, lines 3567-3583 of the model file): To retrieve a policy template by name

Adapted (not in the official docs): in the `GetPolicyTemplate` example "To retrieve a policy template by name", the output `statement` has no operator between `principal` and the `?principal` slot (`principal ?principal`), which is not valid Cedar; it is changed to `principal == ?principal` (see Notes).

```json
          {
            "title": "To retrieve a policy template by name",
            "documentation": "The following example retrieves the details of a policy template using its name instead of its ID.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "name/example-policy-template"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111",
              "name": "name/example-policy-template",
              "description": "Template for research dept",
              "statement": "permit(\n  principal == ?principal,\n  action == Action::\"view\",\n  resource in ?resource\n) when {\n  principal has department && principal.department == \"research\" \n};",
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z"
            }
          }
```

### `GetSchema`

- Retrieve the details for the specified schema in the specified policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.GetSchema`
- CLI: `aws verifiedpermissions get-schema`
- boto3: `get_schema` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:GetSchema`
- Read-only

Request (`GetSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the schema.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |

Response (`GetSchemaOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the schema. |
| `schema` | string | length 1..; sensitive | The body of the schema, written in Cedar schema JSON. |
| `createdDate` | timestamp |  | The date and time that the schema was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the schema was most recently updated. |
| `namespaces` | list<string> |  | The namespaces of the entities referenced by this schema. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetSchema`, lines 3689-3701 of the model file, verbatim): GetSchema

```json
          {
            "title": "GetSchema",
            "documentation": "The following example retrieves the current schema stored in the specified policy store.\n\nNote\nThe JSON in the parameters of this operation are strings that can contain embedded quotation marks (\") within the outermost quotation mark pair. This requires that you stringify the JSON object by preceding all embedded quotation marks with a backslash character ( \\\" ) and combining all lines into a single text line with no line breaks.\n\nExample strings might be displayed wrapped across multiple lines here for readability, but the operation requires the parameters be submitted as single line strings.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "schema": "{\n\"My::Application\": {\n\"actions\": {\n\"remoteAccess\": {\n\"appliesTo\": {\n\"principalTypes\":   [\"Employee\"]\n}\n}\n},\n\"entityTypes\":   {\n\"Employee\": {\n\"shape\": {\n\"attributes\": {\n\"jobLevel\": { \"type\": \"Long\" },\n\"name\": { \"type\":\"String\" }\n},\n\"type\": \"Record\"\n}\n}\n}\n}\n  }",
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z"
            }
          }
```

### `IsAuthorized`

- Makes an authorization decision about a service request described in the parameters. The information in the parameters can also define additional context that Verified Permissions can include in the evaluation. The request is evaluated against all matching policies in the specified policy store. The result of the decision is either `Allow` or `Deny`, along with a list of the policies that resulted in the decision.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.IsAuthorized`
- CLI: `aws verifiedpermissions is-authorized`
- boto3: `is_authorized` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:IsAuthorized`
- Read-only

Request (`IsAuthorizedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store. Policies in this policy store will be used to make an authorization decision for the input.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the principal for which the authorization decision is to be made. |
| `action` | [ActionIdentifier](shapes-1.md#actionidentifier) | no |  | Specifies the requested action to be authorized. For example, is the principal authorized to perform this action on the resource? |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the resource for which the authorization decision is to be made. |
| `context` | [ContextDefinition](shapes-1.md#contextdefinition) | no |  | Specifies additional context that can be used to make more granular authorization decisions. |
| `entities` | [EntitiesDefinition](shapes-1.md#entitiesdefinition) | no |  | (Optional) Specifies the list of resources and principals and their associated attributes that Verified Permissions can examine when evaluating the policies. These additional entities and their attributes can be referenced and checked by conditional elements in the policies in the specified policy store.<br>Note:<br>You can include only principal and resource entities in this parameter; you can't include actions. You must specify actions in the schema. |

Response (`IsAuthorizedOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `decision` | [Decision](shapes-1.md#decision) |  | An authorization decision that indicates if the authorization request should be allowed or denied. |
| `determiningPolicies` | list<[DeterminingPolicyItem](shapes-1.md#determiningpolicyitem)> |  | The list of determining policies used to make the authorization decision. For example, if there are two matching policies, where one is a forbid and the other is a permit, then the forbid policy will be the determining policy. In the case of multiple matching permit policies then there would be multiple determining policies. In the case that no policies match, and hence the response is DENY, there would be no determining policies. |
| `errors` | list<[EvaluationErrorItem](shapes-1.md#evaluationerroritem)> |  | Errors that occurred while making an authorization decision, for example, a policy references an Entity or entity Attribute that does not exist in the slice. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `IsAuthorized`, lines 4072-4099 of the model file, verbatim): IsAuthorized - Example 1

```json
          {
            "title": "IsAuthorized - Example 1",
            "documentation": "The following example requests an authorization decision for a principal of type User named Alice, who wants to perform the updatePhoto operation, on a resource of type Photo named VacationPhoto94.jpg.\n\nThe response shows that the request was allowed by one policy.",
            "input": {
              "principal": {
                "entityType": "User",
                "entityId": "alice"
              },
              "action": {
                "actionType": "Action",
                "actionId": "updatePhoto"
              },
              "resource": {
                "entityType": "Photo",
                "entityId": "VacationPhoto94.jpg"
              },
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "decision": "ALLOW",
              "determiningPolicies": [
                {
                  "policyId": "9wYxMpljbbZQb5fcZHyJhY"
                }
              ],
              "errors": []
            }
          },
```

Example from the model (`smithy.api#examples` of `IsAuthorized`, lines 4100-4123 of the model file, verbatim): IsAuthorized - Example 2

```json
          {
            "title": "IsAuthorized - Example 2",
            "documentation": "The following example is the same as the previous example, except that the principal is User::\"bob\", and the policy store doesn't contain any policy that allows that user access to Album::\"alice_folder\". The output infers that the Deny was implicit because the list of DeterminingPolicies is empty.",
            "input": {
              "principal": {
                "entityType": "User",
                "entityId": "bob"
              },
              "action": {
                "actionType": "Action",
                "actionId": "view"
              },
              "resource": {
                "entityType": "Photo",
                "entityId": "VacationPhoto94.jpg"
              },
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "decision": "DENY",
              "determiningPolicies": [],
              "errors": []
            }
          }
```

### `IsAuthorizedWithToken`

- Makes an authorization decision about a service request described in the parameters. The principal in this request comes from an external identity source in the form of an identity token formatted as a [JSON web token (JWT)](https://wikipedia.org/wiki/JSON_Web_Token). The information in the parameters can also define additional context that Verified Permissions can include in the evaluation. The request is evaluated against all matching policies in the specified policy store. The result of the decision is either `Allow` or `Deny`, along with a list of the policies that resulted in the decision.<br>Verified Permissions validates each token that is specified in a request by checking its expiration date and its signature.<br>Important:<br>Tokens from an identity source user continue to be usable until they expire. Token revocation and resource deletion have no effect on the validity of a token in your policy store
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.IsAuthorizedWithToken`
- CLI: `aws verifiedpermissions is-authorized-with-token`
- boto3: `is_authorized_with_token` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:IsAuthorizedWithToken`
- Read-only

Request (`IsAuthorizedWithTokenInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store. Policies in this policy store will be used to make an authorization decision for the input.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `identityToken` | string | no | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | Specifies an identity token for the principal to be authorized. This token is provided to you by the identity provider (IdP) associated with the specified identity source. You must specify either an `accessToken`, an `identityToken`, or both.<br>Must be an ID token. Verified Permissions returns an error if the `token_use` claim in the submitted token isn't `id`. |
| `accessToken` | string | no | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | Specifies an access token for the principal to be authorized. This token is provided to you by the identity provider (IdP) associated with the specified identity source. You must specify either an `accessToken`, an `identityToken`, or both.<br>Must be an access token. Verified Permissions returns an error if the `token_use` claim in the submitted token isn't `access`. |
| `action` | [ActionIdentifier](shapes-1.md#actionidentifier) | no |  | Specifies the requested action to be authorized. Is the specified principal authorized to perform this action on the specified resource. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) | no |  | Specifies the resource for which the authorization decision is made. For example, is the principal allowed to perform the action on the resource? |
| `context` | [ContextDefinition](shapes-1.md#contextdefinition) | no |  | Specifies additional context that can be used to make more granular authorization decisions. |
| `entities` | [EntitiesDefinition](shapes-1.md#entitiesdefinition) | no |  | (Optional) Specifies the list of resources and their associated attributes that Verified Permissions can examine when evaluating the policies. These additional entities and their attributes can be referenced and checked by conditional elements in the policies in the specified policy store.<br>Important:<br>You can't include principals in this parameter, only resource and action entities. This parameter can't include any entities of a type that matches the user or group entity types that you defined in your identity source.<br>- The `IsAuthorizedWithToken` operation takes principal attributes from only the `identityToken` or `accessToken` passed to the operation.<br>- For action entities, you can include only their `Identifier` and `EntityType`. |

Response (`IsAuthorizedWithTokenOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `decision` | [Decision](shapes-1.md#decision) |  | An authorization decision that indicates if the authorization request should be allowed or denied. |
| `determiningPolicies` | list<[DeterminingPolicyItem](shapes-1.md#determiningpolicyitem)> |  | The list of determining policies used to make the authorization decision. For example, if there are multiple matching policies, where at least one is a forbid policy, then because forbid always overrides permit the forbid policies are the determining policies. If all matching policies are permit policies, then those policies are the determining policies. When no policies match and the response is the default DENY, there are no determining policies. |
| `errors` | list<[EvaluationErrorItem](shapes-1.md#evaluationerroritem)> |  | Errors that occurred while making an authorization decision. For example, a policy references an entity or entity attribute that does not exist in the slice. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The identifier of the principal in the ID or access token. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListIdentitySources`

- Returns a paginated list of all of the identity sources defined in the specified policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListIdentitySources`
- CLI: `aws verifiedpermissions list-identity-sources`
- boto3: `list_identity_sources` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListIdentitySources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `identitySources`
- Read-only

Request (`ListIdentitySourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the identity sources that you want to list.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `nextToken` | string | no | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | no | range 1.. | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results.<br>If you do not specify this parameter, the operation defaults to 10 identity sources per response. You can specify a maximum of 50 identity sources per response. |
| `filters` | list<[IdentitySourceFilter](shapes-1.md#identitysourcefilter)> | no | length 0..10 | Specifies characteristics of an identity source that you can use to limit the output to matching identity sources. |

Response (`ListIdentitySourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |
| `identitySources` | list<[IdentitySourceItem](shapes-1.md#identitysourceitem)> |  | The list of identity sources stored in the specified policy store. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListIdentitySources`, lines 4414-4439 of the model file, verbatim): ListIdentitySources

```json
          {
            "title": "ListIdentitySources",
            "documentation": "The following example request creates lists the identity sources currently defined in the specified policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "identitySources": [
                {
                  "createdDate": "2023-05-19T20:29:23.66812Z",
                  "details": {
                    "clientIds": [
                      "a1b2c3d4e5f6g7h8i9j0kalbmc"
                    ],
                    "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5",
                    "discoveryUrl": "https://cognito-idp.us-east-1.amazonaws.com/us-east-1_1a2b3c4d5",
                    "openIdIssuer": "COGNITO"
                  },
                  "identitySourceId": "ISEXAMPLEabcdefg111111",
                  "lastUpdatedDate": "2023-05-19T20:29:23.66812Z",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "principalEntityType": "User"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `GetIdentitySource`: `details` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This attribute has been replaced by configuration.cognitoUserPoolConfiguration").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateIdentitySource`: `verifiedpermissions:CreateIdentitySource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreateIdentitySource.html) | `CreatePolicy`: `verifiedpermissions:CreatePolicy` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html) | `CreatePolicyStore`: `verifiedpermissions:CreatePolicyStore` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicyStore.html) | `CreatePolicyStoreAlias`: `verifiedpermissions:CreatePolicyStoreAlias` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicyStoreAlias.html) | `CreatePolicyTemplate`: `verifiedpermissions:CreatePolicyTemplate` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicyTemplate.html) | `DeleteIdentitySource`: `verifiedpermissions:DeleteIdentitySource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_DeleteIdentitySource.html) | `DeletePolicy`: `verifiedpermissions:DeletePolicy` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_DeletePolicy.html) | `DeletePolicyStore`: `verifiedpermissions:DeletePolicyStore` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_DeletePolicyStore.html) | `DeletePolicyStoreAlias`: `verifiedpermissions:DeletePolicyStoreAlias` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_DeletePolicyStoreAlias.html) | `DeletePolicyTemplate`: `verifiedpermissions:DeletePolicyTemplate` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_DeletePolicyTemplate.html) | `GetIdentitySource`: `verifiedpermissions:GetIdentitySource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetIdentitySource.html) | `GetPolicy`: `verifiedpermissions:GetPolicy` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicy.html) | `GetPolicyStore`: `verifiedpermissions:GetPolicyStore` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicyStore.html) | `GetPolicyStoreAlias`: `verifiedpermissions:GetPolicyStoreAlias` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicyStoreAlias.html) | `GetPolicyTemplate`: `verifiedpermissions:GetPolicyTemplate` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetPolicyTemplate.html) | `GetSchema`: `verifiedpermissions:GetSchema` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_GetSchema.html) | `IsAuthorized`: `verifiedpermissions:IsAuthorized` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorized.html) | `IsAuthorizedWithToken`: `verifiedpermissions:IsAuthorizedWithToken` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) | `ListIdentitySources`: `verifiedpermissions:ListIdentitySources` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListIdentitySources.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/verifiedpermissions/2021-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Adapted from the official docs: in the `GetPolicyTemplate` example "GetPolicyTemplate", `principal ?principal` in the output `statement` is changed to `principal == ?principal`: Cedar needs an operator between `principal` and the `?principal` slot, so `principal ?principal` cannot be parsed, and the Amazon Verified Permissions User Guide (https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html, retrieved 2026-12-16) writes the slot as `principal == ?principal` (see the `Adapted` line before that example).
- Adapted from the official docs: in the `GetPolicyTemplate` example "To retrieve a policy template by name", `principal ?principal` in the output `statement` is changed to `principal == ?principal`: Cedar needs an operator between `principal` and the `?principal` slot, so `principal ?principal` cannot be parsed, and the Amazon Verified Permissions User Guide (https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html, retrieved 2026-12-16) writes the slot as `principal == ?principal` (the same fix as in the example "GetPolicyTemplate") (see the `Adapted` line before that example).
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CreatePolicyOutput.actions` says `{"entityID": "SharePhoto", "entityType": "PhotoFlash::Action"}`; the second element uses the keys `entityID` and `entityType`, but `actions` is a list of `ActionIdentifier`, whose members are `actionId` and `actionType` (both required); the first element of the same example already uses them. The API Reference pages for `CreatePolicy`, `GetPolicy` and `UpdatePolicy` repeat the model text in the `actions` response element. The AWS Verified Permissions API Reference (CreatePolicy, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html, retrieved 2026-12-15) states "{ "actionId": "SharePhoto", "actionType": "PhotoFlash::Action" }". The table shows the corrected text "The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`." instead of the model text.
- Corrected from the official docs: the model documentation of `GetPolicyOutput.actions` says `{"entityID": "SharePhoto", "entityType": "PhotoFlash::Action"}`; the second element uses the keys `entityID` and `entityType`, but `actions` is a list of `ActionIdentifier`, whose members are `actionId` and `actionType` (both required); the first element of the same example already uses them. The API Reference pages for `CreatePolicy`, `GetPolicy` and `UpdatePolicy` repeat the model text in the `actions` response element. The AWS Verified Permissions API Reference (CreatePolicy, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html, retrieved 2026-12-15) states "{ "actionId": "SharePhoto", "actionType": "PhotoFlash::Action" }". The table shows the corrected text "The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`." instead of the model text.
- 7 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/verifiedpermissions/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
