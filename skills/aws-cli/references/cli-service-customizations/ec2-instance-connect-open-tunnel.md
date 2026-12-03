---
source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/open-tunnel.html
---

# open-tunnel

## Signature / Usage

### Description

Opens a websocket tunnel to the specified EC2 Instance or IP address.

### Synopsis

```
  open-tunnel
[--instance-id <value>]
[--instance-connect-endpoint-id <value>]
[--instance-connect-endpoint-dns-name <value>]
[--private-ip-address <value>]
[--remote-port <value>]
[--local-port <value>]
[--max-tunnel-duration <value>]
[--max-websocket-connections <value>]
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

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--instance-id` | string | no | Specify the id of the EC2 instance that a tunnel should be opened for. |
| `--instance-connect-endpoint-id` | string | no | Specify the EC2 Instance Connect Endpoint Id that should be used to open the tunnel. |
| `--instance-connect-endpoint-dns-name` | string | no | Specify the EC2 Instance Connect Endpoint DNS Name that should be used to open the tunnel. If this is specified, you must specify instance-connect-endpoint-id. |
| `--private-ip-address` | string | no | Specify the private IPv4 (or IPv6) address to open a tunnel for. If this is specified, you must specify instance-connect-endpoint-id. |
| `--remote-port` | integer | no | Specify the remote port to connect to on the instance. This defaults to port 22. |
| `--local-port` | integer | no | Specify the local port to listen on. Each new connection will have a separate websocket tunnel read and write to it. |
| `--max-tunnel-duration` | integer | no | Specify the maximum time, in seconds, to keep a websocket tunnel alive for. This defaults to 3600 seconds. |
| `--max-websocket-connections` | integer | no | Specify the maximum amount of websocket connections allowed when local-port is specified. This value defaults to 10. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/open-tunnel.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/open-tunnel.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [ec2-instance-connect-ssh](./ec2-instance-connect-ssh.md)
