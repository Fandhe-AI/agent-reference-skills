---
source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/jobs/update
---

# gcloud transfer jobs update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud transfer jobs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud transfer jobs update - update a Transfer Service transfer job

SYNOPSIS
    gcloud transfer jobs update NAME
        [--status=STATUS --source=SOURCE --destination=DESTINATION
          --clear-description --clear-source-creds-file
          --clear-source-agent-pool --clear-destination-agent-pool
          --clear-intermediate-storage-path --clear-manifest-file
          --description=DESCRIPTION --source-creds-file=SOURCE_CREDS_FILE
          --source-agent-pool=SOURCE_AGENT_POOL
          --destination-agent-pool=DESTINATION_AGENT_POOL
          --intermediate-storage-path=INTERMEDIATE_STORAGE_PATH
          --manifest-file=MANIFEST_FILE]
        [--event-stream-name=EVENT_STREAM_NAME
          --event-stream-starts=EVENT_STREAM_STARTS
          --event-stream-expires=EVENT_STREAM_EXPIRES --clear-event-stream]
        [--clear-schedule --schedule-starts=SCHEDULE_STARTS
          --schedule-repeats-every=SCHEDULE_REPEATS_EVERY
          --schedule-repeats-until=SCHEDULE_REPEATS_UNTIL]
        [--clear-include-prefixes --clear-exclude-prefixes --clear-match-glob
          --clear-include-modified-before-absolute
          --clear-include-modified-after-absolute
          --clear-include-modified-before-relative
          --clear-include-modified-after-relative
          --clear-include-storage-classes
          --include-prefixes=[INCLUDED_PREFIXES,...]
          --exclude-prefixes=[EXCLUDED_PREFIXES,...] --match-glob=MATCH_GLOB
          --include-modified-before-absolute=INCLUDE_MODIFIED_BEFORE_ABSOLUTE
          --include-modified-after-absolute=INCLUDE_MODIFIED_AFTER_ABSOLUTE
          --include-modified-before-relative=INCLUDE_MODIFIED_BEFORE_RELATIVE
          --include-modified-after-relative=INCLUDE_MODIFIED_AFTER_RELATIVE
          --include-storage-classes=[INCLUDED_STORAGE_CLASSES,...]]
        [--clear-delete-from --clear-preserve-metadata
          --clear-custom-storage-class --overwrite-when=OVERWRITE_WHEN
          --delete-from=DELETE_FROM --preserve-metadata=[METADATA_FIELDS,...]
          --custom-storage-class=CUSTOM_STORAGE_CLASS]
        [--clear-notification-config --clear-notification-event-types
          --notification-pubsub-topic=NOTIFICATION_PUBSUB_TOPIC
          --notification-event-types=[EVENT_TYPES,...]
          --notification-payload-format=NOTIFICATION_PAYLOAD_FORMAT]
        [--clear-log-config --[no-]enable-posix-transfer-logs
          --log-actions=[LOG_ACTIONS,...]
          --log-action-states=[LOG_ACTION_STATES,...]]
        [--source-endpoint=SOURCE_ENDPOINT
          --source-signing-region=SOURCE_SIGNING_REGION
          --source-auth-method=SOURCE_AUTH_METHOD
          --source-list-api=SOURCE_LIST_API
          --source-network-protocol=SOURCE_NETWORK_PROTOCOL
          --source-request-model=SOURCE_REQUEST_MODEL
          --s3-cloudfront-domain=S3_CLOUDFRONT_DOMAIN --clear-source-endpoint
          --clear-source-signing-region --clear-source-auth-method
          --clear-source-list-api --clear-source-network-protocol
          --clear-source-request-model --clear-s3-cloudfront-domain]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Transfer Service transfer job.

EXAMPLES
    To disable transfer job 'foo', run:

        $ gcloud transfer jobs update foo --status=disabled \
            --project=PROJECT_ID

    To remove the schedule for transfer job 'foo' so that it will only run when
    you manually start it, run:

        $ gcloud transfer jobs update foo --clear-schedule \
            --project=PROJECT_ID

    To clear the values from the include=prefixes object condition in transfer
    job 'foo', run:

        $ gcloud transfer jobs update foo --clear-include-prefixes \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the transfer job you'd like to update.

