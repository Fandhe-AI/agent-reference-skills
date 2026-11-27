---
source: https://docs.cloud.google.com/data-fusion/docs/concepts/versioning
---

# Cloud Data Fusion versioning scheme

Cloud Data Fusion uses the semantically versioned industry standard (`MAJOR.MINOR.PATCH.REVISION`).

## Signature / Usage

Update an instance to a version and a patch revision (example from the gcloud help; it shows the syntax with `6.9.2`, a version that is past its last day of support, so use a supported version from the version support policy instead, see Notes):

```bash
gcloud beta data-fusion instances update --project=my-project \
    --location=my-location --version=6.9.2 \
    --patch_revision=6.9.2.1 my-instance
```

### Version parts

- **Major version**: if any backwards incompatible changes are introduced, major versions typically are incremented. A major version increments the version from `MAJOR.MINOR` to `MAJOR+1.MINOR`.
- **Minor version**: typically released twice a year; typically includes new features, enhancements, deprecations, bug fixes and performance improvements. Minor version releases require upgrading both Cloud Data Fusion instances and pipelines. A minor version increments the version from `MAJOR.MINOR` to `MAJOR.MINOR+1`.
- **Patch release**: typically includes major bug fixes. Patch releases require upgrading both instances and pipelines.
- **Patch revision**: the fourth suffix, such as `6.9.2.1`; includes security updates and bug fixes for the Cloud Data Fusion platform. These revisions only require upgrading instances. Pipeline upgrades are disassociated and aren't required with patch revisions.

## Notes

- The current support schedule is in the version support policy page.
- `gcloud beta data-fusion instances update` has `--version=VERSION` ("Version of Datafusion to update to") and `--patch_revision=PATCH_REVISION` ("Patch revision version of Cloud Data Fusion to update to") in the gcloud 593.0.0 help; `data-fusion` is available only in the beta track.
- Source: https://docs.cloud.google.com/data-fusion/docs/concepts/versioning (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/instances/update (gcloud 593.0.0 help)
- The gcloud help example updates to `--version=6.9.2` and `--patch_revision=6.9.2.1`. The Cloud Data Fusion version support policy lists the last day of support of 6.9 as March 31, 2025 and of 6.11.1 as February 28, 2027 (https://docs.cloud.google.com/data-fusion/docs/version-support-policy, retrieved 2026-11-28), and says "When a version is not supported, existing instances will continue to work, but no new instances can be created." Use the example for its syntax only, and pick a supported version and patch revision as the update target.

## Related

- [version-support-policy.md](./version-support-policy.md)
- [upgrading.md](./upgrading.md)
