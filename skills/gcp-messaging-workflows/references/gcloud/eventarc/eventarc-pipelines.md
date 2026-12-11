---
source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/pipelines
---

# gcloud eventarc pipelines

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud eventarc pipelines create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFLOW`), also in its description; the email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc pipelines create - create an Eventarc pipeline

SYNOPSIS
    gcloud eventarc pipelines create (PIPELINE : --location=LOCATION)
        --destinations=[http_endpoint_uri=URI],
          [http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],
          [workflow=WORKFLOW],[message_bus=MESSAGE_BUS],
          [pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],
          [network_attachment=NETWORK_ATTACHMENT],
          [google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],
          [google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],
          [oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],
          [oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],
          [output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],
          [output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],
          [output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]
        [--async] [--crypto-key=CRYPTO_KEY] [--labels=[KEY=VALUE,...]]
        [--logging-config=LOGGING_CONFIG]
        [--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]]
        [--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION | --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON | --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]
        [--max-retry-attempts=MAX_RETRY_ATTEMPTS
          --max-retry-delay=MAX_RETRY_DELAY --min-retry-delay=MIN_RETRY_DELAY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Eventarc pipeline.

EXAMPLES
    To create a new pipeline my-pipeline in location us-central1 with its
    destination targeting HTTP endpoint URI 'https://example-endpoint.com',
    run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination and a message binding template, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',http_endpoint_message_binding_template='{"headers":
         {"new-header-key": "new-header-value"}}' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with a Cloud
    Workflow destination WORKFLOW, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 --destinations=workflow=WORKFLOW \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with a message
    bus destination my-message-bus, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 --destinations=message_bus=my-message-bus \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with a Cloud
    Pub/Sub Topic destination my-topic, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 --destinations=pubsub_topic=my-topic \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with a Cloud
    Workflow in project example-project and location us-east1, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=workflow=WORKFLOW,project=example-project,location=us-east1 \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a service account
    example-service-account@example.com for OIDC
    authentication, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',google_oidc_authentication_service_account=example-service-account@example.com \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a service account
    example-service-account@example.com for OIDC
    authentication with audience https://example.com, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',google_oidc_authentication_service_account=example-service-account@example.com,google_oidc_authentication_audience='https://example.com' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a service account
    example-service-account@example.com for OAuth
    token authentication, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',oauth_token_authentication_service_account=example-service-account@example.com \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a service account
    example-service-account@example.com for OAuth
    token authentication with scope
    https://www.googleapis.com/auth/cloud-platform, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',oauth_token_authentication_service_account=example-service-account@example.com,oauth_token_authentication_scope='https://www.googleapis.com/auth/cloud-platform' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and the JSON input
    and output payload formats, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_json= --input-payload-format-json= \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and the Avro input
    and output payload formats, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_avro_schema_definition='{"type": "record",
         "name": "my_record", "fields": [{"name": "my_field", "type":
         "string"}]}' \
            --input-payload-format-avro-schema-definition='{"type":
         "record", "name": "my_record", "fields": [{"name": "my_field",
         "type": "string"}]}' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and the Protobuf
    input and output payload formats, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_protobuf_schema_definition='syntax =
         "proto3"; message Location { string home_address = 1; }' \
            --input-payload-format-protobuf-schema-definition='syntax =
         "proto3"; message Location { string home_address = 1; }' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a transformation
    mediation, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com'--mediations=transformation_template='message.removeFields(["data.credit_card_number","data.ssn"])' \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a INFO level
    logging configuration, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com'--logging_config=INFO \
            --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a custom retry
    policy, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com' \
        --max-retry-attempts=10 --min-retry-delay=2s --max-retry-delay=64s \
        --project=PROJECT_ID

    To create a new pipeline my-pipeline in location us-central1 with an HTTP
    endpoint URI destination https://example-endpoint.com and a Cloud KMS
    CryptoKey, run:

        $ gcloud eventarc pipelines create my-pipeline \
            --location=us-central1 \
            --destinations=http_endpoint_uri='https://example-endpoint.com' \
        --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY \
        --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Pipeline resource - The pipeline to create. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument pipeline on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PIPELINE
          ID of the pipeline or fully qualified identifier for the pipeline.

          To set the pipeline attribute:
          + provide the argument pipeline on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc pipeline, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument pipeline on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

REQUIRED FLAGS
     --destinations=[http_endpoint_uri=URI],[http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],[workflow=WORKFLOW],[message_bus=MESSAGE_BUS],[pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],[network_attachment=NETWORK_ATTACHMENT],[google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],[google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],[oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],[oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],[output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],[output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],[output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]
        The pipeline's destinations. This flag can be repeated to add more
        destinations to the list. Currently, only one destination is supported
        per pipeline. A destination is specified in a dict format. For more
        information, see Create an enrollment to receive events
        (https://cloud.google.com/eventarc/advanced/docs/receive-events/create-enrollment).

        Note: Exactly one of the http_endpoint_uri, workflow, message_bus, or
        pubsub_topic keys must be set.

        Valid keys are:

         http_endpoint_uri
            The URI of the HTTP endpoint. The value must be a RFC2396 URI
            string. Only HTTPS protocol is supported. The host can be either a
            static IP addressable from the VPC specified by the network config,
            or an internal DNS hostname of the service resolvable via Cloud
            DNS. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com'

         http_endpoint_message_binding_template
            The CEL expression used to construct a new HTTP request to be sent
            to the final destination. It can be optionally specified alongside
            with http_endpoint_uri. It represents a configuration used to bind
            a message to the final HTTP request that will be sent to the
            destination. If a binding is not specified, by default the message
            is treated as a CloudEvent and is mapped to the HTTP request
            according to the CloudEvent HTTP Protocol Binding Binary Content
            Mode. The pipeline converts the data field of the message to the
            format provided in output_payload_format and maps it to the body
            field of the result. It also sets the corresponding Content-Type
            header to the output_payload_format type. If the
            output_payload_format is unspecified, then the pipeline will treat
            the data field of the message as opaque binary data and attach it
            to the request body as bytes. In this case, the Content-Type header
            will be set to the value of the datacontenttype attribute set on
            the incoming CloudEvent message if present, or the
            application/octet-stream MIME type otherwise. The pipeline expects
            that the content of the message will adhere to the standard
            CloudEvent format. If not then the outgoing message request may
            fail with a persistent error.

            Note: When http_endpoint_uri is not set,
            http_endpoint_message_binding_template can't be set.

            The result of the CEL expression must be a map of key-value pairs
            such that:

            1. If a map named headers exists on the result of the expression,
            then its key-value pairs are directly mapped to the HTTP request
            headers. The headers values are constructed from the corresponding
            value type's canonical representation. If the headers field does
            not exist, then the resulting HTTP request will not contain
            headers.

            2. If a field named body exists on the result of the expression,
            then its value is directly mapped to the body of the request. If
            the value of the body field is of type bytes or string, then it is
            used as the HTTP request body as-is withouth any conversion. If the
            body field is of any other type, then it is converted to a JSON
            string. If the body field does not exist, then the resulting HTTP
            request will not contain a body.

            3. Any other fields in the resulting expression will be ignored.

            The CEL expression may access the incoming CloudEvent message in
            its definition, as follows:

            1. The data field of the incoming CloudEvent message can be
            accessed using the message.data value.

            2. Each attribute of the incoming CloudEvent message can be
            accessed using the message.<key> value, where <key> is the name of
            the attribute.

            Headers added to the request by previous filters in the chain can
            be accessed in the CEL expression using the headers variable. The
            headers variable defines a map of key-value pairs corresponding to
            the HTTP headers added by previous mediation steps and not the
            headers present on the original incoming request. For example, the
            following CEL expression can be used to construct a headers-only
            HTTP request by adding an additional header to the headers added by
            previous mediations in the pipeline:

                {"headers": headers.merge({"new-header-key": "new-header-value"})}

            Additionally, the following CEL extension functions can be used in
            this CEL expression:

            + toBase64Url: map.toBase64Url() -> string
              - Converts a CelValue to a base64url encoded string.

            + toJsonString: map.toJsonString() -> string
              - Converts a CelValue to a JSON string.

            + merge: map1.merge(map2) -> map3
              - Merges the passed CEL map with the existing CEL map the
                function is applied to. If the same key exists in both maps, or
                if the key's value is type map, then both maps are merged;
                Otherwise, the value from the passed map is used.

            + toMap: list(map).toMap() -> map
              - Converts a CEL list of CEL maps to a single CEL map.

            + toDestinationPayloadFormat:
              message.data.toDestinationPayloadFormat() -> string or bytes
              - Converts the message data to the destination payload format
                specified in output_payload_format. This function is meant to
                be applied to the message.data field. If the destination
                payload format is not set, the function will return the message
                data unchanged.

            + toCloudEventJsonWithPayloadFormat:
              message.toCloudEventJsonWithPayloadFormat() -> map
              - Converts a message to the corresponding structure of JSON
                format for CloudEvents. This function applies
                toDestinationPayloadFormat() to the message data. It also sets
                the corresponding datacontenttype of the CloudEvent, as
                indicated by the output_payload_format field. If
                output_payload_format is not set, it will use the existing
                datacontenttype on the CloudEvent if present; Otherwise, it
                leaves the datacontenttype unset. This function expects that
                the content of the message will adhere to the standard
                CloudEvent format. If it doesn't then this function will fail.
                The result is a CEL map that corresponds to the JSON
                representation of the CloudEvent. To convert that data to a
                JSON string it can be chained with the toJsonString() function.

              For example:

                $ gcloud eventarc pipelines create example-pipeline \
                --destinations=http_endpoint_uri='https://example.com',\
                http_endpoint_message_binding_template='{"headers":
                 headers.merge({"new-header-key": "new-header-value"}),"body":
                 "new-body"}'

         workflow
            The destination Workflow ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=workflow=my-workflow

         message_bus
            The destination Message Bus ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=message_bus=my-message-bus

         pubsub_topic
            The destination Pub/Sub topic ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=pubsub_topic=my-topic

         project
            The project ID of the destination resource. If project is not set,
            then the project ID of the pipeline is used. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=project=example-project,workflow=my-workflow

            Note: When http_endpoint_uri is set, project can't be set.

         location
            The location of the destination resource. If location is not set,
            then the location of the pipeline is used. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=location=us-east1,workflow=my-workflow

            Note: When http_endpoint_uri is set, location can't be set.

         network_attachment
            The ID of the network attachment that allows access to the consumer
            VPC. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=network_attachment=my-network-attachment,\
                http_endpoint_uri='https://example.com'

            Note: network_attachment can only be set when http_endpoint_uri is
            set as well.

         google_oidc_authentication_service_account
            The service account email used to generate the OIDC token. The
            token can be used to invoke Cloud Run and Cloud Run functions
            destinations or HTTP endpoints that support Google OIDC. Note that
            the principal who calls this API must have
            iam.serviceAccounts.actAs permission on the service account. For
            more information, see Service accounts overview
            (https://cloud.google.com/iam/docs/understanding-service-accounts).
            For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                google_oidc_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com

         google_oidc_authentication_audience
            The audience claim which identifies the recipient that the JWT is
            intended for. If unspecified, the destination URI will be used. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                google_oidc_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com,\
                google_oidc_authentication_audience='https://example.com'

            Note: google_oidc_authentication_audience can only be set if
            google_oidc_authentication_service_account is set.

         oauth_token_authentication_service_account
            The service account email used to generate the OAuth token. OAuth
            authorization should generally only be used when calling Google
            APIs hosted on *.googleapis.com. Note that the principal who calls
            this API must have iam.serviceAccounts.actAs permission in the
            service account. For more information, see Service accounts
            overview
            (https://cloud.google.com/iam/docs/understanding-service-accounts).
            For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                oauth_token_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com

         oauth_token_authentication_scope
            The scope used to generate the OAuth token. If unspecified,
            "https://www.googleapis.com/auth/cloud-platform" will be used. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                oauth_token_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com,\
                oauth_token_authentication_scope=https://www.googleapis.com/auth/\
                cloud-platform

            Note: At most one of google_oidc_authentication_service_account or
            oauth_token_authentication_service_account can be set; and
            oauth_token_authentication_scope can only be set if
            oauth_token_authentication_service_account is set.

         output_payload_format_json
            Indicates that the output payload format is JSON. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_json= --input-payload-format-json=

            Note: JSON schemas are not supported. Any value specified by this
            key is ignored.

         output_payload_format_avro_schema_definition
            The schema definition of the Avro output payload format. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_avro_schema_definition='{"type": "record",
                 "name": "my_record", "fields": [{"name": "field1", "type":
                 "string"}]}' \
                    --input-payload-format-avro-schema-definition='{"type":
                 "record", "name": "my_record", "fields": [{"name": "field1",
                 "type": "string"}]}'

         output_payload_format_protobuf_schema_definition
            The schema definition of the Protobuf output payload format. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_protobuf_schema_definition='syntax =
                 "proto3"; message Location { string home_address = 1; }' \
                    --input-payload-format-protobuf-schema-definition='syntax =
                 "proto3"; message Location { string home_address = 1; }'

            Note: If none of the input_payload_format_json,
            input_payload_format_avro_schema_definition, or
            input_payload_format_protobuf_schema_definition is set, then the
            message data is treated as an opaque binary and no output format
            can be set on the pipeline through the output_payload_format_json,
            output_payload_format_avro_schema_definition, or
            output_payload_format_protobuf_schema_definition field. Any
            mediations on the pipeline that involve access to the data field
            will fail as persistent errors.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --crypto-key=CRYPTO_KEY
        Fully qualified name of the crypto key to use for customer-managed
        encryption. If this is unspecified, Google-managed keys will be used
        for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --logging-config=LOGGING_CONFIG
        The logging config of the pipeline. LOGGING_CONFIG must be one of:
        NONE, DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL, ALERT, EMERGENCY.

     --mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]
        The different ways to modify the pipeline. Currently, only one
        mediation is supported per pipeline.

        A mediation is specified in a dict format. Currently, the only valid
        choice is transformation_template.

        This is the template to apply to transform messages.

        For complex transformations, shell parameter processing may fail to
        parse the CEL expressions. Please see gcloud topic flags-file for how
        to use https://cloud.google.com/sdk/gcloud/reference/topic/flags-file
        feature of gcloud to pass in CEL expressions.

        Examples:

            $ gcloud eventarc pipelines create example-pipeline \
                --mediations=transformation_template='message.removeFields(["dat\
            a.credit_card_number","data.ssn"])'

     At most one of these can be specified:

       --input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION
          The pipeline's input payload Avro schema definition. If this is set,
          then any messages not matching this format will be treated as
          persistent errors.

       --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON
          The pipeline's input payload format is JSON. If this is set, then any
          messages not matching this format will be treated as persistent
          errors.

       --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION
          The pipeline's input payload Protobuf schema definition. If this is
          set, then any messages not matching this format will be treated as
          persistent errors.

    The retry policy configuration for the pipeline. The pipeline exponentially
    backs off if the destination is non-responsive or returns a retryable error
    code. The backoff starts with a 1 second delay and doubles the delay after
    each failed attempt. The delay is capped at 60 seconds. If the
    max-retry-delay and min-retry-delay are set to the same value, then the
    duration between retries is constant.

     --max-retry-attempts=MAX_RETRY_ATTEMPTS
        The maximum number of delivery attempts. If not set, the default value
        is 5.

     --max-retry-delay=MAX_RETRY_DELAY
        The maximum retry delay in seconds. If not set, the default value is
        60.

     --min-retry-delay=MIN_RETRY_DELAY
        The minimum retry delay in seconds. If not set, the default value is 1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc pipelines create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',http_endpoint_message_binding_template='{"headers": {"new-header-key": "new-header-value"}}' \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=workflow=WORKFLOW,project=example-project,location=us-east1 \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',google_oidc_authentication_service_account=example-service-account@example-project.iam.gserviceaccount.com \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',google_oidc_authentication_service_account=example-service-account@example-project.iam.gserviceaccount.com,google_oidc_authentication_audience='https://example.com' \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',oauth_token_authentication_service_account=example-service-account@example-project.iam.gserviceaccount.com \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',oauth_token_authentication_service_account=example-service-account@example-project.iam.gserviceaccount.com,oauth_token_authentication_scope='https://www.googleapis.com/auth/cloud-platform' \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_json= \
    --input-payload-format-json= \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_avro_schema_definition='{"type": "record", "name": "my_record", "fields": [{"name": "my_field", "type": "string"}]}' \
    --input-payload-format-avro-schema-definition='{"type": "record", "name": "my_record", "fields": [{"name": "my_field", "type": "string"}]}' \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com',output_payload_format_protobuf_schema_definition='syntax = "proto3"; message Location { string home_address = 1; }' \
    --input-payload-format-protobuf-schema-definition='syntax = "proto3"; message Location { string home_address = 1; }' \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com' \
    --mediations=transformation_template='message.removeFields(["data.credit_card_number","data.ssn"])' \
    --input-payload-format-json= \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com' \
    --logging-config=INFO \
    --project=PROJECT_ID

gcloud eventarc pipelines create my-pipeline \
    --location=us-central1 \
    --destinations=http_endpoint_uri='https://example-endpoint.com' \
    --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY \
    --project=PROJECT_ID
```

