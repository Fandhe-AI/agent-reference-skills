---
source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/deletegroup.html
---

# DeleteGroup

## Signature / Usage

The `DELETE` request is also available for the `/Groups` endpoint to delete existing groups using the value of the `id`.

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
DELETE https://scim.us-east-1.amazonaws.com/{tenant_id}/scim/v2/Groups/9067729b3d-f987ac4d-a175-44f0-a528-6d23c5d2ec4d
User-Agent: Mozilla/5.0
Authorization: Bearer <bearer_token>
```

**Example Response**

```
HTTP/1.1 204 
Date: Mon, 06 Apr 2020 22:21:24 GMT
Content-Type: application/json
x-amzn-RequestId: abbf9e53-9ecc-46d2-8efe-104a66ff128
```

## Options / Props

### Errors

The following IAM Identity Center SCIM implementation errors are common for this API operation.

| Error | Condition | HTTP Status Code | 
| --- | --- | --- | 
|  ValidationException  | Request cannot be parsed, is syntactically incorrect, or violates schema. This error also occurs if the operation is unsupported. | 400 | 
| UnauthorizedException | Authorization header is invalid or missing. This error also occurs if the tenant ID is incorrect. | 401 | 
| AccessDeniedException | Operation is not permitted based on the supplied authorization. | 403 | 
| ResourceNotFoundException | Specified group does not exist. | 404 | 
| ThrottlingException | Too many requests exceeded the limits. | 429 | 
| InternalServerException | Service failed to process the request. | 500 | 

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/deletegroup.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/developerguide/deletegroup.md; retrieved 2026-12-02; guide Document history latest entry 2024-02-07)
- The example request deletes the group with the given ID and cannot be undone; run it only against a test tenant or an ID you intend to remove.

## Related

- [identity-center-scim](./README.md)
- [CreateGroup](./creategroup.md)
- [GetGroup](./getgroup.md)
- [ListGroups](./listgroups.md)
- [Limitations from SCIM specification](./limitations.md)
