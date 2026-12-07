---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html
---

# Writing rows in Avro

## Signature / Usage

To send Avro, set `x-amz-payload-format` to `AVRO`. Avro is the more efficient format for PutRows to process, especially for large payloads. If you can choose, we recommend that you use Avro.

### Formatting an Avro payload

Send the rows as an Avro object container file (OCF):
- Send exactly one Avro object container file (OCF) with at least one row. Every data block in the file must contain at least one row.
- PutRows doesn't accept single-object encoding, the Confluent wire format, or multiple concatenated files.
- Include the writer schema in the file header. Avro libraries do this automatically when they write an object container file.

The following example uses the fastavro library for Python to write the same two rows as the JSON example to an Avro object container file.

```python
import datetime
from fastavro import parse_schema, writer

schema = parse_schema({
    "type": "record", "name": "Row",
    "fields": [
        {"name": "id", "type": "long"},
        {"name": "name", "type": ["null", "string"]},
        {"name": "signup", "type": {"type": "int", "logicalType": "date"}},
    ],
})
rows = [
    {"id": 1, "name": "Alice", "signup": datetime.date(2026, 1, 15)},
    {"id": 2, "name": "Bob", "signup": datetime.date(2026, 2, 3)},
]
with open("rows.avro", "wb") as f:
    writer(f, schema, rows)
```

To send the file, run the following command.

Adapted (not in the official docs): `$TABLE_ARN` is quoted as `"${TABLE_ARN}"` (AGENTS.md: shell examples quote expanded values).

```
aws s3tables put-rows --table-arn "${TABLE_ARN}" --payload-format AVRO --payload fileb://rows.avro
```

### Mapping Avro fields to columns

PutRows matches each field in the Avro writer schema to a column in the following order:

1. If the field has a `field-id` property, PutRows uses the column with that Iceberg field ID.

1. Otherwise, PutRows matches the field's name to a column name. If the field has an `iceberg-field-name` property, PutRows uses that name. Otherwise, it uses the field's `name`. (Not all Iceberg field names are valid Avro field names.)

1. PutRows doesn't read the table's name mapping (`schema.name-mapping.default`). To write a renamed column, use its current name or its `field-id`.

PutRows rejects a field that doesn't match a column. The same rules apply to fields of nested records at any depth.

To write a column's default value (its `write-default` in the table schema), leave the field out of the writer schema. If the column has no default, PutRows writes null to an optional column and rejects the request for a required column.
- Every row in an Avro file has a value for every field in the writer schema, so leaving out a field applies to the whole file. To write the default in only some rows, send those rows in a separate request whose writer schema leaves out the field, or write the default value in those rows.
- A null value doesn't write the default. PutRows writes null to an optional column and rejects null for a required column.
- PutRows ignores a field's `default` attribute in the writer schema.

### Nullable fields

To make a field nullable, use a union of `"null"` and one other type, in either order, such as `["null", "string"]`. PutRows doesn't accept other unions. The null branch of the union must be the string `"null"`. e.g., `["string", {"type": "null"}]` is rejected, although the Avro spec treats the object form as equivalent.

### Maps in Avro
- For maps with `string` keys, use an Avro `map`.
- For any key type, you can use an `array` with `"logicalType": "map"`. Each item is a record with two fields: the first is the key, and the second is the value.
- Map keys can't be nullable.
- As in JSON, PutRows doesn't support `geometry`, `geography`, or `variant` as map key types.
- PutRows rejects duplicate keys. Keys are compared by value, as in JSON.

## Options / Props

### Avro data types

The following table lists the Avro types that PutRows accepts for each Iceberg column type. PutRows rejects any other Avro type.

**Avro types for Iceberg column types**  

