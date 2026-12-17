---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json
---

# Amazon Verified Permissions operations (verifiedpermissions) (part 2/2)

## Signature / Usage

Operations of `verifiedpermissions` (sdkId `VerifiedPermissions`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListPolicies`

- Returns a paginated list of all policies stored in the specified policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListPolicies`
- CLI: `aws verifiedpermissions list-policies`
- boto3: `list_policies` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policies`
- Read-only

Request (`ListPoliciesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store you want to list policies from.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `nextToken` | string | no | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | no | range 1.. | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results.<br>If you do not specify this parameter, the operation defaults to 10 policies per response. You can specify a maximum of 50 policies per response. |
| `filter` | [PolicyFilter](shapes-1.md#policyfilter) | no |  | Specifies a filter that limits the response to only policies that match the specified criteria. For example, you list only the policies that reference a specified principal. |

Response (`ListPoliciesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |
| `policies` | list<[PolicyItem](shapes-1.md#policyitem)> |  | Lists all policies that are available in the specified policy store. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListPolicies`, lines 4531-4579 of the model file, verbatim): ListPolicies - Example 1

```json
          {
            "title": "ListPolicies - Example 1",
            "documentation": "The following example lists all policies in the policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policies": [
                {
                  "createdDate": "2024-08-12T18:20:50.99Z",
                  "definition": {
                    "static": {
                      "description": "Grant members of janeFriends UserGroup access to the vacationFolder Album"
                    }
                  },
                  "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
                  "policyId": "9wYxMpljbbZQb5fcZHyJhY",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyType": "STATIC",
                  "name": "name/example-policy",
                  "principal": {
                    "entityId": "janeFriends",
                    "entityType": "UserGroup"
                  },
                  "resource": {
                    "entityId": "vacationFolder",
                    "entityType": "Album"
                  }
                },
                {
                  "createdDate": "2024-08-12T18:20:50.99Z",
                  "definition": {
                    "static": {
                      "description": "Grant everyone access to the publicFolder Album"
                    }
                  },
                  "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
                  "policyId": "Et9KxMplyaDdyurDw8TeFa",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyType": "STATIC",
                  "name": "name/example-policy-2",
                  "resource": {
                    "entityId": "publicFolder",
                    "entityType": "Album"
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListPolicies`, lines 4580-4636 of the model file, verbatim): ListPolicies - Example 2

```json
          {
            "title": "ListPolicies - Example 2",
            "documentation": "The following example lists all policies for a specified principal.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "filter": {
                "principal": {
                  "identifier": {
                    "entityType": "User",
                    "entityId": "alice"
                  }
                }
              }
            },
            "output": {
              "policies": [
                {
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyId": "Et9KxMplyaDdyurDw8TeFa",
                  "policyType": "STATIC",
                  "principal": {
                    "entityType": "User",
                    "entityId": "alice"
                  },
                  "resource": {
                    "entityType": "Album",
                    "entityId": "bob_folder"
                  },
                  "definition": {
                    "static": {
                      "description": "An example policy"
                    }
                  },
                  "createdDate": "2022-12-09T22:55:16.067533Z",
                  "lastUpdatedDate": "2022-12-09T22:55:16.067533Z"
                },
                {
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyId": "9wYxMpljbbZQb5fcZHyJhY",
                  "policyType": "STATIC",
                  "principal": {
                    "entityType": "User",
                    "entityId": "alice"
                  },
                  "resource": {
                    "entityType": "Album",
                    "entityId": "alice_folder"
                  },
                  "definition": {
                    "static": {}
                  },
                  "createdDate": "2022-12-09T23:00:24.66266Z",
                  "lastUpdatedDate": "2022-12-09T23:00:24.66266Z"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListPolicies`, lines 4637-4678 of the model file, verbatim): ListPolicies - Example 3

