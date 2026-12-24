---
source: https://docs.cloud.google.com/bigquery/docs/pipeline-property-graphs
---

# Pipeline property graphs

A BigQuery pipeline can define one BigQuery Graph property graph in `definitions/graph.yaml`. BigQuery compiles it into `CREATE OR REPLACE PROPERTY GRAPH` and runs it in dependency order after the node and edge tables.

## Signature / Usage

`workflow_settings.yaml` needs `dataformCoreVersion` 3.1.7 or later:

```yaml
defaultProject: PROJECT_ID
defaultDataset: DATASET_NAME
defaultLocation: LOCATION
dataformCoreVersion: 3.1.7
```

`definitions/graph.yaml`:

```yaml
# filename: definitions/graph.yaml
version: 0.2.0.dev0/google
tags:
  - graph
  - finance

semantic_model:
  - name: FinGraph
    description: Financial graph of people, accounts, and transfers.
    deployments:
      - name: default
        target: bigquery.googleapis.com/projects/my-project/datasets/graph_db/propertyGraphs/FinGraph

    entities:
      - name: Person
        source:
          ref: Person
        primary_key:
          - id
        description: Bank customers
        ai_context:
          synonyms:
            - customer
            - client
          examples:
            - Alice
        fields:
          - name: id
          - name: name
          - name: country
          - name: city

      - name: Account
        source:
          ref: Account
        primary_key:
          - id
        fields:
          - name: id
          - name: owner_id
          - name: balance
            description: Current account balance

      - name: Transfer
        source:
          ref: AccountTransferAccount
        primary_key:
          - id
          - to_id
          - create_time

    relationships:
      - name: OwnedByPerson
        from: Account
        to: Person
        from_columns:
          - owner_id
        to_columns:
          - id
        description: Links an account to its owner

      - name: TransferredFrom
        from: Transfer
        to: Account
        from_columns:
          - id
        to_columns:
          - id
        description: Source account of a transfer

      - name: TransferredTo
        from: Transfer
        to: Account
        from_columns:
          - to_id
        to_columns:
          - id
        description: Destination account of a transfer

    metrics:
      - name: total_balance
        entity: Account
        expression: SUM(balance)
        description: Sum of account balances
```

## Options / Props

### Top level

| Field | Required | Description |
| --- | --- | --- |
| `version` | Yes | Must be `"0.2.0.dev0/google"` |
| `semantic_model` | Yes | Single-element list with the graph definition |
| `tags` | No | Execution tags for selective runs |
| `disabled` | No | `true` keeps the task in the DAG but doesn't create the graph |
| `depend_on_dependency_assertions` | No | Adds assertions of `source.ref` actions as dependencies; default `false` |
| `job_labels` | No | BigQuery job labels for the DDL |

### `semantic_model`

| Field | Required | Description |
| --- | --- | --- |
| `name` | Yes | Task and graph name |
| `entities` | Yes | Non-empty list of node tables (`datasets` is an alias); names are unique and case-insensitive |
| `relationships` | No | Edge tables |
| `metrics` | No | Measures, compiled to `MEASURE(...)` |
| `description`, `ai_context` | No | Action metadata only |
| `deployments` | No | Single-element list of targets; default is `defaultDataset` |
| `custom_extensions` | No | Vendor objects (`vendor_name`, `data`); `vendor_name: "GOOGLE"` is rejected (3.1.7+) |

### Entities, relationships, metrics

| Object | Required fields | Notes |
| --- | --- | --- |
| Entity | `name`, `source`, `primary_key` | `source.ref` adds an upstream dependency; a qualified table string is also accepted. Without `fields` and metrics, all columns become properties |
| Field (in `fields`) | `name` | Optional `expression`, `description`, `label`, `dimension`, `datatype`, `ai_context` |
| Relationship | `name`, `from`, `to`, `from_columns`, `to_columns` | N:1; backed by the `from` entity's table. `to_columns` must match the `to` entity's `primary_key`. Model M:N with a bridge entity and two relationships |
| Metric | `name`, `entity`, `expression` | `name` must differ from every field name of the target entity. Aggregate SQL, or a derived measure defined with `AGG(SIBLING_METRIC)`; `COUNT(*)` and literal-only counts are rejected. An entity with metrics needs an explicit `fields` list |

A deployment target (no leading `//`; `GRAPH_NAME` must match `semantic_model[].name`):

```yaml
deployments:
  - name: default
    target: bigquery.googleapis.com/projects/PROJECT_ID/datasets/DATASET_NAME/propertyGraphs/GRAPH_NAME
```

## Notes

- Editing and running needs `roles/dataform.editor`, plus `roles/bigquery.dataEditor` and `roles/bigquery.jobUser`; the executing service account needs the two BigQuery roles. Pipelines in user or team folders need the matching Dataform code or team folder roles.
- Single-file graph assets fail to compile with Dataform core earlier than 3.1.4: 3.1.0 to 3.1.3 use a different schema, and earlier versions don't support `definitions/graph.yaml`.
- `Not found: Table ...` during the DDL: reference tables with `source.ref` or materialize them first. **Open in BigQuery Explorer** works only after the graph has been created.
- `snake_case` and `camelCase` property names are both accepted.
- The page's setup step asks for 3.1.7 or later, while its troubleshooting text names versions earlier than 3.1.4 as the ones that fail to compile; `custom_extensions` and `ai_context.custom` need 3.1.7.
- Source: https://docs.cloud.google.com/bigquery/docs/pipeline-property-graphs (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Conflicting official statements: the release notes of December 14, 2026 announce pipeline property graphs as generally available, while the BigQuery pipelines introduction still labels property graphs Preview.
- Source: https://docs.cloud.google.com/bigquery/docs/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/bigquery/docs/pipelines-introduction (retrieved 2026-12-24)

## Related

- [overview.md](./overview.md)
- [Graph and GQL](../graph-gql/README.md)