| Iceberg type | Avro type | 
| --- | --- | 
| boolean | boolean | 
| int | int | 
| long | long or int | 
| float | float | 
| double | double or float | 
| decimal(P,S) | bytes or fixed, with the decimal logical type | 
| date | int, with the date logical type | 
| time | long with the time-micros logical type, or int with the time-millis logical type | 
| timestamp, timestamp\_ns | long, with a zone-less timestamp logical type. For more information, see [Timestamps in Avro](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html#s3-tables-putrows-avro-timestamps). | 
| timestamptz, timestamptz\_ns | long, with an instant timestamp logical type. For more information, see [Timestamps in Avro](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html#s3-tables-putrows-avro-timestamps). | 
| string | string or enum | 
| uuid | fixed(16) or string, with the uuid logical type | 
| binary | bytes | 
| fixed(L) | fixed of size L. For a fixed(16) column, a fixed(16) with the uuid logical type is also accepted. | 
| geometry, geography | bytes that contain WKB | 
| variant | A record with two bytes fields, metadata and value. Both fields without logical type. | 
| unknown | null, or leave out the field | 
| struct | record | 
| list | array | 
| map | map, or an array of key-value records. For more information, see [Maps in Avro](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html#s3-tables-putrows-avro-maps). | 
| Any optional column | A union with "null", such as ["null", "string"], and a null value to write a null | 
| Any column with a default | Leave the field out of the writer schema, to write the default | 

Note the following for specific types:
- **Logical types** – Set a logical type in the writer schema, which your Avro library stores in the file header. For example, the following field is an `int` with the `date` logical type: `{"name": "d", "type": {"type": "int", "logicalType": "date"}}`. PutRows doesn't accept a plain `int` for a `date` column.
  - PutRows rejects a logical type that it doesn't recognize (e.g. a misspelled `timestamp-milis`), except on an `enum`, where the logical type annotation is ignored.
  - PutRows doesn't accept `duration` or `big-decimal` logical types.
  - The record for a variant may carry `"logicalType": "variant"`.
- **Numbers** – PutRows doesn't accept `int` or `long` for `float` or `double` columns.
- **Decimals** – The Avro decimal must fit the column without loss. Its scale can't be larger than the column's scale, and it can't have more integer digits than the column.
- **Times** – A `time` value must be a time of day: from 0 to 86,399,999 for `time-millis`, and from 0 to 86,399,999,999 for `time-micros`.
- **Enums** – PutRows writes an `enum` as the text of its symbol, and accepts it only for `string` columns.
- **UUID strings** – Use the hyphenated form, in uppercase or lowercase.
- **Variant** – Send the unshredded Parquet variant encoding.

### Timestamps in Avro

PutRows uses the logical type to tell an instant, which is a point in time relative to UTC, from a zone-less date and time.

**Avro timestamp logical types**  

| Avro logical type | Kind of value | Iceberg columns | 
| --- | --- | --- | 
| timestamp-millis, timestamp-micros, timestamp-nanos | Instant | timestamptz, timestamptz\_ns | 
| timestamp-millis, timestamp-micros, timestamp-nanos with "adjust-to-utc": false | Zone-less | timestamp, timestamp\_ns | 
| local-timestamp-millis, local-timestamp-micros, local-timestamp-nanos | Zone-less | timestamp, timestamp\_ns | 
- PutRows doesn't accept an instant for a zone-less column, or a zone-less value for a column with a time zone.
- PutRows converts milliseconds and microseconds to the column's unit.
- PutRows doesn't accept nanosecond values for microsecond columns, because the conversion would lose precision.
- Microsecond columns hold dates about 292,000 years before and after 1970. PutRows rejects a millisecond value outside that range.
- Nanosecond columns hold dates from 1677-09-21 to 2262-04-11. PutRows rejects a value outside that range.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-putrows-avro.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source passes `--table-arn $TABLE_ARN` unquoted; the example quotes it as `"${TABLE_ARN}"`, as the repository rules require for expanded shell values.

## Related

- [directly-ingest-data-into-s3-tables](./README.md)
- [Working with Apache Iceberg V3](./working-with-apache-iceberg-v3.md)
- [Replicating S3 tables](./s3-tables-replication-tables.md)
- [How S3 Tables replication works](./s3-tables-replication-how-replication-works.md)
- [Setting up S3 Tables replication](./s3-tables-replication-setting-up.md)
- [Managing S3 Tables replication](./s3-tables-replication-managing.md)
- [Disassociating a replica table from replication](./s3-tables-replication-disassociate.md)
- [Directly ingest data into S3 Tables using PutRows](./s3-tables-putrows.md)
- [How PutRows works](./s3-tables-putrows-how-it-works.md)
- [Setting up PutRows](./s3-tables-putrows-setting-up.md)
- [Writing rows with PutRows](./s3-tables-putrows-writing.md)
- [Payload formats](./s3-tables-putrows-payload-formats.md)
- [Writing rows in JSON](./s3-tables-putrows-json.md)
- [Best practices, monitoring, and troubleshooting PutRows](./s3-tables-putrows-monitoring.md)
- [S3 Tables AWS Regions, endpoints, and service quotas](./s3-tables-regions-quotas.md)
- [Making requests to S3 Tables over IPv6](./s3-tables-ipv6.md)
