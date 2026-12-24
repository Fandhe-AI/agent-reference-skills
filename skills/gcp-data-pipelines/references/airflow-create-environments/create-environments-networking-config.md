---
source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments
---

# Create Managed Airflow (Gen 3) environments: networking and configuration

Optional Steps 7 to 16 of creating a Managed Airflow (Gen 3) environment: networking (Public IP / Private IP, VPC network, internal IP range), network tags, web server network access, Airflow configuration overrides and environment variables, maintenance windows, data lineage integration, CMEK, a custom environment's bucket, database retention and labels. The basic creation steps are in [create-environments.md](./create-environments.md).

## Signature / Usage

### Step 7. Networking (optional)

Example: Private IP environment with a connected VPC network. Replace `NETWORK_ID` and `SUBNETWORK_ID` with your VPC network and subnetwork IDs.

Adapted (not in the official docs): removed the trailing `\` after the last flag (a continuation with no following line).

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --enable-private-environment \
    --network NETWORK_ID \
    --subnetwork SUBNETWORK_ID
```

### Step 8. Network tags (optional)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --tags TAGS
```

REST: in `Environment` > `EnvironmentConfig` (the source's template body; `TAG` is a network tag). The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "nodeConfig": {
      "tags": [
        "TAG"
      ],
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

### Step 9. Web server network access (optional)

Adapted (not in the official docs): adds `--service-account "SERVICE_ACCOUNT"`, which the source's other create commands and its own filled-in Step 9 example pass (see Notes).

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --web-server-allow-ip ip_range=WS_IP_RANGE,description=WS_RANGE_DESCRIPTION
```

`WS_IP_RANGE` is the IP range, in CIDR notation, that can access the Airflow UI; `WS_RANGE_DESCRIPTION` is its description. REST (the source's template body). The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "webServerNetworkAccessControl": {
      "allowedIpRanges": [
        {
          "value": "WS_IP_RANGE",
          "description": "WS_RANGE_DESCRIPTION"
        }
      ]
    },
      "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

### Step 10. Airflow configuration overrides and environment variables (optional)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --env-variables ENV_VARS \
    --airflow-configs CONFIG_OVERRIDES
```

REST: in `Environment` > `EnvironmentConfig` (the source's template body). The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (add it inside the same `softwareConfig`) (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

Adapted (not in the official docs): removed the trailing comma after `"VAR_NAME": "VAR_VALUE"` (not valid JSON).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/environments/ENVIRONMENT_NAME",
  "config": {
    "softwareConfig": {
      "airflowConfigOverrides": {
        "SECTION-KEY": "OVERRIDE_VALUE"
      },
      "envVariables": {
        "VAR_NAME": "VAR_VALUE"
      }
    },
    "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

### Step 11. Maintenance windows (optional)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --maintenance-window-start 'DATETIME_START' \
    --maintenance-window-end 'DATETIME_END' \
    --maintenance-window-recurrence 'MAINTENANCE_RECURRENCE'
```

The source's example REST request specifies a 6-hour maintenance window between 01:00 and 07:00 (UTC) on Wednesdays, Saturdays, and Sundays; the 1 January, 2023 date is ignored. The body is a partial example: merge its fields into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```text
// POST https://composer.googleapis.com/v1/{parent=projects/*/locations/*}/environments
```

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment",
  "config": {
    "maintenanceWindow": {
        "startTime": "2023-01-01T01:00:00Z",
        "endTime": "2023-01-01T07:00:00Z",
        "recurrence": "FREQ=WEEKLY;BYDAY=SU,WE,SA"
    },
    "nodeConfig": {
      "serviceAccount": "SERVICE_ACCOUNT"
    }
  }
}
```

### Step 12. Data lineage integration (optional)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --disable-cloud-data-lineage-integration
```

### Steps 13 to 15. CMEK, custom bucket, database retention

These steps only link to other pages: [Using customer-managed encryption keys](https://docs.cloud.google.com/composer/docs/composer-3/configure-cmek-encryption), [Use a custom environment's bucket](https://docs.cloud.google.com/composer/docs/composer-3/custom-bucket) and [Configure database retention policy](https://docs.cloud.google.com/composer/docs/composer-3/configure-db-retention).

### Step 16. Environment labels (optional)

```bash
gcloud composer environments create ENVIRONMENT_NAME \
    --location LOCATION \
    --image-version composer-3-airflow-3.3.1-build.16 \
    --service-account "SERVICE_ACCOUNT" \
    --labels LABELS
