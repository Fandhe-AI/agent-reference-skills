---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.Querying.html
---

# Querying data in DynamoDB

## Signature / Usage

The following examples show some ways that you can use HiveQL to query data stored in DynamoDB.

These examples refer to the *ddb\_features* table in the tutorial ([Step 5: Copy data to DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.Tutorial.CopyDataToDDB.html)).

### Using aggregate functions

HiveQL provides built-in functions for summarizing data values. For example, you can use the `MAX` function to find the largest value for a selected column. The following example returns the elevation of the highest feature in the state of Colorado.

```
SELECT MAX(elev_in_ft)
FROM ddb_features
WHERE state_alpha = 'CO';
```

### Using the GROUP BY and HAVING clauses

You can use the `GROUP BY` clause to collect data across multiple records. This is often used with an aggregate function such as `SUM`, `COUNT`, `MIN`, or `MAX`. You can also use the `HAVING` clause to discard any results that do not meet certain criteria.

### Joining two DynamoDB tables

The following example maps another Hive table (*east\_coast\_states*) to a table in DynamoDB. The `SELECT` statement is a join across these two tables. The join is computed on the cluster and returned. The join does not take place in DynamoDB.

Consider a DynamoDB table named EastCoastStates that contains the following data:

```
StateName       StateAbbrev

Maine           ME
New Hampshire   NH
Massachusetts   MA
Rhode Island    RI
Connecticut     CT
New York        NY
New Jersey      NJ
Delaware        DE
Maryland        MD
Virginia        VA
North Carolina  NC
South Carolina  SC
Georgia         GA
Florida         FL
```

Let's assume the table is available as a Hive external table named east\_coast\_states:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
CREATE EXTERNAL TABLE ddb_east_coast_states (state_name STRING, state_alpha STRING)
STORED BY 'org.apache.hadoop.hive.dynamodb.DynamoDBStorageHandler'
TBLPROPERTIES ("dynamodb.table.name" = "EastCoastStates",
"dynamodb.column.mapping" = "state_name:StateName,state_alpha:StateAbbrev");
```

The following join returns the states on the East Coast of the United States that have at least three features:

```
SELECT ecs.state_name, f.feature_class, COUNT(*)
FROM ddb_east_coast_states ecs
JOIN ddb_features f on ecs.state_alpha = f.state_alpha
GROUP BY ecs.state_name, f.feature_class
HAVING COUNT(*) >= 3;
```

### Joining tables from different sources

In the following example, s3\_east\_coast\_states is a Hive table associated with a CSV file stored in Amazon S3. The *ddb\_features* table is associated with data in DynamoDB. The following example joins these two tables, returning the geographic features from states whose names begin with "New."

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
create external table s3_east_coast_states (state_name STRING, state_alpha STRING)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
LOCATION 's3://{{bucketname}}/{{path}}/{{subpath}}/';
```

```
SELECT ecs.state_name, f.feature_name, f.feature_class
FROM s3_east_coast_states ecs
JOIN ddb_features f
ON ecs.state_alpha = f.state_alpha
WHERE ecs.state_name LIKE 'New%';
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.Querying.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.Querying.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the source code blocks with display line numbers at the start of each line have the numbers removed so the statements can be copied and run. The statements themselves are unchanged.
- Omitted: the source's `GROUP BY` / `HAVING` example and its introductory sentence ("The following example returns a list of the highest elevations from states that have more than five features in the *ddb\_features* table."), because the query's condition `HAVING count(*) >= 5` also returns states with exactly five features, so the sentence and the query do not agree, and no AWS page found states which of the two is intended.
- Omitted: the "Topics" link list of the source page(s) (the category README lists the pages).
- `{{...}}` values are placeholders of the source page and are kept as written; replace them with your own values.
- The Hive statements run on an Amazon EMR cluster; the examples assume the `ddb_features` external table of the Tutorial page of the source guide (`https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EMRforDynamoDB.Tutorial.html`), which this skill does not reproduce.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [emrfordynamodb-externaltableforddb](./emrfordynamodb-externaltableforddb.md)
- [emrfordynamodb-processinghiveql](./emrfordynamodb-processinghiveql.md)
