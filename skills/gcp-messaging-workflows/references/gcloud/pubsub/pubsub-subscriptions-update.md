---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/update
---

# gcloud pubsub subscriptions update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub subscriptions update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`SUBSCRIPTION --project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub subscriptions update - updates an existing Cloud Pub/Sub
        subscription

SYNOPSIS
    gcloud pubsub subscriptions update SUBSCRIPTION
        [--ack-deadline=ACK_DEADLINE] [--enable-exactly-once-delivery]
        [--expiration-period=EXPIRATION_PERIOD]
        [--message-retention-duration=MESSAGE_RETENTION_DURATION]
        [--retain-acked-messages] [--update-labels=[KEY=VALUE,...]]
        [--clear-bigquery-config | [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-service-account-email=BIGQUERY_SERVICE_ACCOUNT_EMAIL
          --drop-unknown-fields --write-metadata --use-table-schema
          | --use-topic-schema] | --clear-cloud-storage-config
          | [--cloud-storage-bucket=CLOUD_STORAGE_BUCKET
          : --cloud-storage-file-datetime-format=CLOUD_STORAGE_FILE_DATETIME_FORMAT --cloud-storage-file-prefix=CLOUD_STORAGE_FILE_PREFIX --cloud-storage-file-suffix=CLOUD_STORAGE_FILE_SUFFIX --cloud-storage-max-bytes=CLOUD_STORAGE_MAX_BYTES --cloud-storage-max-duration=CLOUD_STORAGE_MAX_DURATION --cloud-storage-max-messages=CLOUD_STORAGE_MAX_MESSAGES --cloud-storage-output-format=OUTPUT_FORMAT; default="text" --cloud-storage-service-account-email=CLOUD_STORAGE_SERVICE_ACCOUNT_EMAIL --cloud-storage-use-topic-schema --cloud-storage-write-metadata]]
        [--clear-dead-letter-policy
          | --max-delivery-attempts=MAX_DELIVERY_ATTEMPTS
          [--dead-letter-topic=DEAD_LETTER_TOPIC
          : --dead-letter-topic-project=DEAD_LETTER_TOPIC_PROJECT]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-message-transforms
          | --message-transforms-file=MESSAGE_TRANSFORMS_FILE]
        [--clear-retry-policy | --max-retry-delay=MAX_RETRY_DELAY
          --min-retry-delay=MIN_RETRY_DELAY]
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL
          --push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE
          --push-endpoint=PUSH_ENDPOINT --clear-push-no-wrapper-config
          | [--push-no-wrapper : --push-no-wrapper-write-metadata]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates an existing Cloud Pub/Sub subscription.

POSITIONAL ARGUMENTS
     Subscription resource - Name of the subscription to update. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument subscription on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SUBSCRIPTION
          ID of the subscription or fully qualified identifier for the
          subscription.

          To set the subscription attribute:
          + provide the argument subscription on the command line.

