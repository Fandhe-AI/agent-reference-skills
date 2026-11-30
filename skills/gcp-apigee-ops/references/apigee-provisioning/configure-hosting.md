---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-hosting
---

# Configure hosting and encryption (console provisioning)

This step of console provisioning sets the hosting locations for the Apigee control plane (analytics), the runtime instance and the API consumer data region, and selects the encryption keys. It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### Choose a user journey

The four journeys that the source describes for a Pay-as-you-go organization created in the Google Cloud console differ in who manages the encryption keys and whether data residency is enabled. Journey A is the simplest; the source lists the journeys in order of complexity (A through F in its flow diagram; only A to D have steps on this page).

1. In the **Encryption type** section, select **Google-managed encryption key** or **Customer-managed encryption key (CMEK)**.
2. In the **Control Plane** section, select or clear **Enable data residency**, then choose the **Analytics region** (no data residency) or the **Control plane hosting jurisdiction** (data residency).
3. With data residency, choose the **API consumer data region** (and, for CMEK, its key).
4. In the **Runtime** section, choose the **Runtime hosting region**, the **Runtime database encryption key** and the **Runtime disk encryption key**. With data residency, the runtime location must be within the control plane region.

The source also shows the Console click-by-click steps for each journey.

### Create a CMEK key ring

The console step "How to create a key" creates a key ring and a key. The same key ring can be created with the gcloud CLI (the `gcloud kms keyrings create` command below is taken from the data residency provisioning page).

```bash
gcloud kms keyrings create DATA_KEY_RING \
      --location LOCATION \
      --project=PROJECT_ID
```

## Options / Props

### Encryption keys used when the organization is created

| Encryption key | Description |
|---|---|
| Control plane key | Encrypts Analytics data that is stored within BigQuery in Apigee tenant project. Encrypts API proxies, Target Servers, Truststores and Keystores and anything else shared across runtimes. |
| API consumer data key | Encrypts service infrastructure data. This is required to be a region within the control plane location. |
| Runtime database key | Encrypts application data such as KVMs, cache, and client secrets, which is then stored in the database. |

### Encryption key used for each instance

| Encryption key | Description |
|---|---|
| Runtime disk key | Encrypts KVMs; environment cache; quota buckets and counters. Encrypts KMS data API products, developers, developer apps, OAuth tokens (including access tokens, refresh tokens, and authorization codes), and API keys. |

### User journeys

| Journey | Encryption | Data residency | Select it if |
|---|---|---|---|
| A | Google-managed | No | You want Google to manage keys, you are not required to store core content and processing in the same geographic region, and the project has no CMEK organization policy constraint. |
| B | Google-managed | Yes | You want Google to manage keys, you want core content and processing in the same geographic region, and the project has no CMEK organization policy constraint. |
| C | Customer-managed (CMEK) | No | You want to manage your own keys and are not required to store core content and processing in the same geographic region (no CMEK organization policy constraint). |
| D | Customer-managed (CMEK) | Yes | You want to manage your own keys and store core content and processing in the same geographic region. The source lists this as the choice when the project does have a CMEK organization policy constraint. |

### Hosting fields

| Field | Applies to | Notes |
|---|---|---|
| Analytics region | Journeys A, C (no data residency) | Physical location of analytics data. Regions that support API hub are listed in Apigee locations; if you select a region that does not support API hub, an API hub instance is not created. |
| Control plane hosting jurisdiction | Journeys B, D | A jurisdiction is a location within a geopolitical boundary that may span more than one region. |
| Control plane encryption key | Journey D | Required only if the jurisdiction is `us (multiple regions in us)` or `eu (multiple regions in European Union)`. |
| API consumer data region / key | Journeys B, D | Single region within the control plane location. |
| Runtime hosting region | All | With data residency, must be within the control plane region. |

### Key ring and key names

| Item | Rule |
|---|---|
| Key ring name | Letters, numbers, underscores (`_`) and hyphens (`-`). Key rings can't be renamed or deleted. |
| Key name | Letters, numbers, underscores (`_`) and hyphens (`-`). Keys can't be renamed or deleted. |
| Protection level | **Software** is suggested; it is the same default that Cloud KMS uses. |

## Notes

- If the Google Cloud project has a CMEK organization policy constraint, data residency is enabled by default and CMEK is required; journey D is the only applicable path. **Google-managed encryption key** is disabled and **Customer-managed encryption key** cannot be cleared.
- If a resource location constraint is applied in an organization policy, confirm it is set to `global` when you provision without data residency. "Because the Apigee control plane is a global entity by default, provisioning will fail if a constraint other than `global` is applied."
- Warning from the source: when you submit the completed configuration for provisioning (at the end of the routing step), you cannot go back and change the hosting region and encryption key selections. Apigee does not support updating them after provisioning is complete; a Google-managed choice cannot later become customer-managed and vice versa.
- Provisioning choices here are permanent, so try the flow in a disposable project first. Cloud KMS is covered by `gcp-security`.
- Required permissions: a predefined Apigee provisioner role or fine-grained runtime instance permissions (see the permissions page of the Apigee documentation).
- Source inconsistency: the source numbers this page as "Step 3" while the neighbouring pages call the next step "Step 4: Customize access routing" and the networking page links to a hosting step "Step 4".
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-provision (the `gcloud kms keyrings create` block). Flags checked against the gcloud 593.0.0 help for `gcloud kms keyrings create`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-hosting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-routing.md](./configure-routing.md)
- [configure-service-networking.md](./configure-service-networking.md)
- [cmek-concepts.md](./cmek-concepts.md)
- [drz-concepts.md](./drz-concepts.md)
