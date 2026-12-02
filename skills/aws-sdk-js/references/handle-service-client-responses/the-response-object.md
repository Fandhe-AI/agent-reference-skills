---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-response-object.html
---

# Handle service client responses

## Signature / Usage

After a service client method has been called, it returns a response object instance of an interface with the name associated with the client method. For example, if you use the {{ AbcCommand}} client method, the response object is of {{AbcResponse}} (interface) type.

### Access data returned in the response

The response object contains the data, as properties, returned by the service request.

In [Create service client requests](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-request-object.html), the ` ListTablesCommand` command returned the table names in the `TableNames` property of the response.

### Access error information

If a command fails, it throws an exception. The following code snippet shows a way of handling a service exception.

```javascript
try {
  await client.send({{someCommand}});
} catch (e) {
  if (e.name === "{{InvalidSignatureException}}") {
    // Handle InvalidSignatureException
  } else if (e.name === "{{ResourceNotFoundException}}") {
    // Handle ResourceNotFoundException
  } else if (e.name === "{{FooServiceException}}") {
    // Handle all other server-side exceptions from Foo service
  } else {
    // Handle errors from SDK
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-response-object.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/the-response-object.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- The `{{...}}` names in the snippet are placeholders as written in the source page; the snippet is not runnable as is.

## Related

- [handle-service-client-responses](./README.md)
- [Create service client requests](../create-service-client-requests/the-request-object.md)