FLAGS
     --ack-deadline=ACK_DEADLINE
        The number of seconds the system will wait for a subscriber to
        acknowledge receiving a message before re-attempting delivery.

     --enable-exactly-once-delivery
        Whether or not to enable exactly-once delivery on the subscription. If
        true, Pub/Sub provides the following guarantees for the delivery of a
        message with a given value of message_id on this subscription: The
        message sent to a subscriber is guaranteed not to be resent before the
        message's acknowledgment deadline expires. An acknowledged message will
        not be resent to a subscriber. Use --no-enable-exactly-once-delivery to
        disable this flag.

     --expiration-period=EXPIRATION_PERIOD
        The subscription will expire if it is inactive for the given period.
        Valid values are strings of the form INTEGER[UNIT], where UNIT is one
        of "s", "m", "h", and "d" for seconds, minutes, hours, and days,
        respectively. If the unit is omitted, seconds is assumed. This flag
        additionally accepts the special value "never" to indicate that the
        subscription will never expire.

     --message-retention-duration=MESSAGE_RETENTION_DURATION
        How long to retain unacknowledged messages in the subscription's
        backlog, from the moment a message is published. If
        --retain-acked-messages is true, this also configures the retention of
        acknowledged messages. Specify "default" to use the default value of 7
        days. The minimum is 10 minutes, and the maximum is 31 days. Valid
        values are strings of the form INTEGER[UNIT], where UNIT is one of "s",
        "m", "h", and "d" for seconds, minutes, hours, and days, respectively.
        If the unit is omitted, seconds is assumed.

     --retain-acked-messages
        Whether or not to retain acknowledged messages. If true, messages are
        not expunged from the subscription's backlog until they fall out of the
        --message-retention-duration window. Acknowledged messages are not
        retained by default. Use --no-retain-acked-messages to disable this
        flag.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       At most one of these can be specified:

         --clear-bigquery-config
            If set, clear the BigQuery config from the subscription. Use
            --no-clear-bigquery-config to disable this flag.

         Or at least one of these can be specified:

           BigQuery Config Options. The Cloud Pub/Sub service account
           associated with the enclosing subscription's parent project (i.e.,
           service-{project_number}@gcp-sa-pubsub.iam.gserviceaccount.com) must
           have permission to write to this BigQuery table.

           When updating BigQueryConfig flags, all BigQueryConfig flags must be
           specified. Otherwise, any omitted BigQueryConfig flags revert to
           their default value.

           --bigquery-table=BIGQUERY_TABLE
              A BigQuery table of the form
              {project}:{dataset_name}.{table_name} to which to write messages
              for this subscription.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --bigquery-service-account-email=BIGQUERY_SERVICE_ACCOUNT_EMAIL
              The service account email to use when writing to BigQuery. If
              unspecified, uses the Pub/Sub service agent
              (https://cloud.google.com/iam/docs/service-account-types#service-agents).

           --drop-unknown-fields
              If either --use-topic-schema or --use-table-schema is set,
              whether or not to ignore fields in the message that do not appear
              in the BigQuery table schema. Use --no-drop-unknown-fields to
              disable this flag.

           --write-metadata
              Whether or not to write message metadata including message ID,
              publish timestamp, ordering key, and attributes to BigQuery. The
              subscription name, message_id, and publish_time fields are put in
              their own columns while all other message properties other than
              data (for example, an ordering_key, if present) are written to a
              JSON object in the attributes column. Use --no-write-metadata to
              disable this flag.

           At most one of these can be specified:

             --use-table-schema
                Whether or not to use the BigQuery table schema when writing
                messages to BigQuery. Use --no-use-table-schema to disable this
                flag.

             --use-topic-schema
                Whether or not to use the schema for the subscription's topic
                (if it exists) when writing messages to BigQuery. If
                --drop-unknown-fields is not set, then the BigQuery schema must
                contain all fields that are present in the topic schema. Use
                --no-use-topic-schema to disable this flag.

       At most one of these can be specified:

         --clear-cloud-storage-config
            If set, clear the Cloud Storage config from the subscription. Use
            --no-clear-cloud-storage-config to disable this flag.

         Or at least one of these can be specified:

           Cloud Storage Config Options. The Cloud Pub/Sub service account
           associated with the enclosing subscription's parent project (i.e.,
           service-{project_number}@gcp-sa-pubsub.iam.gserviceaccount.com) must
           have permission to write to this Cloud Storage bucket and to read
           this bucket's metadata.

           When updating CloudStorageConfig flags, all CloudStorageConfig flags
           must be specified. Otherwise, any omitted CloudStorageConfig flags
           revert to their default value.

           Note that an update to the Cloud Storage config will replace it with
           a new config containing only the flags that are passed in the update
           CLI.

           --cloud-storage-bucket=CLOUD_STORAGE_BUCKET
              A Cloud Storage bucket to which to write messages for this
              subscription.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --cloud-storage-file-datetime-format=CLOUD_STORAGE_FILE_DATETIME_FORMAT
              The custom datetime format string for Cloud Storage filename. See
              the datetime format guidance
              (https://cloud.google.com/pubsub/docs/create-cloudstorage-subscription#file_names).

           --cloud-storage-file-prefix=CLOUD_STORAGE_FILE_PREFIX
              The prefix for Cloud Storage filename.

           --cloud-storage-file-suffix=CLOUD_STORAGE_FILE_SUFFIX
              The suffix for Cloud Storage filename.

           --cloud-storage-max-bytes=CLOUD_STORAGE_MAX_BYTES
              The maximum bytes that can be written to a Cloud Storage file
              before a new file is created. The value must be between 1000B and
              10GB. If the unit is omitted, KB is assumed.

           --cloud-storage-max-duration=CLOUD_STORAGE_MAX_DURATION
              The maximum duration that can elapse before a new Cloud Storage
              file is created. The value must be between 1m and 10m. Valid
              values are strings of the form INTEGER[UNIT], where UNIT is one
              of "s", "m", "h", and "d" for seconds, minutes, hours, and days,
              respectively. If the unit is omitted, seconds is assumed.

           --cloud-storage-max-messages=CLOUD_STORAGE_MAX_MESSAGES
              The maximum number of messages that can be written to a Cloud
              Storage file before a new file is created. The value must be
              greater than or equal to 1000.

           --cloud-storage-output-format=OUTPUT_FORMAT; default="text"
              The output format for data written to Cloud Storage. Values: text
              (messages will be written as raw text, separated by a newline) or
              avro (messages will be written as an Avro binary). OUTPUT_FORMAT
              must be one of: text, avro.

           --cloud-storage-service-account-email=CLOUD_STORAGE_SERVICE_ACCOUNT_EMAIL
              The service account email to use when writing to Cloud Storage.
              If unspecified, uses the Pub/Sub service agent
              (https://cloud.google.com/iam/docs/service-account-types#service-agents).

           --cloud-storage-use-topic-schema
              Whether or not to use the schema for the subscription's topic (if
              it exists) when writing messages to Cloud Storage. This has an
              effect only for subscriptions with
              --cloud-storage-output-format=avro. Use
              --no-cloud-storage-use-topic-schema to disable this flag.

           --cloud-storage-write-metadata
              Whether or not to write the subscription name, message_id,
              publish_time, attributes, and ordering_key as additional fields
              in the output. The subscription name, message_id, and
              publish_time fields are put in their own fields while all other
              message properties other than data (for example, an ordering_key,
              if present) are added as entries in the attributes map. This has
              an effect only for subscriptions with
              --cloud-storage-output-format=avro. Use
              --no-cloud-storage-write-metadata to disable this flag.

     At most one of these can be specified:

       --clear-dead-letter-policy
          If set, clear the dead letter policy from the subscription. Use
          --no-clear-dead-letter-policy to disable this flag.

       Or at least one of these can be specified:

         Dead Letter Queue Options. The Cloud Pub/Sub service account
         associated with the enclosing subscription's parent project (i.e.,
         service-{project_number}@gcp-sa-pubsub.iam.gserviceaccount.com) must
         have permission to Publish() to this topic and Acknowledge() messages
         on this subscription.

         When updating DeadLetterPolicy flags, all DeadLetterPolicy flags must
         be specified. Otherwise, any omitted DeadLetterPolicy flags revert to
         their default value.

         --max-delivery-attempts=MAX_DELIVERY_ATTEMPTS
            Maximum number of delivery attempts for any message. The value must
            be between 5 and 100. Defaults to 5. --dead-letter-topic must also
            be specified.

         Dead letter topic resource - Name of the topic to publish dead letter
         messages to. The arguments in this group can be used to specify the
         attributes of this resource.

         --dead-letter-topic=DEAD_LETTER_TOPIC
            ID of the dead-letter-topic or fully qualified identifier for the
            dead-letter-topic.

            To set the topic attribute:
            - provide the argument --dead-letter-topic on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --dead-letter-topic-project=DEAD_LETTER_TOPIC_PROJECT
            Project ID of the Google Cloud project for the dead-letter-topic.

            To set the project attribute:
            - provide the argument --dead-letter-topic on the command line
              with a fully specified name;
            - provide the argument --dead-letter-topic-project on the command
              line;
            - provide the argument --project on the command line;
            - set the property core/project.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud pubsub subscriptions update SUBSCRIPTION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud pubsub subscriptions update SUBSCRIPTION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --clear-message-transforms
          If set, clears the message transforms field. Use
          --no-clear-message-transforms to disable this flag.

       --message-transforms-file=MESSAGE_TRANSFORMS_FILE
          Path to YAML or JSON file containing message transforms.

     At most one of these can be specified:

       --clear-retry-policy
          If set, clear the retry policy from the subscription. Use
          --no-clear-retry-policy to disable this flag.

       Or at least one of these can be specified:

         Retry Policy Options. Retry policy specifies how Cloud Pub/Sub retries
         message delivery for this subscription.

         When updating RetryPolicy flags, all RetryPolicy flags must be
         specified. Otherwise, any omitted RetryPolicy flags revert to their
         default value.

         --max-retry-delay=MAX_RETRY_DELAY
            The maximum delay between consecutive deliveries of a given
            message. Value should be between 0 and 600 seconds. Defaults to 600
            seconds. Valid values are strings of the form INTEGER[UNIT], where
            UNIT is one of "s", "m", "h", and "d" for seconds, minutes, hours,
            and days, respectively. If the unit is omitted, seconds is assumed.

         --min-retry-delay=MIN_RETRY_DELAY
            The minimum delay between consecutive deliveries of a given
            message. Value should be between 0 and 600 seconds. Defaults to 10
            seconds. Valid values are strings of the form INTEGER[UNIT], where
            UNIT is one of "s", "m", "h", and "d" for seconds, minutes, hours,
            and days, respectively. If the unit is omitted, seconds is assumed.

     Push Config Options. Configuration for a push delivery endpoint.

     When updating PushConfig flags, all PushConfig flags must be specified.
     Otherwise, any omitted PushConfig flags revert to their default value.

     --push-auth-service-account=SERVICE_ACCOUNT_EMAIL
        Service account email used as the identity for the generated Open ID
        Connect token for authenticated push.

     --push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE
        Audience used in the generated Open ID Connect token for authenticated
        push. If not specified, it will be set to the push-endpoint.

     --push-endpoint=PUSH_ENDPOINT
        A URL to use as the endpoint for this subscription. This will also
        automatically set the subscription type to PUSH.

     At most one of these can be specified:

       --clear-push-no-wrapper-config
          If set, clear the NoWrapper config from the subscription. Use
          --no-clear-push-no-wrapper-config to disable this flag.

       Or at least one of these can be specified:

         NoWrapper Config Options.

         --push-no-wrapper
            When set, the message data is delivered directly as the HTTP body.
            Use --no-push-no-wrapper to disable this flag.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --push-no-wrapper-write-metadata
            When true, writes the Pub/Sub message metadata to
            x-goog-pubsub-<KEY>:<VAL> headers of the HTTP request. Writes the
            Pub/Sub message attributes to <KEY>:<VAL> headers of the HTTP
            request. Use --no-push-no-wrapper-write-metadata to disable this
            flag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub subscriptions update

        $ gcloud beta pubsub subscriptions update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--ack-deadline=ACK_DEADLINE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud pubsub subscriptions update SUBSCRIPTION_ID \
    --ack-deadline=ACK_DEADLINE \
    --project=PROJECT_ID
