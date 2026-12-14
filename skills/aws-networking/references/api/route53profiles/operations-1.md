---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json
---

# Route 53 Profiles operations (route53profiles)

## Signature / Usage

Operations of `route53profiles` (sdkId `Route53Profiles`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateProfile`, built from the `smithy.api#http` trait; no values or body.

```http
POST /profileassociation HTTP/1.1
```

## Options / Props

### `AssociateProfile`

- Associates a Route 53 Profiles profile with a VPC. A VPC can have up to two Profile associations. A Profile can be associated with up to 1,000 VPCs, and you can request a higher quota for the number of VPCs. For more information, see [Quotas on Route 53 Profiles](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html#limits-api-entities-route53-profiles).<br>Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest `Priority` value. If the VPC has no other Profile associations, you can omit `Priority`, and the association gets priority 100. When the VPC already has a Profile association, you must specify a `Priority`, and each Profile association for the VPC must have a unique priority. To change the priority of an existing association, use `UpdateProfileAssociation`.<br>The request fails with a `ValidationException` in these cases:<br>- You omit `Priority`, and the VPC already has a Profile association.<br>- Another Profile association for the VPC already uses the priority that you specify.<br>- The priority is outside the range 100–9900.<br>- The Profile is already associated with the VPC, and you specify a different `Name` or `Priority`. To change the priority, use [UpdateProfileAssociation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_UpdateProfileAssociation.html).<br>The request fails with a `LimitExceededException` if the VPC already has the maximum number of Profile associations.
- HTTP: `POST /profileassociation` (success 200)
- CLI: `aws route53profiles associate-profile`
- boto3: `associate_profile` (client `route53profiles`)
- IAM actions: `route53profiles:AssociateProfile`, `route53profiles:TagResource`

Request (`AssociateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | body | yes | length 1..64 | ID of the Profile. |
| `ResourceId` | string | body | yes | length 1..64 | The ID of the VPC. |
| `Name` | string | body | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name for the association. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of the tag keys and values that you want to identify the Profile association. |
| `Priority` | integer | body | no | range 100..9900 | The priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value.<br>When the VPC already has a Profile association, you must specify a priority that no other Profile association for the VPC uses. If you omit the priority for the first association with a VPC, the association gets priority 100. |

Response (`AssociateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileAssociation` | [ProfileAssociation](shapes-1.md#profileassociation) | body |  | The association that you just created. The association has an ID that you can use to identify it in other requests, such as update and delete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateResourceToProfile`

- Associates a DNS resource configuration to a Route 53 Profile.
- HTTP: `POST /profileresourceassociation` (success 200)
- CLI: `aws route53profiles associate-resource-to-profile`
- boto3: `associate_resource_to_profile` (client `route53profiles`)
- IAM actions: `route53profiles:AssociateResourceToProfile`

Request (`AssociateResourceToProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | body | yes | length 1..64 | ID of the Profile. |
| `ResourceArn` | string | body | yes | length 1..255 | Amazon resource number, ARN, of the resource to associate. Either a private hosted zone, DNS Firewall rule group, Resolver rule, or an interface VPC endpoint. |
| `Name` | string | body | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name for the resource association. |
| `ResourceProperties` | string | body | no |  | If you are adding a DNS Firewall rule group, include also a priority. The priority indicates the processing order for the rule groups, starting with the priority assinged the lowest value.<br>The allowed values for priority are between 100 and 9900. |

Response (`AssociateResourceToProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileResourceAssociation` | [ProfileResourceAssociation](shapes-1.md#profileresourceassociation) | body |  | Infromation about the `AssociateResourceToProfile`, including a status message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProfile`

- Creates an empty Route 53 Profile.
- HTTP: `POST /profile` (success 200)
- CLI: `aws route53profiles create-profile`
- boto3: `create_profile` (client `route53profiles`)
- IAM actions: `route53profiles:CreateProfile`, `route53profiles:TagResource`

Request (`CreateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | A name for the Profile. |
| `ClientToken` | string | body | yes | length 1..255 | `ClientToken` is an idempotency token that ensures a call to `CreateProfile` completes only once. You choose the value to pass. For example, an issue might prevent you from getting a response from `CreateProfile`. In this case, safely retry your call to `CreateProfile` by using the same `CreateProfile` parameter value. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of the tag keys and values that you want to associate with the Route 53 Profile. |

Response (`CreateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Profile` | [Profile](shapes-1.md#profile) | body |  | The Profile that you just created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProfile`

- Deletes the specified Route 53 Profile. Before you can delete a profile, you must first disassociate it from all VPCs.
- HTTP: `DELETE /profile/{ProfileId}` (success 200)
- CLI: `aws route53profiles delete-profile`
- boto3: `delete_profile` (client `route53profiles`)
- IAM actions: `route53profiles:DeleteProfile`
- Idempotent

Request (`DeleteProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | uri | yes | length 1..64 | The ID of the Profile that you want to delete. |

Response (`DeleteProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Profile` | [Profile](shapes-1.md#profile) | body |  | Information about the `DeleteProfile` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateProfile`

- Dissociates a specified Route 53 Profile from the specified VPC.
- HTTP: `DELETE /profileassociation/Profileid/{ProfileId}/resourceid/{ResourceId}` (success 200)
- CLI: `aws route53profiles disassociate-profile`
- boto3: `disassociate_profile` (client `route53profiles`)
- IAM actions: `route53profiles:DisassociateProfile`
- Idempotent

Request (`DisassociateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | uri | yes | length 1..64 | ID of the Profile. |
| `ResourceId` | string | uri | yes | length 1..64 | The ID of the VPC. |

Response (`DisassociateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileAssociation` | [ProfileAssociation](shapes-1.md#profileassociation) | body |  | Information about the `DisassociateProfile` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateResourceFromProfile`

- Dissoaciated a specified resource, from the Route 53 Profile.
- HTTP: `DELETE /profileresourceassociation/profileid/{ProfileId}/resourcearn/{ResourceArn}` (success 200)
- CLI: `aws route53profiles disassociate-resource-from-profile`
- boto3: `disassociate_resource_from_profile` (client `route53profiles`)
- IAM actions: `route53profiles:DisassociateResourceFromProfile`
- Idempotent

Request (`DisassociateResourceFromProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | uri | yes | length 1..64 | The ID of the Profile. |
| `ResourceArn` | string | uri | yes | length 1..255 | The Amazon Resource Name (ARN) of the resource. |

Response (`DisassociateResourceFromProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileResourceAssociation` | [ProfileResourceAssociation](shapes-1.md#profileresourceassociation) | body |  | Information about the `DisassociateResourceFromProfile` request, including the status of the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetProfile`

- Returns information about a specified Route 53 Profile, such as whether whether the Profile is shared, and the current status of the Profile.
- HTTP: `GET /profile/{ProfileId}` (success 200)
- CLI: `aws route53profiles get-profile`
- boto3: `get_profile` (client `route53profiles`)
- IAM actions: `route53profiles:GetProfile`
- Read-only

Request (`GetProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | uri | yes | length 1..64 | ID of the Profile. |

Response (`GetProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Profile` | [Profile](shapes-1.md#profile) | body |  | Information about the Profile, including the status of the Profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetProfileAssociation`

- Retrieves a Route 53 Profile association for a VPC. A VPC can have up to two Profile associations, and a Profile can be associated with up to 1,000 VPCs.
- HTTP: `GET /profileassociation/{ProfileAssociationId}` (success 200)
- CLI: `aws route53profiles get-profile-association`
- boto3: `get_profile_association` (client `route53profiles`)
- IAM actions: `route53profiles:GetProfileAssociation`
- Read-only

Request (`GetProfileAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileAssociationId` | string | uri | yes | length 1..64 | The identifier of the association you want to get information about. |

Response (`GetProfileAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileAssociation` | [ProfileAssociation](shapes-1.md#profileassociation) | body |  | Information about the Profile association that you specified in a `GetProfileAssociation` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetProfileResourceAssociation`

- Returns information about a specified Route 53 Profile resource association.
- HTTP: `GET /profileresourceassociation/{ProfileResourceAssociationId}` (success 200)
- CLI: `aws route53profiles get-profile-resource-association`
- boto3: `get_profile_resource_association` (client `route53profiles`)
- IAM actions: `route53profiles:GetProfileResourceAssociation`
- Read-only

Request (`GetProfileResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileResourceAssociationId` | string | uri | yes | length 1..64 | The ID of the profile resource association that you want to get information about. |

Response (`GetProfileResourceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileResourceAssociation` | [ProfileResourceAssociation](shapes-1.md#profileresourceassociation) | body |  | Information about the Profile resource association that you specified in a `GetProfileResourceAssociation` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfileAssociations`

- Lists all the VPCs that the specified Route 53 Profile is associated with.
- HTTP: `GET /profileassociations` (success 200)
- CLI: `aws route53profiles list-profile-associations`
- boto3: `list_profile_associations` (client `route53profiles`)
- IAM actions: `route53profiles:ListProfileAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProfileAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListProfileAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceId` | string | query `resourceId` | no | length 1..64 | ID of the VPC. |
| `ProfileId` | string | query `profileId` | no | length 1..64 | ID of the Profile. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of objects that you want to return for this request. If more objects are available, in the response, a `NextToken` value, which you can use in a subsequent call to get the next batch of objects, is provided.<br>If you don't specify a value for `MaxResults`, up to 100 objects are returned. |
| `NextToken` | string | query `nextToken` | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, at most the number of objects specified by `MaxResults` is returned. If more objects are available for retrieval, a `NextToken` value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListProfileAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileAssociations` | list<[ProfileAssociation](shapes-1.md#profileassociation)> | body |  | A complex type that containts settings information about the profile's VPC associations. |
| `NextToken` | string | body |  | If more than `MaxResults` profile associations match the specified criteria, you can submit another `ListProfileAssociations` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfileResourceAssociations`

- Lists all the resource associations for the specified Route 53 Profile.
- HTTP: `GET /profileresourceassociations/profileid/{ProfileId}` (success 200)
- CLI: `aws route53profiles list-profile-resource-associations`
- boto3: `list_profile_resource_associations` (client `route53profiles`)
- IAM actions: `route53profiles:ListProfileResourceAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProfileResourceAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListProfileResourceAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileId` | string | uri | yes | length 1..64 | The ID of the Profile. |
| `ResourceType` | string | query `resourceType` | no |  | ID of a resource if you want information on only one type. |
| `ResourceArn` | string | query `resourceArn` | no | length 1..255 | The Amazon Resource Name (ARN) of a resource. If you specify this parameter, only the association with that resource is returned. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of objects that you want to return for this request. If more objects are available, in the response, a `NextToken` value, which you can use in a subsequent call to get the next batch of objects, is provided.<br>If you don't specify a value for `MaxResults`, up to 100 objects are returned. |
| `NextToken` | string | query `nextToken` | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, at most the number of objects specified by `MaxResults` is returned. If more objects are available for retrieval, a `NextToken` value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListProfileResourceAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileResourceAssociations` | list<[ProfileResourceAssociation](shapes-1.md#profileresourceassociation)> | body |  | Information about the profile resource association that you specified in a `GetProfileResourceAssociation` request. |
| `NextToken` | string | body |  | If more than `MaxResults` resource associations match the specified criteria, you can submit another `ListProfileResourceAssociations` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfiles`

- Lists all the Route 53 Profiles associated with your Amazon Web Services account.
- HTTP: `GET /profiles` (success 200)
- CLI: `aws route53profiles list-profiles`
- boto3: `list_profiles` (client `route53profiles`)
- IAM actions: `route53profiles:ListProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProfileSummaries`, pageSize `MaxResults`
- Read-only

Request (`ListProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of objects that you want to return for this request. If more objects are available, in the response, a `NextToken` value, which you can use in a subsequent call to get the next batch of objects, is provided.<br>If you don't specify a value for `MaxResults`, up to 100 objects are returned. |
| `NextToken` | string | query `nextToken` | no |  | For the first call to this list request, omit this value.<br>When you request a list of objects, at most the number of objects specified by `MaxResults` is returned. If more objects are available for retrieval, a `NextToken` value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request. |

Response (`ListProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileSummaries` | list<[ProfileSummary](shapes-1.md#profilesummary)> | body |  | Summary information about the Profiles. |
| `NextToken` | string | body |  | If more than `MaxResults` resource associations match the specified criteria, you can submit another `ListProfiles` request to get the next group of results. In the next request, specify the value of `NextToken` from the previous response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags that you associated with the specified resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws route53profiles list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `route53profiles`)
- IAM actions: `route53profiles:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to list the tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 0..200 | The tags that are associated with the resource that you specified in the `ListTagsForResource` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tags to a specified resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws route53profiles tag-resource`
- boto3: `tag_resource` (client `route53profiles`)
- IAM actions: `route53profiles:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to add tags to. |
| `Tags` | map<string, string> | body | yes | length 0..200 | The tags that you want to add to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from a specified resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws route53profiles untag-resource`
- boto3: `untag_resource` (client `route53profiles`)
- IAM actions: `route53profiles:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..255 | The Amazon Resource Name (ARN) for the resource that you want to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The tags that you want to remove to the specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProfileAssociation`

- Updates the name or priority of the specified Route 53 Profile association with a VPC. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. Only the account that created the association can update it.<br>When you change the priority, the association status is `UPDATING` until the change propagates, and then `COMPLETE`. While the status is `UPDATING`, Route 53 VPC Resolver might still use the previous priority for some queries. When the status is `COMPLETE`, the new priority applies to all queries from the VPC.<br>The request fails with a `ValidationException` if another Profile association for the VPC already uses the priority that you specify, or if the priority is outside the range 100–9900.<br>You can update an association whose status is `CREATING`, `UPDATING`, or `COMPLETE`. The request fails with a `ConflictException` if the association status is `DELETING`, `DELETED`, or `FAILED`, or if the account that owns the association is inactive.
- HTTP: `PATCH /profileassociation/{ProfileAssociationId}` (success 200)
- CLI: `aws route53profiles update-profile-association`
- boto3: `update_profile_association` (client `route53profiles`)
- IAM actions: `route53profiles:UpdateProfileAssociation`
- Idempotent

Request (`UpdateProfileAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileAssociationId` | string | uri | yes | length 1..64 | The ID of the Profile association to update. |
| `Name` | string | body | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | The name of the Profile association. |
| `Priority` | integer | body | no | range 100..9900 | The new priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value.<br>The priority must be unique among the Profile associations for the VPC. |

Response (`UpdateProfileAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileAssociation` | [ProfileAssociation](shapes-1.md#profileassociation) | body |  | Information about the `UpdateProfileAssociation` request, including a status message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProfileResourceAssociation`

- Updates the specified Route 53 Profile resourse association.
- HTTP: `PATCH /profileresourceassociation/{ProfileResourceAssociationId}` (success 200)
- CLI: `aws route53profiles update-profile-resource-association`
- boto3: `update_profile_resource_association` (client `route53profiles`)
- IAM actions: `route53profiles:UpdateProfileResourceAssociation`

Request (`UpdateProfileResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProfileResourceAssociationId` | string | uri | yes | length 1..64 | ID of the resource association. |
| `Name` | string | body | no | length 0..64; pattern `^(?!^[0-9]+$)([a-zA-Z0-9\-_' ']+)$` | Name of the resource association. |
| `ResourceProperties` | string | body | no |  | If you are adding a DNS Firewall rule group, include also a priority. The priority indicates the processing order for the rule groups, starting with the priority assinged the lowest value.<br>The allowed values for priority are between 100 and 9900. |

Response (`UpdateProfileResourceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProfileResourceAssociation` | [ProfileResourceAssociation](shapes-1.md#profileresourceassociation) | body |  | Information about the `UpdateProfileResourceAssociation` request, including a status message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53profiles.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53profiles/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53profiles/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
