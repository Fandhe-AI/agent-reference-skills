---
source: https://docs.cloud.google.com/vmware-engine/docs/environment/howto-forward-syslog
---

# Forwarding syslog messages to a remote server

VMware Engine can send syslog messages to your remote syslog server. vCenter and ESXi logs (including NSX Distributed Firewall log) are forwarded through VMware Engine logging servers (console, gcloud or API); NSX Manager logs are forwarded from the NSX appliance; for NSX Edge VMs contact Cloud Customer Care.

## Signature / Usage

### Create a logging server

```bash
gcloud vmware private-clouds logging-servers create LOGGING_SERVER_ID \
  --project=PROJECT_ID \
  --hostname="HOST_NAME" \
  --port="PORT" \
  --source-type="SOURCE_TYPE" \
  --protocol="PROTOCOL" \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

### Create a logging server (API)

The source says to make a `POST` request but its block starts with `GET` and is not a runnable command.

Adapted (not in the official docs): the request is written as a `curl` POST command, as the surrounding text says "make a `POST` request"; the body is unchanged.

```bash
curl -X POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/loggingServers?logging_server_id=LOGGING_SERVER_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
      "hostname": "HOST_NAME",
      "port": "PORT",
      "sourceType": "SOURCE_TYPE",
      "protocol": "PROTOCOL"
    }'
```

### Describe, list, update, delete

```bash
gcloud vmware private-clouds logging-servers describe LOGGING_SERVER_ID \
  --project=PROJECT_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```bash
gcloud vmware private-clouds logging-servers list \
  --project=PROJECT_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```bash
gcloud vmware private-clouds logging-servers update LOGGING_SERVER_ID \
  --project=PROJECT_ID \
  --hostname="HOST_NAME" \
  --port="PORT" \
  --source-type="SOURCE_TYPE" \
  --protocol="PROTOCOL" \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

```bash
gcloud vmware private-clouds logging-servers delete LOGGING_SERVER_ID \
  --project=PROJECT_ID \
  --private-cloud=PRIVATE_CLOUD_ID \
  --location=ZONE
```

### NSX Manager

In the NSX appliance go to **System** > **Fabric** > **Profiles** > **Node Profiles**, select **All NSX Nodes** (or specific nodes), and under **Syslog Servers** click **Add**: enter the **FQDN or IP Address**, **Port**, **Protocol** and **Log Level**.

## Options / Props

| Placeholder | Meaning |
|-------------|---------|
| `LOGGING_SERVER_ID` | Logging server ID for the request |
| `PROJECT_ID` | Project for the request |
| `HOST_NAME` | IP address or fully qualified domain name of the syslog server |
| `PORT` | Port number |
| `SOURCE_TYPE` | Source type, either ESXi or vCenter (the source's API and update lists say ESXi or VCSA) |
| `PROTOCOL` | Either UDP or TCP |
| `PRIVATE_CLOUD_ID` | Private cloud ID |
| `ZONE` | Zone |

## Notes

- Do not update your syslog server configuration with the vCenter Server Appliance Management Interface (VAMI): VMware Engine automatically reverts any changes made this way. Use the Google Cloud console, Google Cloud CLI or the VMware Engine API.
- To reference the syslog host by name, configure DNS bindings (Standard VMware Engine networks) or conditional DNS forwarding rules (Legacy VMware Engine networks).
- If you forward syslog from ESXi hosts, change the default port the log agent listens on from `5142` to `514`, and use `514` for vCenter and NSX forwarding as well.
- Source inconsistency: the source says the source type is "either ESXi or vCenter" in the create section and "either ESXi or VCSA" elsewhere; the gcloud 593.0.0 help for `logging-servers create` lists `SOURCE_TYPE must be one of: VCSA, ESXI` and `PROTOCOL must be one of: UDP, TCP, TLS, SSL, RELP`.
- Source inconsistency: the source's API blocks for create, describe, list and delete begin with `GET` and the delete block uses `NETWORK_ID` instead of `LOGGING_SERVER_ID`; only the create request is repaired above (the others are omitted). Their paths are `.../privateClouds/PRIVATE_CLOUD_ID/loggingServers/LOGGING_SERVER_ID` (describe, delete with `DELETE`) and `.../loggingServers/` (list with `GET`); update uses `PATCH` with `?updateMask=hostname,sourceType,protocol,port` and the same JSON body.
- Corrected from the official docs: the original create block was `GET "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/ZONE/privateClouds/PRIVATE_CLOUD_ID/loggingServers?logging_server_id=LOGGING_SERVER_ID" -d '{`.
- The source writes the query parameter as `logging_server_id`; the Discovery document names it `loggingServerId`.
- Deleting a logging server stops log forwarding to it; try these commands in a disposable project first.
- The source also shows the Console steps and the API variants for describe, list, update and delete.
- Cloud Logging itself is covered by `gcp-observability`; for forwarding to Cloud Logging see [monitoring-standalone-agent.md](./monitoring-standalone-agent.md).
- Source: https://docs.cloud.google.com/vmware-engine/docs/environment/howto-forward-syslog (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring-standalone-agent.md](./monitoring-standalone-agent.md)
