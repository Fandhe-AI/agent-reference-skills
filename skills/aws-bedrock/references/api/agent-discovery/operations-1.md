---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-discovery/service/2022-07-26/agent-discovery-2022-07-26.json
---

# Agent Discovery operations (agent-discovery)

## Signature / Usage

Operations of `agent-discovery` (sdkId `Agent Discovery`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `SearchPublicRecords`

- Search public agent records across the authoritative + crawler indexes. Hybrid keyword + neural ranking, merged and fused (weighted RRF), with filters, org governance policy, and descriptor-visibility enforcement applied server-side. Public, authenticated (D-1).
- HTTP: `POST /records/search`
- CLI: `aws agent-discovery search-public-records`
- boto3: `search_public_records` (client `agent-discovery`)
- IAM actions: `agent-discovery:SearchPublicRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `records`
- Read-only

Request (`SearchPublicRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `searchQuery` | string | body | no | length 0..1024 | Free-text natural-language query (ARD `text`). Drives semantic + lexical ranking. |
| `filters` | document | body | no |  | Structured filter narrowing the results, in the grammar of Agent Registry's SearchDiscoverableRegistryRecords `filters`: `$eq`, `$ne` and `$in` on a field, with `$and` or `$or` over single-condition objects, never nested. Fields are `identifier`, `domain`, `recordType`, `descriptorType`, `provenance` and `recordVersion`, and `identifier` also takes `$prefix`. For example `{"recordType": {"$eq": "AGENT"}}` or `{"$or": [{"recordType": {"$eq": "MCP"}}, {"domain": {"$eq": "acme.com"}}]}`.<br>Limits, the same ones Agent Registry applies: at most 10 conditions, `$in` takes 1-25 values, values are strings of 1-512 characters, and `{}` is invalid. A `document` can't carry `@length`, so the service enforces these and answers a filter past them with a ValidationException, as Agent Registry does. |
| `maxResults` | integer | body | no | range 1..100 | Max records per page. Default 20, max 100. |
| `nextToken` | string | body | no | length 1..2048 | Opaque composite-cursor pagination token (O-DM12). |

Response (`SearchPublicRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `records` | list<[PublicRecord](shapes-1.md#publicrecord)> | body |  | The records that match the search, most relevant first. |
| `nextToken` | string | body | length 1..2048 | The token to pass in a later request to get the next page of results. Absent when there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SearchPublicRecords`, lines 1070-1120 of the model file, verbatim): To search for agents by keyword

```json
          {
            "title": "To search for agents by keyword",
            "documentation": "The following example searches public records for flight booking agents and returns the first match.",
            "input": {
              "searchQuery": "book a flight",
              "filters": {
                "recordType": {
                  "$eq": "AGENT"
                }
              },
              "maxResults": 1
            },
            "output": {
              "records": [
                {
                  "identifier": {
                    "uri": "urn:air:example.com:flight-booking:agent"
                  },
                  "displayName": "Flight Booking Agent",
                  "description": "Searches and books flights for a traveler.",
                  "recordType": "AGENT",
                  "domain": "example.com",
                  "descriptors": {
                    "a2aAgentCard": {
                      "version": "0.3.0",
                      "source": {
                        "fromUrl": {
                          "url": "https://example.com/.well-known/agent-card.json"
                        }
                      }
                    }
                  },
                  "trustManifests": [
                    {
                      "contributor": "did:web:agent-registry.global.api.aws",
                      "provenance": [
                        {
                          "relation": "publishedFrom",
                          "sourceId": "urn:air:example.com:flight-booking:agent"
                        }
                      ]
                    }
                  ],
                  "recordVersion": "1.0.0",
                  "createdAt": 1767225600,
                  "updatedAt": 1767225600
                }
              ],
              "nextToken": "MQ"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-discovery/service/2022-07-26/agent-discovery-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-discovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/agent-discovery/2022-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-discovery/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
