---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX-client-config-Go.html
---

# Default client configuration for Go

## Signature / Usage

This guide will walk you through the configuration options that allow you to fine-tune your DAX client's performance, connection management, and logging behavior. By understanding the default settings and how to customize them, you can optimize your Go application's interaction with DAX.

### DAX Go SDK Client Defaults

> [!NOTE]
> For `time.Duration`, the default unit is nanosecond. If we don’t specify any unit for any parameter then it will consider that as nano seconds: `daxCfg.ClusterUpdateInterval = 10` means 10 nano seconds. (`daxCfg.ClusterUpdateInterval = 10 * time.Millisecond` means 10 milliseconds).

### Client creation

**To create a DAX client:**
- Create DAX config, then create DAX client using DAX config. Using this, you can overwrite a DAX configuration if required.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-go-2.html

Adapted (not in the official docs): a module is initialized first and the sample is fetched at `v1.0.0` (the version used by the run-application page).

```
go mod init dax-sample
go get github.com/aws-samples/sample-aws-dax-go-v2@v1.0.0
```

## Options / Props

### DAX Go SDK Client Defaults

| Parameter | Type | Description |
| --- | --- | --- |
| `Region`<br />required | `string` | The AWS Region to use for the DAX client (example- 'us-east-1'). This is a required parameter if not provided through the environment. |
| `HostPorts`<br />required | `[] string` | List of DAX cluster endpoints to which SDK connects. <br />For example:<br />Non-Encrypted – dax://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com<br />Encrypted – daxs://my-cluster.l6fzcv.dax-clusters.us-east-1.amazonaws.com |
| `MaxPendingConnectionsPerHost`<br />default 10 | `number` | Number of concurrent connection attempts. (Connections can be in the process of being established concurrently.) |
| `ClusterUpdateThreshold`<br />default 125 \* time.Millisecond | `time.Duration` | The minimum time that must elapse between cluster refreshes. |
| `ClusterUpdateInterval`<br />default 4 \* time.Second | `time.Duration` | The interval at which the client will automatically refresh the DAX cluster information. |
| `IdleConnectionsReapDelay`<br />default 30 \* time.Second | `time.Duration` | The interval at which the client will close idle connections in the DAX client. |
| `ClientHealthCheckInterval`<br />default 5 \* time.Second | `time.Duration` | The interval at which the client will perform health checks on the DAX cluster endpoints. |
| `Credentials`<br />default | `aws.CredentialsProvider` | The AWS credentials used by the DAX client to authenticate requests to the DAX service. See [Credentials and Credential Providers](https://docs.aws.amazon.com/sdk-for-go/v2/developer-guide/migrate-gosdk.html#credentials--credential-providers). |
| `DialContext`<br />default | `func` | A custom function used by the DAX client to establish connections to the DAX cluster. |
| `SkipHostnameVerification`<br />default false | bool | Skip hostname verification of TLS connections. This setting only affects encrypted clusters. When set to True, it disables hostname verification. Disabling verification means you can't authenticate the identity of the cluster you're connecting to, which poses security risks. By default, hostname verification is enabled. |
| `RouteManagerEnabled`<br />default false | `bool` | This flag is used to remove routes facing network errors. |
| `RequestTimeout`<br />default 60 \* time.Second | `time.Duration` | This defines the maximum time the client will wait for a response from DAX.<br />Priority: Context timeout (if set) > `RequestTimmeout` (if set) > Default 60s `RequestTimeout`. |
| `WriteRetries`<br />default 2 | `number` | The number of retries to attempt for write requests that fail. |
| `ReadRetries`<br />default 2 | `number` | The number of retries to attempt for read requests that fail. |
| `RetryDelay`<br />default 0 | `time.Duration` | The delay for non-throttled errors (in seconds) for retry attempts when a request fails. |
| `Logger`<br />optional | `logging.Logger` | Logger is an interface for logging entries at certain classifications. |
| `LogLevel`<br />default utils.LogOff | `number` | This loglevel is defined for DAX only. It can be imported using [github.com/aws/aws-dax-go-v2/tree/main/dax/utils](https://github.com/aws/aws-dax-go-v2/tree/main/dax/utils). <pre>const (    <br /> LogOff LogLevelType = 0   <br /> LogDebug LogLevelType = 1   <br /> LogDebugWithRequestRetries<br /> LogLevelType = 2<br />)</pre> |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX-client-config-Go.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX-client-config-Go.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: `go mod init` is added before `go get` and the version is pinned to `v1.0.0`, matching dax-client-run-application-go-2.md.
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application-go-2.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed `go get` command installs the DAX SDK for Go sample that uses the client options of this page.
- The untagged Go code block of "Client creation" was omitted (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Caution: the table says that `SkipHostnameVerification` disables the hostname verification of TLS connections; keep the default (`false`) except for testing.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-run-application-go-2](./dax-client-run-application-go-2.md)
- [dax-client-run-application-python](./dax-client-run-application-python.md)