```json
          {
            "title": "ListPolicies - Example 3",
            "documentation": "The following example uses the Filter parameter to list only the template-linked policies in the specified policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "filter": {
                "policyType": "TEMPLATE_LINKED"
              }
            },
            "output": {
              "policies": [
                {
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyId": "9wYxMpljbbZQb5fcZHyJhY",
                  "policyType": "TEMPLATE_LINKED",
                  "principal": {
                    "entityType": "User",
                    "entityId": "alice"
                  },
                  "resource": {
                    "entityType": "Photo",
                    "entityId": "pic.jpg"
                  },
                  "definition": {
                    "templateLinked": {
                      "policyTemplateId": "PTEXAMPLEabcdefg111111",
                      "principal": {
                        "entityType": "User",
                        "entityId": "alice"
                      },
                      "resource": {
                        "entityType": "Photo",
                        "entityId": "pic.jpg"
                      }
                    }
                  },
                  "createdDate": "2023-06-13T16:03:07.620867Z",
                  "lastUpdatedDate": "2023-06-13T16:03:07.620867Z"
                }
              ]
            }
          }
```

### `ListPolicyStoreAliases`

- Returns a paginated list of all policy store aliases in the calling Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListPolicyStoreAliases`
- CLI: `aws verifiedpermissions list-policy-store-aliases`
- boto3: `list_policy_store_aliases` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListPolicyStoreAliases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policyStoreAliases`
- Read-only

Request (`ListPolicyStoreAliasesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | no | range 1..; model default `5` | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results.<br>If you do not specify this parameter, the operation defaults to 5 policy store aliases per response. You can specify a maximum of 50 policy store aliases per response. |
| `filter` | [PolicyStoreAliasFilter](shapes-1.md#policystorealiasfilter) | no |  | Specifies a filter to narrow the results. You can filter by `policyStoreId` to list only the policy store aliases associated with a specific policy store. |

Response (`ListPolicyStoreAliasesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |
| `policyStoreAliases` | list<[PolicyStoreAliasItem](shapes-1.md#policystorealiasitem)> |  | The list of policy store aliases in the account. |

Example from the model (`smithy.api#examples` of `ListPolicyStoreAliases`, lines 4757-4785 of the model file, verbatim): ListPolicyStoreAliases - Example 1

```json
          {
            "title": "ListPolicyStoreAliases - Example 1",
            "documentation": "The following example lists all policy store aliases in the AWS account in the AWS Region in which you call the operation.",
            "output": {
              "policyStoreAliases": [
                {
                  "aliasName": "policy-store-alias/example-policy-store",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store",
                  "createdAt": "2024-01-15T12:30:00.52Z",
                  "state": "Active"
                },
                {
                  "aliasName": "policy-store-alias/example-policy-store-2",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store-2",
                  "createdAt": "2024-01-16T09:15:00.52Z",
                  "state": "Active"
                },
                {
                  "aliasName": "policy-store-alias/example-policy-store-3",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store-3",
                  "createdAt": "2024-01-17T14:45:00.52Z",
                  "state": "Active"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListPolicyStoreAliases`, lines 4786-4812 of the model file, verbatim): ListPolicyStoreAliases - Example 2

```json
          {
            "title": "ListPolicyStoreAliases - Example 2",
            "documentation": "The following example lists all policy store aliases associated with the policy store with ID C7v5xMplfFH3i3e4Jrzb1a",
            "input": {
              "filter": {
                "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
              }
            },
            "output": {
              "policyStoreAliases": [
                {
                  "aliasName": "policy-store-alias/example-policy-store",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store",
                  "createdAt": "2024-01-15T12:30:00.52Z",
                  "state": "Active"
                },
                {
                  "aliasName": "policy-store-alias/example-policy-store-2",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "aliasArn": "arn:aws:verifiedpermissions:us-east-1:123456789012:policy-store-alias/example-policy-store-2",
                  "createdAt": "2024-01-16T09:15:00.52Z",
                  "state": "Active"
                }
              ]
            }
          }
```

### `ListPolicyStores`

- Returns a paginated list of all policy stores in the calling Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListPolicyStores`
- CLI: `aws verifiedpermissions list-policy-stores`
- boto3: `list_policy_stores` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListPolicyStores`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policyStores`
- Read-only

Request (`ListPolicyStoresInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | no | range 1.. | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results.<br>If you do not specify this parameter, the operation defaults to 10 policy stores per response. You can specify a maximum of 50 policy stores per response. |

Response (`ListPolicyStoresOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |
| `policyStores` | list<[PolicyStoreItem](shapes-1.md#policystoreitem)> |  | The list of policy stores in the account. |

Example from the model (`smithy.api#examples` of `ListPolicyStores`, lines 4888-4905 of the model file, verbatim): ListPolicyStores

```json
          {
            "title": "ListPolicyStores",
            "documentation": "The following example lists all policy stores in the AWS account in the AWS Region in which you call the operation.",
            "output": {
              "policyStores": [
                {
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
                  "createdDate": "2023-05-16T17:41:29.103459Z"
                },
                {
                  "policyStoreId": "PSEXAMPLEabcdefg222222",
                  "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/PSEXAMPLEabcdefg222222",
                  "createdDate": "2023-05-16T18:23:04.985521Z"
                }
              ]
            }
          }
```

### `ListPolicyTemplates`

- Returns a paginated list of all policy templates in the specified policy store.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListPolicyTemplates`
- CLI: `aws verifiedpermissions list-policy-templates`
- boto3: `list_policy_templates` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListPolicyTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policyTemplates`
- Read-only

Request (`ListPolicyTemplatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy templates you want to list.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `nextToken` | string | no | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | Specifies that you want to receive the next page of results. Valid only if you received a `NextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `NextToken` response to request the next page of results. |
| `maxResults` | integer | no | range 1.. | Specifies the total number of results that you want included in each response. If additional items exist beyond the number you specify, the `NextToken` response element is returned with a value (not null). Include the specified value as the `NextToken` request parameter in the next call to the operation to get the next set of results. Note that the service might return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results.<br>If you do not specify this parameter, the operation defaults to 10 policy templates per response. You can specify a maximum of 50 policy templates per response. |

Response (`ListPolicyTemplatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..8000; pattern `^[A-Za-z0-9-_=+/\.]*$` | If present, this value indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. This indicates that this is the last page of results. |
| `policyTemplates` | list<[PolicyTemplateItem](shapes-1.md#policytemplateitem)> |  | The list of the policy templates in the specified policy store. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListPolicyTemplates`, lines 4976-5002 of the model file, verbatim): ListPolicyTemplates

```json
          {
            "title": "ListPolicyTemplates",
            "documentation": "The following example retrieves a list of all of the policy templates in the specified policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "policyTemplates": [
                {
                  "createdDate": "2024-08-12T18:20:50.99Z",
                  "description": "Generic template",
                  "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
                  "name": "name/example-policy-template",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyTemplateId": "PTEXAMPLEabcdefg111111"
                },
                {
                  "createdDate": "2024-08-12T18:20:50.99Z",
                  "description": "Template for research dept",
                  "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
                  "name": "name/example-policy-template-2",
                  "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
                  "policyTemplateId": "PTEXAMPLEabcdefg222222"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Returns the tags associated with the specified Amazon Verified Permissions resource. In Verified Permissions, policy stores can be tagged.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.ListTagsForResource`
- CLI: `aws verifiedpermissions list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The ARN of the resource for which you want to view tags. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length ..200 | The list of tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 5089-5101 of the model file): ListTagsForResource

Adapted (not in the official docs): in the `ListTagsForResource` example, the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a` (see Notes).

```json
          {
            "title": "ListTagsForResource",
            "documentation": "The following example lists all the tags for the resource named in the API call.",
            "input": {
              "resourceArn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a"
            },
            "output": {
              "tags": {
                "key1": "value1",
                "key2": "value2"
              }
            }
          }
```

### `PutSchema`

- Creates or updates the policy schema in the specified policy store. The schema is used to validate any Cedar policies and policy templates submitted to the policy store. Any changes to the schema validate only policies and templates submitted after the schema change. Existing policies and templates are not re-evaluated against the changed schema. If you later update a policy, then it is evaluated against the new schema at that time.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.PutSchema`
- CLI: `aws verifiedpermissions put-schema`
- boto3: `put_schema` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:PutSchema`
- Idempotent

Request (`PutSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store in which to place the schema.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `definition` | [SchemaDefinition](shapes-1.md#schemadefinition) | yes |  | Specifies the definition of the schema to be stored. The schema definition must be written in Cedar schema JSON. |

Response (`PutSchemaOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The unique ID of the policy store that contains the schema. |
| `namespaces` | list<string> |  | Identifies the namespaces of the entities referenced by this schema. |
| `createdDate` | timestamp |  | The date and time that the schema was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the schema was last updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `PutSchema`, lines 6219-6236 of the model file): PutSchema

Adapted (not in the official docs): the output `namespaces` value `My::Sample::Namespace` is changed to `MySampleNamespace`, the one namespace the input schema defines (see Notes).

```json
          {
            "title": "PutSchema",
            "documentation": "The following example creates a new schema, or updates an existing schema, in the specified policy store. Note that the schema text is shown line wrapped for readability. You should submit the entire schema text as a single line of text.\n\nNote\nThe JSON in the parameters of this operation are strings that can contain embedded quotation marks (\") within the outermost quotation mark pair. This requires that you stringify the JSON object by preceding all embedded quotation marks with a backslash character ( \\\" ) and combining all lines into a single text line with no line breaks.\n\nExample strings might be displayed wrapped across multiple lines here for readability, but the operation requires the parameters be submitted as single line strings.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "definition": {
                "cedarJson": "{\"MySampleNamespace\": {\"actions\": {\"remoteAccess\": {\"appliesTo\": {\"principalTypes\": [\"Employee\"]}}},\"entityTypes\": {\"Employee\": {\"shape\": {\"attributes\": {\"jobLevel\": {\"type\": \"Long\"},\"name\": {\"type\": \"String\"}},\"type\": \"Record\"}}}}}"
              }
            },
            "output": {
              "createdDate": "2023-06-13T19:28:06.003726Z",
              "lastUpdatedDate": "2023-06-13T19:28:06.003726Z",
              "namespaces": [
                "MySampleNamespace"
              ],
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            }
          }
```

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified Amazon Verified Permissions resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In Verified Permissions, policy stores can be tagged.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the TagResource action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a resource.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.TagResource`
- CLI: `aws verifiedpermissions tag-resource`
- boto3: `tag_resource` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The ARN of the resource that you're adding tags to. |
| `tags` | map<string, string> | yes | length ..200 | The list of key-value pairs to associate with the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 6630-6641 of the model file): TagResource

Adapted (not in the official docs): in the `TagResource` example, the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a` (see Notes).

```json
          {
            "title": "TagResource",
            "documentation": "The following example tags the resource.",
            "input": {
              "resourceArn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
              "tags": {
                "key1": "value1",
                "key2": "value2"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Removes one or more tags from the specified Amazon Verified Permissions resource. In Verified Permissions, policy stores can be tagged.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.UntagResource`
- CLI: `aws verifiedpermissions untag-resource`
- boto3: `untag_resource` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..2048 | The ARN of the resource from which you are removing tags. |
| `tagKeys` | list<string> | yes | length 1..200 | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 6865-6876 of the model file): UntagResource

Adapted (not in the official docs): in the `UntagResource` example, the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a` (see Notes).

```json
          {
            "title": "UntagResource",
            "documentation": "The following example removes the listed tags from the resource.",
            "input": {
              "resourceArn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
              "tagKeys": [
                "key1",
                "key2"
              ]
            },
            "output": {}
          }
```

### `UpdateIdentitySource`

- Updates the specified identity source to use a new identity provider (IdP), or to change the mapping of identities from the IdP to a different principal entity type.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.UpdateIdentitySource`
- CLI: `aws verifiedpermissions update-identity-source`
- boto3: `update_identity_source` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:UpdateIdentitySource`
- Idempotent

Request (`UpdateIdentitySourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the identity source that you want to update.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `identitySourceId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-]*$` | Specifies the ID of the identity source that you want to update. |
| `updateConfiguration` | [UpdateConfiguration](shapes-1.md#updateconfiguration) | yes |  | Specifies the details required to communicate with the identity provider (IdP) associated with this identity source. |
| `principalEntityType` | string | no | length 1..200; pattern `^.*$`; sensitive | Specifies the data type of principals generated for identities authenticated by the identity source. |

Response (`UpdateIdentitySourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createdDate` | timestamp |  | The date and time that the updated identity source was originally created. |
| `identitySourceId` | string | length 1..200; pattern `^[a-zA-Z0-9-]*$` | The ID of the updated identity source. |
| `lastUpdatedDate` | timestamp |  | The date and time that the identity source was most recently updated. |
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the updated identity source. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateIdentitySource`, lines 7002-7023 of the model file, verbatim): UpdateIdentitySource

```json
          {
            "title": "UpdateIdentitySource",
            "documentation": "The following example updates the configuration of the specified identity source with a new configuration.",
            "input": {
              "identitySourceId": "ISEXAMPLEabcdefg111111",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "updateConfiguration": {
                "cognitoUserPoolConfiguration": {
                  "userPoolArn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_1a2b3c4d5",
                  "clientIds": [
                    "a1b2c3d4e5f6g7h8i9j0kalbmc"
                  ]
                }
              }
            },
            "output": {
              "createdDate": "2023-05-19T20:30:28.173926Z",
              "identitySourceId": "ISEXAMPLEabcdefg111111",
              "lastUpdatedDate": "2023-05-22T20:45:59.962216Z",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a"
            }
          }
```

### `UpdatePolicy`

- Modifies a Cedar static policy in the specified policy store. You can change only certain elements of the [UpdatePolicyDefinition](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyInput.html#amazonverifiedpermissions-UpdatePolicy-request-UpdatePolicyDefinition) parameter. You can directly update only static policies. To change a template-linked policy, you must update the template instead, using [UpdatePolicyTemplate](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyTemplate.html).<br>Note:<br>- If policy validation is enabled in the policy store, then updating a static policy causes Verified Permissions to validate the policy against the schema in the policy store. If the updated static policy doesn't pass validation, the operation fails and the update isn't stored.<br>- When you edit a static policy, you can change only certain elements of a static policy:<br>- The action referenced by the policy.<br>- A condition clause, such as when and unless.<br>You can't change these elements of a static policy:<br>- Changing a policy from a static policy to a template-linked policy.<br>- Changing the effect of a static policy from permit or forbid.<br>- The principal referenced by a static policy.<br>- The resource referenced by a static policy.<br>- To update a template-linked policy, you must update the template instead.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.UpdatePolicy`
- CLI: `aws verifiedpermissions update-policy`
- boto3: `update_policy` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:UpdatePolicy`
- Idempotent

Request (`UpdatePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy that you want to update.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy that you want to update. To find this value, you can use [ListPolicies](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html).<br>You can use the policy name in place of the policy ID. When using a name, prefix it with `name/`. For example:<br>- ID: `SPEXAMPLEabcdefg111111`<br>- Name: `name/example-policy` |
| `definition` | [UpdatePolicyDefinition](shapes-1.md#updatepolicydefinition) | no |  | Specifies the updated policy content that you want to replace on the specified policy. The content must be valid Cedar policy language text.<br>If you don't specify this parameter, the existing policy definition remains unchanged.<br>You can change only the following elements from the policy definition:<br>- The `action` referenced by the policy.<br>- Any conditional clauses, such as `when` or `unless` clauses.<br>You can't change the following elements:<br>- Changing from `static` to `templateLinked`.<br>- Changing the effect of the policy from `permit` or `forbid`.<br>- The `principal` referenced by the policy.<br>- The `resource` referenced by the policy. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies a name for the policy that is unique among all policies within the policy store. You can use the name in place of the policy ID in API operations that reference the policy. The name must be prefixed with `name/`.<br>Note:<br>If you don't include the name in an update request, the existing name is unchanged. To remove a name, set it to an empty string (`""`).<br>If you specify a name that is already associated with another policy in the policy store, you receive a `ConflictException` error. |

Response (`UpdatePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the policy that was updated. |
| `policyId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy that was updated. |
| `policyType` | [PolicyType](shapes-1.md#policytype) |  | The type of the policy that was updated. |
| `principal` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The principal specified in the policy's scope. This element isn't included in the response when `Principal` isn't present in the policy content. |
| `resource` | [EntityIdentifier](shapes-1.md#entityidentifier) |  | The resource specified in the policy's scope. This element isn't included in the response when `Resource` isn't present in the policy content. |
| `actions` | list<[ActionIdentifier](shapes-1.md#actionidentifier)> |  | The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`. |
| `createdDate` | timestamp |  | The date and time that the policy was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy was most recently updated. |
| `effect` | [PolicyEffect](shapes-1.md#policyeffect) |  | The effect of the decision that a policy returns to an authorization request. For example, `"effect": "Permit"`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `UpdatePolicy`, lines 7243-7267 of the model file, verbatim): UpdatePolicy

```json
          {
            "title": "UpdatePolicy",
            "documentation": "The following example replaces the definition of the specified static policy with a new one.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyId": "9wYxMpljbbZQb5fcZHyJhY",
              "definition": {
                "static": {
                  "statement": "permit(principal, action, resource in Album::\"public_folder\");"
                }
              },
              "name": "name/example-policy-2"
            },
            "output": {
              "createdDate": "2024-08-12T18:20:50.99Z",
              "lastUpdatedDate": "2024-08-12T18:20:50.99Z",
              "policyId": "9wYxMpljbbZQb5fcZHyJhY",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyType": "STATIC",
              "resource": {
                "entityType": "Album",
                "entityId": "public_folder"
              }
            }
          }
```

### `UpdatePolicyStore`

- Modifies the validation setting for a policy store.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.UpdatePolicyStore`
- CLI: `aws verifiedpermissions update-policy-store`
- boto3: `update_policy_store` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:UpdatePolicyStore`
- Idempotent

Request (`UpdatePolicyStoreInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that you want to update<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `validationSettings` | [ValidationSettings](shapes-1.md#validationsettings) | yes |  | A structure that defines the validation settings that want to enable for the policy store. |
| `deletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | Specifies whether the policy store can be deleted. If enabled, the policy store can't be deleted.<br>When you call `UpdatePolicyStore`, this parameter is unchanged unless explicitly included in the call. |
| `description` | string | no | length 0..150; sensitive | Descriptive text that you can provide to help with identification of the current policy store. |

Response (`UpdatePolicyStoreOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the updated policy store. |
| `arn` | string | length 1..2500; pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the updated policy store. |
| `createdDate` | timestamp |  | The date and time that the policy store was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy store was most recently updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdatePolicyStore`, lines 7413-7428 of the model file, verbatim): UpdatePolicyStore

```json
          {
            "title": "UpdatePolicyStore",
            "documentation": "The following example turns off the validation settings for a policy store.",
            "input": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "validationSettings": {
                "mode": "OFF"
              }
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a",
              "createdDate": "2023-05-17T18:36:10.134448Z",
              "lastUpdatedDate": "2023-05-23T18:18:12.443083Z"
            }
          }
```

### `UpdatePolicyTemplate`

- Updates the specified policy template. You can update only the description and the some elements of the [policyBody](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyTemplate.html#amazonverifiedpermissions-UpdatePolicyTemplate-request-policyBody).<br>Important:<br>Changes you make to the policy template content are immediately (within the constraints of eventual consistency) reflected in authorization decisions that involve all template-linked policies instantiated from this template.<br>Note:<br>Verified Permissions is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency) . It can take a few seconds for a new or changed element to propagate through the service and be visible in the results of other Verified Permissions operations.
- HTTP: `POST /` with `X-Amz-Target: VerifiedPermissions.UpdatePolicyTemplate`
- CLI: `aws verifiedpermissions update-policy-template`
- boto3: `update_policy_template` (client `verifiedpermissions`)
- IAM actions: `verifiedpermissions:UpdatePolicyTemplate`
- Idempotent

Request (`UpdatePolicyTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyStoreId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy store that contains the policy template that you want to update.<br>To specify a policy store, use its ID or alias name. When using an alias name, prefix it with `policy-store-alias/`. For example:<br>- ID: `PSEXAMPLEabcdefg111111`<br>- Alias name: `policy-store-alias/example-policy-store`<br>To view aliases, use [ListPolicyStoreAliases](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html). |
| `policyTemplateId` | string | yes | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | Specifies the ID of the policy template that you want to update.<br>You can use the policy template name in place of the policy template ID. When using a name, prefix it with `name/`. For example:<br>- ID: `PTEXAMPLEabcdefg111111`<br>- Name: `name/example-policy-template` |
| `description` | string | no | length 0..150; sensitive | Specifies a new description to apply to the policy template. |
| `statement` | string | yes | length 1..; sensitive | Specifies new statement content written in Cedar policy language to replace the current body of the policy template.<br>You can change only the following elements of the policy body:<br>- The `action` referenced by the policy template.<br>- Any conditional clauses, such as `when` or `unless` clauses.<br>You can't change the following elements:<br>- The effect (`permit` or `forbid`) of the policy template.<br>- The `principal` referenced by the policy template.<br>- The `resource` referenced by the policy template. |
| `name` | string | no | length 0..150; pattern `^[a-zA-Z0-9-/_]*$` | Specifies a name for the policy template that is unique among all policy templates within the policy store. You can use the name in place of the policy template ID in API operations that reference the policy template. The name must be prefixed with `name/`.<br>Note:<br>If you don't include the name in an update request, the existing name is unchanged. To remove a name, set it to an empty string (`""`).<br>If you specify a name that is already associated with another policy template in the policy store, you receive a `ConflictException` error. |

Response (`UpdatePolicyTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policyStoreId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the policy store that contains the updated policy template. |
| `policyTemplateId` | string | length 1..200; pattern `^[a-zA-Z0-9-/_]*$` | The ID of the updated policy template. |
| `createdDate` | timestamp |  | The date and time that the policy template was originally created. |
| `lastUpdatedDate` | timestamp |  | The date and time that the policy template was most recently updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdatePolicyTemplate`, lines 7525-7541 of the model file): UpdatePolicyTemplate

Adapted (not in the official docs): the input `statement` starts with a stray quoted string (`"ResearchAccess"`) and has a stray quotation mark after `resource in ?resource`; neither is valid Cedar, and both are removed (see Notes).

```json
          {
            "title": "UpdatePolicyTemplate",
            "documentation": "The following example updates a policy template with both a new description and a new policy body. The effect, principal, and resource are the same as the original policy template. Only the action in the head, and the when and unless clauses can be different.\n\nNote\nThe JSON in the parameters of this operation are strings that can contain embedded quotation marks (\") within the outermost quotation mark pair. This requires that you stringify the JSON object by preceding all embedded quotation marks with a backslash character ( \\\" ) and combining all lines into a single text line with no line breaks.\n\nExample strings might be displayed wrapped across multiple lines here for readability, but the operation requires the parameters be submitted as single line strings.",
            "input": {
              "description": "My updated template description",
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111",
              "statement": "permit(\nprincipal in ?principal,\naction == Action::\"view\",\nresource in ?resource\n)\nwhen {\nprincipal has department && principal.department == \"research\"\n};",
              "name": "name/example-policy-template-2"
            },
            "output": {
              "policyStoreId": "C7v5xMplfFH3i3e4Jrzb1a",
              "policyTemplateId": "PTEXAMPLEabcdefg111111",
              "createdDate": "2023-05-17T18:58:48.795411Z",
              "lastUpdatedDate": "2023-05-17T19:18:48.870209Z"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListPolicies`: `verifiedpermissions:ListPolicies` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicies.html) | `ListPolicyStoreAliases`: `verifiedpermissions:ListPolicyStoreAliases` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStoreAliases.html) | `ListPolicyStores`: `verifiedpermissions:ListPolicyStores` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyStores.html) | `ListPolicyTemplates`: `verifiedpermissions:ListPolicyTemplates` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListPolicyTemplates.html) | `ListTagsForResource`: `verifiedpermissions:ListTagsForResource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListTagsForResource.html) | `PutSchema`: `verifiedpermissions:PutSchema` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_PutSchema.html) | `TagResource`: `verifiedpermissions:TagResource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_TagResource.html) | `UntagResource`: `verifiedpermissions:UntagResource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UntagResource.html) | `UpdateIdentitySource`: `verifiedpermissions:UpdateIdentitySource` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdateIdentitySource.html) | `UpdatePolicy`: `verifiedpermissions:UpdatePolicy` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicy.html) | `UpdatePolicyStore`: `verifiedpermissions:UpdatePolicyStore` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyStore.html) | `UpdatePolicyTemplate`: `verifiedpermissions:UpdatePolicyTemplate` (linked to https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UpdatePolicyTemplate.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/verifiedpermissions/2021-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Adapted from the official docs: in the `ListTagsForResource` example "ListTagsForResource", the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a`: the model documentation of `ListTagsForResourceInput.resourceArn` says it is "The ARN of the resource for which you want to view tags", the API Reference page (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_ListTagsForResource.html, retrieved 2026-12-16) repeats it, and the model's own `GetPolicyStore` example gives this ARN for the same policy store (see the `Adapted` line before that example).
- Adapted from the official docs: in the `PutSchema` example "PutSchema", the output `namespaces` value `My::Sample::Namespace` is changed to `MySampleNamespace`: the input `cedarJson` defines a single namespace, `MySampleNamespace`, and the model documentation of `PutSchemaOutput.namespaces` says it "Identifies the namespaces of the entities referenced by this schema", so the output cannot name a namespace that the input does not define (see the `Adapted` line before that example).
- Adapted from the official docs: in the `TagResource` example "TagResource", the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a`: the model documentation of `TagResourceInput.resourceArn` says it is "The ARN of the resource that you're adding tags to", the API Reference page (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_TagResource.html, retrieved 2026-12-16) repeats it, and the model's own `GetPolicyStore` example gives this ARN for the same policy store (see the `Adapted` line before that example).
- Adapted from the official docs: in the `UntagResource` example "UntagResource", the `resourceArn` input is changed from the policy store ID `C7v5xMplfFH3i3e4Jrzb1a` to the policy store ARN `arn:aws:verifiedpermissions::123456789012:policy-store/C7v5xMplfFH3i3e4Jrzb1a`: the model documentation of `UntagResourceInput.resourceArn` says it is "The ARN of the resource from which you are removing tags", the API Reference page (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_UntagResource.html, retrieved 2026-12-16) repeats it, and the model's own `GetPolicyStore` example gives this ARN for the same policy store (see the `Adapted` line before that example).
- Adapted from the official docs: in the `UpdatePolicyTemplate` example "UpdatePolicyTemplate", the stray quoted string `"ResearchAccess"` before `permit(` and the stray quotation mark after `resource in ?resource` in the input `statement` are removed: a Cedar policy cannot start with a bare string, the quotation mark closes nothing, and the Amazon Verified Permissions User Guide (https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html, retrieved 2026-12-16) shows a policy template as just the `permit(...)` text; the template name travels in the separate `name` request member (see the `Adapted` line before that example).
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `UpdatePolicyOutput.actions` says `{"entityID": "SharePhoto", "entityType": "PhotoFlash::Action"}`; the second element uses the keys `entityID` and `entityType`, but `actions` is a list of `ActionIdentifier`, whose members are `actionId` and `actionType` (both required); the first element of the same example already uses them. The API Reference pages for `CreatePolicy`, `GetPolicy` and `UpdatePolicy` repeat the model text in the `actions` response element. The AWS Verified Permissions API Reference (CreatePolicy, Example response) (https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_CreatePolicy.html, retrieved 2026-12-15) states "{ "actionId": "SharePhoto", "actionType": "PhotoFlash::Action" }". The table shows the corrected text "The action that a policy permits or forbids. For example, `{"actions": [{"actionId": "ViewPhoto", "actionType": "PhotoFlash::Action"}, {"actionId": "SharePhoto", "actionType": "PhotoFlash::Action"}]}`." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/verifiedpermissions/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
