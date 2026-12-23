---
source: https://github.com/cloudflare/cf/blob/f1b4d09e2f154cf4b8a9a407091a123bffd1a0e4/packages/cli/src/commands/_generated/_meta/commands.json
---

# Command groups

## Signature / Usage

```sh
cf <group> <subcommand> [options]
```

To find the command for a task, describe the task to `cf cli search`.

Snippet taken from https://developers.cloudflare.com/cf/get-started/

```sh
cf cli search "create a DNS record"
```

To see the arguments and options a command accepts, add `--help`.

Snippet taken from https://developers.cloudflare.com/cf/get-started/resources/

```sh
cf cache purge --help
```

## Options / Props

`Commands` counts the commands in the group. `Subcommands` lists the distinct second words of the command paths.

| Group | Description | Commands | Subcommands |
| --- | --- | --- | --- |
| `cf abuse-reports` | Submit and track abuse reports for phishing, malware, and other policy violations on Cloudflare-proxied sites | 10 | `appeals`, `create`, `emails`, `get`, `get-submitted`, `list`, `list-submitted`, `mitigations` |
| `cf access` | Access protected applications and services | 6 | `curl`, `login`, `ssh-config`, `ssh-gen`, `tcp`, `token` |
| `cf accounts` | Account settings, members, roles, subscriptions, and API tokens for your Cloudflare account | 63 | `applications`, `billing`, `categories`, `create`, `delete`, `entitlements`, `get`, `list`, `logs`, `members`, `move`, `organizations`, `profile`, `subscriptions`, `tokens`, `transformations`, `update`, `ut-billing` |
| `cf acm` | — | 6 | `custom-trust-store`, `total-tls` |
| `cf addressing` | — | 46 | `address-maps`, `leases`, `loa-documents`, `prefixes`, `regional-hostnames`, `services` |
| `cf agent-memory` | — | 14 | `create-namespace`, `delete-memory`, `delete-namespace`, `delete-profile`, `delete-session`, `get-memory`, `get-namespace`, `ingest`, `list-memories`, `list-namespaces`, `list-profiles`, `recall`, `remember`, `summary` |
| `cf ai` | — | 14 | `authors`, `finetunes`, `get-model-schema`, `list-markdown-supported-formats`, `models`, `run`, `tasks`, `to-markdown`, `websearch` |
| `cf ai-audit` | — | 2 | `robots` |
| `cf ai-gateway` | Proxy, cache, rate-limit, and observe requests to AI providers — OpenAI, Anthropic, Workers AI, and more | 66 | `catalog`, `custom-domains`, `custom-providers`, `dynamic-routing`, `gateways`, `logs`, `model-aliases`, `models`, `policies`, `policy-drafts` |
| `cf ai-search` | Managed search-as-a-service: crawl, index, and query content with AI-powered relevance and chat completions | 36 | `chat-completions`, `create`, `delete`, `get`, `items`, `jobs`, `list`, `move`, `multi-chat-completions`, `multi-search`, `namespace`, `purge-cache`, `search`, `stats`, `tokens`, `update` |
| `cf ai-security` | Detect prompt injection, PII, and unsafe topics in traffic to your AI applications | 4 | `custom-topics`, `get`, `update` |
| `cf alerting` | — | 25 | `available-alerts`, `destinations`, `history`, `policies`, `silences` |
| `cf analytics` | Zone-level traffic analytics — dashboard summaries, per-colo breakdowns, and Argo latency metrics | 8 | `latency`, `query` |
| `cf analytics-engine` | — | 1 | `sql` |
| `cf api-security` | — | 56 | `schema-validation`, `session-identifier`, `session-identifiers`, `token-validation`, `vulnerability-scanner` |
| `cf api-versioning` | — | 1 | `list` |
| `cf argo` | Network optimization features that speed up and improve reliability of traffic to your origins | 6 | `smart-routing`, `tiered-caching` |
| `cf artifacts` | — | 22 | `namespaces` |
| `cf audit-logs` | — | 1 | `list` |
| `cf auth` | Manage authentication and profiles | 9 | `activate`, `create`, `deactivate`, `delete`, `list`, `login`, `logout`, `scopes`, `whoami` |
| `cf basin-catalog` | Iceberg-compatible data catalog for R2 — organize objects into tables and namespaces for SQL query engines | 16 | `credentials`, `delete`, `disable`, `enable`, `get`, `list`, `maintenance-configs`, `namespaces` |
| `cf billing` | Account billing profiles and usage data for Cloudflare subscriptions and add-on services | 20 | `addresses`, `profiles`, `rate-plans`, `spend-policies`, `usage` |
| `cf bot-management` | — | 4 | `feedback`, `get`, `update` |
| `cf botnet-feed` | Botnet threat intelligence feeds — IP and ASN-level data on known command-and-control infrastructure | 4 | `asn`, `configs` |
| `cf brand-protection` | — | 12 | `logo-matches`, `logos`, `matches`, `queries`, `submit`, `trial`, `url-info` |
| `cf browser` | — | 5 | `watermarks` |
| `cf browser-run` | — | 34 | `batch`, `crawl`, `devtools`, `quick-action`, `recording`, `script` |
| `cf build` | Build a project for Cloudflare | 1 | — |
| `cf builds` | Build and deploy Workers from connected repositories, then inspect build status and logs. | 30 | `cancel`, `create`, `deploy-hooks`, `get`, `limits`, `list`, `logs`, `previews`, `repos`, `retry`, `tokens`, `versions`, `workers` |
| `cf cache` | Purge cached content and configure Cache Reserve, tiered caching, and variant serving | 24 | `invalidate`, `invalidate-environment`, `origin-cloud-regions`, `purge`, `purge-environment`, `settings` |
| `cf cli` | Discover commands and configure the cf CLI | 4 | `search`, `telemetry` |
| `cf client-side-security` | Client-Side Security — monitor JavaScript, connections, and cookies on your pages for supply-chain attacks | 13 | `connections`, `cookies`, `policies`, `scripts`, `settings` |
| `cf cloud-connector` | Route traffic from Cloudflare directly to cloud provider services (AWS, Azure, GCP) without origin servers | 2 | `rules` |
| `cf cloudforce-one` | Threat intelligence platform — request investigations, scan indicators, and track threat events | 211 | `binary-storage`, `credential-monitor`, `priority-intelligence`, `requests`, `rules`, `scans`, `threat-intel`, `threat-signals` |
| `cf complete` | Generate and handle shell completions | 1 | — |
| `cf connector-interrupts` | — | 2 | `create`, `list` |
| `cf connector-telemetry-events` | — | 2 | `get`, `list` |
| `cf connector-telemetry-snapshots` | — | 2 | `get`, `list` |
| `cf connectors` | — | 6 | `create`, `delete`, `edit`, `get`, `list`, `update` |
| `cf containers` | Deploy and manage Containers applications on Cloudflare's global network | 23 | `applications`, `build`, `images`, `push`, `registries`, `snapshots`, `ssh`, `usage` |
| `cf content-scan` | Malicious uploads detection, scan uploaded content in HTTP requests for malware and malicious payloads | 6 | `expressions`, `get`, `update` |
| `cf cps` | — | 2 | `get`, `update` |
| `cf csam-scanner` | — | 2 | `edit`, `get` |
| `cf custom-csrs` | — | 4 | `create`, `delete`, `get`, `list` |
| `cf custom-hostnames` | — | 11 | `certificate-pack`, `create`, `delete`, `edit`, `fallback-origin`, `get`, `list`, `quota` |
| `cf custom-nameservers` | — | 3 | `create`, `delete`, `get` |
| `cf custom-pages` | Manage custom error and challenge pages and their assets for accounts and zones | 9 | `account-assets`, `account-custom-pages` |
| `cf d1` | D1 is Cloudflare's managed, serverless database with SQLite's SQL semantics, built-in disaster recovery, and Worker and HTTP API access. | 18 | `create`, `delete`, `edit`, `get`, `insights`, `list`, `migrations`, `query`, `raw`, `time-travel`, `undelete` |
| `cf deploy` | Deploy a Worker, static site, or full-stack application to Cloudflare | 1 | — |
| `cf dev` | Run the project's Cloudflare dev server | 1 | — |
| `cf diagnostics` | Network diagnostic tools — traceroutes from Cloudflare's edge and endpoint health checks | 6 | `endpoint-healthchecks`, `traceroutes` |
| `cf dls` | — | 7 | `regional-services`, `regions` |
| `cf dns` | — | 58 | `dnssec`, `records`, `settings`, `usage`, `views`, `zone-transfers` |
| `cf dns-firewall` | — | 7 | `create`, `delete`, `edit`, `get`, `list`, `reverse-dns` |
| `cf docs` | Search live Cloudflare documentation | 1 | `search` |
| `cf durable-objects` | Stateful serverless objects with transactional storage, ideal for coordination, sessions, and real-time collaboration | 3 | `export`, `namespaces` |
| `cf email-auth` | — | 3 | `dmarc-reports`, `spf` |
| `cf email-routing` | Route incoming email to verified destination addresses or Workers with routing rules, catch-all behavior, and managed DNS records | 20 | `addresses`, `disable`, `dns`, `enable`, `rules`, `settings` |
| `cf email-security` | Cloud email security — investigate threats, manage allow/block policies, and detect phishing | 71 | `allow-policies`, `analytics`, `block-senders`, `bulk-actions`, `content-policies`, `domains`, `impersonation-registry`, `investigate`, `phishguard`, `sending-domain-restrictions`, `submissions`, `trusted-domains`, `url-ignore-patterns` |
| `cf email-sending` | Send transactional email and manage sending subdomains and their DNS configuration | 21 | `get`, `limits`, `reputation`, `send`, `send-raw`, `subdomains`, `suppressions` |
| `cf feedback` | — | 2 | `diagnose`, `send` |
| `cf field-extractors` | — | 3 | `delete`, `get`, `update` |
| `cf firewall` | Legacy firewall rules, zone lockdowns, access rules, user-agent blocking, and WAF packages | 18 | `access-rules`, `lockdowns`, `payload-logging`, `ua-rules` |
| `cf flagship` | — | 15 | `apps` |
| `cf fraud` | — | 2 | `get`, `update` |
| `cf google-tag-gateway` | Google Tag Gateway operations | 2 | `config` |
| `cf healthchecks` | Standalone health checks that monitor origin server availability from Cloudflare's edge | 9 | `create`, `delete`, `edit`, `get`, `list`, `previews`, `update` |
| `cf hyperdrive` | Accelerate access to existing databases by caching queries and pooling connections at the edge | 9 | `create`, `delete`, `edit`, `get`, `integration`, `list`, `mtls`, `replace`, `restart` |
| `cf iam` | Identity and access management — permission groups, resource groups, user groups, and SSO connectors | 31 | `oauth-clients`, `oauth-scopes`, `permission-groups`, `resource-groups`, `sso`, `user-groups` |
| `cf images` | Store, resize, and deliver optimized images globally - variants, signing keys, and direct uploads | 35 | `config`, `create`, `delete`, `direct-upload`, `edit`, `flows`, `get`, `get-blob`, `import`, `keys`, `list`, `stats`, `variants` |
| `cf init` | Create a new Cloudflare project or set up an existing one | 1 | — |
| `cf intel` | Threat intelligence lookups — IP reputation, domain info, ASN details, WHOIS, and indicator feeds | 34 | `asn`, `attack-surface-report`, `dns`, `domain-history`, `domains`, `indicator-feeds`, `ip-lists`, `ips`, `miscategorizations`, `sinkholes`, `urls`, `whois` |
| `cf k2` | Durable, ordered event streams that you produce records to and consume from with subscriptions | 6 | `streams` |
| `cf kv` | — | 13 | `keys`, `metadata`, `namespaces` |
| `cf leaked-credential-checks` | Detect compromised credentials in login requests by checking against known breach databases | 7 | `detections`, `get`, `update` |
| `cf load-balancers` | Distribute traffic across origin pools with health monitoring, geo-steering, and failover | 36 | `account`, `monitor-groups`, `monitors`, `pools`, `previews`, `regions`, `searches` |
| `cf logpush` | — | 22 | `account-datasets`, `account-jobs`, `account-ownership`, `account-validate`, `edge`, `transformers` |
| `cf logs` | Log control, retention, and raw log access — CMB config, ray ID lookups, and received fields | 12 | `datasets`, `list`, `query`, `rayid`, `received`, `retrieve` |
| `cf magic-network-monitoring` | Flow-based network traffic monitoring with configurable alerting rules and VPC flow ingestion | 16 | `configs`, `rules`, `vpc-flows` |
| `cf magic-transit` | DDoS-protected network transit — GRE/IPsec tunnels, static routes, Magic WAN sites, connectors, and packet captures | 137 | `advanced-dns-protection`, `advanced-tcp-protection`, `apps`, `bgp-filter-profiles`, `bgp-settings`, `cf-interconnects`, `cf1-sites`, `gre-tunnels`, `ipsec-tunnels`, `pcaps`, `redundancy-groups`, `routes`, `sites` |
| `cf managed-defense` | — | 9 | `vulnerability-discovery` |
| `cf managed-transforms` | — | 3 | `delete`, `list`, `update` |
| `cf mcp` | Manage MCP portals and upstream MCP servers for Cloudflare Access AI controls | 14 | `portals`, `servers` |
| `cf mesh` | — | 16 | `nodes` |
| `cf migrate` | Migrate a Wrangler project to cf | 1 | — |
| `cf monetization` | — | 8 | `account-eligibility`, `rules` |
| `cf network` | — | 26 | `routes`, `subnets`, `virtual-networks` |
| `cf network-interconnects` | Physical and virtual private interconnects between your infrastructure and Cloudflare's network | 16 | `cnis`, `interconnects`, `settings`, `slots` |
| `cf network-quality` | — | 3 | `settings`, `tokens` |
| `cf o11y` | — | 49 | `agents`, `config`, `datasets`, `destinations`, `issues`, `metrics-export`, `queries`, `shared-queries`, `telemetry`, `tracing`, `usage` |
| `cf observability` | — | 2 | `tail`, `usage-limit` |
| `cf ohttp-gateway` | — | 3 | `enablement` |
| `cf organization-policies` | — | 13 | `default-deny`, `enforce-twofactor`, `list` |
| `cf organizations` | Multi-user organizations that group accounts, members, and shared settings under a single entity | 19 | `accounts`, `billing`, `create`, `delete`, `get`, `invites`, `list`, `logs`, `members`, `profile`, `shares`, `update` |
| `cf page-rules` | — | 6 | `create`, `delete`, `edit`, `get`, `list`, `update` |
| `cf pages` | Full-stack application hosting with Git-integrated builds, preview deployments, and custom domains | 21 | `build-cache`, `create`, `delete`, `deploy`, `deployments`, `domains`, `edit`, `get`, `list`, `source` |
| `cf pay-per-crawl` | — | 17 | `config`, `crawler`, `crawlers`, `publisher`, `terms`, `zones` |
| `cf pay-per-use` | — | 16 | `buyer`, `deals`, `enabled-publishers`, `publisher`, `publishers`, `usage-reports` |
| `cf pipelines` | Ingest, transform, and route event streams into R2, analytics, or other destinations in real time | 21 | `create`, `delete`, `get`, `legacy-create`, `legacy-delete`, `legacy-get`, `legacy-list`, `legacy-update`, `list`, `sinks`, `streams`, `update-tables`, `validate-sql` |
| `cf precursor` | Precursor settings for a zone | 2 | `get`, `update` |
| `cf previews` | Manage Worker Previews | 2 | `delete`, `deploy` |
| `cf queues` | Reliable message queuing between Workers — produce, consume, and batch-process messages at scale | 25 | `consumers`, `create`, `delete`, `edit`, `get`, `list`, `messages`, `metrics`, `purge`, `subscriptions` |
| `cf r2` | S3-compatible object storage with zero egress fees — buckets, lifecycle rules, event notifications, and data migration | 51 | `buckets`, `objects`, `super-slurper`, `temporary-credentials` |
| `cf radar` | Internet-wide traffic intelligence — BGP, DNS, HTTP trends, attack data, and network quality insights | 162 | `agent-readiness`, `ai`, `annotations`, `as112`, `attacks`, `bgp`, `bots`, `ct`, `cves`, `datasets`, `dns`, `email`, `entities`, `geolocations`, `http`, `leaked-credentials`, `netflows`, `origins`, `post-quantum`, `quality`, `ranking`, `robots-txt`, `search`, `tcp-resets-timeouts`, `tlds`, `traffic-anomalies`, `zero-wire` |
| `cf realtime` | Real-time audio, video, and data services on Cloudflare's global network | 82 | `kit`, `moq`, `sfu`, `turn` |
| `cf registrar` | — | 17 | `extensions`, `registrations` |
| `cf registrar-sandbox` | — | 14 | `extensions`, `registrations` |
| `cf reporting` | — | 6 | `industry`, `policies`, `reports` |
| `cf request-tracers` | Trace how a request would be processed through Cloudflare's rules and configuration pipeline | 1 | `traces` |
| `cf resource-sharing` | Share account-level resources (WAF custom rulesets, Gateway policies and settings, Access IdP federation grants) with other accounts in the same organization | 20 | `create`, `delete`, `excluded-recipients`, `get`, `list`, `recipients`, `resources`, `update` |
| `cf rules` | Resources used by Cloudflare rules and rulesets | 11 | `lists` |
| `cf rulesets` | Versioned collections of rules that control how Cloudflare processes traffic — WAF, transform, redirect, and more | 10 | `create`, `delete`, `entrypoint`, `get`, `list`, `replace`, `rules` |
| `cf rum` | Real User Measurement (Web Analytics) — track page loads, Core Web Vitals, and visitor metrics | 13 | `rules`, `site-info` |
| `cf schema` | Show API schema details for a command | 1 | — |
| `cf scim` | SCIM 2.0 provisioning — manage users, groups, and identity provider sync for your account | 17 | `groups`, `resource-types`, `schemas`, `service-provider-config`, `users` |
| `cf secrets-store` | Centralized secret management — store API keys, tokens, and credentials for use across Workers and other products | 10 | `quota`, `secrets`, `stores` |
| `cf security-insights` | — | 19 | `audit-logs`, `classify`, `context`, `count`, `dismiss`, `list`, `partners`, `scans`, `state` |
| `cf security-txt` | Manage the /.well-known/security.txt file that tells security researchers how to report vulnerabilities | 3 | `delete`, `get`, `update` |
| `cf self-update` | Update the current installation of cf | 1 | — |
| `cf smart-shield` | Smart Shield settings, health checks, and cache reserve management | 10 | `cache-reserve-clear`, `get`, `health-checks`, `update` |
| `cf snippets` | — | 8 | `content`, `delete`, `get`, `list`, `rules`, `update` |
| `cf spectrum` | Proxy and protect arbitrary TCP/UDP applications through Cloudflare's network with DDoS mitigation | 10 | `analytics`, `apps`, `protocols` |
| `cf speed` | Observatory speed tests — run Lighthouse audits, track performance trends, and schedule recurring tests | 10 | `availabilities`, `pages`, `schedule` |
| `cf sql` | — | 2 | `datasets`, `query` |
| `cf ssl` | SSL/TLS certificate management — certificate packs, Universal SSL, verification, and TLS mode recommendations | 59 | `analyze`, `auto-origin-tls-kex`, `automatic-upgrader`, `certificate-authorities`, `certificate-packs`, `client-certificates`, `ct-alerting`, `custom-certificates`, `dcv-delegation`, `keyless-certificates`, `mtls-certificates`, `origin-ca-certificates`, `origin-tls-client-auth`, `recommendations`, `universal`, `verification` |
| `cf stream` | Video encoding, storage, and delivery — upload, live-stream, clip, caption, and embed video at scale | 44 | `keys`, `live-inputs`, `storage-usage`, `videos`, `watermarks`, `webhooks` |
| `cf tags` | — | 8 | `account-resources`, `keys`, `resources`, `suggestions`, `summary`, `values` |
| `cf tenant-custom-nameservers` | — | 3 | `create`, `delete`, `get` |
| `cf tenants` | Multi-tenant account management | 1 | `accounts` |
| `cf tunnels` | — | 20 | `config`, `connections`, `connectors`, `create`, `delete`, `diag`, `edit`, `get`, `list`, `list-all`, `login`, `management-token`, `quick-start`, `ready`, `run`, `tail`, `token` |
| `cf turnstile` | CAPTCHA-free bot verification widgets that protect forms and APIs without degrading user experience | 6 | `widgets` |
| `cf url-normalization` | — | 3 | `delete`, `get`, `update` |
| `cf url-scanner` | Scan URLs for phishing, malware, and other threats — submit scans and retrieve detailed results | 8 | `responses`, `scans` |
| `cf user` | Your Cloudflare user profile, invitations, organizations, billing, and personal API tokens | 51 | `audit-logs`, `billing`, `edit`, `firewall`, `get`, `invites`, `load-balancers`, `load-balancing-analytics`, `memberships`, `subscriptions`, `tenants`, `tokens` |
| `cf vectorize` | Globally distributed vector database for building semantic search, recommendations, and RAG applications on Workers | 14 | `create`, `delete`, `get`, `info`, `list`, `metadata-indexes`, `vectors` |
| `cf waiting-rooms` | Virtual queues that throttle traffic to your site during peak demand with customizable waiting pages | 23 | `account-waiting-rooms`, `create`, `delete`, `edit`, `events`, `get`, `page`, `rules`, `settings`, `statuses`, `update` |
| `cf wallets` | — | 1 | `activation` |
| `cf web-assets` | — | 28 | `discovery`, `labels`, `operations`, `schemas` |
| `cf web3` | Web3 gateways — serve IPFS and Ethereum content through custom hostnames on Cloudflare | 12 | `hostnames` |
| `cf workers` | Deploy and manage serverless JavaScript/WASM applications on Cloudflare's global network | 22 | `check`, `delete`, `deployments`, `get`, `list`, `previews`, `scripts`, `secrets`, `triggers`, `types`, `versions` |
| `cf workers-for-platforms` | Workers for Platforms uses dispatch namespaces to isolate and route requests to many individual user Workers, letting platforms run untrusted customer or AI-generated code at scale with per-tenant bindings, limits, and observability | 18 | `dispatch-namespaces` |
| `cf workers-vpc` | — | 5 | `services` |
| `cf workflows` | Durable, multi-step workflows that run on Workers with automatic retries and state persistence | 25 | `concurrency`, `delete`, `get`, `instances`, `list`, `settings`, `versions` |
| `cf zaraz` | Server-side tag manager — load third-party tools (analytics, pixels, etc.) from Cloudflare's edge without client-side JS | 10 | `config`, `default`, `export`, `history`, `publish`, `workflow` |
| `cf zero-trust` | Cloudflare's SASE platform — secure access, device posture, DLP, tunnels, gateway policies, and network segmentation | 479 | `access`, `casb`, `connectivity-settings`, `cws`, `devices`, `dex`, `dlp`, `gateway`, `identity-providers`, `organization`, `region`, `regions`, `risk-scoring`, `users` |
| `cf zones` | Zones are domains on Cloudflare — list, create, and configure domain settings | 54 | `activation-check`, `aegis`, `automatic-platform-optimization`, `binary-ast`, `create`, `delete`, `edit`, `fonts`, `get`, `h2-prioritization`, `holds`, `hostnames`, `image-resizing`, `list`, `origin-h2-max-streams`, `origin-max-http-version`, `origin-tls-compliance-modes`, `plans`, `rate-plans`, `rum`, `settings`, `speed-brain`, `subscriptions`, `transformations-allowed-origins`, `transformations-c2pa`, `transformations-config` |

## Notes

- Source: https://github.com/cloudflare/cf/blob/f1b4d09e2f154cf4b8a9a407091a123bffd1a0e4/packages/cli/src/commands/_generated/_meta/commands.json (`cf@1.3.0`, commit `f1b4d09`, retrieved 2026-12-23)
- 146 groups and 3,140 commands are listed. The groups `ips` and `tools`, whose commands are all marked `hideCommand: true`, are omitted.
- `—` means that the metadata has no description other than the group name. No description was written for those groups.
- For the arguments of one command, use `cf <group> --help`. For the API request that a generated command sends, use `cf schema`.

## Related

- [Coding agents](../getting-started/agents.md)
- [Manage resources](../getting-started/resources.md)
- [Develop, build, and deploy](../projects/projects.md)
