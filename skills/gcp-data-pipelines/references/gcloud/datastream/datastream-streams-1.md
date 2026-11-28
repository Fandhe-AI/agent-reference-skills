---
source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams
---

# gcloud datastream streams (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud datastream streams create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DESTINATION`, `SOURCE`); the JSON examples with `"merge": {}` in the `--bigquery-destination-config` description add the comma after it (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream streams create - create a Datastream stream

SYNOPSIS
    gcloud datastream streams create (STREAM : --location=LOCATION)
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
        (--destination=DESTINATION
          (--bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
          | --gcs-destination-config=GCS_DESTINATION_CONFIG))
        (--source=SOURCE (--dataverse-source-config=DATAVERSE_SOURCE_CONFIG
          | --mongodb-source-config=MONGODB_SOURCE_CONFIG
          | --mysql-source-config=MYSQL_SOURCE_CONFIG
          | --oracle-source-config=ORACLE_SOURCE_CONFIG
          | --postgresql-source-config=POSTGRESQL_SOURCE_CONFIG
          | --salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG | --salesforce-source-config=SALESFORCE_SOURCE_CONFIG | --servicenow-source-config=SERVICENOW_SOURCE_CONFIG | --spanner-source-config=SPANNER_SOURCE_CONFIG | --sqlserver-source-config=SQLSERVER_SOURCE_CONFIG))
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--rule-sets=RULE_SETS] [--force | --validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Datastream stream. If successful, the response body contains a
    newly created instance of Operation. To get the operation result, call:
    describe OPERATION

EXAMPLES
    To create a stream with an Oracle source and a Google Cloud Storage
    destination:

        $ gcloud datastream streams create STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --oracle-source-config=source_config.json \
          --destination=DESTINATION \
          --gcs-destination-config=destination_config.json --backfill-none \
          --project=PROJECT_ID

    To create a stream with a MySQL source and a Cloud Storage destination and
    that excludes some objects from being backfilled:

        $ gcloud datastream streams create STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --mysql-source-config=source_config.json \
          --destination=DESTINATION \
          --gcs-destination-config=destination_config.json \
          --backfill-all --mysql-excluded-objects=excluded_objects.json \
          --project=PROJECT_ID

    To create a stream with an Oracle source and a BigQuery destination:

        $ gcloud datastream streams create STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --oracle-source-config=source_config.json \
          --destination=DESTINATION \
          --bigquery-destination-config=destination_config.json \
          --backfill-none \
          --project=PROJECT_ID

    To create a stream with a PostgreSQL source and a BigQuery destination:

        $ gcloud datastream streams create STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --postgresql-source-config=source_config.json \
          --destination=DESTINATION \
          --bigquery-destination-config=destination_config.json \
          --backfill-none \
          --project=PROJECT_ID

    To create a stream with a MongoDB source and a Cloud Storage destination
    and that excludes some objects from being backfilled:

        $ gcloud datastream streams create STREAM --location=us-central1 \
          --display-name=my-stream --source=SOURCE \
          --mongodb-source-config=source_config.json \
          --destination=DESTINATION \
          --gcs-destination-config=destination_config.json \
          --backfill-all --mongodb-excluded-objects=excluded_objects.json \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream resource - The stream to create. The arguments in this group can be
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

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Friendly name for the stream.

     Exactly one of these must be specified:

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

     This must be specified.

       Connection profile resource - Resource ID of the destination connection
       profile. This represents a Cloud resource. (NOTE) Some attributes are
       not given arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --destination on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --destination on the command line with a fully
          specified name;
        + provide the argument --location on the command line.

       This must be specified.

         --destination=DESTINATION
            ID of the connection_profile or fully qualified identifier for the
            connection_profile.

            To set the connection_profile attribute:
            - provide the argument --destination on the command line.

       Exactly one of these must be specified:

         --bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG
            Path to a YAML (or JSON) file containing the configuration for
            Google BigQuery Destination Config.

            The YAML (or JSON) file should be formatted as follows:

            BigQuery configuration with source hierarchy datasets and merge
            mode (merge mode is by default):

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

            BigQuery configuration with source hierarchy datasets and append
            only mode:                {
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

            BigQuery configuration with Big Lake table configuration:                {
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
            Path to a YAML (or JSON) file containing the configuration for
            Google Cloud Storage Destination Config.

            The JSON file is formatted as follows:

                 {
                 "path": "some/path",
                 "fileRotationMb":5,
                 "fileRotationInterval":"15s",
                 "avroFileFormat": {}
                 }

     This must be specified.

       Connection profile resource - Resource ID of the source connection
       profile. This represents a Cloud resource. (NOTE) Some attributes are
       not given arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --source on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --source on the command line with a fully
          specified name;
        + provide the argument --location on the command line.

       This must be specified.

         --source=SOURCE
            ID of the connection_profile or fully qualified identifier for the
            connection_profile.

            To set the connection_profile attribute:
            - provide the argument --source on the command line.

       Exactly one of these must be specified:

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
            Path to a YAML (or JSON) file containing the configuration for
            MySQL Source Config.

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
            Path to a YAML (or JSON) file containing the configuration for
            Oracle Source Config.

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
                    "changeStreamName": "SAMPLE_CHANGE_STREAM_NAME",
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

OPTIONAL FLAGS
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

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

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

     At most one of these can be specified:

       --force
          Create the stream without validating it.

       --validate-only
          Only validate the stream, but do not create any resources. The
          default is false.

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

        $ gcloud beta datastream streams create
```

### gcloud datastream streams delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream streams delete - delete a Datastream stream

SYNOPSIS
    gcloud datastream streams delete (STREAM : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a stream.

EXAMPLES
    To delete a stream:

        $ gcloud datastream streams delete STREAM --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream resource - Stream resource - Stream to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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
          The location of the resources.

          To set the location attribute:
          + provide the argument stream on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream streams delete
```

### gcloud datastream streams describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STREAM_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud datastream streams describe - show details about a Datastream stream
        resource

SYNOPSIS
    gcloud datastream streams describe (STREAM : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a Datastream stream resource.

EXAMPLES
    To show details about a stream, run:

        $ gcloud datastream streams describe STREAM_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Stream resource - The stream you want to get the details of. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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
          The location of the resources.

          To set the location attribute:
          + provide the argument stream on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream streams describe
```

### gcloud datastream streams list

```text
NAME
    gcloud datastream streams list - list Datastream stream resources

SYNOPSIS
    gcloud datastream streams list --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Datastream stream resources.

EXAMPLES
    To list all streams in a project and location 'us-central1', run:

        $ gcloud datastream streams list --location=us-central1

REQUIRED FLAGS
     Location resource - The location you want to list the streams for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

FLAGS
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

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datastream/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/datastream/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud beta datastream streams list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud datastream streams create` | `STREAM` | POSITIONAL ARGUMENTS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream streams create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the stream. |
| `gcloud datastream streams create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly name for the stream. |
| `gcloud datastream streams create` | `--backfill-none` | REQUIRED FLAGS | Do not automatically backfill any objects. |
| `gcloud datastream streams create` | `--backfill-all` | REQUIRED FLAGS | Automatically backfill objects included in the stream source configuration. |
| `gcloud datastream streams create` | `--mongodb-excluded-objects=MONGODB_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the MongoDB data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--mysql-excluded-objects=MYSQL_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the MySQL data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--oracle-excluded-objects=ORACLE_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the Oracle data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--postgresql-excluded-objects=POSTGRESQL_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the PostgreSQL data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--saas-excluded-objects=SAAS_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the SaaS data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--salesforce-excluded-objects=SALESFORCE_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the Salesforce data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--spanner-excluded-objects=SPANNER_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the Spanner data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--sqlserver-excluded-objects=SQLSERVER_EXCLUDED_OBJECTS` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the SQL Server data sources to avoid backfilling. |
| `gcloud datastream streams create` | `--destination=DESTINATION` | REQUIRED FLAGS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream streams create` | `--bigquery-destination-config=BIGQUERY_DESTINATION_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Google BigQuery Destination Config. |
| `gcloud datastream streams create` | `--gcs-destination-config=GCS_DESTINATION_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Google Cloud Storage Destination Config. |
| `gcloud datastream streams create` | `--source=SOURCE` | REQUIRED FLAGS | ID of the connection\_profile or fully qualified identifier for the connection\_profile. |
| `gcloud datastream streams create` | `--dataverse-source-config=DATAVERSE_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Dataverse Source Config. |
| `gcloud datastream streams create` | `--mongodb-source-config=MONGODB_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for MongoDB Source Config. |
| `gcloud datastream streams create` | `--mysql-source-config=MYSQL_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for MySQL Source Config. |
| `gcloud datastream streams create` | `--oracle-source-config=ORACLE_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Oracle Source Config. |
| `gcloud datastream streams create` | `--postgresql-source-config=POSTGRESQL_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for PostgreSQL Source Config. |
| `gcloud datastream streams create` | `--salesforce-marketing-cloud-source-config=SALESFORCE_MARKETING_CLOUD_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Salesforce Marketing Cloud Source Config. |
| `gcloud datastream streams create` | `--salesforce-source-config=SALESFORCE_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Salesforce Source Config. |
| `gcloud datastream streams create` | `--servicenow-source-config=SERVICENOW_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for ServiceNow Source Config. |
| `gcloud datastream streams create` | `--spanner-source-config=SPANNER_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for Spanner Source Config. |
| `gcloud datastream streams create` | `--sqlserver-source-config=SQLSERVER_SOURCE_CONFIG` | REQUIRED FLAGS | Path to a YAML (or JSON) file containing the configuration for SQL Server Source Config. |
| `gcloud datastream streams create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream streams create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud datastream streams create` | `--rule-sets=RULE_SETS` | OPTIONAL FLAGS | Path to a JSON file containing a list of rule sets to be applied to the stream. |
| `gcloud datastream streams create` | `--force` | OPTIONAL FLAGS | Create the stream without validating it. |
| `gcloud datastream streams create` | `--validate-only` | OPTIONAL FLAGS | Only validate the stream, but do not create any resources. |
| `gcloud datastream streams delete` | `STREAM` | POSITIONAL ARGUMENTS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream streams delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream streams delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream streams describe` | `STREAM` | POSITIONAL ARGUMENTS | ID of the stream or fully qualified identifier for the stream. |
| `gcloud datastream streams describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resources. |
| `gcloud datastream streams describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream streams list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud datastream streams list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud datastream streams list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud datastream streams list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud datastream streams list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud datastream streams list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud datastream streams list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`destination`, `source`) are written as placeholders (`DESTINATION`, `SOURCE`), also in their descriptions.
- Corrected from the official docs: the two JSON examples with merge mode in the `--bigquery-destination-config` description ("BigQuery configuration with source hierarchy datasets and merge mode" and "BigQuery configuration with single target dataset and merge mode") write `"merge": {}` and `"dataFreshness": "3600s"` on consecutive lines without a comma between them, so neither `json.loads` nor `googlecloudsdk.core.yaml.load` (which `api_lib/datastream/util.py` of Google Cloud CLI 593.0.0 uses to read the file) can parse them ("Expecting ',' delimiter"); this page writes `"merge": {},` there, as the append-only examples write `"appendOnly": {},` (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
