---
source: https://docs.aws.amazon.com/cli/latest/reference/lightsail/push-container-image.html
---

# push-container-image

## Signature / Usage

### Description

Push container image for use in a service deployment.

### Synopsis

```
  push-container-image
--service-name <value>
--image <value>
--label <value>
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--service-name` (string) [required]
The name of the container service to which the container image will be pushed.

`--image` (string) [required]
The name of the container image to push from the local machine to the container service.

`--label` (string) [required]
The label to apply to the registered container image on the container service.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lightsail/push-container-image.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lightsail/push-container-image.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Docker CLI and container image operations after login are covered by `docker`.

## Related

- [cli-service-customizations](./README.md)
- [logs-tail](./logs-tail.md)
