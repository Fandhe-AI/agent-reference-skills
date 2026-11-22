---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/compliance-security-controls
---

# Agent Search compliance, security controls and data governance

High-level view of the compliance certifications and security controls supported by Agent Search (formerly Vertex AI Search; Discovery Engine API), plus how Google governs customer data used by the service. Customer data used in Agent Search is not used to train foundation models.

## Signature / Usage

The CMEK control in the table below is only available in the Enterprise Edition. To see whether a CMEK key is registered for a location, call `ListCmekConfigs`:

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cmekConfigs" )
```

## Options / Props

### Security controls

| Security controls compliance | Standard Edition | Enterprise Edition |
|---|---|---|
| Data Residency (DRZ) | Yes, US and EU multi-region APIs only | Yes, US and EU multi-region APIs only |
| Customer-managed encryption keys (CMEK) | No | Yes, US and EU multi-region APIs only (EKM or HSM with CMEK is in GA with allowlist) |
| VPC Service Controls | Yes | Yes |
| Access Transparency | Yes, US and EU multi-regions only | Yes, US and EU multi-regions only |

### Security controls for RAG APIs

| Security controls compliance | Ranking API | Grounded generation API | Check grounding API |
|---|---|---|---|
| Data Residency (DRZ) | N/A | N/A | N/A |
| Customer-managed encryption keys (CMEK) | N/A | N/A | N/A |
| VPC Service Controls | Yes | Yes | Yes |
| Access Transparency | Yes | Yes | Yes |

## Notes

- Certifications: to find out whether a product has a compliance certification, search for the product name in the security pages for FedRAMP, ISO 27001, ISO 27017, ISO 27018, ISO 27701, SOC 1, SOC 2, SOC 3, PCI DSS, BSI C5:2020 and HIPAA. HIPAA: Agent Search Pre-GA offerings are included in the Google Cloud Business Associate Agreement (BAA); to store or process Protected Health Information subject to HIPAA you must enter into an appropriate BAA with Google.
- Data governance: Agent Search uses generative AI services to build search, personalized and conversational experiences. Under the Google Cloud AI/ML Privacy Commitment, customer data used in Agent Search is not used to train foundation models; foundation models are frozen and only process input to provide output.
- Customer-specific models are, when applicable, built automatically and used only in the context of the customer's own project for the Agent Search service. Customer data used to create them is not used to train foundation models, and they remain protected by Google's security controls like all customer data.
- The Grounded Generation API is deprecated ("Google isn't accepting new requests for the Grounded Generation API"; https://docs.cloud.google.com/generative-ai-app-builder/docs/grounded-gen, retrieved 2026-11-21); it appears in the RAG API table because the source lists it.
- In the `ListCmekConfigs` request, `LOCATION` (in the host and in the path) is "the multi-region of your app or data connector: `us` or `eu`" (CMEK page); CMEK is available only for US and EU multi-region APIs, as the table above states.
- Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/compliance-security-controls (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/data-governance (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [cmek.md](./cmek.md)
- [data-source-access-control.md](./data-source-access-control.md)
