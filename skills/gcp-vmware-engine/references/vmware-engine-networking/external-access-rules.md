---
source: https://docs.cloud.google.com/vmware-engine/docs/networking/external-access-rules
---

# Manage external access rules

VMware Engine uses firewall rules (external access rules) to control access to external IP addresses. For all other access controls, manage firewall settings in NSX; firewalls created in NSX are not visible in VMware Engine.

## Signature / Usage

Before you begin: in the network policy that applies to your private cloud, enable the internet access service and the external IP address service, and allocate an external IP.

### Create

Adapted (not in the official docs): added `--source-ranges=34.148.30.114/32` (required by the gcloud help; the value is the source range of the source's own API example).

```bash
gcloud vmware network-policies external-access-rules create RULE_NAME \
--location=REGION \
--network-policy=NETWORK_POLICY_NAME \
--priority=1000 \
--ip-protocol=TCP \
--source-ranges=34.148.30.114/32 \
--destination-ranges=0.0.0.0/0 \
--source-ports=22,10000-11000 \
--destination-ports=22 \
--action=ACTION
```

Adapted (not in the official docs): the source's URL has `networkPolicies/NETWORK_POLICY_NAME-network-policy`; the suffix is dropped so the request targets the same policy as the gcloud, list and edit examples.

```text
POST "https://vmwareengine.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/networkPolicies/NETWORK_POLICY_NAME/externalAccessRules?external_access_rule_id=RULE_NAME"

'{
  "priority": 1000,
  "action": "ACTION",
  "ip_protocol":  "tcp",
  "destination_ip_ranges": [{"ip_address_range": "0.0.0.0/0"}],
  "destination_ports": ["22"],
  "source_ip_ranges": [{"ip_address_range": "34.148.30.114/32"}],
  "source_ports": ["22", "10000-11000"]
}'
```

### List, edit, delete

```bash
gcloud vmware network-policies external-access-rules list \
--network-policy=NETWORK_POLICY_NAME \
--location=REGION
```

```bash
gcloud vmware network-policies external-access-rules update RULE_NAME \
  --network-policy=NETWORK_POLICY_NAME \
  --location=REGION \
  --action=ACTION \
  --ip-protocol UDP \
  --priority 999
```

```bash
gcloud vmware network-policies external-access-rules delete RULE_NAME \
  --network-policy=NETWORK_POLICY_NAME \
  --location=REGION
```

## Options / Props

### Firewall rule properties

| Property | Description |
| --- | --- |
| Rule name | Uniquely identifies the rule and its purpose |
| Network policy | The policy the rule is associated with; applies to traffic to or from VMware Engine networks that use it |
| Description | Description of the rule |
| Priority | 100 to 4096, 100 is the highest; processed highest to lowest; processing stops at the first match; need not be unique |
| Action on match | Allow or deny traffic on a successful match |
| Protocol | The internet protocol covered by the rule |
| Source IPs | IP addresses or CIDR blocks (for example `10.0.0.0/24`) |
| Source port | Individual ports or ranges, such as 443 or 8000-8080 |
| Destination IPs | IP addresses or all external IP addresses that have been allocated |
| Destination port | Individual ports or ranges, such as 443 or 8000-8080; a range lets you create fewer rules |

## Notes

- The maximum number of ports in a single rule is 15; a port range counts as two ports.
- Permissive: the create example sets `--destination-ranges=0.0.0.0/0` (all IP addresses allowed per the gcloud help) and the action is a placeholder; review source and destination ranges before use.
- Source inconsistency: the source says the action is "such as `ACCESS` or `DENY`"; the gcloud 593.0.0 help says "ACTION must be one of: ALLOW, DENY". The API example also uses lowercase `"ip_protocol": "tcp"` and the help lists `TCP, UDP, ICMP`. Kept as written.
- Corrected from the official docs: `networkPolicies/NETWORK_POLICY_NAME-network-policy/externalAccessRules` in the API create URL; the source's list, edit and delete URLs use `networkPolicies/NETWORK_POLICY_NAME`, its gcloud examples pass `--network-policy=NETWORK_POLICY_NAME`, and it defines `NETWORK_POLICY_NAME` as "the network policy for this request".
- The source writes the query parameter as `external_access_rule_id`; the Discovery document names it `externalAccessRuleId`.
- Deleting a rule: try it in a disposable project first.
- Corrected from the official docs: the gcloud create example did not include `--source-ranges`, which is a required flag.
- The source also shows the Console steps and the API edit and delete requests; omitted (the edit request is `PATCH` with `update_mask=action,ip_protocol,priority`).
- Source: https://docs.cloud.google.com/vmware-engine/docs/networking/external-access-rules (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [network-policies.md](./network-policies.md)
- [allocate-external-ip.md](./allocate-external-ip.md)
