---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scheduler/jobs/update
---

# gcloud scheduler jobs update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scheduler jobs update app-engine

Adapted (not in the official docs): in this help text, the `app-engine` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scheduler jobs update app-engine - update a Cloud Scheduler job with
        an App Engine target

SYNOPSIS
    gcloud scheduler jobs update app-engine (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--version=VERSION]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-relative-url | --relative-url=RELATIVE_URL; default="/"]
        [--clear-service | --service=SERVICE; default="default"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Scheduler job with an App Engine target.

EXAMPLES
    Update JOB_ID's retry attempt limit:

        $ gcloud scheduler jobs update app-engine JOB_ID \
            --max-retry-attempts=2 \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Job resource - Job to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       JOB
          ID of the job or fully qualified identifier for the job.

          To set the job attribute:
          + provide the argument job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the job. By default, uses the location of the current
          project's App Engine app if there is an associated app.

          To set the location attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + defaults to App Engine's app location if not provided & an app
            exists.

FLAGS
     --attempt-deadline=ATTEMPT_DEADLINE
        The deadline for job attempts. If the request handler doesn't respond
        by this dealine, the request is cancelled and the attempt is marked as
        failed. For example, 20s.

     --description=DESCRIPTION
        Human-readable description of the job.

     --http-method=HTTP_METHOD; default="post"
        HTTP method to use for the request. HTTP_METHOD must be one of: delete,
        get, head, post, put.

     --schedule=SCHEDULE
        Schedule on which the job will be executed.

        As a general rule, execution n + 1 of a job will not begin until
        execution n has finished. Cloud Scheduler will never allow two
        simultaneously outstanding executions. For example, this implies that
        if the n+1 execution is scheduled to run at 16:00 but the n execution
        takes until 16:15, the n+1 execution will not start until 16:15. A
        scheduled start time will be delayed if the previous execution has not
        ended when its scheduled time occurs. Learn more about the cron job
        format
        (https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules).

        If --retry-count > 0 and a job attempt fails, the job will be tried a
        total of --retry-count times, with exponential backoff, until the job
        succeeds or the number of retries is exhausted. Note that the next
        scheduled execution time might be skipped if the retries continue
        through that time. For more information, see Retry jobs
        (https://cloud.google.com/scheduler/docs/configuring/retry-jobs).

     --version=VERSION
        Version of the App Engine service to send the request to.

     At most one of these can be specified:

       --clear-headers
          Clear the list of HTTP headers.

       Or at least one of these can be specified:

         --remove-headers=[REMOVE_HEADERS,...]
            KEY1,KEY2 list of HTTP headers to remove from the request.
            --remove-headers Accept-Language,Accept

         --update-headers=[KEY=VALUE,...]
            KEY=VALUE pairs of HTTP headers to include in the request. Cannot
            be repeated. For example: --update-headers
            Accept-Language=en-us,Accept=text/plain

     At most one of these can be specified:

       --clear-max-backoff
          Clear the field corresponding to --max-backoff.

       --max-backoff=MAX_BACKOFF; default="3600s"
          Maximum amount of time to wait before retrying a job after it fails.
          For example, 60s. Default is 3600s (1 hour).

     At most one of these can be specified:

       --clear-max-doublings
          Clear the field corresponding to --max-doublings.

       --max-doublings=MAX_DOUBLINGS; default=5
          Maximum number of times that the interval between failed job retries
          will be doubled before the increase becomes constant.

     At most one of these can be specified:

       --clear-max-retry-attempts
          Clear the field corresponding to --max-retry-attempts.

       --max-retry-attempts=MAX_RETRY_ATTEMPTS
          Number of times to retry the request if it fails or times out. Must
          be in range 0-5 inclusive. Default is 0.

     At most one of these can be specified:

       --clear-max-retry-duration
          Clear the field corresponding to --max-retry-duration.

       --max-retry-duration=MAX_RETRY_DURATION
          Time limit for retrying a failed job, measured from when the job was
          first run. If specified with --max-retry-attempts greater than 0, the
          job will be retried until both limits are reached. Default is 0
          seconds (which means unlimited); however, if --max-retry-attempts is
          also 0, a job attempt won't be retried if it fails.

     At most one of these can be specified:

       --clear-message-body
          Clear the field corresponding to --message-body or
          --message-body-from-file.

       --message-body=MESSAGE_BODY
          Data payload to be included as the body of the HTTP request. May only
          be given with compatible HTTP methods (PUT or POST).

       --message-body-from-file=PATH_TO_FILE
          Path to file containing the data payload to be included as the body
          of the HTTP request. May only be given with compatible HTTP methods
          (PUT or POST). Use a full or relative path to a local file containing
          the value of message_body.

     At most one of these can be specified:

       --clear-min-backoff
          Clear the field corresponding to --min-backoff.

       --min-backoff=MIN_BACKOFF; default="5s"
          Minimum amount of time to wait before retrying a job after it fails.
          For example, 10s. Default is 5s.

     At most one of these can be specified:

       --clear-relative-url
          Clear the field corresponding to --relative-url.

       --relative-url=RELATIVE_URL; default="/"
          Relative URL to use for the request (beginning with "/").

     At most one of these can be specified:

       --clear-service
          Clear the field corresponding to --service.

       --service=SERVICE; default="default"
          ID of the App Engine service to send the request to.

     At most one of these can be specified:

       --clear-time-zone
          Clear the field corresponding to --time-zone.

       --time-zone=TIME_ZONE; default="Etc/UTC"
          Specifies the time zone to be used in interpreting --schedule. The
          value of this field must be a time zone name from the tz database
          (https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

          Note that some time zones include a provision for daylight savings
          time. The rules for daylight saving time are determined by the chosen
          time zone.

          For UTC use the string "utc". Default is "utc".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudscheduler/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/scheduler/

NOTES
    These variants are also available:

        $ gcloud alpha scheduler jobs update app-engine

        $ gcloud beta scheduler jobs update app-engine
```

### gcloud scheduler jobs update http

Adapted (not in the official docs): in this help text, the `http` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scheduler jobs update http - update a Cloud Scheduler job that
        triggers an action via HTTP

SYNOPSIS
    gcloud scheduler jobs update http (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--uri=URI]
        [--clear-auth-token
          | [--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Scheduler job that triggers an action via HTTP.

EXAMPLES
    Update JOB_ID's retry attempt limit:

        $ gcloud scheduler jobs update http JOB_ID --max-retry-attempts=2 \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Job resource - Job to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       JOB
          ID of the job or fully qualified identifier for the job.

          To set the job attribute:
          + provide the argument job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the job. By default, uses the location of the current
          project's App Engine app if there is an associated app.

          To set the location attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + defaults to App Engine's app location if not provided & an app
            exists.

FLAGS
     --attempt-deadline=ATTEMPT_DEADLINE
        The deadline for job attempts. If the request handler doesn't respond
        by this dealine, the request is cancelled and the attempt is marked as
        failed. For example, 20s.

     --description=DESCRIPTION
        Human-readable description of the job.

     --http-method=HTTP_METHOD; default="post"
        HTTP method to use for the request. HTTP_METHOD must be one of: delete,
        get, head, post, put.

     --schedule=SCHEDULE
        Schedule on which the job will be executed.

        As a general rule, execution n + 1 of a job will not begin until
        execution n has finished. Cloud Scheduler will never allow two
        simultaneously outstanding executions. For example, this implies that
        if the n+1 execution is scheduled to run at 16:00 but the n execution
        takes until 16:15, the n+1 execution will not start until 16:15. A
        scheduled start time will be delayed if the previous execution has not
        ended when its scheduled time occurs. Learn more about the cron job
        format
        (https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules).

        If --retry-count > 0 and a job attempt fails, the job will be tried a
        total of --retry-count times, with exponential backoff, until the job
        succeeds or the number of retries is exhausted. Note that the next
        scheduled execution time might be skipped if the retries continue
        through that time. For more information, see Retry jobs
        (https://cloud.google.com/scheduler/docs/configuring/retry-jobs).

     --uri=URI
        The full URI path that the request will be sent to. This string must
        begin with either "http://" or "https://". For example, http://acme.com
        or https://acme.com/sales:8080. Cloud Scheduler will encode some
        characters for safety and compatibility. The maximum allowed URL length
        is 2083 characters after encoding.

     How the request sent to the target when executing the job should be
     authenticated.

     At most one of these can be specified:

       --clear-auth-token
          Clear the auth token fields: --oidc-service-account-email,
          --oidc-token-audience, --oauth-service-account-email, and
          --oauth-token-scope.

       Or at least one of these can be specified:

         OAuth2

         --oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
            The service account email to be used for generating an OAuth2
            access token to be included in the request sent to the target when
            executing the job. The service account must be within the same
            project as the job. The caller must have iam.serviceAccounts.actAs
            permission for the service account. The token must be OAuth if the
            target is a Google APIs service with URL *.googleapis.com.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --oauth-token-scope=OAUTH_TOKEN_SCOPE
            The scope to be used when generating an OAuth2 access token to be
            included in the request sent to the target when executing the job.
            If not specified, "https://www.googleapis.com/auth/cloud-platform"
            will be used.

       Or at least one of these can be specified:

         OpenId Connect

         --oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
            The service account email to be used for generating an OpenId
            Connect token to be included in the request sent to the target when
            executing the job. The service account must be within the same
            project as the job. The caller must have iam.serviceAccounts.actAs
            permission for the service account. The OIDC token is generally
            used except for Google APIs hosted on *.googleapis.com: these APIs
            expect an OAuth token.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --oidc-token-audience=OIDC_TOKEN_AUDIENCE
            The audience to be used when generating an OpenId Connect token to
            be included in the request sent to the target when executing the
            job. If not specified, the URI specified in target will be used.

     At most one of these can be specified:

       --clear-headers
          Clear the list of HTTP headers.

       Or at least one of these can be specified:

         --remove-headers=[REMOVE_HEADERS,...]
            KEY1,KEY2 list of HTTP headers to remove from the request.
            --remove-headers Accept-Language,Accept

         --update-headers=[KEY=VALUE,...]
            KEY=VALUE pairs of HTTP headers to include in the request. Cannot
            be repeated. For example: --update-headers
            Accept-Language=en-us,Accept=text/plain

     At most one of these can be specified:

       --clear-max-backoff
          Clear the field corresponding to --max-backoff.

       --max-backoff=MAX_BACKOFF; default="3600s"
          Maximum amount of time to wait before retrying a job after it fails.
          For example, 60s. Default is 3600s (1 hour).

     At most one of these can be specified:

       --clear-max-doublings
          Clear the field corresponding to --max-doublings.

       --max-doublings=MAX_DOUBLINGS; default=5
          Maximum number of times that the interval between failed job retries
          will be doubled before the increase becomes constant.

     At most one of these can be specified:

       --clear-max-retry-attempts
          Clear the field corresponding to --max-retry-attempts.

       --max-retry-attempts=MAX_RETRY_ATTEMPTS
          Number of times to retry the request if it fails or times out. Must
          be in range 0-5 inclusive. Default is 0.

     At most one of these can be specified:

       --clear-max-retry-duration
          Clear the field corresponding to --max-retry-duration.

       --max-retry-duration=MAX_RETRY_DURATION
          Time limit for retrying a failed job, measured from when the job was
          first run. If specified with --max-retry-attempts greater than 0, the
          job will be retried until both limits are reached. Default is 0
          seconds (which means unlimited); however, if --max-retry-attempts is
          also 0, a job attempt won't be retried if it fails.

     At most one of these can be specified:

       --clear-message-body
          Clear the field corresponding to --message-body or
          --message-body-from-file.

       --message-body=MESSAGE_BODY
          Data payload to be included as the body of the HTTP request. May only
          be given with compatible HTTP methods (PUT or POST).

       --message-body-from-file=PATH_TO_FILE
          Path to file containing the data payload to be included as the body
          of the HTTP request. May only be given with compatible HTTP methods
          (PUT or POST). Use a full or relative path to a local file containing
          the value of message_body.

     At most one of these can be specified:

       --clear-min-backoff
          Clear the field corresponding to --min-backoff.

       --min-backoff=MIN_BACKOFF; default="5s"
          Minimum amount of time to wait before retrying a job after it fails.
          For example, 10s. Default is 5s.

     At most one of these can be specified:

       --clear-time-zone
          Clear the field corresponding to --time-zone.

       --time-zone=TIME_ZONE; default="Etc/UTC"
          Specifies the time zone to be used in interpreting --schedule. The
          value of this field must be a time zone name from the tz database
          (https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

          Note that some time zones include a provision for daylight savings
          time. The rules for daylight saving time are determined by the chosen
          time zone.

          For UTC use the string "utc". Default is "utc".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudscheduler/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/scheduler/

NOTES
    These variants are also available:

        $ gcloud alpha scheduler jobs update http

        $ gcloud beta scheduler jobs update http
```

### gcloud scheduler jobs update pubsub

Adapted (not in the official docs): in this help text, the `pubsub` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scheduler jobs update pubsub - update a Cloud Scheduler job with a
        Pub/Sub target

SYNOPSIS
    gcloud scheduler jobs update pubsub (JOB : --location=LOCATION)
        [--description=DESCRIPTION] [--schedule=SCHEDULE] [--topic=TOPIC]
        [--clear-attributes | --remove-attributes=[REMOVE_ATTRIBUTES,...]
          --update-attributes=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [--message-body=MESSAGE_BODY | --message-body-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Cloud Scheduler job with a Pub/Sub target.

EXAMPLES
    Update JOB_ID's retry attempt limit:

        $ gcloud scheduler jobs update pubsub JOB_ID --max-retry-attempts=2 \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Job resource - Job to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       JOB
          ID of the job or fully qualified identifier for the job.

          To set the job attribute:
          + provide the argument job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the job. By default, uses the location of the current
          project's App Engine app if there is an associated app.

          To set the location attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + defaults to App Engine's app location if not provided & an app
            exists.

FLAGS
     --description=DESCRIPTION
        Human-readable description of the job.

     --schedule=SCHEDULE
        Schedule on which the job will be executed.

        As a general rule, execution n + 1 of a job will not begin until
        execution n has finished. Cloud Scheduler will never allow two
        simultaneously outstanding executions. For example, this implies that
        if the n+1 execution is scheduled to run at 16:00 but the n execution
        takes until 16:15, the n+1 execution will not start until 16:15. A
        scheduled start time will be delayed if the previous execution has not
        ended when its scheduled time occurs. Learn more about the cron job
        format
        (https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules).

        If --retry-count > 0 and a job attempt fails, the job will be tried a
        total of --retry-count times, with exponential backoff, until the job
        succeeds or the number of retries is exhausted. Note that the next
        scheduled execution time might be skipped if the retries continue
        through that time. For more information, see Retry jobs
        (https://cloud.google.com/scheduler/docs/configuring/retry-jobs).

     --topic=TOPIC
        Name of the Google Cloud Pub/Sub topic to publish to when the job runs.

     At most one of these can be specified:

       --clear-attributes
          Clear the field corresponding to --attributes.

       Or at least one of these can be specified:

         --remove-attributes=[REMOVE_ATTRIBUTES,...]
            Comma-separated list of attribute keys to remove with the form
            "KEY1,KEY2".

         --update-attributes=[KEY=VALUE,...]
            Comma-separated list of attributes. Each attribute has the form
            "NAME=VALUE". You can specify up to 100 attributes.

     At most one of these can be specified:

       --clear-max-backoff
          Clear the field corresponding to --max-backoff.

       --max-backoff=MAX_BACKOFF; default="3600s"
          Maximum amount of time to wait before retrying a job after it fails.
          For example, 60s. Default is 3600s (1 hour).

     At most one of these can be specified:

       --clear-max-doublings
          Clear the field corresponding to --max-doublings.

       --max-doublings=MAX_DOUBLINGS; default=5
          Maximum number of times that the interval between failed job retries
          will be doubled before the increase becomes constant.

     At most one of these can be specified:

       --clear-max-retry-attempts
          Clear the field corresponding to --max-retry-attempts.

       --max-retry-attempts=MAX_RETRY_ATTEMPTS
          Number of times to retry the request if it fails or times out. Must
          be in range 0-5 inclusive. Default is 0.

     At most one of these can be specified:

       --clear-max-retry-duration
          Clear the field corresponding to --max-retry-duration.

       --max-retry-duration=MAX_RETRY_DURATION
          Time limit for retrying a failed job, measured from when the job was
          first run. If specified with --max-retry-attempts greater than 0, the
          job will be retried until both limits are reached. Default is 0
          seconds (which means unlimited); however, if --max-retry-attempts is
          also 0, a job attempt won't be retried if it fails.

     At most one of these can be specified:

       --clear-min-backoff
          Clear the field corresponding to --min-backoff.

       --min-backoff=MIN_BACKOFF; default="5s"
          Minimum amount of time to wait before retrying a job after it fails.
          For example, 10s. Default is 5s.

     At most one of these can be specified:

       --clear-time-zone
          Clear the field corresponding to --time-zone.

       --time-zone=TIME_ZONE; default="Etc/UTC"
          Specifies the time zone to be used in interpreting --schedule. The
          value of this field must be a time zone name from the tz database
          (https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

          Note that some time zones include a provision for daylight savings
          time. The rules for daylight saving time are determined by the chosen
          time zone.

          For UTC use the string "utc". Default is "utc".

     Body of the message to publish to the given topic name. Information on
     message formatting and size limits can be found at:
     https://cloud.google.com/pubsub/docs/publisher#publish

     At most one of these can be specified:

       --message-body=MESSAGE_BODY
          Body of the message.

       --message-body-from-file=PATH_TO_FILE
          Path to a file containing the body of the message. Use a full or
          relative path to a local file containing the value of message_body.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudscheduler/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/scheduler/

NOTES
    These variants are also available:

        $ gcloud alpha scheduler jobs update pubsub

        $ gcloud beta scheduler jobs update pubsub
```

### gcloud beta scheduler jobs update app-engine

```text
NAME
    gcloud beta scheduler jobs update app-engine - update a Cloud Scheduler job
        with an App Engine target

SYNOPSIS
    gcloud beta scheduler jobs update app-engine (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--version=VERSION]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-relative-url | --relative-url=RELATIVE_URL; default="/"]
        [--clear-service | --service=SERVICE; default="default"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scheduler jobs update http

```text
NAME
    gcloud beta scheduler jobs update http - update a Cloud Scheduler job that
        triggers an action via HTTP

SYNOPSIS
    gcloud beta scheduler jobs update http (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--uri=URI]
        [--clear-auth-token
          | [--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta scheduler jobs update pubsub

```text
NAME
    gcloud beta scheduler jobs update pubsub - update a Cloud Scheduler job
        with a Pub/Sub target

SYNOPSIS
    gcloud beta scheduler jobs update pubsub (JOB : --location=LOCATION)
        [--description=DESCRIPTION] [--schedule=SCHEDULE] [--topic=TOPIC]
        [--clear-attributes | --remove-attributes=[REMOVE_ATTRIBUTES,...]
          --update-attributes=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [--message-body=MESSAGE_BODY | --message-body-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scheduler jobs update app-engine

```text
NAME
    gcloud alpha scheduler jobs update app-engine - update a Cloud Scheduler
        job with an App Engine target

SYNOPSIS
    gcloud alpha scheduler jobs update app-engine (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--version=VERSION]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-relative-url | --relative-url=RELATIVE_URL; default="/"]
        [--clear-service | --service=SERVICE; default="default"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scheduler jobs update http

```text
NAME
    gcloud alpha scheduler jobs update http - update a Cloud Scheduler job that
        triggers an action via HTTP

SYNOPSIS
    gcloud alpha scheduler jobs update http (JOB : --location=LOCATION)
        [--attempt-deadline=ATTEMPT_DEADLINE] [--description=DESCRIPTION]
        [--http-method=HTTP_METHOD; default="post"] [--schedule=SCHEDULE]
        [--uri=URI]
        [--clear-auth-token
          | [--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]]
        [--clear-headers | --remove-headers=[REMOVE_HEADERS,...]
          --update-headers=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-message-body | --message-body=MESSAGE_BODY
          | --message-body-from-file=PATH_TO_FILE]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scheduler jobs update pubsub

```text
NAME
    gcloud alpha scheduler jobs update pubsub - update a Cloud Scheduler job
        with a Pub/Sub target

SYNOPSIS
    gcloud alpha scheduler jobs update pubsub (JOB : --location=LOCATION)
        [--description=DESCRIPTION] [--schedule=SCHEDULE] [--topic=TOPIC]
        [--clear-attributes | --remove-attributes=[REMOVE_ATTRIBUTES,...]
          --update-attributes=[KEY=VALUE,...]]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF; default="3600s"]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS; default=5]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF; default="5s"]
        [--clear-time-zone | --time-zone=TIME_ZONE; default="Etc/UTC"]
        [--message-body=MESSAGE_BODY | --message-body-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scheduler jobs update app-engine` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud scheduler jobs update app-engine` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the job. |
| `gcloud scheduler jobs update app-engine` | `--attempt-deadline=ATTEMPT_DEADLINE` | FLAGS | The deadline for job attempts. |
| `gcloud scheduler jobs update app-engine` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the job. |
| `gcloud scheduler jobs update app-engine` | `--http-method=HTTP_METHOD` | FLAGS | HTTP method to use for the request. Default: "post". |
| `gcloud scheduler jobs update app-engine` | `--schedule=SCHEDULE` | FLAGS | Schedule on which the job will be executed. |
| `gcloud scheduler jobs update app-engine` | `--version=VERSION` | FLAGS | Version of the App Engine service to send the request to. |
| `gcloud scheduler jobs update app-engine` | `--clear-headers` | FLAGS | Clear the list of HTTP headers. |
| `gcloud scheduler jobs update app-engine` | `--remove-headers=[REMOVE_HEADERS,...]` | FLAGS | KEY1,KEY2 list of HTTP headers to remove from the request. --remove-headers Accept-Language,Accept |
| `gcloud scheduler jobs update app-engine` | `--update-headers=[KEY=VALUE,...]` | FLAGS | KEY=VALUE pairs of HTTP headers to include in the request. |
| `gcloud scheduler jobs update app-engine` | `--clear-max-backoff` | FLAGS | Clear the field corresponding to --max-backoff. |
| `gcloud scheduler jobs update app-engine` | `--max-backoff=MAX_BACKOFF` | FLAGS | Maximum amount of time to wait before retrying a job after it fails. Default: "3600s". |
| `gcloud scheduler jobs update app-engine` | `--clear-max-doublings` | FLAGS | Clear the field corresponding to --max-doublings. |
| `gcloud scheduler jobs update app-engine` | `--max-doublings=MAX_DOUBLINGS` | FLAGS | Maximum number of times that the interval between failed job retries will be doubled before the increase becomes constant. Default: 5. |
| `gcloud scheduler jobs update app-engine` | `--clear-max-retry-attempts` | FLAGS | Clear the field corresponding to --max-retry-attempts. |
| `gcloud scheduler jobs update app-engine` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | FLAGS | Number of times to retry the request if it fails or times out. |
| `gcloud scheduler jobs update app-engine` | `--clear-max-retry-duration` | FLAGS | Clear the field corresponding to --max-retry-duration. |
| `gcloud scheduler jobs update app-engine` | `--max-retry-duration=MAX_RETRY_DURATION` | FLAGS | Time limit for retrying a failed job, measured from when the job was first run. |
| `gcloud scheduler jobs update app-engine` | `--clear-message-body` | FLAGS | Clear the field corresponding to --message-body or --message-body-from-file. |
| `gcloud scheduler jobs update app-engine` | `--message-body=MESSAGE_BODY` | FLAGS | Data payload to be included as the body of the HTTP request. |
| `gcloud scheduler jobs update app-engine` | `--message-body-from-file=PATH_TO_FILE` | FLAGS | Path to file containing the data payload to be included as the body of the HTTP request. |
| `gcloud scheduler jobs update app-engine` | `--clear-min-backoff` | FLAGS | Clear the field corresponding to --min-backoff. |
| `gcloud scheduler jobs update app-engine` | `--min-backoff=MIN_BACKOFF` | FLAGS | Minimum amount of time to wait before retrying a job after it fails. Default: "5s". |
| `gcloud scheduler jobs update app-engine` | `--clear-relative-url` | FLAGS | Clear the field corresponding to --relative-url. |
| `gcloud scheduler jobs update app-engine` | `--relative-url=RELATIVE_URL` | FLAGS | Relative URL to use for the request (beginning with "/"). Default: "/". |
| `gcloud scheduler jobs update app-engine` | `--clear-service` | FLAGS | Clear the field corresponding to --service. |
| `gcloud scheduler jobs update app-engine` | `--service=SERVICE` | FLAGS | ID of the App Engine service to send the request to. Default: "default". |
| `gcloud scheduler jobs update app-engine` | `--clear-time-zone` | FLAGS | Clear the field corresponding to --time-zone. |
| `gcloud scheduler jobs update app-engine` | `--time-zone=TIME_ZONE` | FLAGS | Specifies the time zone to be used in interpreting --schedule. Default: "Etc/UTC". |
| `gcloud scheduler jobs update http` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud scheduler jobs update http` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the job. |
| `gcloud scheduler jobs update http` | `--attempt-deadline=ATTEMPT_DEADLINE` | FLAGS | The deadline for job attempts. |
| `gcloud scheduler jobs update http` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the job. |
| `gcloud scheduler jobs update http` | `--http-method=HTTP_METHOD` | FLAGS | HTTP method to use for the request. Default: "post". |
| `gcloud scheduler jobs update http` | `--schedule=SCHEDULE` | FLAGS | Schedule on which the job will be executed. |
| `gcloud scheduler jobs update http` | `--uri=URI` | FLAGS | The full URI path that the request will be sent to. |
| `gcloud scheduler jobs update http` | `--clear-auth-token` | FLAGS | Clear the auth token fields: --oidc-service-account-email, --oidc-token-audience, --oauth-service-account-email, and --oauth-token-scope. |
| `gcloud scheduler jobs update http` | `--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL` | FLAGS | The service account email to be used for generating an OAuth2 access token to be included in the request sent to the target when executing the job. |
| `gcloud scheduler jobs update http` | `--oauth-token-scope=OAUTH_TOKEN_SCOPE` | FLAGS | The scope to be used when generating an OAuth2 access token to be included in the request sent to the target when executing the job. |
| `gcloud scheduler jobs update http` | `--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL` | FLAGS | The service account email to be used for generating an OpenId Connect token to be included in the request sent to the target when executing the job. |
| `gcloud scheduler jobs update http` | `--oidc-token-audience=OIDC_TOKEN_AUDIENCE` | FLAGS | The audience to be used when generating an OpenId Connect token to be included in the request sent to the target when executing the job. |
| `gcloud scheduler jobs update http` | `--clear-headers` | FLAGS | Clear the list of HTTP headers. |
| `gcloud scheduler jobs update http` | `--remove-headers=[REMOVE_HEADERS,...]` | FLAGS | KEY1,KEY2 list of HTTP headers to remove from the request. --remove-headers Accept-Language,Accept |
| `gcloud scheduler jobs update http` | `--update-headers=[KEY=VALUE,...]` | FLAGS | KEY=VALUE pairs of HTTP headers to include in the request. |
| `gcloud scheduler jobs update http` | `--clear-max-backoff` | FLAGS | Clear the field corresponding to --max-backoff. |
| `gcloud scheduler jobs update http` | `--max-backoff=MAX_BACKOFF` | FLAGS | Maximum amount of time to wait before retrying a job after it fails. Default: "3600s". |
| `gcloud scheduler jobs update http` | `--clear-max-doublings` | FLAGS | Clear the field corresponding to --max-doublings. |
| `gcloud scheduler jobs update http` | `--max-doublings=MAX_DOUBLINGS` | FLAGS | Maximum number of times that the interval between failed job retries will be doubled before the increase becomes constant. Default: 5. |
| `gcloud scheduler jobs update http` | `--clear-max-retry-attempts` | FLAGS | Clear the field corresponding to --max-retry-attempts. |
| `gcloud scheduler jobs update http` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | FLAGS | Number of times to retry the request if it fails or times out. |
| `gcloud scheduler jobs update http` | `--clear-max-retry-duration` | FLAGS | Clear the field corresponding to --max-retry-duration. |
| `gcloud scheduler jobs update http` | `--max-retry-duration=MAX_RETRY_DURATION` | FLAGS | Time limit for retrying a failed job, measured from when the job was first run. |
| `gcloud scheduler jobs update http` | `--clear-message-body` | FLAGS | Clear the field corresponding to --message-body or --message-body-from-file. |
| `gcloud scheduler jobs update http` | `--message-body=MESSAGE_BODY` | FLAGS | Data payload to be included as the body of the HTTP request. |
| `gcloud scheduler jobs update http` | `--message-body-from-file=PATH_TO_FILE` | FLAGS | Path to file containing the data payload to be included as the body of the HTTP request. |
| `gcloud scheduler jobs update http` | `--clear-min-backoff` | FLAGS | Clear the field corresponding to --min-backoff. |
| `gcloud scheduler jobs update http` | `--min-backoff=MIN_BACKOFF` | FLAGS | Minimum amount of time to wait before retrying a job after it fails. Default: "5s". |
| `gcloud scheduler jobs update http` | `--clear-time-zone` | FLAGS | Clear the field corresponding to --time-zone. |
| `gcloud scheduler jobs update http` | `--time-zone=TIME_ZONE` | FLAGS | Specifies the time zone to be used in interpreting --schedule. Default: "Etc/UTC". |
| `gcloud scheduler jobs update pubsub` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud scheduler jobs update pubsub` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the job. |
| `gcloud scheduler jobs update pubsub` | `--description=DESCRIPTION` | FLAGS | Human-readable description of the job. |
| `gcloud scheduler jobs update pubsub` | `--schedule=SCHEDULE` | FLAGS | Schedule on which the job will be executed. |
| `gcloud scheduler jobs update pubsub` | `--topic=TOPIC` | FLAGS | Name of the Google Cloud Pub/Sub topic to publish to when the job runs. |
| `gcloud scheduler jobs update pubsub` | `--clear-attributes` | FLAGS | Clear the field corresponding to --attributes. |
| `gcloud scheduler jobs update pubsub` | `--remove-attributes=[REMOVE_ATTRIBUTES,...]` | FLAGS | Comma-separated list of attribute keys to remove with the form "KEY1,KEY2". |
| `gcloud scheduler jobs update pubsub` | `--update-attributes=[KEY=VALUE,...]` | FLAGS | Comma-separated list of attributes. |
| `gcloud scheduler jobs update pubsub` | `--clear-max-backoff` | FLAGS | Clear the field corresponding to --max-backoff. |
| `gcloud scheduler jobs update pubsub` | `--max-backoff=MAX_BACKOFF` | FLAGS | Maximum amount of time to wait before retrying a job after it fails. Default: "3600s". |
| `gcloud scheduler jobs update pubsub` | `--clear-max-doublings` | FLAGS | Clear the field corresponding to --max-doublings. |
| `gcloud scheduler jobs update pubsub` | `--max-doublings=MAX_DOUBLINGS` | FLAGS | Maximum number of times that the interval between failed job retries will be doubled before the increase becomes constant. Default: 5. |
| `gcloud scheduler jobs update pubsub` | `--clear-max-retry-attempts` | FLAGS | Clear the field corresponding to --max-retry-attempts. |
| `gcloud scheduler jobs update pubsub` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | FLAGS | Number of times to retry the request if it fails or times out. |
| `gcloud scheduler jobs update pubsub` | `--clear-max-retry-duration` | FLAGS | Clear the field corresponding to --max-retry-duration. |
| `gcloud scheduler jobs update pubsub` | `--max-retry-duration=MAX_RETRY_DURATION` | FLAGS | Time limit for retrying a failed job, measured from when the job was first run. |
| `gcloud scheduler jobs update pubsub` | `--clear-min-backoff` | FLAGS | Clear the field corresponding to --min-backoff. |
| `gcloud scheduler jobs update pubsub` | `--min-backoff=MIN_BACKOFF` | FLAGS | Minimum amount of time to wait before retrying a job after it fails. Default: "5s". |
| `gcloud scheduler jobs update pubsub` | `--clear-time-zone` | FLAGS | Clear the field corresponding to --time-zone. |
| `gcloud scheduler jobs update pubsub` | `--time-zone=TIME_ZONE` | FLAGS | Specifies the time zone to be used in interpreting --schedule. Default: "Etc/UTC". |
| `gcloud scheduler jobs update pubsub` | `--message-body=MESSAGE_BODY` | FLAGS | Body of the message. |
| `gcloud scheduler jobs update pubsub` | `--message-body-from-file=PATH_TO_FILE` | FLAGS | Path to a file containing the body of the message. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `app-engine` / `http` / `pubsub` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`JOB_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scheduler/jobs/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
