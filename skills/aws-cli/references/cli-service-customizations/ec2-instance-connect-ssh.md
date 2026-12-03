---
source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/ssh.html
---

# ssh

## Signature / Usage

### Description

Connect to your EC2 instance using your OpenSSH client.

### Synopsis

```
  ssh
--instance-id <value>
[--instance-ip <value>]
[--private-key-file <value>]
[--os-user <value>]
[--ssh-port <value>]
[--local-forwarding <value>]
[--connection-type <value>]
[--eice-options <value>]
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
| `--instance-id` | string | yes | Specify the ID of the EC2 instance to connect to. |
| `--instance-ip` | string | no | Specify the IP address of the instance to connect to. |
| `--private-key-file` | string | no | Specify the path to the private key file for login. |
| `--os-user` | string | no | Specify the OS SSH user. (Default: ec2-user) |
| `--ssh-port` | integer | no | Specify the SSH port. (Default: 22) |
| `--local-forwarding` | string | no | Specify the local forwarding specification as defined by your OpenSSH client. (Example: 3336:remote.host:3306) |
| `--connection-type` | string | no | Specify how to SSH into the instance. (Default: auto)<br>- direct: SSH directly to the instance. The CLI tries to connect using the IP addresses in the following order:<br>  - Public IPv4<br>  - IPv6<br>  - Private IPv4<br>- eice: SSH using EC2 Instance Connect Endpoint. The CLI tries to connect using the private IPv4 address, falling back to IPv6 if the instance has no private IPv4.<br>- auto: The CLI automatically determines the connection type (direct or eice) to use based on the instance info. Currently the CLI tries to connect using the IP addresses in the following order and with the corresponding connection type:<br>  - Public IPv4: direct<br>  - Private IPv4: eice<br>  - IPv6: direct<br>In the future, we might change the behavior of the auto connection type. To ensure that your desired connection type is used, we recommend that you explicitly set the –connection-type to either direct or eice. |
| `--eice-options` | structure | no | Specify the options for your EC2 Instance Connect Endpoint.maxTunnelDuration -> (integer)<br>Specify the maximum duration (in seconds) for an established TCP connection. Default: 3600 seconds (1 hour).<br>endpointId -> (string)<br>Specify the EC2 Instance Connect Endpoint ID to use to open the tunnel.<br>dnsName -> (string)<br>Specify the EC2 Instance Connect Endpoint DNS name to use to open the tunnel. If this is specified, you must also specify endpointId. |

### Syntax of `--eice-options`

Shorthand Syntax:

```
maxTunnelDuration=integer,endpointId=string,dnsName=string
```

JSON Syntax:

```json
{
  "maxTunnelDuration": integer,
  "endpointId": "string",
  "dnsName": "string"
}
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/ssh.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/ssh.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [ec2-instance-connect-open-tunnel](./ec2-instance-connect-open-tunnel.md)
