# extensions

| Name | Description | Path |
| --- | --- | --- |
| Managing Lambda Event Function dependencies with layers | A Lambda layer is a .zip file archive that contains supplementary code or data. | [chapter-layers.md](./chapter-layers.md) |
| Creating and managing a layer | Learn how to create, view, update, tag, and delete a Lambda layer, the parent of your layer versions. | [layers-resource.md](./layers-resource.md) |
| Packaging your layer content | Learn how to properly package a Lambda layer. | [packaging-layers.md](./packaging-layers.md) |
| Publishing and deleting layer versions in Lambda | Learn how to publish and delete Lambda layer versions. | [creating-deleting-layers.md](./creating-deleting-layers.md) |
| Adding layers to Event Functions | Learn how to add a Lambda layer to an Event Function. | [adding-layers.md](./adding-layers.md) |
| Controlling access to Lambda layers | Learn which permissions layer publishers and layer consumers need, how to share a layer version with other AWS accounts, how to use tags to control access to layers and layer versions, and how to govern layer sharing in your organization. | [layers-permissions.md](./layers-permissions.md) |
| Using AWS CloudFormation with layers | Learn how to use Lambda layers with CloudFormation. | [layers-cfn.md](./layers-cfn.md) |
| Using AWS SAM with layers | Learn how to use Lambda layers with AWS SAM. | [layers-sam.md](./layers-sam.md) |
| Augment Lambda Event Functions using Lambda extensions | You can use Lambda extensions to augment your Lambda Event Functions. | [lambda-extensions.md](./lambda-extensions.md) |
| Configuring Lambda extensions | Learn how to configure extensions for both Lambda .zip file archives and container images. | [extensions-configuration.md](./extensions-configuration.md) |
| AWS Lambda extensions partners | List of AWS Lambda partners with ready to use extensions. | [extensions-api-partners.md](./extensions-api-partners.md) |
| Using the Lambda Extensions API to create extensions | Use the extensions API to create extensions that integrate code with the Lambda execution environment. | [runtimes-extensions-api.md](./runtimes-extensions-api.md) |
| Accessing real-time telemetry data for extensions using the Telemetry API | The Telemetry API enables your extensions to receive telemetry data directly from Lambda. | [telemetry-api.md](./telemetry-api.md) |
| Lambda Telemetry API reference | Learn how to use the Subscribe API in the Lambda Telemetry API to subscribe a Lambda extension to a telemetry stream. | [telemetry-api-reference.md](./telemetry-api-reference.md) |
| Lambda Telemetry API `Event` schema reference | Learn about all the Event and shared object types that the Lambda Telemetry API supports, and how you can use them. | [telemetry-schema-reference.md](./telemetry-schema-reference.md) |
| Converting Lambda Telemetry API `Event` objects to OpenTelemetry Spans | Learn how to convert Lambda Telemetry API Event objects to OTel Spans using Span Events or Child Spans. | [telemetry-otel-spans.md](./telemetry-otel-spans.md) |
| Using the Lambda Logs API | Lambda extensions can use the Logs API to subscribe to Event Function logs and platform logs. | [runtimes-logs-api.md](./runtimes-logs-api.md) |