```

REST: in the `Environment` resource. The source's example request. The body is a partial example: merge its `labels` into the Step 2 request body in [create-environments.md](./create-environments.md), which also sets `config.softwareConfig.imageVersion` and `config.nodeConfig.serviceAccount` (this body has no `config`) (an image version is required for Managed Airflow (Gen 3); by default, the API uses the default image for Managed Airflow (Gen 2)).

```text
// POST https://composer.googleapis.com/v1/{parent=projects/*/locations/*}/environments
```

```json
{
  "name": "projects/example-project/locations/us-central1/environments/example-environment",
  "labels": {
    "owner": "engineering-team",
    "env": "production"
  }
}
```

## Options / Props

### Networking flags

| Flag | Description |
|------|-------------|
| `--enable-private-environment` | Private IP environment (Airflow components have no internet access) |
| `--network`, `--subnetwork` | VPC network ID and subnetwork ID |
| `--composer-internal-ipv4-cidr-block` | Environment's internal IP range, used in the tenant project; can't be changed later |
| `--tags` | Comma-separated network tags for all node VMs; each tag must comply with RFC 1035; can't be changed later |

### Web server access flags

| Flag | Description |
|------|-------------|
| `--web-server-allow-all` | Access from all IP addresses (default) |
| `--web-server-allow-ip` | Only specific source IP ranges; repeat the flag for several ranges |
| `--web-server-deny-all` | No access from any IP address |

REST: omit `webServerNetworkAccessControl` to allow all; list ranges in `allowedIpRanges` to restrict; an empty `allowedIpRanges` list forbids all.

### Other flags

| Flag | Description |
|------|-------------|
| `--env-variables` | Comma-separated `NAME=VALUE` pairs; names may contain upper and lowercase letters, digits and underscores but may not begin with a digit |
| `--airflow-configs` | Comma-separated `SECTION-KEY=VALUE` pairs, for example `core-dags_are_paused_at_creation` |
| `--maintenance-window-start`, `--maintenance-window-end` | Date/time input format; only the time of day is used. The end must be after the start |
| `--maintenance-window-recurrence` | RFC 5545 RRULE: `FREQ=DAILY` or `FREQ=WEEKLY;BYDAY=SU,MO,TU,WE,TH,FR,SA` |
| `--disable-cloud-data-lineage-integration` | Disable data lineage integration |
| `--labels` | Comma-separated `KEY=VALUE` pairs |

### Default maintenance windows (Gen 3)

| Days | Window |
|------|--------|
| Tuesday, Wednesday, Thursday, Friday | 00:00:00 to 02:00:00 |
| Saturday, Sunday, Monday | 00:00:00 to 04:00:00 |

Times are in the local time zone of the environment's region, ignoring daylight saving time.

## Notes

- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Managed Airflow was formerly Cloud Composer; Managed Airflow (Gen 3) was Cloud Composer 3. This page is for Gen 3.
- Permissive: a Public IP environment's Airflow components can access the internet; a Private IP environment's can't. Private IP environments can still enable internet access for PyPI packages. Shared VPC needs extra host project setup (https://docs.cloud.google.com/composer/docs/composer-3/configure-shared-vpc).
- Permissive: the default web server access is all IP addresses (`--web-server-allow-all`); the web server is always protected by IAM regardless. Changes to web server access can take up to 10 minutes to propagate. Allowed IP ranges can't use private IP addresses.
- Network tags and the environment's internal IP range can't be changed after creation.
- Some Airflow configuration options are blocked and can't be overridden (https://docs.cloud.google.com/composer/docs/airflow-configurations).
- Maintenance windows in the Console: at least 12 hours of time must be allocated in a single week, and each time slot must be at least 4 hours (the source states this in its Console steps).
- Data lineage is automatically enabled in a new environment if the Data Lineage API is enabled and no custom Lineage Backend is configured. After the Data Lineage API is enabled, Knowledge Catalog automatically starts ingesting data for BigQuery, Cloud Data Fusion and Managed Service for Apache Spark, even without Managed Airflow lineage integration. Knowledge Catalog itself is covered by the gcp-knowledge-catalog skill.
- Permissive: users who can add or modify DAGs in a custom environment's bucket can run code as the environment's service account and exercise all its permissions.
- Database retention is enabled by default; it removes DAG run and user session records older than the configured period but keeps the most recent DAG run information.
- Adapted from the official docs: the networking example ended with `--subnetwork SUBNETWORK_ID \`; the trailing backslash was removed.
- Corrected from the official docs: the Step 9 gcloud template is `gcloud composer environments create ENVIRONMENT_NAME --location LOCATION --image-version composer-3-airflow-3.3.1-build.16 --web-server-allow-ip ip_range=WS_IP_RANGE,description=WS_RANGE_DESCRIPTION` without `--service-account`. The source's Step 1 says "When you create an environment, you specify a service account" and "You can't change the service account of your environment later", and its filled-in Step 9 example passes `--service-account`; the command here adds `--service-account "SERVICE_ACCOUNT"` as in the other create commands of this page.
- Corrected from the official docs: the environment variables REST template had `"VAR_NAME": "VAR_VALUE",`; the trailing comma (not valid JSON) was removed.
- `ENV_VARS`, `CONFIG_OVERRIDES`, `DATETIME_START` and `LABELS` are placeholders; gcloud 593.0.0 rejects them until they are replaced with `NAME=VALUE` pairs, a date/time value and `KEY=VALUE` pairs.
- The Step 8 to 11 and Step 16 REST bodies are the source's per-step templates and examples, which show only the fields of that step; the same source page says "You must specify an image version for Managed Airflow (Gen 3). By default, Cloud Composer API uses the default image for Managed Airflow (Gen 2)." They are kept verbatim (apart from the Adapted fix) and marked as partial bodies to merge into the Step 2 body in [create-environments.md](./create-environments.md).
- Omitted: the Console and Terraform forms; the filled-in gcloud examples and the Step 8, 9, 10 REST examples (they put the service account value across several lines inside quotes); the Step 11 and Step 16 REST template bodies (the source's examples, which carry the request line, are shown instead). The omitted environment variables example set `SENDGRID_API_KEY` to the sample value `example-key` as an inline environment variable value.
- Source: https://docs.cloud.google.com/composer/docs/composer-3/create-environments (retrieved 2026-12-24): image version in the create commands and in the quoted Step 9 template.

## Related

- [create-environments.md](./create-environments.md)
- [create-environments-scale-resilience.md](./create-environments-scale-resilience.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/create
- REST: https://docs.cloud.google.com/composer/docs/reference/rest/v1/projects.locations.environments
