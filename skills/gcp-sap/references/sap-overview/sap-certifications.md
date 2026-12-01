---
source: https://docs.cloud.google.com/sap/docs/sap-certifications
---

# SAP certifications for Google Cloud

Consolidated information about the certifications SAP has published for running SAP solutions on Google Cloud, including the Compute Engine machine types and supported block storage.

## Signature / Usage

How the certified solutions and machine types table works:

- Filter machine types by SAP solution, vCPU range, memory range, or all of these.
- Click a row to open its detail view with additional SAP certification information for that machine type.
- In the **Certified SAP solution** field, **All** shows every Compute Engine machine type SAP has certified.
- **SAP NetWeaver** represents the ABAP Platform components: SAP NetWeaver application server, SAP S/4HANA (3-tier configuration), SAP BW/4HANA (3-tier configuration), SAP ECC, SAP Business Suite, SAP NetWeaver Business Warehouse, SAP Landscape Transformation Replication Server (SLT), and SAP Solution Manager.
- SAP BusinessObjects BI Suite and SAP Financial Consolidation are also certified for Google Cloud but are omitted from the table because they can run on any Compute Engine machine type.
- Compute Engine calculates disk size, machine type memory and network usage in JEDEC binary gigabytes (GB), also known as gibibytes (GiB): 1 GiB is 2^30 bytes, 1 TiB is 2^40 bytes, or 1024 JEDEC GBs.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/list (gcloud 593.0.0 help):

```bash
gcloud compute machine-types list
```

## Options / Props

### Certified solutions and machine types

The table is split into three pages, generated from the data the source's interactive table loads:

- [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md): general-purpose machine types (137 rows), with the conditions for custom machine types.
- [sap-certifications-compute-memory.md](./sap-certifications-compute-memory.md): compute-optimized and memory-optimized machine types (63 rows).
- [sap-certifications-hana.md](./sap-certifications-hana.md): SAP HANA application type, sizing method and certified block storage per machine type (159 rows).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-certifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/machine-types/list (gcloud 593.0.0 help). The help marks the positional `NAME` argument and the `--regexp` flag as DEPRECATED ("Argument NAME is deprecated. Use --filter=\"name=( 'NAME' ... )\""); the snippet uses neither. The command lists Compute Engine machine types in general, not only SAP-certified ones.
- The table in the source is an embedded interactive frame, not part of the source text. The three linked pages were generated from the JSON file that the frame loads, https://docs.cloud.google.com/sap/docs/static/sap-certification-widget/sap_certification_data.json (retrieved 2026-12-01). Region and zone availability of machine types: https://docs.cloud.google.com/compute/docs/regions-zones#available.
- N2D machine types: the release notes state "[February 27, 2026] The CPU platform AMD EPYC Rome is no longer available for use with N2D machine types." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30).
- SAP resources named by the source: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406); [Certified and supported SAP HANA hardware directory](https://www.sap.com/dmc/exp/2014-09-02-hana-hardware/enEN/#/solutions?filters=iaas;ve:29).
- Machine families, M-series and machine type documentation are covered by the gcp-compute skill. Machine families reference: https://docs.cloud.google.com/compute/docs/machine-resource.

## Related

- [sap-certifications-general-purpose.md](./sap-certifications-general-purpose.md)
- [sap-certifications-compute-memory.md](./sap-certifications-compute-memory.md)
- [sap-certifications-hana.md](./sap-certifications-hana.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
- [checklist-sap-hana.md](./checklist-sap-hana.md)
- [checklist-sap-netweaver.md](./checklist-sap-netweaver.md)
