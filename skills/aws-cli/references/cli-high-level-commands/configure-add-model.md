---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/add-model.html
---


# add-model

## Signature / Usage

### Description

Adds a service JSON model to the appropriate location in ~/.aws/models. Once the model gets added, CLI commands and Boto3 clients will be immediately available for the service JSON model provided.

### Synopsis

```
  add-model
--service-model <value>
[--service-name <value>]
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

### Examples

**To add a model**

The following `add-model` example adds a service model from a file named `service.json`.

```bash
aws configure add-model \
    --service-model file://service.json
```

Contents of `service.json`:

```json
{
    "version": "2.0",
    "metadata": {
        "apiVersion": "2023-01-01",
        "endpointPrefix": "service",
        "jsonVersion": "1.1",
        "protocol": "json",
        "serviceFullName": "Example Service",
        "serviceId": "Service",
        "signatureVersion": "v4",
        "signingName": "service",
        "targetPrefix": "ExampleService",
        "uid": "service-2023-01-01"
    },
    "operations": {
        "ListWidgets": {
            "name": "ListWidgets",
            "http": {
                "method": "POST",
                "requestUri": "/"
            },
            "input": {
                "shape": "ListWidgetsRequest"
            },
            "output": {
                "shape": "ListWidgetsResponse"
            }
        }
    },
    "shapes": {
        "ListWidgetsRequest": {
            "type": "structure",
            "members": {
                "MaxResults": {
                    "shape": "Integer"
                }
            }
        },
        "ListWidgetsResponse": {
            "type": "structure",
            "members": {
                "Widgets": {
                    "shape": "WidgetList"
                }
            }
        },
        "WidgetList": {
            "type": "list",
            "member": {
                "shape": "String"
            }
        },
        "Integer": {
            "type": "integer"
        },
        "String": {
            "type": "string"
        }
    }
}
```

This command produces no output.

Adding a model replaces existing commands for the service defined in the model. To leave existing commands as-is, specify a different service name to use for the new commands.

```bash
aws configure add-model \
    --service-model file://service.json \
    --service-name service2
```

For more information, see [Configuring settings for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html) in the *AWS CLI User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-model` | string | yes | The contents of the service JSON model. |
| `--service-name` | string | no | Overrides the default name used by the service JSON model to generate CLI service commands and Boto3 clients. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/add-model.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/add-model.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
