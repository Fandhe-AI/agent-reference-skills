---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data
---

# Prepare Tabular Training Data for Classification and Regression

Requirements and import-source rules for tabular training data. By default Agent Platform uses a random split: 80% of rows for training, 10% for validation, 10% for test. A manual split or chronological split instead requires a data split column or a time column.

## Signature / Usage

### BigQuery URI format

```text
bq://<project_id>.<dataset_id>.<table_id>
```

The URI cannot contain any other special characters.

## Options / Props

### Data structure requirements

| Requirement Type | Requirement |
|---|---|
| Size | The dataset must be 100 GB or smaller. |
| # of columns | The dataset must have at least 2 and no more than 1,000 columns. The dataset must have a target and at least one feature for training the model. Ideally, your training data has many more than two columns. The maximum number of columns includes both feature and non-feature columns. |
| Target column | You must specify a target column. The target column lets Gemini Enterprise Agent Platform associate the training data with the desired result. It must not contain null values and must be either Categorical or Numerical. If it is Categorical, it must have at least 2 and no more than 500 distinct values. |
| Column name format | The column name can include any alphanumeric character or an underscore (`_`). The column name cannot begin with an underscore. |
| # of rows | The dataset must have at least 1,000 and no more than 100,000,000 rows. Depending on how many features your dataset has, 1,000 rows might not be enough to train a high-performing model. |
| Data format | Use the appropriate data format (wide or narrow) for your objective. Wide format is generally best, with every row representing one training data item (product, person, and so on). |

## Notes

- BigQuery import source: the table or view must conform to the BigQuery location requirements. If it is in a different project than the project where you're creating your Agent Platform dataset, or is backed by an external data source, add one or more roles to the Agent Platform Service Agent. You do not need to specify a schema; Agent Platform automatically infers the schema when you import your data.
- CSV import source (Cloud Storage or local computer): the first line of the first file must be a header containing the names of the columns; if the first row of a subsequent file is the same as the header, it is also treated as a header, otherwise as data. Column names can include any alphanumeric character or an underscore (_) and cannot begin with an underscore. Each file must not be larger than 10 GB; you can include multiple files, up to a maximum amount of 100 GB. The delimiter must be a comma (","). No schema is needed; Agent Platform infers it and uses the header row for column names.
- Cloud Storage bucket (for CSV from Cloud Storage, and as a staging area before importing CSV from your local computer): it must conform to the Agent Platform bucket requirements; if it is not in the same project as Agent Platform, add one or more roles to the Agent Platform Service Agent.
- Weights: by default each row is weighed equally. Add a weight column to give rows a relative weight; it must be a numeric column with values 0-10,000. Higher values indicate that the row is more important when training the model; a weight of 0 causes the row to be ignored. If you include a weight column, it must contain a value for every row.
- Specify the weight column as the `Weight` column when training the model. Custom weighting is used only for training; it does not affect the test set used for evaluation.
- If your dataset is small and you don't need more complex data types, CSV might be easier; for larger datasets that include arrays and structs, use BigQuery.
- Location, bucket and Service Agent role details: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations and https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control. BigQuery itself is covered by `gcp-bigquery`, Cloud Storage by `gcp-storage`.
- Data splits: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits; best practices: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular; data types: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-dataset.md](./create-dataset.md)
- [train-model.md](./train-model.md)
- [classification-regression-overview.md](./classification-regression-overview.md)
