---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams
---

# gcloud datastream streams (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream streams update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`STREAM_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SOURCE`); the JSON examples with `"merge": {}` in the `--bigquery-destination-config` description add the comma after it (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream streams update - updates a Datastream stream

SYNOPSIS
    gcloud datastream streams update (STREAM : --location=LOCATION)
        [--display-name=DISPLAY_NAME] [--endpoint-mode=ENDPOINT_MODE]
        [--rule-sets=RULE_SETS] [--state=STATE]
        [--update-labels=[KEY=VALUE,...]] [--update-mask=UPDATE_MASK]
        [--backfill-none
          | --backfill-all --mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS
          | --mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS
          | --oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS
          | --postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS
          | --saas-excluded-objects=SAAS_EXCLUDED_OBJECTS
          | --salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS
          | --spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS
          | --sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--destination=DESTINATION
          --bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
          | --gcs-destination-config=GCS_DESTINATION_CONFIG]
        [--force | --validate-only]
        [--source=SOURCE --dataverse-source-config=DATAVERSE_SOURCE_CONFIG
          | --mongodb-source-config=MONGODB_SOURCE_CONFIG
          | --mysql-source-config=MYSQL_SOURCE_CONFIG
          | --oracle-source-config=ORACLE_SOURCE_CONFIG
          | --postgresql-source-config=POSTGRESQL_SOURCE_CONFIG
          | --salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG | --salesforce-source-config=SALESFORCE_SOURCE_CONFIG | --servicenow-source-config=SERVICENOW_SOURCE_CONFIG | --spanner-source-config=SPANNER_SOURCE_CONFIG | --sqlserver-source-config=SQLSERVER_SOURCE_CONFIG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Datastream stream. If successful, the response body contains a
    newly created instance of Operation. To get the operation result, call:
    describe OPERATION

EXAMPLES
    To update a stream with a new source and new display name:

        $ gcloud datastream streams update STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --update-mask=display_name,source \
          --project=PROJECT_ID

    To update a stream's state to RUNNING:

        $ gcloud datastream streams update STREAM --location=us-central1 \
          --state=RUNNING --update-mask=state \
          --project=PROJECT_ID

    To update a stream's oracle source config:

        $ gcloud datastream streams update STREAM --location=us-central1 \
          --oracle-source-config=good_oracle_cp.json \
          --update-mask=oracle_source_config.include_objects \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream resource - The stream to update. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument stream on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       STREAM
          ID of the stream or fully qualified identifier for the stream.

          To set the stream attribute:
          + provide the argument stream on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the stream.

          To set the location attribute:
          + provide the argument stream on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        Friendly name for the stream.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --rule-sets=RULE_SETS
        Path to a JSON file containing a list of rule sets to be applied to the
        stream.

            The JSON file is formatted as follows, with camelCase field naming:

            [
              {
                "objectFilter": {
                  "sourceObjectIdentifier": {
                    "oracleIdentifier": {
                      "schema": "schema1",
                      "table": "table1"
                    }
                  }
                },
                "customizationRules": [
                  {
                    "bigqueryClustering": {
                      "columns": ["COL_A"]
                    }
                  }
                ]
              },
              {
                "objectFilter": {
                  "sourceObjectIdentifier": {
                    "oracleIdentifier": {
                      "schema": "schema2",
                      "table": "table2"
                    }
                  }
                },
                "customizationRules": [
                  {
                    "bigqueryPartitioning": {
                      "timeUnitPartition": {
                        "column": "TIME_COL",
                        "partitioningTimeGranularity": "PARTITIONING_TIME_GRANULARITY_DAY"
                      }
                    }
                  }
                ]
              }
            ]

     --state=STATE
        Stream state, can be set to: "RUNNING" or "PAUSED".

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --update-mask=UPDATE_MASK
        Used to specify the fields to be overwritten in the stream resource by
        the update. If the update mask is used, then a field will be
        overwritten only if it is in the mask. If the user does not provide a
        mask then all fields will be overwritten. This is a comma-separated
        list of fully qualified names of fields, written as snake_case or
        camelCase. Example: "display_name, source_config.oracle_source_config".

     At most one of these can be specified:

       --backfill-none
          Do not automatically backfill any objects. This flag is equivalent to
          selecting the Manual backfill type in the Google Cloud console.

       Or at least one of these can be specified:

         --backfill-all
            Automatically backfill objects included in the stream source
            configuration. Specific objects can be excluded. This flag is
            equivalent to selecting the Automatic backfill type in the Google
            Cloud console.

         At most one of these can be specified:

           --mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the MongoDB data sources
              to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "databases": [
                        {
                          "database":"sample_database",
                          "collections": [
                            {
                              "collection": "sample_collection",
                              "fields": [
                                {
                                  "field": "sample_field",
                                }
                              ]
                            }
                          ]
                        }
                      ]
                    }

           --mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the MySQL data sources
              to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "mysqlDatabases": [
                        {
                          "database":"sample_database",
                          "mysqlTables": [
                            {
                              "table": "sample_table",
                              "mysqlColumns": [
                                {
                                  "column": "sample_column",
                                }
                                ]
                            }
                          ]
                        }
                      ]
                    }

           --oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the Oracle data sources
              to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "oracleSchemas": [
                        {
                          "schema": "SAMPLE",
                          "oracleTables": [
                            {
                              "table": "SAMPLE_TABLE",
                              "oracleColumns": [
                                {
                                  "column": "COL",
                                }
                              ]
                            }
                          ]
                        }
                      ]
                    }

           --postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the PostgreSQL data
              sources to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "postgresqlSchemas": [
                        {
                          "schema": "SAMPLE",
                          "postgresqlTables": [
                            {
                              "table": "SAMPLE_TABLE",
                              "postgresqlColumns": [
                                {
                                  "column": "COL",
                                }
                              ]
                            }
                          ]
                        }
                      ]
                    }

           --saas-excluded-objects=SAAS_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the SaaS data sources to
              avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "objects": [
                        {
                          "objectName": "Account",
                        }
                      ]
                    }

           --salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the Salesforce data
              sources to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "objects": [
                        {
                          "objectName": "SAMPLE",
                        },
                        {
                          "objectName": "SAMPLE2",
                        }
                      ]
                    }

           --spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the Spanner data sources
              to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "schemas": [
                        {
                          "schema": "SAMPLE_SCHEMA",
                          "tables": [
                            {
                              "table": "SAMPLE_TABLE",
                              "columns": [
                                {
                                  "column": "SAMPLE_COLUMN",
                                }
                              ]
                            }
                          ]
                        }
                      ]
                    }

           --sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS
              Path to a YAML (or JSON) file containing the SQL Server data
              sources to avoid backfilling.

              The JSON file is formatted as follows, with camelCase field
              naming:

                    {
                      "schemas": [
                        {
                          "schema": "SAMPLE",
                          "tables": [
                            {
                              "table": "SAMPLE_TABLE",
                              "columns": [
                                {
                                  "column": "COL",
                                }
                              ]
                            }
                          ]
                        }
                      ]
                    }

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud datastream streams update STREAM_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud datastream streams update STREAM_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     Connection profile resource - Resource ID of the destination connection
     profile. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --destination on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --destination on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --destination=DESTINATION
        ID of the connection_profile or fully qualified identifier for the
        connection_profile.

        To set the connection_profile attribute:
        * provide the argument --destination on the command line.

     At most one of these can be specified:

       --bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
          Path to a YAML (or JSON) file containing the configuration for Google
          BigQuery Destination Config.

          The YAML (or JSON) file should be formatted as follows:

          BigQuery configuration with source hierarchy datasets and merge mode
          (merge mode is by default):

              {
                "sourceHierarchyDatasets": {
                  "datasetTemplate": {
                    "location": "us-central1",
                    "datasetIdPrefix": "my_prefix",
                    "kmsKeyName": "projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{cryptoKey}"
                  }
                },
                "merge": {},
                "dataFreshness": "3600s"
              }

          BigQuery configuration with source hierarchy datasets and append only
          mode:              {
                "sourceHierarchyDatasets": {
                  "datasetTemplate": {
                    "location": "us-central1",
                    "datasetIdPrefix": "my_prefix",
                    "kmsKeyName": "projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{cryptoKey}"
                  }
                },
                "appendOnly": {}
              }

          BigQuery configuration with single target dataset and merge mode:

              {
                "singleTargetDataset": {
                  "datasetId": "projectId:my_dataset"
                },
                "merge": {},
                "dataFreshness": "3600s"
              }

          BigQuery configuration with Big Lake table configuration:              {
                "singleTargetDataset": {
                  "datasetId": "projectId:datasetId"
                },
                "appendOnly": {},
                "blmtConfig": {
                  "bucket": "bucketName",
                  "tableFormat": "ICEBERG",
                  "fileFormat": "PARQUET",
                  "connectionName": "projectId.region.connectionName",
                  "rootPath": "/root"
                }
              }

       --gcs-destination-config=GCS_DESTINATION_CONFIG
          Path to a YAML (or JSON) file containing the configuration for Google
          Cloud Storage Destination Config.

          The JSON file is formatted as follows:

               {
               "path": "some/path",
               "fileRotationMb":5,
               "fileRotationInterval":"15s",
               "avroFileFormat": {}
               }

     At most one of these can be specified:

       --force
          Update the stream without validating it.

       --validate-only
          Only validate the stream, but do not update any resources. The
          default is false.

     Connection profile resource - Resource ID of the source connection
     profile. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --source on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --source=SOURCE
        ID of the connection_profile or fully qualified identifier for the
        connection_profile.

        To set the connection_profile attribute:
        * provide the argument --source on the command line.

     At most one of these can be specified:

       --dataverse-source-config=DATAVERSE_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          Dataverse Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "pollingInterval": "300s",
                  "includeObjects": {},
                  "excludeObjects": {
                    "objects": [
                      {
                        "objectName": "Account",
                        "properties": [
                          {
                            "propertyName": "name",
                          }
                        ]
                      }
                    ]
                  }
                }

       --mongodb-source-config=MONGODB_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          MongoDB Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects": {
                    "databases": [
                      {
                        "database": "sampleDb",
                        "collections": [
                          {
                            "collection": "sampleCollection",
                            "fields": [
                              {
                                "field": "SAMPLE_FIELD",
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                }

       --mysql-source-config=MYSQL_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for MySQL
          Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects":  {
                    "mysqlDatabases": [
                        {
                          "database":"sample_database",
                          "mysqlTables": [
                            {
                              "table": "sample_table",
                              "mysqlColumns": [
                                {
                                  "column": "sample_column",
                                }
                               ]
                            }
                          ]
                        }
                      ]
                    }
                }

       --oracle-source-config=ORACLE_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for Oracle
          Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects": {
                    "oracleSchemas": [
                      {
                        "schema": "SAMPLE",
                        "oracleTables": [
                          {
                            "table": "SAMPLE_TABLE",
                            "oracleColumns": [
                              {
                                "column": "COL",
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  }
                }

       --postgresql-source-config=POSTGRESQL_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          PostgreSQL Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects": {
                    "postgresqlSchemas": [
                      {
                        "schema": "SAMPLE",
                        "postgresqlTables": [
                          {
                            "table": "SAMPLE_TABLE",
                            "postgresqlColumns": [
                              {
                                "column": "COL",
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  "replicationSlot": "SAMPLE_REPLICATION_SLOT",
                  "publication": "SAMPLE_PUBLICATION"
                }

       --salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          Salesforce Marketing Cloud Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "pollingInterval": "300s",
                  "fullRefreshPollingInterval": "86400s",
                  "includeObjects": {},
                  "excludeObjects": {
                    "objects": [
                      {
                        "objectName": "Subscriber",
                        "properties": [
                          {
                            "propertyName": "EmailAddress",
                          }
                        ]
                      }
                    ]
                  }
                }

       --salesforce-source-config=SALESFORCE_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          Salesforce Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "pollingInterval": "3000s",
                  "includeObjects": {},
                  "excludeObjects": {
                    "objects": [
                      {
                        "objectName": "SAMPLE",
                        "fields": [
                          {
                            "fieldName": "SAMPLE_FIELD",
                          }
                        ]
                      }
                    ]
                  }
                }

       --servicenow-source-config=SERVICENOW_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          ServiceNow Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "pollingInterval": "300s",
                  "includeObjects": {},
                  "excludeObjects": {
                    "objects": [
                      {
                        "objectName": "incident",
                        "properties": [
                          {
                            "propertyName": "short_description",
                          }
                        ]
                      }
                    ]
                  }
                }

       --spanner-source-config=SPANNER_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for
          Spanner Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects": {
                    "schemas": [
                      {
                        "schema": "SAMPLE",
                        "tables": [
                          {
                            "table": "SAMPLE_TABLE",
                            "columns": [
                              {
                                "column": "COL",
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  "maxConcurrentCdcTasks": 1000,
                  "maxConcurrentBackfillTasks": 10,
                  "backfillDataBoostEnabled": false,
                  "fgacRole": "SAMPLE_FGAC_ROLE",
                  "spannerRpcPriority": "MEDIUM"
                }

       --sqlserver-source-config=SQLSERVER_SOURCE_CONFIG
          Path to a YAML (or JSON) file containing the configuration for SQL
          Server Source Config.

          The JSON file is formatted as follows, with camelCase field naming:

                {
                  "includeObjects": {},
                  "excludeObjects": {
                    "schemas": [
                      {
                        "schema": "SAMPLE",
                        "tables": [
                          {
                            "table": "SAMPLE_TABLE",
                            "columns": [
                              {
                                "column": "COL",
                              }
                            ]
                          }
                        ]
                      }
                    ]
                  },
                  "maxConcurrentCdcTasks": 2,
                  "maxConcurrentBackfillTasks": 10,
                  "transactionLogs": {}  # Or changeTables
                }

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream streams update
```

### gcloud beta datastream streams create

```text
NAME
    gcloud beta datastream streams create - creates a Datastream stream

SYNOPSIS
    gcloud beta datastream streams create (STREAM : --location=LOCATION)
        --display-name=DISPLAY_NAME
        (--backfill-none
          | --backfill-all --mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS
          | --mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS
          | --oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS
          | --postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS
          | --saas-excluded-objects=SAAS_EXCLUDED_OBJECTS
          | --salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS
          | --spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS
          | --sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS)
        (--destination-name=DESTINATION_NAME
          (--bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
          | --gcs-destination-config=GCS_DESTINATION_CONFIG))
        (--source-name=SOURCE_NAME
          (--dataverse-source-config=DATAVERSE_SOURCE_CONFIG
          | --mongodb-source-config=MONGODB_SOURCE_CONFIG
          | --mysql-source-config=MYSQL_SOURCE_CONFIG
          | --oracle-source-config=ORACLE_SOURCE_CONFIG
          | --postgresql-source-config=POSTGRESQL_SOURCE_CONFIG
          | --salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG | --salesforce-source-config=SALESFORCE_SOURCE_CONFIG | --servicenow-source-config=SERVICENOW_SOURCE_CONFIG | --spanner-source-config=SPANNER_SOURCE_CONFIG | --sqlserver-source-config=SQLSERVER_SOURCE_CONFIG))
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--rule-sets=RULE_SETS] [--force | --validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream streams delete

```text
NAME
    gcloud beta datastream streams delete - delete a Datastream stream

SYNOPSIS
    gcloud beta datastream streams delete (STREAM : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream streams describe

```text
NAME
    gcloud beta datastream streams describe - show details about a Datastream
        stream resource

SYNOPSIS
    gcloud beta datastream streams describe (STREAM : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream streams list

```text
NAME
    gcloud beta datastream streams list - list Datastream stream resources

SYNOPSIS
    gcloud beta datastream streams list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta datastream streams update

```text
NAME
    gcloud beta datastream streams update - updates a Datastream stream

SYNOPSIS
    gcloud beta datastream streams update (STREAM : --location=LOCATION)
        [--display-name=DISPLAY_NAME] [--endpoint-mode=ENDPOINT_MODE]
        [--rule-sets=RULE_SETS] [--state=STATE]
        [--update-labels=[KEY=VALUE,...]] [--update-mask=UPDATE_MASK]
        [--backfill-none
          | --backfill-all --mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS
          | --mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS
          | --oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS
          | --postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS
          | --saas-excluded-objects=SAAS_EXCLUDED_OBJECTS
          | --salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS
          | --spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS
          | --sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--destination-name=DESTINATION_NAME
          --bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
          | --gcs-destination-config=GCS_DESTINATION_CONFIG]
        [--force | --validate-only]
        [--source-name=SOURCE_NAME
          --dataverse-source-config=DATAVERSE_SOURCE_CONFIG
          | --mongodb-source-config=MONGODB_SOURCE_CONFIG
          | --mysql-source-config=MYSQL_SOURCE_CONFIG
          | --oracle-source-config=ORACLE_SOURCE_CONFIG
          | --postgresql-source-config=POSTGRESQL_SOURCE_CONFIG
          | --salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG | --salesforce-source-config=SALESFORCE_SOURCE_CONFIG | --servicenow-source-config=SERVICENOW_SOURCE_CONFIG | --spanner-source-config=SPANNER_SOURCE_CONFIG | --sqlserver-source-config=SQLSERVER_SOURCE_CONFIG]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream streams update` | `STREAM` | POSITIONAL ARGUMENTS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream streams update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the stream. |
| `gcloud datastream streams update` | `--display-name=DISPLAY_NAME` | FLAGS | Friendly name for the stream. |
| `gcloud datastream streams update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream streams update` | `--rule-sets=RULE_SETS` | FLAGS | Path to a JSON file containing a list of rule sets to be applied to the stream. |
| `gcloud datastream streams update` | `--state=STATE` | FLAGS | Stream state, can be set to: "RUNNING" or "PAUSED". |
| `gcloud datastream streams update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud datastream streams update` | `--update-mask=UPDATE_MASK` | FLAGS | Used to specify the fields to be overwritten in the stream resource by the update. |
| `gcloud datastream streams update` | `--backfill-none` | FLAGS | Do not automatically backfill any objects. |
| `gcloud datastream streams update` | `--backfill-all` | FLAGS | Automatically backfill objects included in the stream source configuration. |
| `gcloud datastream streams update` | `--mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the MongoDB data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the MySQL data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the Oracle data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the PostgreSQL data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--saas-excluded-objects=SAAS_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the SaaS data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the Salesforce data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the Spanner data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS` | FLAGS | Path to a YAML (or JSON) file containing the SQL Server data sources to avoid backfilling. |
| `gcloud datastream streams update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud datastream streams update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud datastream streams update` | `--destination=DESTINATION` | FLAGS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream streams update` | `--bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Google BigQuery Destination Config. |
| `gcloud datastream streams update` | `--gcs-destination-config=GCS_DESTINATION_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Google Cloud Storage Destination Config. |
| `gcloud datastream streams update` | `--force` | FLAGS | Update the stream without validating it. |
| `gcloud datastream streams update` | `--validate-only` | FLAGS | Only validate the stream, but do not update any resources. |
| `gcloud datastream streams update` | `--source=SOURCE` | FLAGS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream streams update` | `--dataverse-source-config=DATAVERSE_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Dataverse Source Config. |
| `gcloud datastream streams update` | `--mongodb-source-config=MONGODB_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for MongoDB Source Config. |
| `gcloud datastream streams update` | `--mysql-source-config=MYSQL_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for MySQL Source Config. |
| `gcloud datastream streams update` | `--oracle-source-config=ORACLE_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Oracle Source Config. |
| `gcloud datastream streams update` | `--postgresql-source-config=POSTGRESQL_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for PostgreSQL Source Config. |
| `gcloud datastream streams update` | `--salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Salesforce Marketing Cloud Source Config. |
| `gcloud datastream streams update` | `--salesforce-source-config=SALESFORCE_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Salesforce Source Config. |
| `gcloud datastream streams update` | `--servicenow-source-config=SERVICENOW_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for ServiceNow Source Config. |
| `gcloud datastream streams update` | `--spanner-source-config=SPANNER_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for Spanner Source Config. |
| `gcloud datastream streams update` | `--sqlserver-source-config=SQLSERVER_SOURCE_CONFIG` | FLAGS | Path to a YAML (or JSON) file containing the configuration for SQL Server Source Config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`source`) are written as placeholders (`SOURCE`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud datastream streams update` (added: `STREAM_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the two JSON examples with merge mode in the `--bigquery-destination-config` description ("BigQuery configuration with source hierarchy datasets and merge mode" and "BigQuery configuration with single target dataset and merge mode") write `"merge": {}` and `"dataFreshness": "3600s"` on consecutive lines without a comma between them, so neither `json.loads` nor `googlecloudsdk.core.yaml.load` (which `api_lib/datastream/util.py` of Google Cloud CLI 593.0.0 uses to read the file) can parse them ("Expecting ',' delimiter"); this page writes `"merge": {},` there, as the append-only examples write `"appendOnly": {},` (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta datastream streams create`: "Datastream beta version is deprecated. Please use\`gcloud datastream streams create command instead."; `gcloud beta datastream streams delete`: "This command has been deprecated. Use gcloud datastream streams delete instead."; `gcloud beta datastream streams describe`: "This command has been deprecated. Use gcloud datastream streams describe instead."; `gcloud beta datastream streams list`: "This command has been deprecated. Use gcloud datastream streams list instead."; `gcloud beta datastream streams update`: "Datastream beta version is deprecated. Please use\`gcloud datastream streams update command instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
