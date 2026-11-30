---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/graphql
---

# GraphQL Policy: Parsing and Verifying GraphQL Requests

The GraphQL policy parses GraphQL request payloads into message flow variables, verifies the request against a GraphQL schema, or both. Use it to process only schema-conformant requests, limit the number of fragments, associate GraphQL with API products, and use the OAuth2, VerifyAPIKey, and Quota policy features as in REST. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). The full policy reference is at https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/graphql-policy.

## Signature / Usage

### Schema file

Create a GraphQL schema file with the extension `.graphql` and upload it when you create the policy (one schema per policy):

```text
type Query {
  allPersons(last: Int): [Person!]!
}

type Mutation {
  createPerson(name: String!, age: Int!): Person!
}

type Subscription {
  newPerson: Person!
}

type Person {
  name: String!
  sex: String!
  age: Int!
  posts: [Post!]!
}

type Post {
  title: String!
  author: Person!
}
```

### Add the policy

In the Apigee UI go to Proxy development > API Proxies, select the proxy, open the Develop tab, click + next to Policies, choose Mediation > GraphQL, enter a Display name and Name, and select **Import GraphQL schema (.graphql)** (or **No Schema**). Then attach the policy to a PreFlow step, save, and deploy. The default name prefix is `GQL-`. The source shows these Console steps only; the policy XML is in the policy reference.

### Test the policy

Adapted (not in the official docs): removed `-k`, which turns off TLS certificate verification; the URL changed from `https://PROXY_BASEPATH/HOST_NAME` to `https://HOST_NAME/PROXY_BASEPATH` and `-H 'Content-Type: application/graphql'` added.

```bash
curl --location --request POST 'https://HOST_NAME/PROXY_BASEPATH' -H 'Content-Type: application/graphql' --data-raw 'query query_name {allPersons {name}}'
```

`HOST_NAME` is the hostname that routes to the environment where the proxy is deployed and `PROXY_BASEPATH` is the proxy basepath. The source writes the URL as `https://PROXY_BASEPATH/HOST_NAME` and describes `HOST_NAME` as "the name of your proxy, including the latest revision number". The request sends the query as `Content-Type: application/graphql`, one of the supported payload types below; without a Content-Type header, curl sends `--data-raw` as `application/x-www-form-urlencoded`. A valid request returns:

```json
{
  "query query_name {allPersons {name}}": "",
  "id": 101
}
```

A request that does not conform to the schema:

Adapted (not in the official docs): removed `-k`, which turns off TLS certificate verification; the URL changed from `https://PROXY_BASEPATH/HOST_NAME` to `https://HOST_NAME/PROXY_BASEPATH` and `-H 'Content-Type: application/graphql'` added.

```bash
curl --location --request POST 'https://HOST_NAME/PROXY_BASEPATH' -H 'Content-Type: application/graphql' --data-raw 'query ilovegql {DEADBEEF}'
```

fails validation with:

```json
{"fault":{"faultstring":"steps.graphQL.SchemaValidationFailed","detail":{"errorcode":"steps.graphQL.SchemaValidationFailed"}}}
```

### JSON payload form

For `application/json` payloads of this form, Apigee currently ignores the optional `operationName` and `variables` fields:

```text
{
"query": "...",
"operationName": "...",
"variables": { "myVariable": "someValue", ... }
}
```

## Options / Props

### GraphQL policy options

| Option | Values and meaning |
|---|---|
| `OperationType` | `query` (the GraphQL equivalent of REST `GET`), `mutation` (the GraphQL equivalent of REST `PUT`), `query_mutation` (both) |
| `MaxDepth` | Maximum depth of the query represented as a tree. Blocks deep queries so Apigee does not need very large flow variables; the payload is sent as is regardless of `MaxDepth` |
| `MaxCount` | Maximum number of fragments in the payload; prevents highly complex queries from reaching the GraphQL back end and forces clients to break logic into smaller payloads |
| `Action` | `parse`: parses the payload into flow variables (usable in policies such as JavaCallout; also verifies the payload). `verify`: verifies the payload against the uploaded schema, saving back-end CPU time. `parse_verify`: both |
| `ResourceURL` | Path to the GraphQL schema file used to verify the request |

### Supported payload types

| Payload |
|---|
| POST with `Content-Type : application/graphql` |
| POST with `Content-Type: applcation/json` (spelled this way in the source list; the note on the same page writes `application/json`) |
| GET where the payload is a query parameter |

## Notes

- Applies to Apigee and Apigee hybrid.
- Caution (source): verifying the payload against the schema is generally an expensive operation and can be CPU intensive, especially when the payload and schema are complex, resulting in significant latencies. Choose schema validation with care. You can only provide one schema per policy; add multiple GraphQL policies for multiple schemas.
- Corrected from the official docs: both test commands were `curl --location --request POST 'https://PROXY_BASEPATH/HOST_NAME' --data-raw '...' -k`; `-k` was removed.
- Corrected from the official docs: both test commands use the URL `https://PROXY_BASEPATH/HOST_NAME`, which puts the proxy basepath in the host position, and send no Content-Type, so curl posts the body as `application/x-www-form-urlencoded`, which is not one of the supported payload types. They use `https://HOST_NAME/PROXY_BASEPATH` and `-H 'Content-Type: application/graphql'`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/graphql (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction-flow-variables.md](./introduction-flow-variables.md)