```

### gcloud beta pubsub subscriptions update

```text
NAME
    gcloud beta pubsub subscriptions update - updates an existing Cloud Pub/Sub
        subscription

SYNOPSIS
    gcloud beta pubsub subscriptions update SUBSCRIPTION
        [--ack-deadline=ACK_DEADLINE] [--enable-exactly-once-delivery]
        [--expiration-period=EXPIRATION_PERIOD]
        [--message-retention-duration=MESSAGE_RETENTION_DURATION]
        [--retain-acked-messages] [--update-labels=[KEY=VALUE,...]]
        [--clear-bigquery-config | [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-service-account-email=BIGQUERY_SERVICE_ACCOUNT_EMAIL
          --drop-unknown-fields --write-metadata --use-table-schema
          | --use-topic-schema] | --clear-bigtable-config
          | [--bigtable-table=BIGTABLE_TABLE
          : --bigtable-app-profile-id=BIGTABLE_APP_PROFILE_ID
          --bigtable-service-account-email=BIGTABLE_SERVICE_ACCOUNT_EMAIL
          --bigtable-write-metadata --bigtable-use-row-key-schema
          | [--bigtable-key-fields=[KEY_FIELD,...]
          : --bigtable-delimiter=BIGTABLE_DELIMITER]]
          | --clear-cloud-storage-config
          | [--cloud-storage-bucket=CLOUD_STORAGE_BUCKET
          : --cloud-storage-file-datetime-format=CLOUD_STORAGE_FILE_DATETIME_FORMAT --cloud-storage-file-prefix=CLOUD_STORAGE_FILE_PREFIX --cloud-storage-file-suffix=CLOUD_STORAGE_FILE_SUFFIX --cloud-storage-max-bytes=CLOUD_STORAGE_MAX_BYTES --cloud-storage-max-duration=CLOUD_STORAGE_MAX_DURATION --cloud-storage-max-messages=CLOUD_STORAGE_MAX_MESSAGES --cloud-storage-output-format=OUTPUT_FORMAT; default="text" --cloud-storage-service-account-email=CLOUD_STORAGE_SERVICE_ACCOUNT_EMAIL --cloud-storage-use-topic-schema --cloud-storage-write-metadata]]
        [--clear-dead-letter-policy
          | --max-delivery-attempts=MAX_DELIVERY_ATTEMPTS
          [--dead-letter-topic=DEAD_LETTER_TOPIC
          : --dead-letter-topic-project=DEAD_LETTER_TOPIC_PROJECT]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-message-transforms
          | --message-transforms-file=MESSAGE_TRANSFORMS_FILE]
        [--clear-retry-policy | --max-retry-delay=MAX_RETRY_DELAY
          --min-retry-delay=MIN_RETRY_DELAY]
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL
          --push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE
          --push-endpoint=PUSH_ENDPOINT --clear-push-no-wrapper-config
          | [--push-no-wrapper : --push-no-wrapper-write-metadata]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub subscriptions update