FLAGS
     JOB INFORMATION

     --status=STATUS
        Specify this flag to change the status of the job. Options include
        'enabled', 'disabled', 'deleted'. STATUS must be one of: deleted,
        disabled, enabled.

     --source=SOURCE
        The source of your data. Available sources and formatting information:

        Public clouds -
        * [Google Cloud Storage] gs://example-bucket/example-folder/
        * [Amazon S3] s3://examplebucket/example-folder
        * [Azure Blob Storage or Data Lake Storage]
          http://examplestorageaccount.blob.core.windows.net/examplecontainer/examplefolder

        POSIX filesystem - Specify the posix:// scheme followed by the absolute
        path to the desired directory, starting from the root of the host
        machine (denoted by a leading slash). For example:
        * posix:///path/directory/

        A file transfer agent must be installed on the POSIX filesystem, and
        you need an agent pool flag on this jobs command to activate the agent.

        Hadoop Distributed File System (HDFS) - Specify the hdfs:// scheme
        followed by the absolute path to the desired directory, starting from
        the root of the file system (denoted by a leading slash). For example:
        * hdfs:///path/directory/

        Namenode details should not be included in the path specification, as
        they are required separately during the agent installation process.

        A file transfer agent must be installed, and you need an agent pool
        flag on this jobs command to activate the agent.

        Publicly-accessible objects - Specify the URL of a TSV file containing
        a list of URLs of publicly-accessible objects. For example:
        * http://example.com/tsvfile

     --destination=DESTINATION
        The destination of your transferred data. Available destinations and
        formatting information:

        Google Cloud Storage - Specify the gs:// scheme; name of the bucket;
        and, if transferring to a folder, the path to the folder. For example:
        * gs://example-bucket/example-folder/

        POSIX filesystem - Specify the posix:// scheme followed by the absolute
        path to the desired directory, starting from the root of the host
        machine (denoted by a leading slash). For example:
        * posix:///path/directory/

        A file transfer agent must be installed on the POSIX filesystem, and
        you need an agent pool flag on this jobs command to activate the agent.

     --clear-description
        Remove the description from the transfer job.

     --clear-source-creds-file
        Remove the source creds file from the transfer job.

     --clear-source-agent-pool
        Remove the source agent pool from the transfer job.

     --clear-destination-agent-pool
        Remove the destination agent pool from the transfer job.

     --clear-intermediate-storage-path
        Remove the intermediate storage path from the transfer job.

     --clear-manifest-file
        Remove the manifest file from the transfer job.

     --description=DESCRIPTION
        An optional description to help identify the job using details that
        don't fit in its name.

     --source-creds-file=SOURCE_CREDS_FILE
        Path to a local file on your machine that includes credentials for an
        Amazon S3 or Azure Blob Storage source (not required for Google Cloud
        Storage sources). If not specified for an S3 source, gcloud will check
        your system for an AWS config file. However, this flag must be
        specified to use AWS's "role_arn" auth service. For formatting, see:

        S3:
        https://cloud.google.com/storage-transfer/docs/reference/rest/v1/TransferSpec#AwsAccessKey
        Note: Be sure to put quotations around the JSON value strings.

        Azure:
        https://cloud.google.com/storage-transfer/docs/reference/rest/v1/TransferSpec#AzureCredentials

     --source-agent-pool=SOURCE_AGENT_POOL
        If using a POSIX filesystem source, specify the ID of the agent pool
        associated with source filesystem.

     --destination-agent-pool=DESTINATION_AGENT_POOL
        If using a POSIX filesystem destination, specify the ID of the agent
        pool associated with destination filesystem.

     --intermediate-storage-path=INTERMEDIATE_STORAGE_PATH
        If transferring between filesystems, specify the path to a folder in a
        Google Cloud Storage bucket (gs://example-bucket/example-folder) to use
        as intermediary storage. Recommended: Use an empty folder reserved for
        this transfer job to ensure transferred data doesn't interact with any
        of your existing Cloud Storage data.

     --manifest-file=MANIFEST_FILE
        Path to a .csv file containing a list of files to transfer from your
        source. For manifest files in Cloud Storage, specify the absolute path
        (e.g., gs://mybucket/manifest.csv). For manifest files stored in a
        source or destination POSIX file system, provide the relative path
        (e.g., source://path/to/manfest.csv or
        destination://path/to/manifest.csv). For manifest file formatting, see
        https://cloud.google.com/storage-transfer/docs/manifest.

     EVENT STREAM

     Configure an event-driven transfer to transfer data whenever it is added
     or changed at your source. Event-driven transfers are available from
     Google Cloud Storage, Amazon S3, and Azure Blob Storage sources. For more
     information, see
     https://docs.cloud.google.com/storage-transfer/docs/event-driven-transfers.

     --event-stream-name=EVENT_STREAM_NAME
        Specify the event stream used to listen for object creations and
        updates. Supported formats by source are:
        * Cloud Storage: A Cloud Pub/Sub subscription
          (projects/project_id/subscriptions/subscription_id).
        * Amazon S3: An Amazon SQS queue ARN
          (arn:aws:sqs:region:account_id:queue_name).
        * Azure Storage: An Azure Event Grid topic
          (azure_storage_account.queue.core.windows.net/queue_name).

     --event-stream-starts=EVENT_STREAM_STARTS
        When to start listening for events, in UTC using the
        %Y-%m-%dT%H:%M:%S%z datetime format (e.g., 2020-04-12T06:42:12+04:00).
        If not set, the job starts running and listening for events upon the
        successful submission of the create job command.

     --event-stream-expires=EVENT_STREAM_EXPIRES
        When to stop listening for events, in UTC using the %Y-%m-%dT%H:%M:%S%z
        datetime format (e.g., 2020-04-12T06:42:12+04:00). If not set, the job
        continues running and listening for events indefinitely.

     --clear-event-stream
        Remove the job's entire event stream configuration by clearing all
        event stream flags. The job will no longer listen for events unless a
        new configuration is specified.

     SCHEDULE

     A job's schedule determines when and how often the job will run. For
     formatting information, see
     https://cloud.google.com/sdk/gcloud/reference/topic/datetimes.

     --clear-schedule
        Remove the job's entire schedule by clearing all scheduling flags. The
        job will no longer run unless an operation is manually started or a new
        schedule is specified.

     --schedule-starts=SCHEDULE_STARTS
        Set when the job will start using the %Y-%m-%dT%H:%M:%S%z datetime
        format (e.g., 2020-04-12T06:42:12+04:00). If not set, the job will run
        upon the successful submission of the create job command unless the
        --do-not-run flag is included.

     --schedule-repeats-every=SCHEDULE_REPEATS_EVERY
        Set the frequency of the job using the absolute duration format (e.g.,
        1 month is p1m; 1 hour 30 minutes is 1h30m). If not set, the job will
        run once.

     --schedule-repeats-until=SCHEDULE_REPEATS_UNTIL
        Set when the job will stop recurring using the %Y-%m-%dT%H:%M:%S%z
        datetime format (e.g., 2020-04-12T06:42:12+04:00). If specified, you
        must also include a value for the --schedule-repeats-every flag. If not
        specified, the job will continue to repeat as specified in its
        repeat-every field unless the job is manually disabled or you add this
        field later.

     OBJECT CONDITIONS

     A set of conditions to determine which objects are transferred. For
     time-based object condition formatting tips, see
     https://cloud.google.com/sdk/gcloud/reference/topic/datetimes. Note: If
     you specify multiple conditions, objects must have at least one of the
     specified 'include' prefixes and all of the specified time conditions. If
     an object has an 'exclude' prefix, it will be excluded even if it matches
     other conditions.

     --clear-include-prefixes
        Remove the list of object prefixes to include from the object
        conditions.

     --clear-exclude-prefixes
        Remove the list of object prefixes to exclude from the object
        conditions.

     --clear-match-glob
        Remove the glob pattern from the object conditions.

     --clear-include-modified-before-absolute
        Remove the maximum modification datetime from the object conditions.

     --clear-include-modified-after-absolute
        Remove the minimum modification datetime from the object conditions.

     --clear-include-modified-before-relative
        Remove the maximum duration since modification from the object
        conditions.

     --clear-include-modified-after-relative
        Remove the minimum duration since modification from the object
        conditions.

     --clear-include-storage-classes
        Remove the storage class filter from the object conditions.

     --include-prefixes=[INCLUDED_PREFIXES,...]
        Include only objects that start with the specified prefix(es). Separate
        multiple prefixes with commas, omitting spaces after the commas (e.g.,
        --include-prefixes=foo,bar).

     --exclude-prefixes=[EXCLUDED_PREFIXES,...]
        Exclude any objects that start with the prefix(es) entered. Separate
        multiple prefixes with commas, omitting spaces after the commas (e.g.,
        --exclude-prefixes=foo,bar).

     --match-glob=MATCH_GLOB
        Include only objects that match the specified glob pattern. For more
        information about glob patterns, see
        https://docs.cloud.google.com/storage-transfer/docs/filter-by-glob-pattern

     --include-modified-before-absolute=INCLUDE_MODIFIED_BEFORE_ABSOLUTE
        Include objects last modified before an absolute date/time. Ex. by
        specifying '2020-01-01', the transfer would include objects last
        modified before January 1, 2020. Use the %Y-%m-%dT%H:%M:%S%z datetime
        format.

     --include-modified-after-absolute=INCLUDE_MODIFIED_AFTER_ABSOLUTE
        Include objects last modified after an absolute date/time. Ex. by
        specifying '2020-01-01', the transfer would include objects last
        modified after January 1, 2020. Use the %Y-%m-%dT%H:%M:%S%z datetime
        format.

     --include-modified-before-relative=INCLUDE_MODIFIED_BEFORE_RELATIVE
        Include objects that were modified before a relative date/time in the
        past. Ex. by specifying a duration of '10d', the transfer would include
        objects last modified more than 10 days before its start time. Use the
        absolute duration format (ex. 1m for 1 month; 1h30m for 1 hour 30
        minutes).

     --include-modified-after-relative=INCLUDE_MODIFIED_AFTER_RELATIVE
        Include objects that were modified after a relative date/time in the
        past. Ex. by specifying a duration of '10d', the transfer would include
        objects last modified less than 10 days before its start time. Use the
        absolute duration format (ex. 1m for 1 month; 1h30m for 1 hour 30
        minutes).

     --include-storage-classes=[INCLUDED_STORAGE_CLASSES,...]
        Include only objects belonging to the specified Amazon S3 Storage
        classes. Objects in other storage classes are skipped. Separate
        multiple classes with commas, omitting spaces E.g.,
        --include-storage-classes=STANDARD,GLACIER. See Filter source objects
        by storage class
        (https://cloud.google.com/storage-transfer/docs/filtering-objects#filter-storage-class)
        for more information.

     TRANSFER OPTIONS

     --clear-delete-from
        Remove a specified deletion option from the transfer job. If this flag
        is specified, the transfer job won't delete any data from your source
        or destination.

     --clear-preserve-metadata
        Skips preserving optional metadata fields of objects being transferred.

     --clear-custom-storage-class
        Reverts to using destination default storage class.

     --overwrite-when=OVERWRITE_WHEN
        Determine when destination objects are overwritten by source objects.
        Options include:
        * 'different' - Overwrites files with the same name if the contents
          are different (e.g., if etags or checksums don't match)
        * 'always' - Overwrite destination file whenever source file has the
          same name -- even if they're identical
        * 'never' - Never overwrite destination file when source file has the
          same name

        OVERWRITE_WHEN must be one of: always, different, never.

     --delete-from=DELETE_FROM
        By default, transfer jobs won't delete any data from your source or
        destination. These options enable you to delete data if needed for your
        use case. Options include:
        * 'destination-if-unique' - Delete files from destination if they're
          not also at source. Use to sync destination to source (i.e., make
          destination match source exactly)
        * 'source-after-transfer' - Delete files from source after they're
          transferred

        DELETE_FROM must be one of: destination-if-unique,
        source-after-transfer.

     --preserve-metadata=[METADATA_FIELDS,...]
        Specify object metadata values that can optionally be preserved.
        Example: --preserve-metadata=storage-class,uid

        For more info, see:
        https://cloud.google.com/storage-transfer/docs/metadata-preservation.

        METADATA_FIELDS must be one of: acl, gid, kms-key, mode, storage-class,
        symlink, temporary-hold, time-created, uid.

     --custom-storage-class=CUSTOM_STORAGE_CLASS
        Specifies the storage class to set on objects being transferred to
        Cloud Storage buckets. If unspecified, the objects' storage class is
        set to the destination bucket default. Valid values are:

        * Any of the values listed in the Cloud Storage documentation:
          Available storage classes
          (https://cloud.google.com/storage/docs/storage-classes#classes).
        * preserve - Preserves each object's original storage class. Only
          supported for transfers between Cloud Storage buckets.

        Custom storage class settings are ignored if the destination bucket is
        Autoclass-enabled (https://cloud.google.com/storage/docs/autoclass).
        Objects transferred into Autoclass-enabled buckets are initially set to
        the STANDARD storage class.

     NOTIFICATION CONFIG

     A configuration for receiving notifications of transfer operation status
     changes via Cloud Pub/Sub.

     --clear-notification-config
        Remove the job's full notification configuration to no longer receive
        notifications via Cloud Pub/Sub.

     --clear-notification-event-types
        Remove the event types from the notification config.

     --notification-pubsub-topic=NOTIFICATION_PUBSUB_TOPIC
        Pub/Sub topic used for notifications.

     --notification-event-types=[EVENT_TYPES,...]
        Define which change of transfer operation status will trigger Pub/Sub
        notifications. Choices include 'success', 'failed', 'aborted'. To
        trigger notifications for all three status changes, you can leave this
        flag unspecified as long as you've specified a topic for the
        --notification-pubsub-topic flag. EVENT_TYPES must be one of: success,
        failed, aborted.

     --notification-payload-format=NOTIFICATION_PAYLOAD_FORMAT
        If 'none', no transfer operation details are included with
        notifications. If 'json', a json representation of the relevant
        transfer operation is included in notification messages (e.g., to see
        errors after an operation fails). NOTIFICATION_PAYLOAD_FORMAT must be
        one of: json, none.

     LOGGING CONFIG

     Configure which transfer actions and action states are reported when logs
     are generated for this job. Logs can be viewed by running the following
     command: gcloud logging read "resource.type=storage_transfer_job"

     --clear-log-config
        Remove the job's full logging config.

     --[no-]enable-posix-transfer-logs
        Sets whether to generate logs for transfers with a POSIX filesystem
        source. This setting will later be merged with other log
        configurations. Use --enable-posix-transfer-logs to enable and
        --no-enable-posix-transfer-logs to disable.

     --log-actions=[LOG_ACTIONS,...]
        Define the transfer operation actions to report in logs. Separate
        multiple actions with commas, omitting spaces after the commas (e.g.,
        --log-actions=find,copy). LOG_ACTIONS must be one of: copy, delete,
        find.

     --log-action-states=[LOG_ACTION_STATES,...]
        The states in which the actions specified in --log-actions are logged.
        Separate multiple states with a comma, omitting the space after the
        comma (e.g., --log-action-states=succeeded,failed). LOG_ACTION_STATES
        must be one of: failed, skipped, succeeded.

     ADDITIONAL OPTIONS

     --source-endpoint=SOURCE_ENDPOINT
        For transfers from S3-compatible sources, specify your storage system's
        endpoint. Check with your provider for formatting (ex.
        s3.us-east-1.amazonaws.com for Amazon S3).

     --source-signing-region=SOURCE_SIGNING_REGION
        For transfers from S3-compatible sources, specify a region for signing
        requests. You can leave this unspecified if your storage provider
        doesn't require a signing region.

     --source-auth-method=SOURCE_AUTH_METHOD
        For transfers from S3-compatible sources, choose a process for adding
        authentication information to S3 API requests. Refer to AWS's SigV4
        (https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html)
        and SigV2
        (https://docs.aws.amazon.com/general/latest/gr/signature-version-2.html)
        documentation for more information. SOURCE_AUTH_METHOD must be one of:
        AWS_SIGNATURE_V2, AWS_SIGNATURE_V4.

     --source-list-api=SOURCE_LIST_API
        For transfers from S3-compatible sources, choose the version of the S3
        listing API for returning objects from the bucket. Refer to AWS's
        ListObjectsV2
        (https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)
        and ListObjects
        (https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html)
        documentation for more information. SOURCE_LIST_API must be one of:
        LIST_OBJECTS, LIST_OBJECTS_V2.

     --source-network-protocol=SOURCE_NETWORK_PROTOCOL
        For transfers from S3-compatible sources, choose the network protocol
        agents should use for this job. SOURCE_NETWORK_PROTOCOL must be one of:
        HTTP, HTTPS.

     --source-request-model=SOURCE_REQUEST_MODEL
        For transfers from S3-compatible sources, choose which addressing style
        to use. Determines if the bucket name is in the hostname or part of the
        URL. For example, https://s3.region.amazonaws.com/bucket-name/key-name
        for path style and Ex.
        https://bucket-name.s3.region.amazonaws.com/key-name for virtual-hosted
        style. SOURCE_REQUEST_MODEL must be one of: PATH_STYLE,
        VIRTUAL_HOSTED_STYLE.

     --s3-cloudfront-domain=S3_CLOUDFRONT_DOMAIN
        For transfers from S3, optionally route egress traffic through a
        CloudFront instance. Supply the endpoint of the CloudFront instance:
        https://example.cloudfront.net. See documentation
        (https://cloud.google.com/storage-transfer/docs/s3-cloudfront) for more
        information.

     --clear-source-endpoint
        Removes source endpoint.

     --clear-source-signing-region
        Removes source signing region.

     --clear-source-auth-method
        Removes source auth method.

     --clear-source-list-api
        Removes source list API.

     --clear-source-network-protocol
        Removes source network protocol.

     --clear-source-request-model
        Removes source request model.

     --clear-s3-cloudfront-domain
        Removes S3 CloudFront domain.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha transfer jobs update
```

### gcloud alpha transfer jobs update

```text
NAME
    gcloud alpha transfer jobs update - update a Transfer Service transfer job

SYNOPSIS
    gcloud alpha transfer jobs update NAME
        [--status=STATUS --source=SOURCE --destination=DESTINATION
          --clear-description --clear-source-creds-file
          --clear-source-agent-pool --clear-destination-agent-pool
          --clear-intermediate-storage-path --clear-manifest-file
          --description=DESCRIPTION --source-creds-file=SOURCE_CREDS_FILE
          --source-agent-pool=SOURCE_AGENT_POOL
          --destination-agent-pool=DESTINATION_AGENT_POOL
          --intermediate-storage-path=INTERMEDIATE_STORAGE_PATH
          --manifest-file=MANIFEST_FILE]
        [--event-stream-name=EVENT_STREAM_NAME
          --event-stream-starts=EVENT_STREAM_STARTS
          --event-stream-expires=EVENT_STREAM_EXPIRES --clear-event-stream]
        [--clear-schedule --schedule-starts=SCHEDULE_STARTS
          --schedule-repeats-every=SCHEDULE_REPEATS_EVERY
          --schedule-repeats-until=SCHEDULE_REPEATS_UNTIL]
        [--clear-include-prefixes --clear-exclude-prefixes --clear-match-glob
          --clear-include-modified-before-absolute
          --clear-include-modified-after-absolute
          --clear-include-modified-before-relative
          --clear-include-modified-after-relative
          --clear-include-storage-classes
          --include-prefixes=[INCLUDED_PREFIXES,...]
          --exclude-prefixes=[EXCLUDED_PREFIXES,...] --match-glob=MATCH_GLOB
          --include-modified-before-absolute=INCLUDE_MODIFIED_BEFORE_ABSOLUTE
          --include-modified-after-absolute=INCLUDE_MODIFIED_AFTER_ABSOLUTE
          --include-modified-before-relative=INCLUDE_MODIFIED_BEFORE_RELATIVE
          --include-modified-after-relative=INCLUDE_MODIFIED_AFTER_RELATIVE
          --include-storage-classes=[INCLUDED_STORAGE_CLASSES,...]]
        [--clear-delete-from --clear-preserve-metadata
          --clear-custom-storage-class --overwrite-when=OVERWRITE_WHEN
          --delete-from=DELETE_FROM --preserve-metadata=[METADATA_FIELDS,...]
          --custom-storage-class=CUSTOM_STORAGE_CLASS]
        [--clear-notification-config --clear-notification-event-types
          --notification-pubsub-topic=NOTIFICATION_PUBSUB_TOPIC
          --notification-event-types=[EVENT_TYPES,...]
          --notification-payload-format=NOTIFICATION_PAYLOAD_FORMAT]
        [--clear-log-config --[no-]enable-posix-transfer-logs
          --log-actions=[LOG_ACTIONS,...]
          --log-action-states=[LOG_ACTION_STATES,...]]
        [--source-endpoint=SOURCE_ENDPOINT
          --source-signing-region=SOURCE_SIGNING_REGION
          --source-auth-method=SOURCE_AUTH_METHOD
          --source-list-api=SOURCE_LIST_API
          --source-network-protocol=SOURCE_NETWORK_PROTOCOL
          --source-request-model=SOURCE_REQUEST_MODEL
          --s3-cloudfront-domain=S3_CLOUDFRONT_DOMAIN --clear-source-endpoint
          --clear-source-signing-region --clear-source-auth-method
          --clear-source-list-api --clear-source-network-protocol
          --clear-source-request-model --clear-s3-cloudfront-domain]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud transfer jobs update` | `NAME` | POSITIONAL ARGUMENTS | Name of the transfer job you'd like to update. |
| `gcloud transfer jobs update` | `--status=STATUS` | FLAGS | Specify this flag to change the status of the job. |
| `gcloud transfer jobs update` | `--source=SOURCE` | FLAGS | The source of your data. |
| `gcloud transfer jobs update` | `--destination=DESTINATION` | FLAGS | The destination of your transferred data. |
| `gcloud transfer jobs update` | `--clear-description` | FLAGS | Remove the description from the transfer job. |
| `gcloud transfer jobs update` | `--clear-source-creds-file` | FLAGS | Remove the source creds file from the transfer job. |
| `gcloud transfer jobs update` | `--clear-source-agent-pool` | FLAGS | Remove the source agent pool from the transfer job. |
| `gcloud transfer jobs update` | `--clear-destination-agent-pool` | FLAGS | Remove the destination agent pool from the transfer job. |
| `gcloud transfer jobs update` | `--clear-intermediate-storage-path` | FLAGS | Remove the intermediate storage path from the transfer job. |
| `gcloud transfer jobs update` | `--clear-manifest-file` | FLAGS | Remove the manifest file from the transfer job. |
| `gcloud transfer jobs update` | `--description=DESCRIPTION` | FLAGS | An optional description to help identify the job using details that don't fit in its name. |
| `gcloud transfer jobs update` | `--source-creds-file=SOURCE_CREDS_FILE` | FLAGS | Path to a local file on your machine that includes credentials for an Amazon S3 or Azure Blob Storage source (not required for Google Cloud Storage sources). |
| `gcloud transfer jobs update` | `--source-agent-pool=SOURCE_AGENT_POOL` | FLAGS | If using a POSIX filesystem source, specify the ID of the agent pool associated with source filesystem. |
| `gcloud transfer jobs update` | `--destination-agent-pool=DESTINATION_AGENT_POOL` | FLAGS | If using a POSIX filesystem destination, specify the ID of the agent pool associated with destination filesystem. |
| `gcloud transfer jobs update` | `--intermediate-storage-path=INTERMEDIATE_STORAGE_PATH` | FLAGS | If transferring between filesystems, specify the path to a folder in a Google Cloud Storage bucket (gs://example-bucket/example-folder) to use as intermediary storage. |
| `gcloud transfer jobs update` | `--manifest-file=MANIFEST_FILE` | FLAGS | Path to a .csv file containing a list of files to transfer from your source. |
| `gcloud transfer jobs update` | `--event-stream-name=EVENT_STREAM_NAME` | FLAGS | Specify the event stream used to listen for object creations and updates. |
| `gcloud transfer jobs update` | `--event-stream-starts=EVENT_STREAM_STARTS` | FLAGS | When to start listening for events, in UTC using the %Y-%m-%dT%H:%M:%S%z datetime format (e.g., 2020-04-12T06:42:12+04:00). |
| `gcloud transfer jobs update` | `--event-stream-expires=EVENT_STREAM_EXPIRES` | FLAGS | When to stop listening for events, in UTC using the %Y-%m-%dT%H:%M:%S%z datetime format (e.g., 2020-04-12T06:42:12+04:00). |
| `gcloud transfer jobs update` | `--clear-event-stream` | FLAGS | Remove the job's entire event stream configuration by clearing all event stream flags. |
| `gcloud transfer jobs update` | `--clear-schedule` | FLAGS | Remove the job's entire schedule by clearing all scheduling flags. |
| `gcloud transfer jobs update` | `--schedule-starts=SCHEDULE_STARTS` | FLAGS | Set when the job will start using the %Y-%m-%dT%H:%M:%S%z datetime format (e.g., 2020-04-12T06:42:12+04:00). |
| `gcloud transfer jobs update` | `--schedule-repeats-every=SCHEDULE_REPEATS_EVERY` | FLAGS | Set the frequency of the job using the absolute duration format (e.g., 1 month is p1m; 1 hour 30 minutes is 1h30m). |
| `gcloud transfer jobs update` | `--schedule-repeats-until=SCHEDULE_REPEATS_UNTIL` | FLAGS | Set when the job will stop recurring using the %Y-%m-%dT%H:%M:%S%z datetime format (e.g., 2020-04-12T06:42:12+04:00). |
| `gcloud transfer jobs update` | `--clear-include-prefixes` | FLAGS | Remove the list of object prefixes to include from the object conditions. |
| `gcloud transfer jobs update` | `--clear-exclude-prefixes` | FLAGS | Remove the list of object prefixes to exclude from the object conditions. |
| `gcloud transfer jobs update` | `--clear-match-glob` | FLAGS | Remove the glob pattern from the object conditions. |
| `gcloud transfer jobs update` | `--clear-include-modified-before-absolute` | FLAGS | Remove the maximum modification datetime from the object conditions. |
| `gcloud transfer jobs update` | `--clear-include-modified-after-absolute` | FLAGS | Remove the minimum modification datetime from the object conditions. |
| `gcloud transfer jobs update` | `--clear-include-modified-before-relative` | FLAGS | Remove the maximum duration since modification from the object conditions. |
| `gcloud transfer jobs update` | `--clear-include-modified-after-relative` | FLAGS | Remove the minimum duration since modification from the object conditions. |
| `gcloud transfer jobs update` | `--clear-include-storage-classes` | FLAGS | Remove the storage class filter from the object conditions. |
| `gcloud transfer jobs update` | `--include-prefixes=[INCLUDED_PREFIXES,...]` | FLAGS | Include only objects that start with the specified prefix(es). |
| `gcloud transfer jobs update` | `--exclude-prefixes=[EXCLUDED_PREFIXES,...]` | FLAGS | Exclude any objects that start with the prefix(es) entered. |
| `gcloud transfer jobs update` | `--match-glob=MATCH_GLOB` | FLAGS | Include only objects that match the specified glob pattern. |
| `gcloud transfer jobs update` | `--include-modified-before-absolute=INCLUDE_MODIFIED_BEFORE_ABSOLUTE` | FLAGS | Include objects last modified before an absolute date/time. |
| `gcloud transfer jobs update` | `--include-modified-after-absolute=INCLUDE_MODIFIED_AFTER_ABSOLUTE` | FLAGS | Include objects last modified after an absolute date/time. |
| `gcloud transfer jobs update` | `--include-modified-before-relative=INCLUDE_MODIFIED_BEFORE_RELATIVE` | FLAGS | Include objects that were modified before a relative date/time in the past. |
| `gcloud transfer jobs update` | `--include-modified-after-relative=INCLUDE_MODIFIED_AFTER_RELATIVE` | FLAGS | Include objects that were modified after a relative date/time in the past. |
| `gcloud transfer jobs update` | `--include-storage-classes=[INCLUDED_STORAGE_CLASSES,...]` | FLAGS | Include only objects belonging to the specified Amazon S3 Storage classes. |
| `gcloud transfer jobs update` | `--clear-delete-from` | FLAGS | Remove a specified deletion option from the transfer job. |
| `gcloud transfer jobs update` | `--clear-preserve-metadata` | FLAGS | Skips preserving optional metadata fields of objects being transferred. |
| `gcloud transfer jobs update` | `--clear-custom-storage-class` | FLAGS | Reverts to using destination default storage class. |
| `gcloud transfer jobs update` | `--overwrite-when=OVERWRITE_WHEN` | FLAGS | Determine when destination objects are overwritten by source objects. |
| `gcloud transfer jobs update` | `--delete-from=DELETE_FROM` | FLAGS | By default, transfer jobs won't delete any data from your source or destination. |
| `gcloud transfer jobs update` | `--preserve-metadata=[METADATA_FIELDS,...]` | FLAGS | Specify object metadata values that can optionally be preserved. |
| `gcloud transfer jobs update` | `--custom-storage-class=CUSTOM_STORAGE_CLASS` | FLAGS | Specifies the storage class to set on objects being transferred to Cloud Storage buckets. |
| `gcloud transfer jobs update` | `--clear-notification-config` | FLAGS | Remove the job's full notification configuration to no longer receive notifications via Cloud Pub/Sub. |
| `gcloud transfer jobs update` | `--clear-notification-event-types` | FLAGS | Remove the event types from the notification config. |
| `gcloud transfer jobs update` | `--notification-pubsub-topic=NOTIFICATION_PUBSUB_TOPIC` | FLAGS | Pub/Sub topic used for notifications. |
| `gcloud transfer jobs update` | `--notification-event-types=[EVENT_TYPES,...]` | FLAGS | Define which change of transfer operation status will trigger Pub/Sub notifications. |
| `gcloud transfer jobs update` | `--notification-payload-format=NOTIFICATION_PAYLOAD_FORMAT` | FLAGS | If 'none', no transfer operation details are included with notifications. |
| `gcloud transfer jobs update` | `--clear-log-config` | FLAGS | Remove the job's full logging config. |
| `gcloud transfer jobs update` | `--[no-]enable-posix-transfer-logs` | FLAGS | Sets whether to generate logs for transfers with a POSIX filesystem source. |
| `gcloud transfer jobs update` | `--log-actions=[LOG_ACTIONS,...]` | FLAGS | Define the transfer operation actions to report in logs. |
| `gcloud transfer jobs update` | `--log-action-states=[LOG_ACTION_STATES,...]` | FLAGS | The states in which the actions specified in --log-actions are logged. |
| `gcloud transfer jobs update` | `--source-endpoint=SOURCE_ENDPOINT` | FLAGS | For transfers from S3-compatible sources, specify your storage system's endpoint. |
| `gcloud transfer jobs update` | `--source-signing-region=SOURCE_SIGNING_REGION` | FLAGS | For transfers from S3-compatible sources, specify a region for signing requests. |
| `gcloud transfer jobs update` | `--source-auth-method=SOURCE_AUTH_METHOD` | FLAGS | For transfers from S3-compatible sources, choose a process for adding authentication information to S3 API requests. |
| `gcloud transfer jobs update` | `--source-list-api=SOURCE_LIST_API` | FLAGS | For transfers from S3-compatible sources, choose the version of the S3 listing API for returning objects from the bucket. |
| `gcloud transfer jobs update` | `--source-network-protocol=SOURCE_NETWORK_PROTOCOL` | FLAGS | For transfers from S3-compatible sources, choose the network protocol agents should use for this job. |
| `gcloud transfer jobs update` | `--source-request-model=SOURCE_REQUEST_MODEL` | FLAGS | For transfers from S3-compatible sources, choose which addressing style to use. |
| `gcloud transfer jobs update` | `--s3-cloudfront-domain=S3_CLOUDFRONT_DOMAIN` | FLAGS | For transfers from S3, optionally route egress traffic through a CloudFront instance. |
| `gcloud transfer jobs update` | `--clear-source-endpoint` | FLAGS | Removes source endpoint. |
| `gcloud transfer jobs update` | `--clear-source-signing-region` | FLAGS | Removes source signing region. |
| `gcloud transfer jobs update` | `--clear-source-auth-method` | FLAGS | Removes source auth method. |
| `gcloud transfer jobs update` | `--clear-source-list-api` | FLAGS | Removes source list API. |
| `gcloud transfer jobs update` | `--clear-source-network-protocol` | FLAGS | Removes source network protocol. |
| `gcloud transfer jobs update` | `--clear-source-request-model` | FLAGS | Removes source request model. |
| `gcloud transfer jobs update` | `--clear-s3-cloudfront-domain` | FLAGS | Removes S3 CloudFront domain. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/transfer/jobs/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
