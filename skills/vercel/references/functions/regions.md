# Configuring Regions for Vercel Functions

Functions should execute close to their data source to minimize latency. Default region is `iad1` (Washington D.C., USA) for all new projects.

## Signature / Usage

```json
// vercel.json — project-wide
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "regions": ["sfo1"]
}
```

```json
// vercel.json — per-function override
{
  "regions": ["iad1"],
  "functionFailoverRegions": ["cle1"],
  "functions": {
    "api/eu-data.js": {
      "regions": ["cdg1"],
      "functionFailoverRegions": ["lhr1"]
    }
  }
}
```

## Region Limits by Plan

| Plan | Function regions |
|------|-----------------|
| Hobby | Single region |
| Pro | 3 regions |
| Enterprise | All regions |

## Configuration Methods

| Method | How |
|--------|-----|
| Dashboard | Project Settings → Functions → Function Regions |
| `vercel.json` | `"regions": ["region-id"]` |
| Per-function | `functions` property with `regions` array |
| CLI | `vercel deploy --regions sfo1` |

## Failover

- **All runtimes**: Automatic multi-AZ failover within same region on all plans
- **Edge runtime**: Automatic cross-region failover on all plans
- **Node.js runtime (Enterprise only)**: Configure `functionFailoverRegions` in `vercel.json` or enable in dashboard

```json
// vercel.json — Node.js failover (Enterprise)
{
  "functionFailoverRegions": ["dub1", "fra1"]
}
```

- Failover regions must differ from primary `regions`
- Per-function `functionFailoverRegions` is Enterprise only and accepts up to 4 region IDs; per-function `regions` / `functionFailoverRegions` completely override the project-level setting
- Routing Middleware deploys to all regions by default (fewer regions on Hobby)

## Selected Region IDs

| Region | ID |
|--------|----|
| Washington D.C., USA (default) | `iad1` |
| San Francisco, USA | `sfo1` |
| Cleveland, USA | `cle1` |
| Portland, USA | `pdx1` |
| Montreal, Canada | `yul1` |
| Dublin, Ireland | `dub1` |
| London, UK | `lhr1` |
| Frankfurt, Germany | `fra1` |
| Paris, France | `cdg1` |
| Stockholm, Sweden | `arn1` |
| Singapore | `sin1` |
| Tokyo, Japan | `hnd1` |
| Osaka, Japan | `kix1` |
| Seoul, South Korea | `icn1` |
| Hong Kong | `hkg1` |
| Sydney, Australia | `syd1` |
| Mumbai, India | `bom1` |
| São Paulo, Brazil | `gru1` |
| Cape Town, South Africa | `cpt1` |

## Access from Mainland China

Vercel has no regions or Points of Presence in mainland China, so sites can load slowly or fail to load there, and Vercel can't guarantee availability or performance. Contributing factors: no infrastructure in mainland China, network controls (the Great Firewall can block or throttle domains, including `.vercel.app`), and licensing (hosting there requires an ICP license, which Vercel does not offer).

To reduce slow and blocked requests: use a custom domain instead of `.vercel.app`, self-host third-party resources, and if needed compare a static mirror outside mainland China, a separate version hosted in mainland China (requires ICP license), or a managed delivery service (Vercel does not recommend a reverse proxy in front of the project).

## Notes

- Vercel lists 19 compute-capable regions and 126 Points of Presence (PoPs); the table above omits `bru1`, which appears in the failover orders but not in the region list
- Local development (`vercel dev`) runs in region `dev1` (localhost)
- Default region `iad1` failover order (P0 to P19): `iad1`, `cle1`, `yul1`, `sfo1`, `pdx1`, `dub1`, `lhr1`, `cdg1`, `fra1`, `bru1`, `arn1`, `gru1`, `hnd1`, `kix1`, `icn1`, `bom1`, `syd1`, `hkg1`, `sin1`, `cpt1`; traffic is rerouted to the next closest region during regional downtime
- Source: https://vercel.com/docs/regions (fetched 2026-12-26)
- Source: https://vercel.com/docs/functions/configuring-functions/region (fetched 2026-12-26)
- Deploying to more regions than plan allows causes the deployment to fail before build
- Choosing regions far from external services increases latency
- ISR cache region is tied to the project's default function region

## Related

- [configuring-functions.md](./configuring-functions.md)
- [fluid-compute.md](./fluid-compute.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