### gcloud eventarc pipelines delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PIPELINE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc pipelines delete - delete an Eventarc pipeline

SYNOPSIS
    gcloud eventarc pipelines delete (PIPELINE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Eventarc pipeline.

EXAMPLES
    To delete the pipeline PIPELINE_ID in location us-central1, run:

        $ gcloud eventarc pipelines delete PIPELINE_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Pipeline resource - Pipeline to delete. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument pipeline on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PIPELINE
          ID of the pipeline or fully qualified identifier for the pipeline.

          To set the pipeline attribute:
          + provide the argument pipeline on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc pipeline, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument pipeline on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc pipelines delete
```

### gcloud eventarc pipelines describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PIPELINE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc pipelines describe - describe an Eventarc pipeline

SYNOPSIS
    gcloud eventarc pipelines describe (PIPELINE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Eventarc pipeline.

EXAMPLES
    To describe the pipeline PIPELINE_ID in location us-central1, run:

        $ gcloud eventarc pipelines describe PIPELINE_ID \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Pipeline resource - Pipeline to describe. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument pipeline on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PIPELINE
          ID of the pipeline or fully qualified identifier for the pipeline.

          To set the pipeline attribute:
          + provide the argument pipeline on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc pipeline, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument pipeline on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc pipelines describe
```

### gcloud eventarc pipelines list

```text
NAME
    gcloud eventarc pipelines list - list Eventarc pipelines

SYNOPSIS
    gcloud eventarc pipelines list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Eventarc pipelines.

EXAMPLES
    To list all pipelines in location us-central1, run:

        $ gcloud eventarc pipelines list --location=us-central1

    To list all pipelines in all locations, run:

        $ gcloud eventarc pipelines list --location=-

    or

        $ gcloud eventarc pipelines list

FLAGS
     Location resource - Location for which to list pipelines. This should be
     one of the supported regions. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property eventarc/location with a fully specified name;
      * use '-' location to aggregate results for all Eventarc locations with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property eventarc/location;
        * use '-' location to aggregate results for all Eventarc locations.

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

NOTES
    This variant is also available:

        $ gcloud beta eventarc pipelines list
```

### gcloud eventarc pipelines update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`PIPELINE_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PIPELINE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc pipelines update - update an Eventarc pipeline

SYNOPSIS
    gcloud eventarc pipelines update (PIPELINE : --location=LOCATION) [--async]
        [--destinations=[http_endpoint_uri=URI],
          [http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],
          [workflow=WORKFLOW],[message_bus=MESSAGE_BUS],
          [pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],
          [network_attachment=NETWORK_ATTACHMENT],
          [google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],
          [google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],
          [oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],
          [oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],
          [output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],
          [output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],
          [output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]]
        [--logging-config=LOGGING_CONFIG]
        [--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-crypto-key | --crypto-key=CRYPTO_KEY]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION | --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON | --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]
        [--max-retry-attempts=MAX_RETRY_ATTEMPTS
          --max-retry-delay=MAX_RETRY_DELAY --min-retry-delay=MIN_RETRY_DELAY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Eventarc pipeline.

EXAMPLES
    To update the pipeline PIPELINE_ID with its destination targeting HTTP
    endpoint URI 'https://example-endpoint.com' and network attachment
    'my-network-attachment', run:

        $ gcloud eventarc pipelines update PIPELINE_ID \
             --location=us-central1 \
             --destinations=http_endpoint_uri='https://example-endpoint.com',network_attachment=my-network-attachment \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Pipeline resource - The pipeline to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument pipeline on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PIPELINE
          ID of the pipeline or fully qualified identifier for the pipeline.

          To set the pipeline attribute:
          + provide the argument pipeline on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc pipeline, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument pipeline on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --destinations=[http_endpoint_uri=URI],[http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],[workflow=WORKFLOW],[message_bus=MESSAGE_BUS],[pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],[network_attachment=NETWORK_ATTACHMENT],[google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],[google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],[oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],[oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],[output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],[output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],[output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]
        The pipeline's destinations. This flag can be repeated to add more
        destinations to the list. Currently, only one destination is supported
        per pipeline. A destination is specified in a dict format. For more
        information, see Create an enrollment to receive events
        (https://cloud.google.com/eventarc/advanced/docs/receive-events/create-enrollment).

        Note: Exactly one of the http_endpoint_uri, workflow, message_bus, or
        pubsub_topic keys must be set.

        Valid keys are:

         http_endpoint_uri
            The URI of the HTTP endpoint. The value must be a RFC2396 URI
            string. Only HTTPS protocol is supported. The host can be either a
            static IP addressable from the VPC specified by the network config,
            or an internal DNS hostname of the service resolvable via Cloud
            DNS. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com'

         http_endpoint_message_binding_template
            The CEL expression used to construct a new HTTP request to be sent
            to the final destination. It can be optionally specified alongside
            with http_endpoint_uri. It represents a configuration used to bind
            a message to the final HTTP request that will be sent to the
            destination. If a binding is not specified, by default the message
            is treated as a CloudEvent and is mapped to the HTTP request
            according to the CloudEvent HTTP Protocol Binding Binary Content
            Mode. The pipeline converts the data field of the message to the
            format provided in output_payload_format and maps it to the body
            field of the result. It also sets the corresponding Content-Type
            header to the output_payload_format type. If the
            output_payload_format is unspecified, then the pipeline will treat
            the data field of the message as opaque binary data and attach it
            to the request body as bytes. In this case, the Content-Type header
            will be set to the value of the datacontenttype attribute set on
            the incoming CloudEvent message if present, or the
            application/octet-stream MIME type otherwise. The pipeline expects
            that the content of the message will adhere to the standard
            CloudEvent format. If not then the outgoing message request may
            fail with a persistent error.

            Note: When http_endpoint_uri is not set,
            http_endpoint_message_binding_template can't be set.

            The result of the CEL expression must be a map of key-value pairs
            such that:

            1. If a map named headers exists on the result of the expression,
            then its key-value pairs are directly mapped to the HTTP request
            headers. The headers values are constructed from the corresponding
            value type's canonical representation. If the headers field does
            not exist, then the resulting HTTP request will not contain
            headers.

            2. If a field named body exists on the result of the expression,
            then its value is directly mapped to the body of the request. If
            the value of the body field is of type bytes or string, then it is
            used as the HTTP request body as-is withouth any conversion. If the
            body field is of any other type, then it is converted to a JSON
            string. If the body field does not exist, then the resulting HTTP
            request will not contain a body.

            3. Any other fields in the resulting expression will be ignored.

            The CEL expression may access the incoming CloudEvent message in
            its definition, as follows:

            1. The data field of the incoming CloudEvent message can be
            accessed using the message.data value.

            2. Each attribute of the incoming CloudEvent message can be
            accessed using the message.<key> value, where <key> is the name of
            the attribute.

            Headers added to the request by previous filters in the chain can
            be accessed in the CEL expression using the headers variable. The
            headers variable defines a map of key-value pairs corresponding to
            the HTTP headers added by previous mediation steps and not the
            headers present on the original incoming request. For example, the
            following CEL expression can be used to construct a headers-only
            HTTP request by adding an additional header to the headers added by
            previous mediations in the pipeline:

                {"headers": headers.merge({"new-header-key": "new-header-value"})}

            Additionally, the following CEL extension functions can be used in
            this CEL expression:

            + toBase64Url: map.toBase64Url() -> string
              - Converts a CelValue to a base64url encoded string.

            + toJsonString: map.toJsonString() -> string
              - Converts a CelValue to a JSON string.

            + merge: map1.merge(map2) -> map3
              - Merges the passed CEL map with the existing CEL map the
                function is applied to. If the same key exists in both maps, or
                if the key's value is type map, then both maps are merged;
                Otherwise, the value from the passed map is used.

            + toMap: list(map).toMap() -> map
              - Converts a CEL list of CEL maps to a single CEL map.

            + toDestinationPayloadFormat:
              message.data.toDestinationPayloadFormat() -> string or bytes
              - Converts the message data to the destination payload format
                specified in output_payload_format. This function is meant to
                be applied to the message.data field. If the destination
                payload format is not set, the function will return the message
                data unchanged.

            + toCloudEventJsonWithPayloadFormat:
              message.toCloudEventJsonWithPayloadFormat() -> map
              - Converts a message to the corresponding structure of JSON
                format for CloudEvents. This function applies
                toDestinationPayloadFormat() to the message data. It also sets
                the corresponding datacontenttype of the CloudEvent, as
                indicated by the output_payload_format field. If
                output_payload_format is not set, it will use the existing
                datacontenttype on the CloudEvent if present; Otherwise, it
                leaves the datacontenttype unset. This function expects that
                the content of the message will adhere to the standard
                CloudEvent format. If it doesn't then this function will fail.
                The result is a CEL map that corresponds to the JSON
                representation of the CloudEvent. To convert that data to a
                JSON string it can be chained with the toJsonString() function.

              For example:

                $ gcloud eventarc pipelines create example-pipeline \
                --destinations=http_endpoint_uri='https://example.com',\
                http_endpoint_message_binding_template='{"headers":
                 headers.merge({"new-header-key": "new-header-value"}),"body":
                 "new-body"}'

         workflow
            The destination Workflow ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=workflow=my-workflow

         message_bus
            The destination Message Bus ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=message_bus=my-message-bus

         pubsub_topic
            The destination Pub/Sub topic ID. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=pubsub_topic=my-topic

         project
            The project ID of the destination resource. If project is not set,
            then the project ID of the pipeline is used. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=project=example-project,workflow=my-workflow

            Note: When http_endpoint_uri is set, project can't be set.

         location
            The location of the destination resource. If location is not set,
            then the location of the pipeline is used. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=location=us-east1,workflow=my-workflow

            Note: When http_endpoint_uri is set, location can't be set.

         network_attachment
            The ID of the network attachment that allows access to the consumer
            VPC. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=network_attachment=my-network-attachment,\
                http_endpoint_uri='https://example.com'

            Note: network_attachment can only be set when http_endpoint_uri is
            set as well.

         google_oidc_authentication_service_account
            The service account email used to generate the OIDC token. The
            token can be used to invoke Cloud Run and Cloud Run functions
            destinations or HTTP endpoints that support Google OIDC. Note that
            the principal who calls this API must have
            iam.serviceAccounts.actAs permission on the service account. For
            more information, see Service accounts overview
            (https://cloud.google.com/iam/docs/understanding-service-accounts).
            For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                google_oidc_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com

         google_oidc_authentication_audience
            The audience claim which identifies the recipient that the JWT is
            intended for. If unspecified, the destination URI will be used. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                google_oidc_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com,\
                google_oidc_authentication_audience='https://example.com'

            Note: google_oidc_authentication_audience can only be set if
            google_oidc_authentication_service_account is set.

         oauth_token_authentication_service_account
            The service account email used to generate the OAuth token. OAuth
            authorization should generally only be used when calling Google
            APIs hosted on *.googleapis.com. Note that the principal who calls
            this API must have iam.serviceAccounts.actAs permission in the
            service account. For more information, see Service accounts
            overview
            (https://cloud.google.com/iam/docs/understanding-service-accounts).
            For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                oauth_token_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com

         oauth_token_authentication_scope
            The scope used to generate the OAuth token. If unspecified,
            "https://www.googleapis.com/auth/cloud-platform" will be used. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                oauth_token_authentication_service_account=example-service-account@e\
                xample-project.gserviceaccount.iam.com,\
                oauth_token_authentication_scope=https://www.googleapis.com/auth/\
                cloud-platform

            Note: At most one of google_oidc_authentication_service_account or
            oauth_token_authentication_service_account can be set; and
            oauth_token_authentication_scope can only be set if
            oauth_token_authentication_service_account is set.

         output_payload_format_json
            Indicates that the output payload format is JSON. For example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_json= --input-payload-format-json=

            Note: JSON schemas are not supported. Any value specified by this
            key is ignored.

         output_payload_format_avro_schema_definition
            The schema definition of the Avro output payload format. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_avro_schema_definition='{"type": "record",
                 "name": "my_record", "fields": [{"name": "field1", "type":
                 "string"}]}' \
                    --input-payload-format-avro-schema-definition='{"type":
                 "record", "name": "my_record", "fields": [{"name": "field1",
                 "type": "string"}]}'

         output_payload_format_protobuf_schema_definition
            The schema definition of the Protobuf output payload format. For
            example:

                $ gcloud eventarc pipelines create example-pipeline \
                  --destinations=http_endpoint_uri='https://example.com',\
                output_payload_format_protobuf_schema_definition='syntax =
                 "proto3"; message Location { string home_address = 1; }' \
                    --input-payload-format-protobuf-schema-definition='syntax =
                 "proto3"; message Location { string home_address = 1; }'

            Note: If none of the input_payload_format_json,
            input_payload_format_avro_schema_definition, or
            input_payload_format_protobuf_schema_definition is set, then the
            message data is treated as an opaque binary and no output format
            can be set on the pipeline through the output_payload_format_json,
            output_payload_format_avro_schema_definition, or
            output_payload_format_protobuf_schema_definition field. Any
            mediations on the pipeline that involve access to the data field
            will fail as persistent errors.

     --logging-config=LOGGING_CONFIG
        The logging config of the pipeline. LOGGING_CONFIG must be one of:
        NONE, DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL, ALERT, EMERGENCY.

     --mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]
        The different ways to modify the pipeline. Currently, only one
        mediation is supported per pipeline.

        A mediation is specified in a dict format. Currently, the only valid
        choice is transformation_template.

        This is the template to apply to transform messages.

        For complex transformations, shell parameter processing may fail to
        parse the CEL expressions. Please see gcloud topic flags-file for how
        to use https://cloud.google.com/sdk/gcloud/reference/topic/flags-file
        feature of gcloud to pass in CEL expressions.

        Examples:

            $ gcloud eventarc pipelines create example-pipeline \
                --mediations=transformation_template='message.removeFields(["dat\
            a.credit_card_number","data.ssn"])'

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-crypto-key
          Remove the previously configured crypto key. The channel will
          continue to be encrypted using Google-managed keys.

       --crypto-key=CRYPTO_KEY
          Fully qualified name of the crypto key to use for customer-managed
          encryption. If this is unspecified, Google-managed keys will be used
          for encryption.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud eventarc pipelines update PIPELINE_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud eventarc pipelines update PIPELINE_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION
          The pipeline's input payload Avro schema definition. If this is set,
          then any messages not matching this format will be treated as
          persistent errors.

       --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON
          The pipeline's input payload format is JSON. If this is set, then any
          messages not matching this format will be treated as persistent
          errors.

       --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION
          The pipeline's input payload Protobuf schema definition. If this is
          set, then any messages not matching this format will be treated as
          persistent errors.

    The retry policy configuration for the pipeline. The pipeline exponentially
    backs off if the destination is non-responsive or returns a retryable error
    code. The backoff starts with a 1 second delay and doubles the delay after
    each failed attempt. The delay is capped at 60 seconds. If the
    max-retry-delay and min-retry-delay are set to the same value, then the
    duration between retries is constant.

     --max-retry-attempts=MAX_RETRY_ATTEMPTS
        The maximum number of delivery attempts. If not set, the default value
        is 5.

     --max-retry-delay=MAX_RETRY_DELAY
        The maximum retry delay in seconds. If not set, the default value is
        60.

     --min-retry-delay=MIN_RETRY_DELAY
        The minimum retry delay in seconds. If not set, the default value is 1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc pipelines update
```

### gcloud beta eventarc pipelines create

```text
NAME
    gcloud beta eventarc pipelines create - create an Eventarc pipeline

SYNOPSIS
    gcloud beta eventarc pipelines create (PIPELINE : --location=LOCATION)
        --destinations=[http_endpoint_uri=URI],
          [http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],
          [workflow=WORKFLOW],[message_bus=MESSAGE_BUS],
          [pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],
          [network_attachment=NETWORK_ATTACHMENT],
          [google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],
          [google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],
          [oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],
          [oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],
          [output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],
          [output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],
          [output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]
        [--async] [--crypto-key=CRYPTO_KEY] [--labels=[KEY=VALUE,...]]
        [--logging-config=LOGGING_CONFIG]
        [--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]]
        [--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION | --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON | --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]
        [--max-retry-attempts=MAX_RETRY_ATTEMPTS
          --max-retry-delay=MAX_RETRY_DELAY --min-retry-delay=MIN_RETRY_DELAY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc pipelines delete

```text
NAME
    gcloud beta eventarc pipelines delete - delete an Eventarc pipeline

SYNOPSIS
    gcloud beta eventarc pipelines delete (PIPELINE : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc pipelines describe

```text
NAME
    gcloud beta eventarc pipelines describe - describe an Eventarc pipeline

SYNOPSIS
    gcloud beta eventarc pipelines describe (PIPELINE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc pipelines list

```text
NAME
    gcloud beta eventarc pipelines list - list Eventarc pipelines

SYNOPSIS
    gcloud beta eventarc pipelines list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc pipelines update

```text
NAME
    gcloud beta eventarc pipelines update - update an Eventarc pipeline

SYNOPSIS
    gcloud beta eventarc pipelines update (PIPELINE : --location=LOCATION)
        [--async]
        [--destinations=[http_endpoint_uri=URI],
          [http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],
          [workflow=WORKFLOW],[message_bus=MESSAGE_BUS],
          [pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],
          [network_attachment=NETWORK_ATTACHMENT],
          [google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],
          [google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],
          [oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],
          [oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],
          [output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],
          [output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],
          [output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]]
        [--logging-config=LOGGING_CONFIG]
        [--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-crypto-key | --crypto-key=CRYPTO_KEY]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION | --input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON | --input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]
        [--max-retry-attempts=MAX_RETRY_ATTEMPTS
          --max-retry-delay=MAX_RETRY_DELAY --min-retry-delay=MIN_RETRY_DELAY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud eventarc pipelines create` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud eventarc pipelines create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc pipeline, which should be one of the supported regions. |
| `gcloud eventarc pipelines create` | `--destinations=[http_endpoint_uri=URI],[http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],[workflow=WORKFLOW],[message_bus=MESSAGE_BUS],[pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],[network_attachment=NETWORK_ATTACHMENT],[google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],[google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],[oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],[oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],[output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],[output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],[output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]` | REQUIRED FLAGS | The pipeline's destinations. |
| `gcloud eventarc pipelines create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc pipelines create` | `--crypto-key=CRYPTO_KEY` | OPTIONAL FLAGS | Fully qualified name of the crypto key to use for customer-managed encryption. |
| `gcloud eventarc pipelines create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud eventarc pipelines create` | `--logging-config=LOGGING_CONFIG` | OPTIONAL FLAGS | The logging config of the pipeline. |
| `gcloud eventarc pipelines create` | `--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]` | OPTIONAL FLAGS | The different ways to modify the pipeline. |
| `gcloud eventarc pipelines create` | `--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION` | OPTIONAL FLAGS | The pipeline's input payload Avro schema definition. |
| `gcloud eventarc pipelines create` | `--input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON` | OPTIONAL FLAGS | The pipeline's input payload format is JSON. |
| `gcloud eventarc pipelines create` | `--input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION` | OPTIONAL FLAGS | The pipeline's input payload Protobuf schema definition. |
| `gcloud eventarc pipelines create` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | OPTIONAL FLAGS | The maximum number of delivery attempts. |
| `gcloud eventarc pipelines create` | `--max-retry-delay=MAX_RETRY_DELAY` | OPTIONAL FLAGS | The maximum retry delay in seconds. |
| `gcloud eventarc pipelines create` | `--min-retry-delay=MIN_RETRY_DELAY` | OPTIONAL FLAGS | The minimum retry delay in seconds. |
| `gcloud eventarc pipelines delete` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud eventarc pipelines delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc pipeline, which should be one of the supported regions. |
| `gcloud eventarc pipelines delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc pipelines describe` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud eventarc pipelines describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc pipeline, which should be one of the supported regions. |
| `gcloud eventarc pipelines list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud eventarc pipelines list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud eventarc pipelines list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud eventarc pipelines list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud eventarc pipelines list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud eventarc pipelines list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud eventarc pipelines update` | `PIPELINE` | POSITIONAL ARGUMENTS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud eventarc pipelines update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc pipeline, which should be one of the supported regions. |
| `gcloud eventarc pipelines update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc pipelines update` | `--destinations=[http_endpoint_uri=URI],[http_endpoint_message_binding_template=HTTP_ENDPOINT_MESSAGE_BINDING_TEMPLATE],[workflow=WORKFLOW],[message_bus=MESSAGE_BUS],[pubsub_topic=PUBSUB_TOPIC],[project=PROJECT],[location=LOCATION],[network_attachment=NETWORK_ATTACHMENT],[google_oidc_authentication_service_account=GOOGLE_OIDC_AUTHENTICATION_SERVICE_ACCOUNT],[google_oidc_authentication_audience=GOOGLE_OIDC_AUTHENTICATION_AUDIENCE],[oauth_token_authentication_service_account=OAUTH_TOKEN_AUTHENTICATION_SERVICE_ACCOUNT],[oauth_token_authentication_scope=OAUTH_TOKEN_AUTHENTICATION_SCOPE],[output_payload_format_json=OUTPUT_PAYLOAD_FORMAT_JSON],[output_payload_format_avro_schema_definition=OUTPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION],[output_payload_format_protobuf_schema_definition=OUTPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION]#[...]` | FLAGS | The pipeline's destinations. |
| `gcloud eventarc pipelines update` | `--logging-config=LOGGING_CONFIG` | FLAGS | The logging config of the pipeline. |
| `gcloud eventarc pipelines update` | `--mediations=[transformation_template=TRANSFORMATION_TEMPLATE#...]` | FLAGS | The different ways to modify the pipeline. |
| `gcloud eventarc pipelines update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud eventarc pipelines update` | `--clear-crypto-key` | FLAGS | Remove the previously configured crypto key. |
| `gcloud eventarc pipelines update` | `--crypto-key=CRYPTO_KEY` | FLAGS | Fully qualified name of the crypto key to use for customer-managed encryption. |
| `gcloud eventarc pipelines update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud eventarc pipelines update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud eventarc pipelines update` | `--input-payload-format-avro-schema-definition=INPUT_PAYLOAD_FORMAT_AVRO_SCHEMA_DEFINITION` | FLAGS | The pipeline's input payload Avro schema definition. |
| `gcloud eventarc pipelines update` | `--input-payload-format-json=INPUT_PAYLOAD_FORMAT_JSON` | FLAGS | The pipeline's input payload format is JSON. |
| `gcloud eventarc pipelines update` | `--input-payload-format-protobuf-schema-definition=INPUT_PAYLOAD_FORMAT_PROTOBUF_SCHEMA_DEFINITION` | FLAGS | The pipeline's input payload Protobuf schema definition. |
| `gcloud eventarc pipelines update` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | FLAGS | The maximum number of delivery attempts. |
| `gcloud eventarc pipelines update` | `--max-retry-delay=MAX_RETRY_DELAY` | FLAGS | The maximum retry delay in seconds. |
| `gcloud eventarc pipelines update` | `--min-retry-delay=MIN_RETRY_DELAY` | FLAGS | The minimum retry delay in seconds. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--destinations=key=value,...` are written as placeholders (`PIPELINE_ID`, `WORKFLOW`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud eventarc pipelines update` (added: `PIPELINE_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `example-service-account@example-project.gserviceaccount.iam.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `example-service-account@example.com` for `example-service-account@example-project.gserviceaccount.iam.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example service account `example-service-account@example-project.gserviceaccount.iam.com` uses the domain `gserviceaccount.iam.com`; service account emails end in `iam.gserviceaccount.com` (`SA_NAME@PROJECT_ID.iam.gserviceaccount.com`), so the runnable form uses `example-service-account@example-project.iam.gserviceaccount.com`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the logging example joins `--destinations=http_endpoint_uri='https://example-endpoint.com'` and `--logging_config=INFO` without a space, so the setting becomes part of the `--destinations` value, and the flag in the SYNOPSIS is `--logging-config` (gcloud 593.0.0 rejects `--logging_config`: "did you mean '--logging-config'?"); the runnable form passes `--logging-config=INFO` as its own flag.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the mediation example joins `--destinations=http_endpoint_uri='https://example-endpoint.com'` and `--mediations=...` without a space, so `--mediations` becomes part of the `--destinations` value; the runnable form passes `--mediations` as its own flag.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the mediation example reads `data.credit_card_number` and `data.ssn` but sets no input payload format; the `--destinations` description says that when none of `input_payload_format_json`, `input_payload_format_avro_schema_definition` or `input_payload_format_protobuf_schema_definition` is set, the message data is treated as opaque binary and "Any mediations on the pipeline that involve access to the data field will fail as persistent errors"; the runnable form adds `--input-payload-format-json=`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/pipelines (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
