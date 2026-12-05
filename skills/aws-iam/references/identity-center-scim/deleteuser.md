---
source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/deleteuser.html
---

# DeleteUser

## Signature / Usage

A user can be deleted by making a `DELETE` request to the `/Users` endpoint with an existing user ID.

### Not supported

The IAM Identity Center SCIM implementation does not support the following aspects of this API operation.
- None

### Constraints

The IAM Identity Center SCIM implementation has the following constraints for this API operation.
- None

### Examples

Following are example requests and responses for this API operation.

**Example Request**

```
DELETE https://scim.us-east-1.amazonaws.com/{tenant_id}/scim/v2/Users/9067729b3d-ee533c18-538a-4cd3-a572-63fb863ed734
User-Agent: Mozilla/5.0
Authorization: Bearer <bearer_token>
```

**Example Response**

```
HTTP/1.1 204 
Date: Tue, 31 Mar 2020 02:36:15 GMT
Content-Type: application/json
x-amzn-RequestId: abbf9e53-9ecc-46d2-8efe-104a66ff128f
```

## Options / Props

### Errors

The following IAM Identity Center SCIM implementation errors are common for this API operation.

| Error | Condition | HTTP Status Code | 
| --- | --- | --- | 
| ValidationException | Request cannot be parsed, is syntactically incorrect, or violates schema. This error also occurs if the operation is unsupported. | 400 | 
| UnauthorizedException | Authorization header is invalid or missing. This error also occurs if the tenant ID is incorrect. | 401 | 
| AccessDeniedException | Operation is not permitted based on the supplied authorization. | 403 | 
| ResourceNotFoundException | Specified user does not exist. | 404 | 
| ThrottlingException | Too many requests exceeded the limits. | 429 | 
| InternalServerException | Service failed to process the request. | 500 | 

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/deleteuser.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/developerguide/deleteuser.md; retrieved 2026-12-02; guide Document history latest entry 2024-02-07)
- The example request deletes the user with the given ID and cannot be undone; run it only against a test tenant or an ID you intend to remove.

## Related

- [identity-center-scim](./README.md)
- [CreateUser](./createuser.md)
- [GetUser](./getuser.md)
- [ListUsers](./listusers.md)
- [Limitations from SCIM specification](./limitations.md)
