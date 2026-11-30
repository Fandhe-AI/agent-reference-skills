---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/api-design-overview
---

# API design overview

In the Design phase you define the requirements for your API in an OpenAPI document or a GraphQL schema, which serves as the source of truth throughout the API lifecycle (development, publishing, monitoring). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### OpenAPI document (fragment)

An OpenAPI document describes a RESTful API in JSON or YAML (base path, paths and verbs, headers, query parameters, content types, response models). This fragment describes Apigee's hello world sample (the `...` is in the source):

```text
openapi: 3.0.0
info:
  description: OpenAPI Specification for the Apigee mock target service endpoint.
  version: 1.0.0
  title: Mock Target API
paths:
  /:
    get:
      summary: View personalized greeting
      operationId: View a personalized greeting
      description: View a personalized greeting for the specified or guest user.
      parameters:
        - name: user
          in: query
          description: Your user name.
          required: false
          schema:
            type: string
      responses:
        "200":
          description: Success
  /help:
    get:
      summary: Get help
      operationId: Get help
      description: View help information about available resources in HTML format.
      responses:
        "200":
          description: Success
...
```

### GraphQL schema

A GraphQL schema describes the data available for a client to query; this example defines the entry point (Query type), write operations (Mutation type) and data types:

```text
type Query {
  Greeting: String
  students: [Student]
}
type Mutation {
  createStudent(firstName: String!, lastName: String!): Student!
}
type Subscription {
  newStudent: Student!
}
type Student {
  Id: ID!
  firstName: String!
  lastName: String!
  password: String!
  collegeId: String!
}
```

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Apigee supports OpenAPI Specification 3.0, though a subset of features is not yet supported (see Apigee known issues, filter by release "Integrated portal").
- If you edit an OpenAPI or GraphQL document, manually edit the related artifacts (the API proxy and the API products that expose its resources) and regenerate the API reference documentation. If you delete a document, manually delete the related artifacts, edit API products to remove the related resources, and regenerate the reference documentation.
- You can create an API proxy from an OpenAPI document with the Create Proxy Wizard (paths, parameters, conditional flows and target endpoints are generated automatically); then add features such as OAuth security, rate limiting and caching.
- When you publish your API you take a snapshot of the OpenAPI document to generate API reference documentation; the snapshot represents a specific revision of the document.
- GraphQL benefits listed by the source: a single endpoint for all fields of an operation, a query language that avoids over- and under-fetching, and parallel processing of queries.
- The sample GraphQL schema is shown as in the source, including a `password` field on `Student`; it is only an illustrative schema.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/api-design-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [publish-api.md](./publish-api.md)
- [create-api-products.md](./create-api-products.md)
