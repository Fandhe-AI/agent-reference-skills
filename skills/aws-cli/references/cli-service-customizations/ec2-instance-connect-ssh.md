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

### Options

`--instance-id` (string) [required]
Specify the ID of the EC2 instance to connect to.

`--instance-ip` (string)
Specify the IP address of the instance to connect to.

`--private-key-file` (string)
Specify the path to the private key file for login.

`--os-user` (string)
Specify the OS SSH user. (Default: ec2-user)

`--ssh-port` (integer)
Specify the SSH port. (Default: 22)

`--local-forwarding` (string)
Specify the local forwarding specification as defined by your OpenSSH client. (Example: 3336:remote.host:3306)

`--connection-type` (string)
Specify how to SSH into the instance. (Default: auto)

> - direct: SSH directly to the instance. The CLI tries to connect using the IP addresses in the following order:
>   - Public IPv4
>   - IPv6
>   - Private IPv4
> - eice: SSH using EC2 Instance Connect Endpoint. The CLI tries to connect using the private IPv4 address, falling back to IPv6 if the instance has no private IPv4.
> - auto: The CLI automatically determines the connection type (direct or eice) to use based on the instance info. Currently the CLI tries to connect using the IP addresses in the following order and with the corresponding connection type:
>   - Public IPv4: direct
>   - Private IPv4: eice
>   - IPv6: direct

> In the future, we might change the behavior of the auto connection type. To ensure that your desired connection type is used, we recommend that you explicitly set the –connection-type to either direct or eice.

`--eice-options` (structure)
Specify the options for your EC2 Instance Connect Endpoint.maxTunnelDuration -> (integer)

> > Specify the maximum duration (in seconds) for an established TCP connection. Default: 3600 seconds (1 hour).

> endpointId -> (string)

> > Specify the EC2 Instance Connect Endpoint ID to use to open the tunnel.

> dnsName -> (string)

> > Specify the EC2 Instance Connect Endpoint DNS name to use to open the tunnel. If this is specified, you must also specify endpointId.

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
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [ec2-instance-connect-open-tunnel](./ec2-instance-connect-open-tunnel.md)