```text
NAME
    gcloud alpha pubsub subscriptions update - updates an existing Cloud
        Pub/Sub subscription

SYNOPSIS
    gcloud alpha pubsub subscriptions update SUBSCRIPTION
        [--ack-deadline=ACK_DEADLINE] [--enable-exactly-once-delivery]
        [--expiration-period=EXPIRATION_PERIOD]
        [--message-retention-duration=MESSAGE_RETENTION_DURATION]
        [--retain-acked-messages] [--update-labels=[KEY=VALUE,...]]
        [--clear-bigquery-config | [--bigquery-table=BIGQUERY_TABLE
          : --bigquery-service-account-email=BIGQUERY_SERVICE_ACCOUNT_EMAIL
          --drop-unknown-fields --write-metadata --use-table-schema
          | --use-topic-schema] | --clear-bigtable-config
          | [--bigtable-table=BIGTABLE_TABLE
          : --bigtable-app-profile-id=BIGTABLE_APP_PROFILE_ID
          --bigtable-service-account-email=BIGTABLE_SERVICE_ACCOUNT_EMAIL
          --bigtable-write-metadata --bigtable-use-row-key-schema
          | [--bigtable-key-fields=[KEY_FIELD,...]
          : --bigtable-delimiter=BIGTABLE_DELIMITER]]
          | --clear-cloud-storage-config
          | [--cloud-storage-bucket=CLOUD_STORAGE_BUCKET
          : --cloud-storage-file-datetime-format=CLOUD_STORAGE_FILE_DATETIME_FORMAT --cloud-storage-file-prefix=CLOUD_STORAGE_FILE_PREFIX --cloud-storage-file-suffix=CLOUD_STORAGE_FILE_SUFFIX --cloud-storage-max-bytes=CLOUD_STORAGE_MAX_BYTES --cloud-storage-max-duration=CLOUD_STORAGE_MAX_DURATION --cloud-storage-max-messages=CLOUD_STORAGE_MAX_MESSAGES --cloud-storage-output-format=OUTPUT_FORMAT; default="text" --cloud-storage-service-account-email=CLOUD_STORAGE_SERVICE_ACCOUNT_EMAIL --cloud-storage-use-topic-schema --cloud-storage-write-metadata]]
        [--clear-dead-letter-policy
          | --max-delivery-attempts=MAX_DELIVERY_ATTEMPTS
          [--dead-letter-topic=DEAD_LETTER_TOPIC
          : --dead-letter-topic-project=DEAD_LETTER_TOPIC_PROJECT]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-message-transforms
          | --message-transforms-file=MESSAGE_TRANSFORMS_FILE]
        [--clear-retry-policy | --max-retry-delay=MAX_RETRY_DELAY
          --min-retry-delay=MIN_RETRY_DELAY]
        [--push-auth-service-account=SERVICE_ACCOUNT_EMAIL
          --push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE
          --push-endpoint=PUSH_ENDPOINT --clear-push-no-wrapper-config
          | [--push-no-wrapper : --push-no-wrapper-write-metadata]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub subscriptions update` | `SUBSCRIPTION` | POSITIONAL ARGUMENTS | ID of the subscription or fully qualified identifier for the subscription. |
