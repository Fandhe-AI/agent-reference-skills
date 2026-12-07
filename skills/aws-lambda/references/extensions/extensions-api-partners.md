---
source: https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html
---

# AWS Lambda extensions partners

## Signature / Usage

AWS Lambda has partnered with several third party entities to provide extensions to integrate with your Lambda Event Functions. The following list details third party extensions that are ready for you to use at any time.
- [AppDynamics](https://docs.appdynamics.com/display/PRO20X/Use+the+AppDynamics+AWS+Lambda+Extension+to+Instrument+Serverless+APM+at+Runtime) – Provides automatic instrumentation of Node.js or Python Lambda Event Functions, providing visibility and alerting on Event Function performance.
- [Axiom](https://axiom.co/docs/apps/lambda) – Provides dashboards for monitoring Lambda Event Function performance and aggregate system-level metrics.
- [Datadog](https://docs.datadoghq.com/serverless/datadog_lambda_library/extension/) – Provides comprehensive, real-time visibility to your serverless applications through the use of metrics, traces, and logs.
- [Dynatrace](https://www.dynatrace.com/support/help/technology-support/cloud-platforms/amazon-web-services/integrations/deploy-oneagent-as-lambda-extension/) – Provides visibility into traces and metrics, and uses AI for automated error detection and root cause analysis across the entire application stack.
- [Elastic](https://www.elastic.co/guide/en/apm/agent/nodejs/current/lambda.html) – Provides Application Performance Monitoring (APM) to identify and resolve root cause issues using correlated traces, metrics, and logs.
- [Epsagon](https://docs.epsagon.com/docs/environment-monitoring/lambda/intro) – Listens to invocation events, stores traces, and sends them in parallel to Lambda Event Function executions.
- [Fastly](https://docs.fastly.com/signalsciences/install-guides/paas/aws-lambda/)– Protects your Lambda Event Functions from suspicious activity, such as injection-style attacks, account takeover through credential stuffing, malicious bots, and API abuse.
- [HashiCorp Vault](https://learn.hashicorp.com/tutorials/vault/aws-lambda) – Manages secrets and makes them available for developers to use within Event Function code, without making Event Functions Vault aware.
- [Honeycomb](https://docs.honeycomb.io/getting-data-in/integrations/aws/aws-lambda/) – Observability tool for debugging your app stack.
- [Lumigo](https://docs.lumigo.io/docs/lambda-extensions) – Profiles Lambda Event Function invocations and collects metrics for troubleshooting issues in serverless and microservice environments.
- [New Relic](https://docs.newrelic.com/docs/serverless-function-monitoring/aws-lambda-monitoring/get-started/monitoring-aws-lambda-serverless-monitoring) – Runs alongside Lambda Event Functions, automatically collecting, enhancing, and transporting telemetry to New Relic's unified observability platform.
- [Sedai](https://docs.sedai.io/get-started/platform/optimization/aws/lambda) – An autonomous cloud management platform, powered by AI/ML, that delivers continuous optimization for cloud operations teams to maximize cloud cost savings, performance, and availability at scale.
- [Sentry](https://docs.sentry.io/platforms/javascript/guides/aws-lambda/) – Diagnose, fix, and optimize performance of Lambda Event Functions.
- [Site24x7](https://www.site24x7.com/help/aws/lambda-execution-logs.html) – Achieve real-time observability into your Lambda environments
- [Splunk](https://github.com/signalfx/splunk-otel-lambda) – Collects high-resolution, low-latency metrics for efficient and effective monitoring of Lambda Event Functions.
- [Sumo Logic](https://help.sumologic.com/03Send-Data/Collect-from-Other-Data-Sources/Collect_AWS_Lambda_Logs_using_an_Extension) – Provides visibility into the health and performance of serverless applications.
- [Salt Security](https://salt.security/press-releases/salt-security-becomes-the-first-and-only-api-security-vendor-to-join-aws-lambda-ready-program?) – Simplifies API posture governance and API security for Lambda Event Functions through automated setup and support for diverse runtimes.

### AWS managed extensions

AWS provides its own managed extensions, including:
- [AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-integration-lambda-extensions.html#appconfig-integration-lambda-extensions-enabling) – Use feature flags and dynamic data to update your Lambda Event Functions. You can also use this extension to update other dynamic configuration, such as ops throttling and tuning.
- [Amazon CodeGuru Profiler](https://docs.aws.amazon.com/codeguru/latest/profiler-ug/python-lambda-layers.html) – Improves application performance and reduces cost by pinpointing an application's most expensive line of code and providing recommendations for improving code.
- [CloudWatch Lambda Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights.html) – Monitor, troubleshoot, and optimize the performance of your Lambda Event Functions through automated dashboards.
- [AWS Distro for OpenTelemetry (ADOT)](https://aws.amazon.com/otel) – Enables Event Functions to send trace data to AWS monitoring services such as AWS X-Ray, and to destinations that support OpenTelemetry such as Honeycomb and Lightstep.
- [AWS Parameters and Secrets](https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html) – Securely retrieve parameters from AWS Systems Manager Parameter Store and secrets from AWS Secrets Manager in Lambda Event Functions.

For additional extensions samples and demo projects, see [AWS Lambda Extensions](https://github.com/aws-samples/aws-lambda-extensions).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html

Adapted (not in the official docs): `ADD` does not unpack a `.zip` file, and the shell-form `CMD` is not a handler for the Lambda base image. The extension is copied as already extracted files, and the handler is passed as a JSON array with the code placed in `${LAMBDA_TASK_ROOT}`.

```dockerfile
FROM public.ecr.aws/lambda/python:3.11

# Copy and install the app into the task root
COPY app.py requirements.txt ${LAMBDA_TASK_ROOT}/
RUN pip install -r ${LAMBDA_TASK_ROOT}/requirements.txt

# Copy an already extracted extension (unzip my-extension.zip beforehand) into /opt/extensions
COPY extensions/ /opt/extensions/
RUN chmod -R +x /opt/extensions

# Handler as module.function in JSON array form
CMD ["app.handler"]
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page lists partner extensions, and the borrowed Dockerfile shows how an extension is added to a function that is deployed as a container image.
- Adapted from the official docs: the official example uses `ADD my-extension.zip /opt/extensions` (Docker `ADD` copies a local `.zip` file without extracting it) and the shell-form `CMD python ./my-function.py` (the Lambda Python base image expects a handler such as `module.function`). The example here copies extracted extension files and uses `CMD ["app.handler"]`.

## Related

- [extensions](./README.md)
- [extensions-configuration](./extensions-configuration.md)
- [runtimes-extensions-api](./runtimes-extensions-api.md)