| `gcloud pubsub subscriptions update` | `--ack-deadline=ACK_DEADLINE` | FLAGS | The number of seconds the system will wait for a subscriber to acknowledge receiving a message before re-attempting delivery. |
| `gcloud pubsub subscriptions update` | `--enable-exactly-once-delivery` | FLAGS | Whether or not to enable exactly-once delivery on the subscription. |
| `gcloud pubsub subscriptions update` | `--expiration-period=EXPIRATION_PERIOD` | FLAGS | The subscription will expire if it is inactive for the given period. |
| `gcloud pubsub subscriptions update` | `--message-retention-duration=MESSAGE_RETENTION_DURATION` | FLAGS | How long to retain unacknowledged messages in the subscription's backlog, from the moment a message is published. |
| `gcloud pubsub subscriptions update` | `--retain-acked-messages` | FLAGS | Whether or not to retain acknowledged messages. |
| `gcloud pubsub subscriptions update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud pubsub subscriptions update` | `--clear-bigquery-config` | FLAGS | If set, clear the BigQuery config from the subscription. |
| `gcloud pubsub subscriptions update` | `--bigquery-table=BIGQUERY_TABLE` | FLAGS | A BigQuery table of the form {project}:{dataset\_name}.{table\_name} to which to write messages for this subscription. |
| `gcloud pubsub subscriptions update` | `--bigquery-service-account-email=BIGQUERY_SERVICE_ACCOUNT_EMAIL` | FLAGS | The service account email to use when writing to BigQuery. |
| `gcloud pubsub subscriptions update` | `--drop-unknown-fields` | FLAGS | If either --use-topic-schema or --use-table-schema is set, whether or not to ignore fields in the message that do not appear in the BigQuery table schema. |
| `gcloud pubsub subscriptions update` | `--write-metadata` | FLAGS | Whether or not to write message metadata including message ID, publish timestamp, ordering key, and attributes to BigQuery. |
| `gcloud pubsub subscriptions update` | `--use-table-schema` | FLAGS | Whether or not to use the BigQuery table schema when writing messages to BigQuery. |
| `gcloud pubsub subscriptions update` | `--use-topic-schema` | FLAGS | Whether or not to use the schema for the subscription's topic (if it exists) when writing messages to BigQuery. |
| `gcloud pubsub subscriptions update` | `--clear-cloud-storage-config` | FLAGS | If set, clear the Cloud Storage config from the subscription. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-bucket=CLOUD_STORAGE_BUCKET` | FLAGS | A Cloud Storage bucket to which to write messages for this subscription. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-file-datetime-format=CLOUD_STORAGE_FILE_DATETIME_FORMAT` | FLAGS | The custom datetime format string for Cloud Storage filename. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-file-prefix=CLOUD_STORAGE_FILE_PREFIX` | FLAGS | The prefix for Cloud Storage filename. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-file-suffix=CLOUD_STORAGE_FILE_SUFFIX` | FLAGS | The suffix for Cloud Storage filename. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-max-bytes=CLOUD_STORAGE_MAX_BYTES` | FLAGS | The maximum bytes that can be written to a Cloud Storage file before a new file is created. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-max-duration=CLOUD_STORAGE_MAX_DURATION` | FLAGS | The maximum duration that can elapse before a new Cloud Storage file is created. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-max-messages=CLOUD_STORAGE_MAX_MESSAGES` | FLAGS | The maximum number of messages that can be written to a Cloud Storage file before a new file is created. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-output-format=OUTPUT_FORMAT` | FLAGS | The output format for data written to Cloud Storage. Default: "text". |
| `gcloud pubsub subscriptions update` | `--cloud-storage-service-account-email=CLOUD_STORAGE_SERVICE_ACCOUNT_EMAIL` | FLAGS | The service account email to use when writing to Cloud Storage. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-use-topic-schema` | FLAGS | Whether or not to use the schema for the subscription's topic (if it exists) when writing messages to Cloud Storage. |
| `gcloud pubsub subscriptions update` | `--cloud-storage-write-metadata` | FLAGS | Whether or not to write the subscription name, message\_id, publish\_time, attributes, and ordering\_key as additional fields in the output. |
| `gcloud pubsub subscriptions update` | `--clear-dead-letter-policy` | FLAGS | If set, clear the dead letter policy from the subscription. |
| `gcloud pubsub subscriptions update` | `--max-delivery-attempts=MAX_DELIVERY_ATTEMPTS` | FLAGS | Maximum number of delivery attempts for any message. |
| `gcloud pubsub subscriptions update` | `--dead-letter-topic=DEAD_LETTER_TOPIC` | FLAGS | ID of the dead-letter-topic or fully qualified identifier for the dead-letter-topic. |
| `gcloud pubsub subscriptions update` | `--dead-letter-topic-project=DEAD_LETTER_TOPIC_PROJECT` | FLAGS | Project ID of the Google Cloud project for the dead-letter-topic. |
| `gcloud pubsub subscriptions update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud pubsub subscriptions update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud pubsub subscriptions update` | `--clear-message-transforms` | FLAGS | If set, clears the message transforms field. |
| `gcloud pubsub subscriptions update` | `--message-transforms-file=MESSAGE_TRANSFORMS_FILE` | FLAGS | Path to YAML or JSON file containing message transforms. |
| `gcloud pubsub subscriptions update` | `--clear-retry-policy` | FLAGS | If set, clear the retry policy from the subscription. |
| `gcloud pubsub subscriptions update` | `--max-retry-delay=MAX_RETRY_DELAY` | FLAGS | The maximum delay between consecutive deliveries of a given message. |
| `gcloud pubsub subscriptions update` | `--min-retry-delay=MIN_RETRY_DELAY` | FLAGS | The minimum delay between consecutive deliveries of a given message. |
| `gcloud pubsub subscriptions update` | `--push-auth-service-account=SERVICE_ACCOUNT_EMAIL` | FLAGS | Service account email used as the identity for the generated Open ID Connect token for authenticated push. |
| `gcloud pubsub subscriptions update` | `--push-auth-token-audience=OPTIONAL_AUDIENCE_OVERRIDE` | FLAGS | Audience used in the generated Open ID Connect token for authenticated push. |
| `gcloud pubsub subscriptions update` | `--push-endpoint=PUSH_ENDPOINT` | FLAGS | A URL to use as the endpoint for this subscription. |
| `gcloud pubsub subscriptions update` | `--clear-push-no-wrapper-config` | FLAGS | If set, clear the NoWrapper config from the subscription. |
| `gcloud pubsub subscriptions update` | `--push-no-wrapper` | FLAGS | When set, the message data is delivered directly as the HTTP body. |
| `gcloud pubsub subscriptions update` | `--push-no-wrapper-write-metadata` | FLAGS | When true, writes the Pub/Sub message metadata to x-goog-pubsub-\<KEY\>:\<VAL\> headers of the HTTP request. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud pubsub subscriptions update` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud pubsub subscriptions update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud pubsub subscriptions update` also passes `--ack-deadline=ACK_DEADLINE`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud pubsub subscriptions update` (added: `SUBSCRIPTION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
